# Review of the 1 October draft

[Six-page report](../docs/endpoint-review.pdf) · [Paper under discussion](../archive/original/build/endpoint-obstructions.pdf)

This report appeared in the project during setup. Its author and independence
are unspecified. It names the draft by date. There is no claim that its author
read this exact binary. The report is preserved where it arrived. Its SHA-256
is `0b18225a2d0269d4dd7c1c0758efdd6929202c136efd6ea365887401b927f5af`.
No finding here has been recorded as a formal pass.

## First issue to resolve

**EO05, Proposition 10.1, p. 17.** The statement quantifies over full-space
classical solutions. In the paragraph just before `c:eq:smoothcollapse`,
the proof invokes `c:lem:comparison` with zero initial difference. That
lemma assumes smooth solutions and its proof commutes at least five
derivatives. If classical includes C², the cited argument needs a separate
justification at that regularity. This concern attaches to the lifespan
proposition. The PA2 comparison uses smooth approximants. Proposition 18.1
also explicitly specifies smooth solutions.

Use the [derivation question](../reviews/c2-cap-v1/question.md) in a fresh
context before showing the proposed repair on report p. 3. Then compare
the derived hypotheses with the actual regularized cap and initial base.
The suggestion is to test an uncommuted difference energy, controlling
the lateral margin by continuity. Verify that a fixed competitor supplies
the required coefficient bounds and that zero difference restores the
strict margin. Check the full range of times used on the evaluation curve.
Record any change in the meaning of classical explicitly. Preserve the
objection until the revised step has been checked. This question gives no
weak–strong comparison theorem at the rough endpoint.

## Other findings to verify against the manuscript

| Report | Assignment | Check or proposed change |
|---|---|---|
| pp. 1–3 | 01–04 | Keep the bound on the PA limit explicit. Locate the equality on the open positive-time domain before taking almost-everywhere slices. Inspect the time neighborhood in the finite cap cover. |
| p. 2 and p. 5 | 02, 03, 10 | Compare the inverse-speed term in (7.6) and (16.5) with the wording in §1.3. Check which concentration steps can be shared without hiding the actual potential or its extra derivative. |
| p. 3 and p. 5 | 04–06, 10 | Review compact support in Corollary 2.4 and the selection and convergence domain in Definition 12.1. Separate plateau and convolution parameters. Integrate the offset of the primitive into its proof. |
| p. 4 | 07, CP01 | In Proposition 19.5 distinguish the exact off-cone quotient in (19.11) from nullity preserved by a positive scalar multiplier. Recompute the derivative of the multiplier. |
| p. 4 | 07, NF02 and NF05 | Check that the constant part meets Proposition 19.2 wherever the square-root overlap is invoked on p. 37. Examine the report's shifted-chart example before choosing a qualification. |
| pp. 5–6 | 07–10 | Check the state-line terminology, trace of the second fundamental form, spatial component norms, null measure and lapse bounds. Check the edition and numbering of the extension theorem and all priority comparisons at their primary locations. |
| p. 5 | 10 | Test a shorter opening that gives the solution class before the classification. Verify the Part I bookmark against the printed page, the placement of the examples and repeated material in §20. Treat a restructuring of §19 as an editorial decision. |

## Optional research suggestions

Report p. 1 proposes excluding PA limits in L¹((0,T);Hᵏ) and a separate conclusion
about approximants even without a limit. Reconstruct the quantifiers and
compact sub-band argument before making either assertion. Report p. 4
suggests a conjugation formula for the smooth graph linearization. Check the
representative, scalar curvature sign and regularity cost independently if
this extension is pursued. Neither suggestion is part of the present claims
or a prerequisite for cleaning up the paper.
