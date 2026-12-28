# Decisions for the specialist-review draft

## 2026-12-27 · Isolate the paper

The source is the working copy of geometric-wave-endpoint, recorded in
[the archive manifest](../archive/manifest.json). Keep the assembled TeX
verbatim, including the complete third part. Retain original bibliographies
under archive/original/. Limit the active bibliography to the ten cited items.
The workbook, its issue database, unrelated claims, source scans and local
tool settings stay in the source project. Use a local Markdown queue here.

Retain the two original obstruction manuscripts and the combined version in
a separate archive so future editing need not defeat the original comparison.
The original preservation records and historical decisions retain their
earlier scope. The live claim index keeps the original statement and kind
for 33 claims. The earlier background examples M03–M08 and local consistency
criterion M10 stay in the historical extract. The new EO01–EO05 IDs separate
existing proof steps, and EO06 asks for the higher-order extension audit.
The new review states start pending. Previous author checks remain available
in the archive. No mathematical assertion is promoted during extraction.

Keep future decisions here with the date, affected labels, substantive change,
reason and required scope of re-review.

## 2026-12-27 · Incoming report

Keep docs/endpoint-review.pdf as received. The [intake](review-intake.md)
indexes objections, editorial suggestions and optional extensions separately.
EO05 needs a classical-regularity check before the lifespan proof can be
treated as covering C² competitors. A blind derivation packet addresses this
point without exposing the suggested repair. The earlier comparison packet
still tests smooth approximants. The report gives neither a packet-based
review state nor permission to change theorems.

## 2026-12-27 · Author revision after the blind calculation

Preserve the [blind report](../reviews/c2-cap-v1/report.md), the six-page
review, frozen inputs and October text separately. The [author analysis](author-review.md)
records calculations, objections, editorial judgments and verification limits.
The original 99 + 81 units remain archived. Both live comparisons differ by
design. The paper keeps the original coordinates, classes and principal
theorems. The working date identifies a revision. Authorship is left blank.

| Before | Working change and reason | Recheck |
|---|---|---|
| Smooth comparison invoked for classical competitors | In c:prop:persistence use C² through the base, c:eq:classical-difference and the uncommuted c:eq:cap-energy on the reference cone. Keep the full covariant term. The old commuted estimate exceeds the regularity. Use the reduced identity separately in d:prop:persistence. | EO05 objection remains pending. Check A03, EO08 and DD06. |
| Two plateau arguments using the mollifier scale symbol | Share c:eq:regularization and c:eq:weightedconvergence at scale δ. Record the primitive tail, compact extension and interior collapse margin. The common log parameter K>2 suffices on the cutoff. | Check both traces and derivative orders in 05. No claim about mollified lifespans. |
| Cap cover asserted, distributional equality extended to the initial slice in prose | Give outward current density, relative time neighborhoods and the order of commutation in c:lem:comparison and d:lem:comparison. Use the open positive-time domain in c:eq:agreement and §18. | EO01, DD03, M11, EO04. No endpoint comparison assumed. |
| Inconsistent compact qualifier, implicit PA3 topology and ambiguous abstract | Match c:cor:conformal to compact data in c:def:pa. Specify the shorter open slab, range and solved equation in d:def:pa. Justify distributional linear uniqueness by Fourier cutoff and both time chain rules in §11.1. | M12, DD04, IC01–IC03. The universal and chart quantifiers stay distinct. |
| Repeated estimates and an extra inverse-speed term attributed only to Part II | Share the tangent, weighted, moment and cap arguments. Keep the compatible potential, extension cost and commutator explicit. Correct the speed derivative to the cubic divided by 2B in §12 and clarify which bounds on the derivative enter c:eq:hessian and d:eq:third. | M01, M09, DD01, DD02, EO02, EO03, L03 and EO06. |
| Essential boundedness only | Add cor:time-integrability, using compact half-radius bands. The separate sequence conclusion needs common-time smooth existence. | EO07, check the two limits in order. |
| Off-cone quotient ambiguous after rescaling, origin implicit in polynomial overlap | Add the logarithmic derivative in prop:graph-family and the shifted-chart example after prop:square-root-null. State the local domain of prop:graph-lagrangian. | CP01, NF02, NF05 and NF06. |
| Graph and linearization metrics compared without conjugating the unknown | Add the on-shell smooth identity eq:graph-conjugation, a test of alignment, and the measure, embedding, frame and lapse assumptions in prop:minimal-conditional-flux. Replace “mean-zero” by “trace-free”. | NF07, NF10, NF11 and NF13. No rough trace consequence. |
| Incomplete comparison to prior work | Rewrite sec:introduction and add c:par:speed-error. A speed error integrated in time gives only an additive error. Add Granowski2018, pin editions, distinguish positive topologies and remove the duplicate Tataru link. | L01–L04, CP03, NF12. Priority unresolved. |

Examples now accompany the statements. Part III stays intact pending an
editorial decision. Section 20 concentrates on the open questions. Updated
the live ledger, source audit, assignments, reader questions and queue.
The [revised comparison](../reviews/01-comparison-v2/question.md) and
[EO05 correction](../reviews/05-classical-v2/question.md) packets are
unread. No review state was promoted.

## 2026-12-27 · Appendix revision, author edit

**Editorial decision.** Keep the examples and positive comparisons in
§19 (DD05, CP04, NF03, CP03). Close the main text with three questions
in §20. The obstruction proofs and the converse use none of the further
algebra, variational families or curvature calculations. Retain those in
Appendices A–C, including the conditional flux bound. The earlier
[author check](author-review.md) uses the numbering of the
[pre-appendix copy](../build/pre-appendix-review.zip).

**Mathematical clarifications.** In prop:affine-null replace the assertion
of changing speed by the root calculation at \(p=(0,b,0,0)\). The derivatives
are \(v^2\) and \(v^3\), so the compatible derivative vanishes. In Appendix B
define \(c=\kappa-q_h(b,b)\) before prop:graph-lagrangian uses it (NF06/NF07).
At eq:graph-versus-linear-metric (NF10) distinguish the operator from
its equation. For minimal graphs the absolute Hessian determinant is
\(D^{-3}\), hence the divergence linearization is \(D^{-3/2}\Box_{D^{-1}g}\).
Recheck the representative in (C.10) and the extra assumptions
in Proposition C.2 (NF13, NF11). No statement or hypothesis changed.

**Verification.** Compared to the previous working TeX, §§2–18 are
unchanged. All 236 old labels and 169 statement and equation blocks
were retained. Two standalone threshold displays became inline strict
inequalities. Only the affine and graph determinant proofs changed.
Checked the affine derivatives from the explicit root. Ran check, pdf
and bundle, inspected the revised pages and logs, verified 54 contents
destinations, 45 bookmarks and the two ZIP members. The v3 packets
differ from v2 only in the TeX entry point among their inputs. The
smooth cap comparisons and EO05 correction are still unreviewed.
All 43 dependency maps remain partial or unmapped.

* [PDF](../build/endpoint-obstructions.pdf) SHA-256 `13f4fd7808c791df0cf0a23757c083f9974660dc984551ff7af2f717ce445fc6`
* [Local ZIP](../build/specialist-review.zip) SHA-256 `456371a97cbca06158290cfa7da02e5812b0ac8c0f2d7114c22fae60a79e20ef`

The [2+1 investigation](../2plus1/START.md) is a standalone problem
with open fractional estimates. It supplies no evidence for this paper.
