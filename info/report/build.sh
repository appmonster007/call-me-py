#!/usr/bin/env bash
# Compile the report to info/report/report.pdf.
#
#   ./build.sh          build (latexmk if installed, otherwise pdflatex three times)
#   ./build.sh clean    remove the build directory and the PDF
#
# Intermediate files go to build/; only report.pdf is written next to main.tex.
set -euo pipefail
cd "$(dirname "$0")"

if [[ "${1:-}" == "clean" ]]; then
    rm -rf build report.pdf
    exit 0
fi

mkdir -p build
flags=(-interaction=nonstopmode -halt-on-error -file-line-error)
if command -v latexmk >/dev/null 2>&1; then
    latexmk -pdf -silent "${flags[@]}" -outdir=build main.tex
else
    for _ in 1 2 3; do
        pdflatex "${flags[@]}" -output-directory=build main.tex >/dev/null
    done
fi
cp build/main.pdf report.pdf
echo "wrote $(pwd)/report.pdf ($(pdfinfo report.pdf 2>/dev/null | awk '/^Pages/ {print $2}') pages)"
