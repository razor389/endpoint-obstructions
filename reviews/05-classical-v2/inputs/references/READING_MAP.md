# Source evidence for the combined paper

These excerpts record the original authors' targeted inspections. Dates, relative paths,
first-person statements and references to the workbook below belong to that history.
The local scan named below stays in the source project. No source PDF is bundled.
For a fresh review, use the original edition, give the paper label and exact source
location, and append the findings here and in the audits list of manifest.json.

## Gate 0 follow-up: supplied Lindblad 1998 primary text

Local file: `lindblad_quasilinear_counterexamples.pdf`, 18 pages, published
version, received August 31, 1998. SHA256
`bff0df14613dc11515bf9e5bad777c22ba7fe918e0cd7444493cbd74571d0516`.
Pages 605--612 and 618--622 were rendered and visually read. The intermediate
geometric estimates on pp. 613--617 have not been audited.

| Location | Verified scope |
|---|---|
| Definition 1.1, p. 606 | Proper solution: distributional solution and weak limit of smooth solutions with mollified data |
| Theorem 1.2, (1.7), p. 606 | Specific model family Box u = (D^ell u) D^(k-ell) u; endpoint gamma=k; small compactly supported data with no proper solution in (1.6) |
| Definition 1.6, p. 607 | Domain of dependence for the actual solution metric |
| Lemma 1.7, p. 608; proof pp. 618--621 | Smooth local convergence on causal domains, with spacelike caps and high-regularity difference energies |
| Theorem 1.8 and its use, p. 608 | Local singular solution, Sobolev extension, and the role of proper-solution agreement |
| (2.1)--(2.5), pp. 610--611 | Exact factorization and characteristic transport for the source model |
| Proposition 2.1, (2.9), p. 611; (2.16), p. 612 | In the undifferentiated case ell=0 the Jacobian stays positive at positive labels and concentrates toward the singular tip |

Claim L01 records this targeted source result. The dictionary and independent
covariant construction M04--M06 are in
[01-background-transfer.md](../archive/original/notes/01-background-transfer.md).
Lindblad uses the opposite flat Box sign, a reduced principal operator, and
an auxiliary characteristic-map variable denoted phi. His incoming D is the
negative flat incoming derivative, not our variable-metric U. His theorem
does not assert robustness under arbitrary lower-order terms. We read the
local-consistency proof as a model for a smooth argument and display the
complete difference equation for our own operator separately.

The 1996 semilinear paper is useful context but is no longer needed to finish
this particular proposed covariant construction. The user-provided PDF is
left in place; no additional third-party PDF was downloaded or copied.

## Construction review: global smallness and smooth extension

**L02, Speck v1:** Section 1.4, (1.4.1a)--(1.4.1c), (1.4.4),
Remarks 1.4.1--1.4.2, printed pp. 8--10 (PDF indices 15--17), and the
high-regularity discussion on printed p. 2 were checked. Definition 11.2.1,
(11.2.1), printed p. 127 (index 134), concerns the separate shock-analysis
norms. Do not use it as the optimal threshold of a global null theorem.
The model calculation and failed global-approximant interpretation are in
[the construction audit](../archive/original/notes/01-construction-audit.md).

**L03, [Lu--Yao, arXiv:2211.15567v1](https://arxiv.org/pdf/2211.15567v1),
28 November 2022:** *On Seeley-type Universal Extension Operators for Upper
Half Space*. Theorem 1(ii), p. 1; Theorem 26(ii) and Lemma 27(i), p. 15;
construction (37), p. 16. The bounded-domain theorem supplies the simultaneous
compactly supported smooth/Sobolev extension used in the audit. Statements
and the domain reduction were checked; the half-space proof was not audited.
This source was initially supplemental; it is now bibliography key
`LuYao2022` for the standalone manuscript. The manifest retains the original
inspection record. No PDF was saved.

The general cone test M09--M10 is a local derivation, not a theorem attributed
to either of these sources or to Lindblad. Its proof still needs independent
mathematical review.

## General proper-solution obstruction follow-up

The supplied Lindblad scan was visually re-read at pp. 606, 608, and
618--621: Definition 1.1, Lemma 1.7, Theorem 1.8, and Appendix I, including
(3.6)--(3.8) and the quasilinear comparison paragraph. The approximation
clause PA in [the new proof](../archive/original/notes/01-proper-obstruction.md) follows the
proper-solution convention but is explicit about common compact time
intervals and the inhomogeneous H2 x H1 setting. Its full covariant smooth
comparison is proved there using A03, not attributed to the source's
different model operator.

The source's Theorem 1.8 has an infinite local norm at positive times. M11
instead obtains finite local norms at each positive time that are unbounded
as t -> 0+. Both conflict with the indicated bounded-time endpoint topology,
but these are distinct calculations. The uniform near-zero assertion M12
is a new local derivation in this project, not a theorem attributed to
Lindblad or Speck. No new literature-novelty claim is made.

## Standalone obstruction manuscript

The standalone obstruction manuscript, `papers/covariant-obstruction.tex`,
cites only Lindblad1998, LuYao2022, and Speck2014. Its source appendix gives
the exact versions and locations above and distinguishes source results
from the proposed covariant proof. Creating the manuscript involved no new
source download or broader source-verification claim.

## Speck convention check (notation edition discarded)

The abandoned notation experiment used
[arXiv:1407.6320v1](https://arxiv.org/pdf/1407.6320v1).
The following locations were checked in the primary PDF's extracted text:

| Location (printed pages) | Use |
|---|---|
| (1.2.4), p. 5 | The book imposes inverse-metric 00 component -1; not imposed here |
| Definition 1.3.1, (1.3.3), p. 8 | Metric derivative G |
| (2.1.1), p. 44 | Ringed Psi and ringed Psi_0 initial data |
| Definitions 2.2.4–2.2.6, pp. 45–46 | Induced metric, connections, slashed derivatives |
| Definitions 2.3.1–2.3.4; Lemmas 2.3.1–2.3.2; (2.3.1)–(2.3.13), pp. 46–48 | L_(Geo), mu, L, incoming L, inward R, and rescaled transversal |
| Definition 2.8.1, (2.8.1), p. 54 | G_LL contraction |
| Lemma 2.17.1, (2.17.1), pp. 60–61 | Auxiliary geometric-to-rectangular map notation |

The source screenshots requested for pp. 44, 47, and 48 failed; the notation
check is therefore recorded as text inspection, not visual verification of
those pages. No source PDF was downloaded. The general-lapse dictionary and
the identity v_z=-(B/2)G_LL were locally derived during the experiment;
they are not attributed to the unit-lapse statements of the book. The
alternate manuscript was discarded at the user's request (D019). These
source notes are retained, without importing a global-existence,
curvature-flux, or endpoint theorem into the original manuscript.

## Derivative-dependent extension — 2026-09-30

The separate source is `papers/derivative-obstruction.tex`; DD01-DD06
are local derivations and proposed proofs. The bibliography and earlier
covariant source claims are preserved. The new targeted inspections are
also recorded in `manifest.json` under `derivative_extension_review`.

| Source and exact version | Inspected location and limited use |
|---|---|
| User-supplied Lindblad, published MRL 5 (1998), 605–622 | Page 606 visually re-read: Definition 1.1 and Theorem 1.2. The choice k=3, ell=1 gives Box_+ u=(D u)D^2 u at the derivative-dependent endpoint. This is already a proper-solution counterexample, not a general-coefficient theorem. |
| [Tataru, arXiv:math/0304397v1](https://arxiv.org/pdf/math/0304397), 24 April 2003 | Definition 11, printed p. 218/PDF index 9: the actual-cone cubic null condition. Its modern sufficiency is not inferred from the adjoining conjecture. Linked directly in the new manuscript. |
| [Ai–Ifrim–Tataru, arXiv:2110.15296v2](https://arxiv.org/html/2110.15296v2), 4 November 2021 | Definition 1.2/(1.18); Theorem 1.3/(1.20); metric formulas (1.4)–(1.6) and targeted Section 3 identities. In dimension three s>11/4 covers H3 x H2 in fixed graph coordinates for timelike data. No estimate from the proof is imported. |
| [Lu–Yao, arXiv:2211.15567v1](https://arxiv.org/pdf/2211.15567v1) | Theorem 26(ii), Lemma 27(i), printed p. 15, and construction (37), p. 16. Rechecked that the compact extension simultaneously covers W^{3,2}, W^{2,2}, and C^k, as required for the potential, velocity, and smooth regularizations. |

Our signature is (-+++); Lindblad's displayed flat operator has the
opposite sign. In the minimal-graph identity only, the raised p in the
rank-one inverse formula is raised with Minkowski, as stated explicitly.
No source PDF was downloaded, copied, or added to the project. These are
targeted statement/identity checks, not full audits of the source proofs.
In particular the uniform coefficient obstruction is not attributed to
Lindblad, and the all-state cubic is not claimed as a new definition.

The focused comparison/localization review on 2026-09-30 reopened the
Lu–Yao v1 primary text at the same Theorem 26(ii), Lemma 27(i), and (37).
The operator has compact support in a fixed neighborhood and simultaneous
Sobolev/smooth bounds. The independence from the direction e in DD02
is our separate translation argument, not an additional uniform-domain
theorem attributed to that source. No source PDF was downloaded.

## Combined paper and derivative framework — 2026-09-30

The original bibliography is preserved. Tataru2003 is a supplemental
entry in references/combined.bib. Targeted source records are in the
manifest under combined_paper_review and combined_references.

| Source and exact version | Inspected location and use |
|---|---|
| Lindblad, published MRL 5 (1998), user-supplied scan | Definition 1.1 and Theorem 1.2/(1.7), printed p. 606, visually re-read. The choices (k,ell)=(2,0),(3,1) already give the two model endpoint obstructions. Prior review of Lemma 1.7/Theorem 1.8 and the smooth comparison proof is retained. The improvement here is the coefficient criterion and uniform background localization, not the threshold or mechanism. |
| [Tataru, arXiv:math/0304397v1](https://arxiv.org/pdf/math/0304397v1), 24 April 2003 | Definition 11 and Conjecture 12, printed p. 218. The nonlinear null condition is historical; the adjoining conjecture is not cited as a sufficiency theorem. |
| [Ai--Ifrim--Tataru, arXiv:2110.15296v2](https://arxiv.org/html/2110.15296v2), 4 November 2021 | Definition 1.2/(1.18), Theorem 1.3/(1.20), Theorem 1.4, and timelike condition (1.12). Spatial dimension three: fixed-graph LWP for s>11/4 with smooth-limit uniqueness. The source proof is not fully audited or transferred to general null families. |
| [Moschidis--Rodnianski, arXiv:2504.01244v1](https://arxiv.org/pdf/2504.01244v1), 1 April 2025 | Theorem 1.1, printed p. 5; Theorems 3.2/3.3, pp. 17-18; the following finite-propagation remark. Near-flat parametrized initial data on T3, s>8/3, with geometric uniqueness under their additional bounds. The authors discuss small asymptotically flat R3 data. No automatic fixed-graph Hs composition claim is made here. |
| [KRS, arXiv:1204.1767v3](https://arxiv.org/pdf/1204.1767v3), 10 October 2014 | Section 2, Steps B-C, printed pp. 13-15; (2.19)-(2.22), C1-C4. Source of the organization into geometry, initial parametrix, error, and multilinear estimates. DF08 is our elementary conditional reconstruction proposition, not a theorem quoted from KRS. No vacuum curvature flux is imported. |

CP01, CP02, CP04 and DF01-DF08 contain local derivations or diagnostics,
not literature-priority claims. The fixed-graph versus geometric distinction
is essential to CP03. All thresholds above are strict. No new source PDF
was downloaded, copied, or added.

## Imported converse and structural catalogue — 2026-10-01

The three user-provided top-level handoffs were read and their mathematics
integrated with local proofs. IC01-IC03 and NF01-NF11 record those proofs
and conditional estimates; NF12 records the narrowly sourced context.
No literature-priority claim is attached to the algebra or scalar transform.

| Source and exact version | Inspected location and use |
|---|---|
| [Ferapontov–Moss, arXiv:1204.2777v1](https://arxiv.org/pdf/1204.2777v1), 12 April 2012 | Introduction, printed pp. 2–3, condition (3) and its dimension statement; Section 2.3, Theorem 1, p. 7. Line-complex and symmetrized-derivative context. Their eleven-type classification uses three independent variables, and its equivalences can mix field and coordinates. No general four-variable normal form or fixed-coordinate endpoint theorem is imported. |
| [Mukohyama–Namba–Watanabe, arXiv:1605.06418v2](https://arxiv.org/pdf/1605.06418v2) | Section III, (26)–(29), printed pp. 6–7; Appendix A, (A1) and surrounding equivalence, p. 10. Planar simple waves and complete exceptionality. Our invariant s=m^{-1}(p,p) and Lagrangian ODE are derived explicitly; the source does not supply a multidimensional endpoint theorem. |
| [Jackiw–Polychronakos, arXiv:hep-th/9902024v1](https://arxiv.org/pdf/hep-th/9902024), 2 February 1999, as verified in the PDF header | Section III, (3.5)–(3.9), printed p. 9; (3.16)–(3.17), p. 10; (3.36)–(3.37), pp. 13–14; Section IV, pp. 15–16, including (4.4)–(4.5). Chaplygin/Born–Infeld/Nambu–Goto context. The paper's normalized flux, pressure and graph identification are local computations. The reparametrization does not transfer Sobolev well-posedness. |
| [KRS, arXiv:1204.1767v3](https://arxiv.org/pdf/1204.1767v3), 10 October 2014 | Section 5.2, Definition 5.3 and (5.1)–(5.2), printed p. 36; Section 5.3, (5.3)–(5.4), p. 37. Spatial L2 curvature and null R dot L flux, with weakly regular null geometry. They normalize g(L,T)=-1; with our Lt=1 and lapse n, their generator is L/n. NF11 is our conditional product proposition, not a KRS result or a trace consequence of scalar slice regularity. |

The preceding targeted Ai–Ifrim–Tataru v2 reading is retained: Definition
1.2/(1.18), Theorem 1.3/(1.20), and Section 3.1, (3.1), (3.8)–(3.13).
The strict fixed-graph threshold s>11/4 is unchanged. In particular, the
source's notation for a rescaled inverse metric is not identified with
our densitized full-linearization metric without the determinant calculation.
The Moschidis–Rodnianski geometric formulation and strict s>8/3 comparison
remain as recorded above. The new Gauss and Hessian estimates are not
attributed to either positive theorem.

For the curvature import, the source packet lowers the output index of
Rop(e_gamma,e_delta)e_beta; our four-slot R(e_alpha,e_beta,e_gamma,e_delta)
is h(Rop(e_alpha,e_beta)e_delta,e_gamma). These arrays exchange the two
index pairs and agree by pair symmetry. The sign was rederived directly,
then checked against all 256 independently computed Christoffel components
with nonzero third jets in three graph branches. These finite checks do
not prove a rough curvature identity or characteristic trace theorem.

All external reading was targeted primary text. No source PDF was
downloaded or added; the three import packets remain unchanged.

## 27 December 2026 · Targeted author verification

Each entry supports the limited use below. The Lindblad scan matched the
recorded SHA-256 and was read visually. Other checks used indexed primary
texts, including the [Princeton dissertation](https://theses-dissertations.princeton.edu/items/05ca5f47-c542-4499-88c2-6db43d55028e).
No source copies were added. The checks cover statements and selected
arguments. They leave the full proofs, other editions, intervening pages
of the Lindblad construction and any general claim of priority unverified.

| Key | Paper location | Edition | Source location inspected | Scope and qualification |
|---|---|---|---|---|
| Lindblad1998 | L01, sec:introduction, c:def:pa, d:def:pa, c:sec:comparison | Published MRL 5 (1998), 605–622 | pp. 605–608, 610–612 and 618–621, (1.3)–(1.7), Definition 1.1, Theorem 1.2, Lemma 1.7, Theorem 1.8, Proposition 2.1, (2.9), (2.16), Appendix I | Both model obstructions, mollified data, smooth comparison and stronger positive-time singularity. Use the printed sign and homogeneous norms. The weak-limit wording does not specify our precise shorter-slab topology. |
| Granowski2018 | L04, sec:introduction, c:par:speed-error | Princeton PhD dissertation, June 2018 | pp. 7–9, Thm 0.1.1 and §0.2.1, pp. 19–24, Thm 0.3.1 and (0.3.0.24)–(0.3.0.28), (0.3.0.35)–(0.3.0.38), pp. 26, 29, 33–34, Thm 0.4.1, Cor. 0.4.0.1, (0.5.0.1)–(0.5.0.4), Cor. 0.5.0.1, §0.7.1 pp. 39–40 | Prior scalar planar and smooth truncation statements and a gradient sketch at a normalized reference state. Cite the statements. The bound used at (0.3.0.26) alone is insufficient for (0.3.0.27). No PA implication or perturbative theorem imported. |
| LuYao2022 | L03, EO06, c:eq:extension, d:eq:extension | arXiv:2211.15567v1 | Thm 26(ii) and Lemma 27(i) p. 15, (37) p. 16 | A single operator for a smooth bounded domain, support compact in a prescribed bounded open neighborhood, simultaneous W^{k,2} and C^k bounds. Use orders 1–3 and every smooth order. Zero extension, fixed cutoffs and translating one ball operator are local steps. |
| Speck2014 | L02, c:eq:referencenull | arXiv:1407.6320v1 | p. 2 and §1.4 pp. 8–10, (1.4.1a–c), (1.4.4), Remarks 1.4.1–2 | Reference-state contraction in the normalized scalar setting. The high-regularity smallness hypotheses do not follow from the endpoint norm. |
| Tataru2003 | sec:introduction, d:eq:cubic | arXiv:math/0304397v1 | Definition 11 and Conjecture 12 | Actual-cone nonlinear null condition. No sufficiency theorem used. |
| AiIfrimTataru2021 | CP03, d:eq:cubic, sec:positive-results | arXiv:2110.15296v2 | (1.11)–(1.12), Definition 1.2 (1.18), Thm 1.3 (1.20) | Timelike fixed graph, three spatial dimensions, strict s>11/4, uniqueness as smooth limits. |
| MoschidisRodnianski2025 | CP03, sec:positive-results | arXiv:2504.01244v1 | Thm 1.1 p. 5, Thms 3.2–3.3, (3.7)–(3.10) and following remark pp. 17–18 | Small near-flat parametrized data on T³ at s>8/3, local geometric uniqueness up to C¹ reparametrization under the matching frame and gauge assumptions. The small asymptotically flat R³ discussion is a remark. |
| KRS2014 | NF11, prop:minimal-conditional-flux, sec:outlook | arXiv:1204.1767v3 | §2 Steps B and C, §§5.2–5.3, Definition 5.3, (5.1)–(5.5) | Spatial curvature and R contracted with a null generator, controlled geometry and connection estimates. With Lt=1 use L/n to have g(L/n,T)=−1. Analogy only. No vacuum estimate or scalar trace inferred. |
| FerapontovMoss2012 | NF12, prop:wedge-null | arXiv:1204.2777v1 | Introduction (3) and dimension discussion, §2.3 Thm 1, §3 Thm 2 | Quadratic line complex context. The eleven normal forms concern three independent variables. No four-variable classification deduced here. |
| MukohyamaNambaWatanabe2016 | NF12, cor:lorentz-lagrangian | arXiv:1605.06418v2 | §III (26)–(29) and Appendix A | Planar simple waves, complete exceptionality and the canonical and DBI alternatives. The invariant ODE here is a separate calculation. |
| JackiwPolychronakos1999 | NF12, eq:chaplygin-fluid | arXiv:hep-th/9902024v1 | Printed §III (3.5)–(3.9), (3.16)–(3.17), (3.36)–(3.37), pp. 9–10 and 13–14, §IV pp. 15–16 | Chaplygin, Born–Infeld and Nambu–Goto context. Printed equation numbers differ from the HTML rendering. Flux and pressure normalization are derived here. |

