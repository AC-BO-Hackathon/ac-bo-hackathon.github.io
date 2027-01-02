#!/usr/bin/env python3
"""Part 1 of the ESI: the Zenodo record's summary document, ready for pandoc.

latex/esi_all_projects.md is ac-bo-hackathon-2024-all-projects.md from the new
version of the AC-BO Hackathon 2024 record (10.5281/zenodo.25766339), copied
unchanged. This prints it with three changes and fails if any of them does
not apply exactly once, so a changed source cannot slip through unnoticed:

1. Project 22's entry gets the line "GitHub: repository no longer available",
   as Table III and ESI Tables S2 and S3 say. Every other entry has a GitHub
   line; the record's copy dropped project 22's along with the link.
2. Unless --project22-zip 1, project-22.zip is left out: its row in the file
   listing becomes "(no zip)" and the entry loses its "Archived code" line.
   Whether the new Zenodo version keeps project-22.zip is undecided; this is
   the one switch (scripts/make_esi.sh passes PROJECT22_ZIP through).
3. The "**Field:** value" lines under each project end in a hard line break,
   so each field prints on its own line instead of running into one paragraph,
   and the file listing's file-name column is narrower (layout only).

Usage: python3 scripts/esi_all_projects.py [--project22-zip 0|1] [SOURCE.md]
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOT_AVAILABLE = "repository no longer available"


def once(pattern, repl, text, what, flags=re.MULTILINE):
    new, n = re.subn(pattern, repl, text, flags=flags)
    if n != 1:
        sys.exit(f"esi_all_projects.py: expected one match for {what}, found {n}")
    return new


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project22-zip", choices=["0", "1"], default="0")
    ap.add_argument("source", nargs="?", default=str(ROOT / "latex" / "esi_all_projects.md"))
    args = ap.parse_args()
    text = Path(args.source).read_text(encoding="utf-8")

    # Project 22's entry, from its heading to the next rule.
    m = re.search(r"^## Project 22:.*?^---$", text, re.MULTILINE | re.DOTALL)
    if not m:
        sys.exit("esi_all_projects.py: project 22 entry not found")
    entry = m.group(0)
    if re.search(r"^\*\*GitHub:\*\*", entry, re.MULTILINE):
        sys.exit("esi_all_projects.py: project 22 already has a GitHub line; check the source")
    entry = once(r"^(\*\*Project page:\*\* .*)$", r"\1\n**GitHub:** " + NOT_AVAILABLE, entry,
                 "project 22's project page line")
    if args.project22_zip == "0":
        entry = once(r"^\*\*Archived code:\*\* project-22\.zip\n", "", entry,
                     "project 22's archived code line")
    text = text[:m.start()] + entry + text[m.end():]
    if args.project22_zip == "0":
        text = once(r"^\| project-22\.zip \| (Project 22: [^|]*?) \|$",
                    r"| *(no zip)* | \1 — " + NOT_AVAILABLE + " |", text,
                    "project-22.zip in the file listing")

    # Hard line break (two trailing spaces) after a field line that is followed
    # by another field line. A trailing backslash would be read as part of a
    # bare URL at the end of the line.
    text = re.sub(r"^(\*\*[A-Za-z ]+:\*\* .*?)[ \t]*\n(?=\*\*[A-Za-z ]+:\*\* )", r"\1  \n",
                  text, flags=re.MULTILINE)

    # Layout only: narrower file-name column in the file listing (pandoc sizes
    # the columns from the dashes in this line).
    text = once(r"^\|------\|---------\|$", "|----|------------|", text, "the file listing's rule")
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
