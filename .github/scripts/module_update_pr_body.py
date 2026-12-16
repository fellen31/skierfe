#!/usr/bin/env python3
"""Build the title and body of an automated nf-core module update PR.

Run from the repository root after the update patch and the regenerated snapshots have been
applied to the working tree (not committed). Old state is read from HEAD (the base branch).
"""

import argparse
import difflib
import json
import os
import re
import subprocess
from pathlib import Path

UPSTREAM = "https://github.com/nf-core/modules"
MAX_DIFF_CHARS = 40000
# Process names in versions maps, e.g. "BCFTOOLS_CONCAT" or "CSVTK_JOIN"
PROCESS_KEY = re.compile(r"^[A-Z0-9_]+$")
CONDA_DEP = re.compile(r"^\s*-\s*(?:[\w.-]+::)?([\w.-]+)\s*[=<>]+\s*([^\s#]+)")


def git(*args, check=True):
    return subprocess.run(["git", *args], check=check, capture_output=True, text=True).stdout


def old_text(path):
    result = subprocess.run(["git", "show", f"HEAD:{path}"], capture_output=True, text=True)
    return result.stdout if result.returncode == 0 else ""


def new_text(path):
    p = Path(path)
    return p.read_text() if p.exists() else ""


def conda_versions(text):
    return {m.group(1): m.group(2) for m in map(CONDA_DEP.match, text.splitlines()) if m}


def interface_blocks(text, kind):
    """Return the input/output (module) or take/emit (subworkflow) declarations."""
    if kind == "module":
        m = re.search(r"^\s*input:\s*$(.*?)^\s*(?:when|script|exec|stub):\s*$", text, re.S | re.M)
        return [line.strip() for line in m.group(1).splitlines() if line.strip()] if m else []
    blocks = []
    for name in ("take", "emit"):
        m = re.search(rf"^\s*{name}:\s*$(.*?)^\s*(?:main|emit|\}}|publish):?\s*$", text, re.S | re.M)
        if m:
            blocks += [f"{name}:"] + [line.strip() for line in m.group(1).splitlines() if line.strip()]
    return blocks


def cell(text):
    """Escape a value for use inside a Markdown table cell."""
    return str(text).replace("|", "\\|")


def component_dir(c):
    return f"{c['type']}s/nf-core/{c['name']}"


def patch_status(component, log):
    if not component["patch"]:
        return ""
    name = re.escape(component["name"])
    if re.search(rf"Failed to (?:apply patch for|patch) \w+ '(?:nf-core/)?{name}'", log):
        return "❌ failed, re-apply manually"
    return "✅ re-applied"


def flatten_diffs(old, new, path=()):
    """Yield paths of leaves that differ between two JSON structures."""
    if isinstance(old, dict) and isinstance(new, dict):
        for key in sorted(set(old) | set(new)):
            if key not in old or key not in new:
                yield path + (key,)
            else:
                yield from flatten_diffs(old[key], new[key], path + (key,))
    elif isinstance(old, list) and isinstance(new, list) and len(old) == len(new):
        for i, (o, n) in enumerate(zip(old, new)):
            yield from flatten_diffs(o, n, path + (i,))
    elif old != new:
        yield path


def is_version_path(path):
    # {"PROCESS_NAME": {"tool": "1.2"}} inside a snapshot's content
    return len(path) >= 2 and isinstance(path[-2], str) and bool(PROCESS_KEY.match(path[-2]))


def snapshot_changes(snap_path):
    """Map snapshot name -> 'versions only' | 'content' | 'added' | 'removed'."""
    try:
        old = json.loads(old_text(snap_path) or "{}")
        new = json.loads(new_text(snap_path) or "{}")
    except json.JSONDecodeError:
        return {"(unparsable snapshot)": "content"}
    changes = {}
    for name in sorted(set(old) | set(new)):
        if name not in old:
            changes[name] = "added"
        elif name not in new:
            changes[name] = "removed"
        else:
            diffs = list(flatten_diffs(old[name].get("content"), new[name].get("content")))
            if diffs:
                changes[name] = "versions only" if all(map(is_version_path, diffs)) else "content"
    return changes


def load_results(results_dir):
    results = {}
    for f in Path(results_dir).glob("**/result.json") if results_dir else []:
        r = json.loads(f.read_text())
        results[r["test"]] = r["status"]
    return results


def build(group, components, tests, results, log):
    lines, title_versions, interface_changed, patch_failed = [], {}, False, False

    lines += [
        f"Automated update of the nf-core `{group}` components by "
        "[update-nf-core-modules](../blob/dev/.github/workflows/update-nf-core-modules.yml).",
        "",
        "## Components",
        "",
        "| Component | Commits | Tool versions | Interface | Patch |",
        "| --- | --- | --- | --- | --- |",
    ]
    interface_diffs = []
    for c in components:
        d = component_dir(c)
        old_v = conda_versions(old_text(f"{d}/environment.yml"))
        new_v = conda_versions(new_text(f"{d}/environment.yml"))
        bumps = [f"{k} {old_v.get(k, '–')} → {v}" for k, v in sorted(new_v.items()) if old_v.get(k) != v]
        for k, v in new_v.items():
            if old_v.get(k) != v:
                title_versions.setdefault(k, set()).add(v)

        main = f"{d}/main.nf"
        old_if, new_if = interface_blocks(old_text(main), c["type"]), interface_blocks(new_text(main), c["type"])
        changed = old_if != new_if
        interface_changed |= changed
        if changed:
            diff = "\n".join(difflib.unified_diff(old_if, new_if, "before", "after", lineterm="", n=1))
            interface_diffs += [f"<details><summary><code>{c['name']}</code></summary>", "", "```diff", diff, "```", "</details>", ""]

        patch = patch_status(c, log)
        patch_failed |= patch.startswith("❌")
        compare = f"[{c['old_sha'][:7]}…{c['new_sha'][:7]}]({UPSTREAM}/compare/{c['old_sha']}...{c['new_sha']})"
        lines.append(
            f"| `{c['type']}s/{c['name']}` | {compare} | {'<br>'.join(bumps) or 'no change'} "
            f"| {'⚠️ changed' if changed else 'unchanged'} | {patch} |"
        )

    if interface_diffs:
        lines += ["", "### Interface changes", "", "Inputs/outputs changed. Check every caller in `subworkflows/`, `workflows/` and `conf/modules/`.", ""]
        lines += interface_diffs

    lines += ["", "## Tests", ""]
    failed = [t for t in tests if results.get(t) != "pass"]
    snap_diff_files = []
    if tests:
        lines += [
            "Each related test was run with `nf-test test <file> --profile=+docker --update-snapshot`.",
            "",
            "| Test | Result | Snapshot changes |",
            "| --- | --- | --- |",
        ]
        for t in tests:
            status = {"pass": "✅", "fail": "❌"}.get(results.get(t), "⚠️ no result")
            changes = snapshot_changes(f"{t}.snap") if Path(f"{t}.snap").exists() or old_text(f"{t}.snap") else {}
            if changes:
                snap_diff_files.append(f"{t}.snap")
            summary = "<br>".join(f"`{cell(name)}`: {kind}" for name, kind in changes.items()) or "none"
            lines.append(f"| `{t}` | {status} | {summary} |")
    else:
        lines.append("No related nf-test tests found.")

    if snap_diff_files:
        diff = git("diff", "HEAD", "--", *snap_diff_files)
        if len(diff) > MAX_DIFF_CHARS:
            diff = diff[:MAX_DIFF_CHARS] + "\n... (truncated, see the Files changed tab)"
        lines += ["", "<details><summary>Snapshot diff</summary>", "", "```diff", diff, "```", "</details>"]

    lines += ["", "## Checklist", ""]
    if failed:
        lines.append(f"- [ ] Fix failing tests: {', '.join(f'`{t}`' for t in failed)} (then re-run them with `--update-snapshot`)")
    if interface_changed:
        lines.append("- [ ] Adapt callers to the interface changes above")
    if patch_failed:
        lines.append("- [ ] Re-apply failed patches with `nf-core modules patch`")
    lines += [
        "- [ ] Review the snapshot changes: only expected version/output changes, no lost outputs",
        "- [ ] Check the `CHANGELOG.md` line the bot added under `Changed`",
    ]

    title = f"Update {group} modules"
    changelog = f"Updated nf-core `{group}` modules"
    main_tool = title_versions.get(group.removeprefix("swf-"))
    if main_tool and len(main_tool) == 1:
        version = next(iter(main_tool))
        title += f" to {version}"
        changelog += f" to {version}"

    draft = bool(failed or patch_failed)
    return title, changelog, "\n".join(lines) + "\n", draft


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--group", required=True, help="Group JSON from find_outdated_modules.py")
    parser.add_argument("--tests", default="[]", help="JSON list of related test files")
    parser.add_argument("--results-dir", default="")
    parser.add_argument("--update-log", default="")
    parser.add_argument("--body-file", required=True)
    args = parser.parse_args()

    group = json.loads(args.group)
    log = Path(args.update_log).read_text() if args.update_log and Path(args.update_log).exists() else ""
    title, changelog, body, draft = build(group["group"], group["components"], json.loads(args.tests), load_results(args.results_dir), log)

    Path(args.body_file).write_text(body)
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as fh:
            fh.write(f"title={title}\nchangelog={changelog}\ndraft={str(draft).lower()}\n")
    print(title, f"(draft={draft})")


if __name__ == "__main__":
    main()
