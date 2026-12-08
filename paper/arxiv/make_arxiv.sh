#!/bin/bash
# Builds paper/draft.tex in a clean folder with only the files arXiv needs, and the upload archive.
# Run from the repository root: bash paper/arxiv/make_arxiv.sh
set -e
out=paper/arxiv/build; rm -rf "$out"; mkdir -p "$out"
cp paper/draft.tex "$out/"; cp -r paper/parts paper/tables "$out/"; rm -f "$out/tables/"*.json "$out/tables/"*.tsv
( cd "$out" && for i in 1 2 3; do pdflatex -interaction=nonstopmode draft.tex >/dev/null; done )
grep -q '^!' "$out/draft.log" && { echo "LaTeX errors, see $out/draft.log"; exit 1; }
grep -E 'undefined' "$out/draft.log" || true
tar -C "$out" -czf paper/arxiv/arxiv-upload.tar.gz draft.tex parts tables
echo "OK: $(pdfinfo "$out/draft.pdf" | awk '/Pages/{print $2}') pages, paper/arxiv/arxiv-upload.tar.gz"
