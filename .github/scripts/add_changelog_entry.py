#!/usr/bin/env python3
"""Add a line for a PR under `### Changed` of the newest version in CHANGELOG.md.

Does nothing if CHANGELOG.md already links to the PR. Exits 0 in both cases.
"""

import argparse
import re
from pathlib import Path

REPO_URL = "https://github.com/genomic-medicine-sweden/nallo"


def add_entry(text, pr, entry):
    if f"/pull/{pr})" in text:
        return text, False
    line = f"- [#{pr}]({REPO_URL}/pull/{pr}) - {entry}"
    lines = text.split("\n")

    # The newest version section: from the first "## " heading to the next one
    start = next(i for i, l in enumerate(lines) if l.startswith("## "))
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))

    changed = next((i for i in range(start, end) if lines[i].strip() == "### Changed"), None)
    if changed is None:
        # Add a new section before the next version (after any trailing blank lines)
        insert = end
        while insert > start and not lines[insert - 1].strip():
            insert -= 1
        lines[insert:insert] = ["", "### Changed", "", line]
    else:
        section_end = next((i for i in range(changed + 1, end) if re.match(r"^#{2,3} ", lines[i])), end)
        items = [i for i in range(changed + 1, section_end) if lines[i].startswith("- ")]
        insert = items[-1] + 1 if items else changed + 1
        lines[insert:insert] = [line] if items else ["", line]
    return "\n".join(lines), True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pr", required=True, type=int)
    parser.add_argument("--entry", required=True, help="Text after the PR link")
    parser.add_argument("--changelog", default="CHANGELOG.md")
    args = parser.parse_args()

    path = Path(args.changelog)
    text, added = add_entry(path.read_text(), args.pr, args.entry)
    if added:
        path.write_text(text)
    print("added" if added else "already present")


if __name__ == "__main__":
    main()
