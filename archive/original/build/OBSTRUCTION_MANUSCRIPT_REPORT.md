# Standalone obstruction manuscript: build and verification

2026-09-29. Authoring-agent verification; not independent mathematical review.

## Outputs

- `build/covariant-obstruction.pdf`: 15-page standalone manuscript.
- `papers/covariant-obstruction.tex`: full source, using the shared bibliography.
- `build/research-notes.pdf`: original 24-page workbook, rebuilt successfully.
- `build/pdf-build.json`: build receipts, PDF hashes, log paths, and package checks.

## Commands and outcomes

`make check` and `make pdf` were attempted; Make is not installed on PATH.
At the user's suggestion the neighboring `timelike-minimal-11-4` native
Python build entry point was inspected and its approach adopted here.

`python scripts/dev.py doctor` found Python 3.13.3, SymPy 1.14.0, pdflatex,
and biber. It reported Make absent and installed nothing.

`python scripts/dev.py check` passed the project audit and all five check
scripts: 10 original identity groups, 4 first-session groups, 4 background
transfer groups, 5 construction-review groups, and 5 proper-obstruction
groups (28 total). The last suite includes 36 high-precision numerical cases.
The structural audit was rerun after integrating manuscript links.

`python scripts/dev.py pdf` built both documents, and
`python scripts/dev.py pdf --document obstruction` rebuilt the standalone
paper after its pagination corrections. Each recipe runs pdflatex, biber,
then enough pdflatex passes to settle references. The helper checks final
logs before reporting success.

The initial sandboxed TeX invocation failed because TeX Live could not access
its installation under AppData. The tool's escalation mechanism authorized
the local build outside that sandbox. No software or source was installed.
An initial two-column formula incorrectly used the `split` environment;
it was corrected to `aligned`. The first reference-resolution pass needed
an additional LaTeX run, so the helper now follows that rerun request with
a bounded number of passes. Its slashed-package receipt was also corrected
to recognize the package declaration across wrapped installation paths.
None of these were mathematical test failures.

## Final log and visual checks

Both final LaTeX logs have no undefined citations or references, duplicate
labels, overfull boxes, or outstanding rerun requests. Both Biber logs have
no WARN or ERROR entries. Both documents load the `slashed` package; the
workbook's slashed derivative macros are preserved.

All 15 manuscript pages were rendered using Windows.Data.Pdf. A page contact
sheet was inspected for margins and clipping, with larger individual views
of the title/contents, statements, rigidity, Hessian/volume calculation,
smooth-comparison energy, uniform localization, regularization, and references.
The contents were adjusted to fit together on the first page; the rigidity
lemma's statement was kept together. The final affected pages were rendered
and inspected again. No observed clipping or equation-number collision.

## Scope

These are structural, finite symbolic/numerical, typesetting, and
authoring-agent checks. They do not establish the analytic PDE theorem or
replace independent mathematical review. The manuscript's PA condition
and the unresolved weak–strong uniqueness problem remain explicit.
