#!/usr/bin/env python3
"""Report the version of every module, as the `versions` topic channel would.

Reads every `modules/**/main.nf`, extracts the outputs sent to `topic: versions` (plus MultiQC's `emit: versions`)
and runs each `eval(...)` command in the module's container. Fixed `val(...)`
versions are reported as-is. Prints YAML in the same shape as
`pipeline_info/nallo_software_mqc_versions.yml`.

With `--compare A B`, reads the modules from two git refs (tags, branches, commits) and prints
YAML with the tool versions that differ (`changed`, `added`, `removed`), keyed by process and tool.
Modules that only write a `versions.yml` (releases before 0.12.0) are not supported and are
left out. All versions are quoted strings.

Usage:
    python .github/scripts/module_versions.py [--engine docker|podman] [--registry quay.io] [--jobs N] [--output FILE]
    python .github/scripts/module_versions.py --compare 0.13.0 upstream/dev
"""

import argparse
import io
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]


@dataclass
class Version:
    tool: str
    bin_dir: Path | None = None  # module's resources/usr/bin on the host, put on PATH like Nextflow does
    command: str | None = None  # eval() command
    value: str | None = None  # fixed val() or eval() result
    error: str | None = None


@dataclass
class Module:
    path: Path
    process: str
    container: str | None
    versions: list[Version] = field(default_factory=list)
    legacy: bool = False  # only writes versions.yml, not supported


def read_string_literal(text: str, start: int) -> tuple[str, int]:
    """Read a Groovy string literal starting at text[start] (a quote). Return (value, end index)."""
    quote = text[start]
    escapes = {"n": "\n", "t": "\t"}
    out = []
    i = start + 1
    while i < len(text):
        c = text[i]
        if c == "\\" and i + 1 < len(text):
            out.append(escapes.get(text[i + 1], text[i + 1]))
            i += 2
        elif c == quote:
            return "".join(out), i + 1
        else:
            out.append(c)
            i += 1
    raise ValueError(f"Unterminated string literal: {text[start : start + 60]}")


def parse_call_args(line: str, name: str) -> list[str]:
    """Return the string literal argument of every `name(...)` call in line."""
    args = []
    for match in re.finditer(rf"(?<![A-Za-z_]){name}\(\s*(['\"])", line):
        value, _ = read_string_literal(line, match.start(1))
        args.append(value)
    return args


def parse_container(text: str) -> str | None:
    """Return the docker image of the `container` directive."""
    match = re.search(r"^\s*container\s+(.*?)(?=\n\s*\n|\n\s*input:|\n\s*output:)", text, re.S | re.M)
    if not match:
        return None
    expr = match.group(1).strip()
    if "${" not in expr:
        return read_string_literal(expr, 0)[0]
    # nf-core ternary: "${ singularity ? 'https://...' : 'docker/image' }"
    images = [m.group(1) for m in re.finditer(r"'([^']+)'", expr)]
    images = [i for i in images if i not in ("singularity", "apptainer") and not i.startswith("https://")]
    return images[-1] if images else None


def parse_module(path: Path, root: Path) -> Module | None:
    text = path.read_text()
    process = re.search(r"^\s*process\s+(\w+)", text, re.M)
    if not process:
        return None
    module = Module(path=path.relative_to(root), process=process.group(1), container=parse_container(text))
    bin_dir = path.parent / "resources" / "usr" / "bin"
    for line in text.splitlines():
        # Also match version tuples that only use `emit:`. This is for MultiQC, which can't send its version to
        # the `versions` topic because it consumes that topic (the pipeline would hang).
        is_version_tuple = "${task.process}" in line and "eval(" in line
        if not (re.search(r"topic:\s*versions", line) or is_version_tuple):
            continue
        vals = parse_call_args(line, "val")
        evals = parse_call_args(line, "eval")
        # vals[0] is "${task.process}", vals[1] is the tool, vals[2] a fixed version
        if evals:
            module.versions.append(
                Version(tool=vals[1], bin_dir=bin_dir if bin_dir.is_dir() else None, command=evals[0])
            )
        else:
            module.versions.append(Version(tool=vals[1], value=vals[2].strip("\"'")))
    module.legacy = not module.versions and "versions.yml" in text
    return module if module.versions or module.legacy else None


def collect_modules(root: Path) -> list[Module]:
    modules = [parse_module(path, root) for path in sorted(root.glob("modules/**/main.nf"))]
    return [m for m in modules if m]


def extract_ref(ref: str, dest: Path) -> Path:
    """Write the `modules/` directory of a git ref to dest, without touching the working tree."""
    archive = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "archive", "--format=tar", ref, "modules"], capture_output=True
    )
    if archive.returncode != 0:
        sys.exit(f"Could not read modules from ref '{ref}': {archive.stderr.decode().strip()}")
    with tarfile.open(fileobj=io.BytesIO(archive.stdout)) as tar:
        tar.extractall(dest, filter="data")
    return dest


def with_registry(image: str, registry: str) -> str:
    """Prefix the default registry like Nextflow's `docker.registry` does."""
    first = image.split("/", 1)[0]
    return image if "." in first or ":" in first or first == "localhost" else f"{registry}/{image}"


def run_in_container(engine: str, image: str, commands: list[tuple[str, Path | None]]) -> list[tuple[str | None, str | None]]:
    """Run (command, bin_dir) pairs for one image in a single container. Return (value, error) per command."""
    with tempfile.TemporaryDirectory(prefix="module_versions_") as tmp:
        tmp_path = Path(tmp)
        os.chmod(tmp_path, 0o777)
        bin_dirs = sorted({str(b) for _, b in commands if b})
        mounts = ["-v", f"{tmp}:/nv"]
        for k, bin_dir in enumerate(bin_dirs):
            mounts += ["-v", f"{bin_dir}:/nv-bin/{k}:ro"]
        driver = []
        for i, (command, bin_dir) in enumerate(commands):
            path_prefix = f"/nv-bin/{bin_dirs.index(str(bin_dir))}:" if bin_dir else ""
            # Same as Nextflow's task wrapper: nxf_eval_cmd STDOUT STDERR bash -c "<cmd with \" escaped>"
            escaped = command.replace('"', '\\"')
            (tmp_path / f"{i}.sh").write_text(f'export PATH="{path_prefix}$PATH"\nbash -c "{escaped}"\n')
            driver.append(f"bash /nv/{i}.sh > /nv/{i}.out 2> /nv/{i}.err; echo $? > /nv/{i}.rc")
        (tmp_path / "run.sh").write_text("\n".join(driver) + "\n")
        result = subprocess.run(
            # Keep the image entrypoint like Nextflow does: some images (e.g. MultiQC) activate their env in it
            [engine, "run", "--rm", "-u", f"{os.getuid()}:{os.getgid()}", *mounts, "-w", "/nv", image]
            + ["bash", "/nv/run.sh"],
            capture_output=True,
            text=True,
        )
        results: list[tuple[str | None, str | None]] = []
        for i in range(len(commands)):
            rc_file = tmp_path / f"{i}.rc"
            if not rc_file.exists():
                results.append((None, f"container failed: {result.stderr.strip()[-300:]}"))
                continue
            rc = rc_file.read_text().strip()
            stdout = (tmp_path / f"{i}.out").read_text().strip()
            stderr = (tmp_path / f"{i}.err").read_text().strip()[-300:]
            if rc != "0":
                results.append((None, f"exit {rc}: {stderr}"))
            elif not stdout:
                # Pipes like `tool --version | sed ...` exit 0 even when the tool is missing
                results.append((None, f"empty output: {stderr}"))
            else:
                results.append((stdout, None))
        return results


def run_versions(modules: list[Module], engine: str, registry: str, jobs: int) -> None:
    """Fill in Version.value/error for all eval commands. Identical image+command pairs run once."""
    by_image: dict[str, dict[tuple[str, Path | None], list[Version]]] = {}
    for module in modules:
        for version in module.versions:
            if version.command is None:
                continue
            if module.container is None:
                version.error = "no container found"
                continue
            image = with_registry(module.container, registry)
            by_image.setdefault(image, {}).setdefault((version.command, version.bin_dir), []).append(version)

    n_commands = sum(map(len, by_image.values()))
    print(f"Running {n_commands} version commands in {len(by_image)} images", file=sys.stderr)
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        futures = {image: pool.submit(run_in_container, engine, image, list(cmds)) for image, cmds in by_image.items()}
        for image, future in futures.items():
            for versions, (value, error) in zip(by_image[image].values(), future.result()):
                for version in versions:
                    version.value, version.error = value, error
            print(f"  done: {image}", file=sys.stderr)


def to_yaml(data: dict, indent: int = 0) -> list[str]:
    """Minimal YAML emitter for nested dicts/lists of strings. Strings are always quoted (JSON strings
    are valid YAML), so versions like 1.10 stay strings instead of becoming the number 1.1."""
    pad = "  " * indent
    lines = []
    for key, value in data.items():
        key = key if re.fullmatch(r"[A-Za-z_][\w-]*", key) else json.dumps(key)
        if isinstance(value, dict) and value:
            lines += [f"{pad}{key}:", *to_yaml(value, indent + 1)]
        elif isinstance(value, list) and value:
            lines += [f"{pad}{key}:", *(f"{pad}  - {json.dumps(v)}" for v in value)]
        else:
            lines.append(f"{pad}{key}: {json.dumps(value)}")
    return lines


def display(version: Version) -> str:
    return f"ERROR: {version.error}" if version.error else str(version.value)


def versions_yaml(modules: list[Module]) -> str:
    lines = []
    for module in sorted(modules, key=lambda m: (m.process, str(m.path))):
        if module.legacy:
            lines.append(f"{module.process}: {{}} # {module.path.parent} (versions.yml, not supported)")
            continue
        lines.append(f"{module.process}: # {module.path.parent}")
        for version in module.versions:
            lines.append(f"  {version.tool}: {json.dumps(display(version))}")
    return "\n".join(lines) + "\n"


def compare_report(ref_a: str, a: list[Module], ref_b: str, b: list[Module]) -> str:
    def table(modules: list[Module]) -> dict[tuple[str, str], str]:
        return {(m.process, v.tool): display(v) for m in modules for v in m.versions}

    def nest(rows: dict[tuple[str, str], object]) -> dict[str, dict[str, object]]:
        out: dict[str, dict[str, object]] = {}
        for (process, tool), value in sorted(rows.items()):
            out.setdefault(process, {})[tool] = value
        return out

    old, new = table(a), table(b)
    # A process that only wrote versions.yml in the other ref existed there, so it isn't added/removed
    legacy_a = {m.process for m in a if m.legacy}
    legacy_b = {m.process for m in b if m.legacy}
    report = {
        "ref_a": ref_a,
        "ref_b": ref_b,
        "changed": nest({k: {"old": old[k], "new": new[k]} for k in old.keys() & new.keys() if old[k] != new[k]}),
        "added": nest({k: new[k] for k in new.keys() - old.keys() if k[0] not in legacy_a}),
        "removed": nest({k: old[k] for k in old.keys() - new.keys() if k[0] not in legacy_b}),
    }
    return "\n".join(to_yaml(report)) + "\n"


def count_errors(modules: list[Module]) -> int:
    return sum(1 for m in modules for v in m.versions if v.error)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--compare", nargs=2, metavar=("REF_A", "REF_B"), help="Compare module versions of two git refs")
    parser.add_argument("--engine", default="docker", choices=["docker", "podman"])
    parser.add_argument("--registry", default="quay.io", help="Registry for images without one (default: quay.io)")
    parser.add_argument("--jobs", type=int, default=4, help="Containers to run in parallel (default: 4)")
    parser.add_argument("-o", "--output", type=Path, help="Write the report here instead of stdout")
    args = parser.parse_args()

    with tempfile.TemporaryDirectory(prefix="module_versions_refs_") as tmp:
        if args.compare:
            ref_a, ref_b = args.compare
            a = collect_modules(extract_ref(ref_a, Path(tmp) / "a"))
            b = collect_modules(extract_ref(ref_b, Path(tmp) / "b"))
            run_versions(a + b, args.engine, args.registry, args.jobs)
            output = compare_report(ref_a, a, ref_b, b)
            failed = count_errors(a) + count_errors(b)
            n_modules = f"{len(a)} + {len(b)}"
        else:
            modules = collect_modules(REPO_ROOT)
            run_versions(modules, args.engine, args.registry, args.jobs)
            output = versions_yaml(modules)
            failed = count_errors(modules)
            n_modules = str(len(modules))

    if args.output:
        args.output.write_text(output)
    else:
        sys.stdout.write(output)
    print(f"{n_modules} modules, {failed} failed version commands", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
