#!/usr/bin/env bash
# Build the complete Electronic Supplementary Information: latex/esi.pdf.
#
#   Part 1  the summary document of the Zenodo record (latex/esi_all_projects.md,
#           ac-bo-hackathon-2024-all-projects.md of 10.5281/zenodo.25766339)
#   Part 2  ESI Tables S1 to S3 (latex/esi_tables.tex)
#
# One switch: PROJECT22_ZIP=1 keeps project-22.zip in Part 1, for a Zenodo
# version that still includes it. The default, 0, leaves it out.
#
#     scripts/make_esi.sh                  # project-22.zip left out
#     PROJECT22_ZIP=1 scripts/make_esi.sh  # project-22.zip kept
#
# Needs python3, pandoc (3.x) and pdflatex. Build with TeX Live 2023, like the
# manuscript (see latex/SUBMITTED_BASELINE.txt and the zip's README).
# Set ESI_TEX_ONLY=1 to stop after regenerating latex/esi_all_projects.tex.
set -euo pipefail
cd "$(dirname "$0")/.."

PROJECT22_ZIP="${PROJECT22_ZIP:-0}"
case "$PROJECT22_ZIP" in 0|1) ;; *) echo "PROJECT22_ZIP must be 0 or 1" >&2; exit 1 ;; esac

python3 scripts/esi_all_projects.py --project22-zip "$PROJECT22_ZIP" latex/esi_all_projects.md |
    pandoc -f markdown+autolink_bare_uris-auto_identifiers -t latex --wrap=preserve \
        -o latex/esi_all_projects.tex
echo "latex/esi_all_projects.tex (PROJECT22_ZIP=$PROJECT22_ZIP)"
[ "${ESI_TEX_ONLY:-0}" = 1 ] && exit 0

cd latex
for _ in 1 2; do
    pdflatex -interaction=nonstopmode -halt-on-error esi.tex >/dev/null
done
rm -f esi.aux esi.log esi.out
if command -v pdfinfo >/dev/null 2>&1; then
    pdfinfo esi.pdf | grep '^Pages'
fi
