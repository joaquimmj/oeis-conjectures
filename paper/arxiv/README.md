# arXiv submission kit (paper/draft.tex)

Build: `bash paper/arxiv/make_arxiv.sh` (from the repository root). It writes `paper/arxiv/build/draft.pdf` and
`paper/arxiv/arxiv-upload.tar.gz`. The archive contains draft.tex, parts/ and tables/ only; the PDF in it is identical to
`paper/draft.pdf`.

## Metadata to paste
- Title: Proofs and disproofs of conjectures in 509 OEIS entries
- Authors: Joaquim Manji-Jung
- Abstract: `paper/arxiv/abstract.txt` (plain text, under the 1,920-character limit)
- Comments: 117 pages. Scripts, Walnut proofs and certificates: https://github.com/joaquimmj/oeis-conjectures
- Primary category: math.CO (endorsed); cross-list: math.NT, cs.FL
- MSC class: 11B83, 11B85, 68R15, 05A15
- License: CC BY 4.0 (recommended for a preprint that others should be able to reuse)

## Checklist before upload
1. Same-day check of the OEIS history of the main entries (A347171, A033485, A007820, A284364): if an editor
   approved or someone else posted a proof, say so in Section 1.2.
2. Run `python3 paper/make_tables.py` and `python3 paper/first_dates.py`, then rebuild, so the counts and the dated
   appendix match the repository.
3. Every reference checked against the source (the bibliography marks the few that are not).
4. Run `make_arxiv.sh`, read the whole PDF once, then upload the archive and check arXiv's own preview.
