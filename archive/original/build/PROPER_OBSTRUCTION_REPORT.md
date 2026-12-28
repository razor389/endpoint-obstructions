# General proper-solution obstruction verification — 2026-09-29

## Commands actually run

`make check` was attempted before and after the new algebra. Both attempts
failed because `make` is not on PATH. The existing five Python recipes passed
at the start. After integration, all six current recipes passed directly:

| Command | Result |
|---|---|
| `python scripts/audit_project.py` | Passed: 15 TeX files, 101 labels, 18 bibliography entries, 36 claims |
| `python checks/verify_identities.py` | Passed: 10 groups |
| `python checks/first_session_regressions.py` | Passed: 4 groups |
| `python checks/background_transfer.py` | Passed: 4 groups |
| `python checks/construction_review.py` | Passed: 5 groups |
| `python checks/proper_obstruction.py` | Passed: 5 groups, including 36 numerical cases at 55 decimal digits |

The new script also passed on its initial separate invocation. There were
no failed regressions or new dependencies installed. The suite totals 28
algebraic/asymptotic regression and diagnostic groups. Numerical diagnostics
are labeled as such; no numerical calculation proves the PDE obstruction,
the extension theorem, or local comparison.

`rg -n 'undefined|Overfull|Warning' build/main.log` returned no matches.
`main.tex` still loads `slashed`; all three screen derivative macros use it.
No TeX file changed, and `make pdf` was not rerun in this follow-up. The
existing workbook build and visual inspection are recorded in BUILD_REPORT.
The new proof is in the Markdown research notes, not yet in the PDF.

## Source and mathematical review

The existing rendered images of the user's Lindblad scan were visually
re-read: printed pp. 606, 608, and 618--621. No additional PDF was fetched,
copied, or changed. The source map records the exact statement/definition
scope and the distinction between the source model and our covariant
calculation.

The primary agent audited the prior general proof and derived the stronger
single-datum and uniform near-zero statements. There was no independent
second reviewer or additional agent. The full analytic arguments, derivative
counts, boundary signs, approximation order, and remaining weak--strong
uniqueness question are in the proof and review note. No claim of arbitrary
distributional nonexistence or literature novelty was made.

## Files changed

- Added `notes/01-proper-obstruction.md`,
  `notes/01-general-obstruction-review.md`, `checks/proper_obstruction.py`,
  and this report.
- Updated `Makefile`, `README.md`, `STATUS.md`,
  `notes/01-general-cone-test.md`, `notes/claim_ledger.json`,
  `notes/decisions.md`, `references/manifest.json`,
  `references/READING_MAP.md`, and `build/BUILD_REPORT.md`.
- Added `build/proper-obstruction-verification.json` and refreshed existing
  audit/verification JSON reports by running their scripts.

New claims: A03, M11, M12. Decisions D014--D016 record the user's accepted
mechanism and the change from a flow obstruction to a proper-solution
nonexistence draft. No commit was made.
