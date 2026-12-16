#!/usr/bin/env python3
"""Find outdated nf-core modules/subworkflows in modules.json and group them by tool.

Each group becomes one update PR on branch `modules-update/<group>`. An open PR for a group is
only rebuilt from the base branch (force-pushed) if it is "bot-only": every commit was authored
and committed by the bot and nobody has reviewed it. It is then rebuilt when upstream has a
newer version than the PR or when the PR conflicts with the base branch. Bot-only PRs for
groups that are no longer outdated (e.g. updated by hand) are listed for closing.

`--check-pr <group>` instead exits non-zero if the open PR for that group is not bot-only;
the update workflow runs it right before force-pushing.

Requires an authenticated `gh` CLI (GH_TOKEN in CI).
"""

import argparse
import base64
import json
import os
import subprocess
import sys
from pathlib import Path

NF_CORE_REPO = "https://github.com/nf-core/modules.git"
UPSTREAM = "nf-core/modules"
BRANCH_PREFIX = "modules-update/"
# Must match the author/committer set on create-pull-request in update-nf-core-tool.yml
BOT_EMAIL = "nallo-module-updater@users.noreply.github.com"


def gh_json(*args):
    out = subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout
    return json.loads(out) if out.strip() else None


def latest_sha(path, branch):
    commits = gh_json("api", f"repos/{UPSTREAM}/commits?path={path}&sha={branch}&per_page=1")
    return commits[0]["sha"] if commits else None


def open_prs(repo, base):
    """Open bot-branch PRs from this repository against `base`, keyed by group name."""
    prs = gh_json(
        "pr", "list", "--repo", repo, "--state", "open", "--limit", "1000",
        "--json", "number,headRefName,baseRefName,isCrossRepository,mergeable,latestReviews",
    )  # fmt: skip
    return {
        pr["headRefName"].removeprefix(BRANCH_PREFIX): pr
        for pr in prs or []
        if pr["headRefName"].startswith(BRANCH_PREFIX) and pr["baseRefName"] == base and not pr["isCrossRepository"]
    }


def is_bot_only(repo, pr):
    """True if every commit was authored and committed by the bot and there are no reviews."""
    if pr.get("latestReviews"):
        return False
    pages = gh_json("api", "--paginate", "--slurp", f"repos/{repo}/pulls/{pr['number']}/commits")
    emails = {c["commit"][role]["email"] for page in pages for c in page for role in ("author", "committer")}
    return emails <= {BOT_EMAIL}


def branch_shas(repo, branch):
    """Map (kind, name) -> git_sha from modules.json on a branch of this repository."""
    contents = gh_json("api", f"repos/{repo}/contents/modules.json?ref={branch}")
    data = json.loads(base64.b64decode(contents["content"]))["repos"][NF_CORE_REPO]
    return {
        (kind, name): info["git_sha"]
        for kind in ("modules", "subworkflows")
        for name, info in data.get(kind, {}).get("nf-core", {}).items()
    }


def open_pr_action(repo, group, pr):
    """Return (refresh, reason) for a group that already has an open PR."""
    if not is_bot_only(repo, pr):
        return False, "has commits or reviews from others"
    pr_shas = branch_shas(repo, pr["headRefName"])
    if any(pr_shas.get((c["type"] + "s", c["name"])) != c["new_sha"] for c in group["components"]):
        return True, "newer upstream version"
    if pr["mergeable"] == "CONFLICTING":
        return True, "conflicts with the base branch"
    return False, "up to date"


def find_groups(modules_json):
    repo = json.loads(Path(modules_json).read_text())["repos"][NF_CORE_REPO]
    groups = {}
    for kind in ("modules", "subworkflows"):
        for name, info in sorted(repo.get(kind, {}).get("nf-core", {}).items()):
            new_sha = latest_sha(f"{kind}/nf-core/{name}", info.get("branch", "master"))
            if not new_sha or new_sha == info["git_sha"]:
                continue
            print(f"outdated: {kind}/{name} {info['git_sha'][:7]} -> {new_sha[:7]}", file=sys.stderr)
            group = name.split("/")[0] if kind == "modules" else f"swf-{name}"
            groups.setdefault(group, []).append(
                {
                    "type": kind[:-1],  # module | subworkflow
                    "name": name,
                    "old_sha": info["git_sha"],
                    "new_sha": new_sha,
                    "patch": info.get("patch", ""),
                }
            )
    return [{"group": g, "components": c} for g, c in sorted(groups.items())]


def write_outputs(**outputs):
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            for key, value in outputs.items():
                fh.write(f"{key}={value}\n")


def write_summary(rows):
    if os.environ.get("GITHUB_STEP_SUMMARY") and rows:
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as fh:
            fh.write("| Group | Decision |\n| --- | --- |\n")
            fh.writelines(f"| `{group}` | {decision} |\n" for group, decision in rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--modules-json", default="modules.json")
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", ""))
    parser.add_argument("--base", default="dev", help="Base branch the PRs target")
    parser.add_argument("--max-prs", type=int, default=10)
    parser.add_argument("--only-tool", default="", help="Only consider this group (e.g. csvtk)")
    parser.add_argument("--check-pr", metavar="GROUP", help="Exit 1 if the open PR for GROUP is not bot-only")
    parser.add_argument("--dry-run", action="store_true", help="Print groups, do not check open PRs")
    args = parser.parse_args()

    if not args.dry_run and not args.repo:
        sys.exit("--repo or GITHUB_REPOSITORY is required")

    if args.check_pr:
        pr = open_prs(args.repo, args.base).get(args.check_pr)
        if pr and not is_bot_only(args.repo, pr):
            print(f"PR #{pr['number']} has commits or reviews from others, not touching it", file=sys.stderr)
            sys.exit(1)
        return

    groups = find_groups(args.modules_json)
    if args.only_tool:
        groups = [g for g in groups if g["group"] == args.only_tool]
    summary, stale = [], []

    if not args.dry_run:
        prs = open_prs(args.repo, args.base)
        outdated = {g["group"] for g in groups}
        selected = []
        for g in groups:
            pr = prs.get(g["group"])
            if pr is None:
                selected.append(g)
                summary.append((g["group"], "new PR"))
                continue
            refresh, reason = open_pr_action(args.repo, g, pr)
            summary.append((g["group"], f"{'refresh' if refresh else 'skip'} #{pr['number']}: {reason}"))
            if refresh:
                selected.append(g)
        groups = selected
        # Bot-only PRs whose group is no longer outdated on the base branch (e.g. updated by hand).
        # Not with --only-tool, where `outdated` only holds that one group.
        if not args.only_tool:
            for name, pr in sorted(prs.items()):
                if name not in outdated and is_bot_only(args.repo, pr):
                    stale.append(pr["number"])
                    summary.append((name, f"close #{pr['number']}: no longer outdated"))

    deferred = {g["group"] for g in groups[args.max_prs :]}
    groups = groups[: args.max_prs]
    summary = [(name, f"deferred to a later run (max_prs), was: {d}" if name in deferred else d) for name, d in summary]
    print(f"selected groups: {', '.join(g['group'] for g in groups) or 'none'}", file=sys.stderr)
    for group, decision in summary:
        print(f"{group}: {decision}", file=sys.stderr)

    if args.dry_run:
        print(json.dumps(groups, indent=2))
        return
    matrix = json.dumps(groups, separators=(",", ":"))
    write_outputs(matrix=matrix, stale=json.dumps(stale))
    write_summary(summary)
    print(matrix)


if __name__ == "__main__":
    main()
