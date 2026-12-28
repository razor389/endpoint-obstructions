# Endpoint obstructions

[Paper I (3+1, PDF)](docs/endpoint-obstructions.pdf) · [Paper II (2+1, PDF)](2plus1/paper-II.pdf) · [Paper III (2+1, PDF)](2plus1/paper-III.pdf) · [Paper III geometric variant (2+1, PDF)](2plus1/paper-III-geometric-variant.pdf)

[Paper I source](papers/endpoint-obstructions.tex) · [Build Paper I](#work-on-the-paper) · [Questions for specialists](SPECIALIST.md) · [Review queue](STATUS.md)

The main project is *Endpoint obstructions and nonlinear null
structure for scalar quasilinear waves*. The draft asks which coefficients
prevent proper endpoint solvability in two scalar wave equations. Its
analytic arguments await independent review.

For the two obstructions and the scalar converse, read §§1–18.
Sections 19–20 illustrate the limits of the gradient criterion.
Appendices A–C contain the algebra, variational structure and curvature
estimates.

Papers II and III belong to the [2+1 project](2plus1/START.md) and build
separately from Paper I.

- **Paper II** · *Fractional endpoint obstructions for quasilinear waves
  in two space dimensions*
- **Paper III** · *Nonlinear nullity and endpoint well-posedness for
  quasilinear waves in two space dimensions*
- **Paper III geometric variant** · *Optical superpositions and endpoint
  energy estimates for planar quasilinear waves* (research draft for verification)

## Start a review

The [author self-check](notes/author-review.md) separates the
[review of the October draft](docs/endpoint-review.pdf) from the revised
argument. It uses the numbering from before the
[appendix revision](notes/decisions.md#2026-12-27--appendix-revision-author-edit).
The earlier draft is stored locally as `build/pre-appendix-review.zip`.
The [blind derivation](reviews/c2-cap-v1/report.md) tests the classical
comparison hypotheses independently of that draft.

For the main proof, open the [comparison packet](reviews/01-comparison-v3/question.md)
in a fresh session with the following prompt.

> Use $eo-referee on reviews/01-comparison-v3/question.md and its frozen
> inputs only. Independently reconstruct both cap estimates and report
> the first unsupported step for each claim. Return the report in chat
> without editing files or delegating.

For the objection to Proposition 10.1 use
[the correction check](reviews/05-classical-v3/question.md) separately.
The v1 comparison packet concerns the October paper. The v2 packets
precede the appendix revision. See the
[review workflow](docs/REVIEW_WORKFLOW.md) for other assignments.
The [original PDF](archive/original/build/endpoint-obstructions.pdf)
remains available for comparison.

## Work on the paper

Edit [the TeX entry point](papers/endpoint-obstructions.tex) and
[papers/combined/](papers/combined/). The two active bibliographies contain
the eleven cited works. The [reading map](references/READING_MAP.md) records
which source passages were previously inspected. The [archive](archive/README.md)
keeps the standalone papers, proof notes, author checks and original imports.

Run these commands from the repository root with Python 3.10 or newer.
Git ignores the local output directory `build/`.
The full checks use SymPy and mpmath. The PDF uses pdfLaTeX and Biber
with the packages listed in the manuscript preamble.

| Command | Result |
|---|---|
| `python scripts/dev.py audit` | Check the TeX input tree, labels, citations, review records and archived bytes using Python alone |
| `python scripts/dev.py check` | Also run the proof transfer comparison, finite mathematical checks and workflow tests |
| `python scripts/dev.py pdf` | Compile `build/endpoint-obstructions.pdf` and check the final TeX and Biber logs |
| `python scripts/dev.py bundle` | Rebuild and create `build/specialist-review.zip` with the PDF and reader questions only |
| `python scripts/review.py summary` | Look up claim IDs, statuses, assignments and TeX labels |

To refresh the linked PDF of Paper I after rebuilding, copy
`build/endpoint-obstructions.pdf` to `docs/endpoint-obstructions.pdf`.

Make targets `audit`, `check`, `pdf` and `bundle` are equivalent where Make
is available. You can build and test the current draft offline without
another checkout or a task server.
The review ZIP is a local draft. Check the author line, date, scope and
open objections before circulation.
