# Review record: task 12 / 2026-10-01 / author integration review

## Claim and status

IC01-IC03 add the exact conformal transform, its complete endpoint
well-posedness proof under conformality, and the universal proper-solvability
characterization. NF01-NF10 give the null-family algebra, a variational
multiplier diagnostic, graph curvature and minimal-graph structure.
NF11 is a spatial estimate plus explicitly conditional characteristic
estimates. NF12 records the limited external structural context.
The ledger distinguishes identities, the diagnostic, conditional estimates
and established source statements. These are author derivations/checks;
independent mathematical review is pending.

The combined PDF is 44 pages. Both original obstruction papers, their PA
hypotheses and proof calculations are preserved. Nothing here removes PA
from a negative result or proves a general derivative-dependent endpoint
theorem. The conformal uniqueness statement is a separate positive result
for solutions whose ranges remain inside the conformal chart.

## Assumptions and conventions

Part I remains the full covariant equation Box_g(phi) phi=0, N=0, in
fixed 3+1 coordinates, at inhomogeneous H2 x H1. Its rough equation is
specified by the densitized first-derivative flux. The proper-approximation
definition itself is unchanged, including the exact nonnegative spatial
mollifier and its original-data mollifications. The new theorem assumes
g(z)=theta(z)g(0), theta>0, on an open interval containing zero, and a
compact initial field range within that interval.

Parts II–III retain the homogeneous reduced equation q(d phi):Hess(phi)=0
at H3 x H2. Principal matrices are Lorentzian and q00<0; general lapse
and shift are retained. A positive scalar multiple of q preserves that
equation and its all-state null condition but changes the inverse metric's
curvature. Every use of exact graph curvature names its representative.

The curvature convention is
R(X,Y,Z,W)=h((D_X D_Y-D_Y D_X-D_[X,Y])W,Z),
Ric_bd=q^ac R_abcd. The curvature import's indexed array exchanges the two
index pairs with this definition; pair symmetry gives the same final
Gauss formula. We rederived the sign rather than relying on that observation
alone. The null-flux discussion uses Lt=1 and g(L,U)=-2; KRS uses L/n,
where n=(-q00)^(-1/2). No convention changes were made to the workbook.
All angular derivatives retain the slashed package.

## Derivation or obstruction

Complete proofs are in the new TeX modules, not deferred to the imported
packets. The key points checked during integration are:

1. **Conformal converse.** In four dimensions omega=theta^2 omega0 and
   q=theta^(-1)q0. With H(z)=integral_0^z theta, the flux becomes
   omega0 q0 dH(u). The smooth identity has prefactor theta^(-2).
   The transformed velocity is theta(F)G. The H2 composition estimate
   uses gradients in L4, and H2 multiplication on H1 uses L3 times L6.
   Nonzero constant coefficient parts are split off. The shifted linear
   wave energy uses the positive Schur complement, not positivity of qij.
   The missing zero-order L2 norm is recovered by time integration.
   A fixed datum's actual strong continuity supplies its compact inverse
   chart; nearby data share the chart by linear stability. No uniform
   strong continuity over an arbitrary bounded endpoint ball is assumed.
   Linear data H(F_epsilon), theta(F_epsilon)G_epsilon invert to exactly
   F_epsilon,G_epsilon. The full small-epsilon family converges strongly
   on one interval. This also gives uniqueness and local Lipschitz
   dependence. Small data have a common time independent of support.

2. **Null catalogue.** Polynomial division on the Lorentz cone gives the
   unique linear quotient; contraction gives the factor 1/2 in four state
   dimensions. The exterior-product construction is constant on p+s xi.
   Hessian compatibility for the actual affine matrix forces a putative
   scalar multiplier to be constant and then to vanish. Hessian symbols
   have quotient one-half the derivative of log absolute determinant.
   Their full linearization is a divergence operator, with the displayed
   densitized metric; no first-order term is omitted.

3. **Overlaps and branches.** Square-root quadratic Lagrangians have
   quotient -3 DQ/(2Q) and polynomial multiplier Q^(3/2). The graph
   determinant ratio is Q_h=(1+r)^2+delta P. For delta nonzero the
   Lagrangian is delta^(-1)sqrt(Q_h); at delta zero it is P/(2(1+r)).
   Both Hessians are Q_h^(-1/2)q_h with a positive multiplier. Every
   admissible square-root quadratic near zero has the explicit inverse
   construction into this graph family. The Chaplygin model is one such
   member, with its normalized flux and pressure derived directly.
   The Lorentz-invariant Lagrangian corollary retains the original
   rank-one proof and solves ell' ell'''=3(ell'')^2.

4. **Graph curvature.** Direct differentiation of h gives Gamma=Z S.
   The third jets cancel by Hessian symmetry, and the ZZS connection
   terms cancel against Gamma squared. The remaining coefficient is
   c=delta/Q_h. On shell, contracted Gamma vanishes and Ric is the
   stated nonzero Hessian square. This proof also covers delta zero.
   Flatness of that branch does not authorize a field-dependent change
   of coordinates in the endpoint Cauchy problem.

5. **Minimal graphs and the count.** The stronger identity
   G_LL^gamma=2(L phi)L^gamma accompanies all-state nullity. The graph
   second form is II=D^(-1/2)partial^2 phi, and R is its alternating
   quadratic square. At a spatial slice, H11/4 x H7/4 gives p in H7/4
   and S in H3/4, including S00 recovered from the equation. The
   coefficients act on H3/4 since 7/4>3/2. Thus R is in L2 by H3/4 to
   L4. On a null hypersurface the analogous embedding and II trace are
   hypotheses. R dot L only requires the displayed mixed product
   ||II||_L4 ||II(L,.)||_L4. The full-linearization metric is D^(-1)g,
   whose conformal curvature corrections cannot be discarded.

The scalar smooth-lifespan proof's primitive offset is clarified in a
paragraph immediately after the preserved proof. The phrase about the
changing region applies to b_epsilon and its derivative; its primitive
also has a constant tail offset tending to zero. No proof unit was edited.

## Derivative and frequency ledger

| Item | Derivatives, norms and uniformity |
|---|---|
| Scalar transform | H2 field, H1 velocity; only first derivatives enter the weak flux. Constants depend on endpoint radius and compact scalar charts. No higher velocity norm is assumed. |
| Linear covariant scalar energy | One spatial commutation; controls two spatial derivatives of the field and one of its velocity. All-space integration by parts has no physical boundary term; smooth decaying approximation justifies completion. |
| Proper approximation | Original mollifications, common compact time interval and common inverse chart. Strong convergence identifies the entire nonlinear flux and time derivative. |
| Graph curvature | Exactly two Hessians, no third jet, before imposing the PDE. Ricci remains nonzero on shell. |
| Minimal spatial curvature | H3/4 components of the second form on R3, hence L4; their products lie in L2. Inhomogeneous norms retain low frequencies. |
| Conditional null flux | Measure dt dA on a three-dimensional null hypersurface; bounded adapted frame and a positive auxiliary Sobolev geometry are required. No free bulk-to-ray or slice-to-characteristic restriction. |
| Summation | The endpoint statements use ordinary inhomogeneous Hs norms (ell2 frequency summation). No positive frequency loss or hidden ell1 requirement is introduced. No new rough parametrix construction is asserted. |

## Sources

Exact version/location records are in references/READING_MAP.md and
references/manifest.json under import_integration_review. Added references:

- Ferapontov–Moss, arXiv:1204.2777v1, Introduction (3), pp. 2–3,
  and Section 2.3, Theorem 1, p. 7: line-complex structural context.
- Mukohyama–Namba–Watanabe, arXiv:1605.06418v2, Section III (26)–(29),
  pp. 6–7, Appendix A, p. 10: planar simple waves only.
- Jackiw–Polychronakos, arXiv:hep-th/9902024v1, Section III
  (3.5)–(3.9), (3.16)–(3.17), (3.36)–(3.37), and Section IV:
  Chaplygin/Born–Infeld/parametrization context.
- KRS, arXiv:1204.1767v3, Definition 5.3 and (5.1)–(5.4), pp. 36–37:
  weak null geometry and the one-L curvature flux normalization.

The existing Lindblad comparison and its verified published-page locations
are unchanged: coefficient generality and uniform background localization
are the extension, not the endpoint thresholds or the characteristic
collapse mechanism. The 1996 article remains bibliography-only.
AIT's strict fixed-graph s>11/4 and MR's distinct geometric s>8/3 statement
are retained with their solution-class qualifications. No source PDF was
downloaded, copied or added.

## Proposition and reference map

| Content | Revised location |
|---|---|
| New conformal theorem / universal characterization | Theorem 2.5, p. 6; Corollary 2.6, p. 7; proof Section 11.1, pp. 18–20 |
| Old Proposition 19.1, affine family | Proposition 19.3, p. 33; original label prop:affine-null |
| Old Proposition 19.2, inverse-metric family | Proposition 19.5, p. 34; original label prop:graph-family |
| Old Proposition 19.3, rank-one ansatz | Proposition 19.11, pp. 38–39; original label prop:rank-one |
| New cubic divisibility / exterior product | Propositions 19.1–19.2, pp. 32–33 |
| No variational multiplier for the affine example | Proposition 19.4, p. 34 |
| Exact graph curvature | Proposition 19.6, p. 35 |
| Variational linearization / square-root families | Propositions 19.7–19.8, p. 36 |
| Graph Lagrangians / reverse overlap | Proposition 19.9 and Corollary 19.10, pp. 37–38 |
| Chaplygin interpretation / Lagrangian ansatz | Section 19.6, p. 38; Corollary 19.12, p. 39 |
| Minimal-graph structure / conditional flux | Sections 19.8–19.9, pp. 40–41; Proposition 19.13, p. 41 |
| Positive source results / three-project outlook | Section 19.10 and Section 20, pp. 42–43 |

Sections 12–20 retain their section numbers. Semantic labels are used
throughout; the two negative proof modules and transferred displays retain
their original formulas modulo the existing label namespaces.

## Verification

- Baseline `python scripts/dev.py check`: all prior 54 groups and source /
  preservation audits passed before edits.
- `python checks/import_integration.py`: six new groups passed. These
  include an indefinite spatial principal block with nonzero shift;
  mixed polynomial coefficients; affine Hessian-compatibility equations;
  all 256 curvature components versus independent Christoffel derivatives
  with nonzero symmetric third jets for delta positive, zero and negative;
  the square-root/rational Hessians, determinants, curvature coefficient
  and full-linearization metric; Chaplygin flux and square completion;
  and a nonzero-defect Lorentz-invariant ODE jet.
- `python scripts/dev.py check`: all 60 groups passed after integration;
  the source audit covers 42 TeX files, 600 labels, 23 bibliography
  entries and 79 claims. Subsequent edits only repaired prose, contents
  spacing and bibliography presentation; the final source audit was rerun.
- `python checks/combined_preservation.py`: 5 original protected artifacts,
  16 archived workbook files, 99 covariant and 81 derivative mathematical
  units unchanged. The new task check verifies 13 current workbook/import
  artifacts against the pre-edit baseline.
- `python scripts/dev.py pdf --document combined`: 44 pages; slashed loaded,
  no unresolved references/citations or overfull boxes. The initial
  sandboxed TeX call failed resolving AppData; the authorized escalated
  native helper built successfully. No software was installed.
- Visual inspection: pages 1, 2, 6, 18, 20, 35, 37, 40–42 and 44.
  The contents-number spacing and duplicated bibliography URLs were
  corrected; final affected pages were rendered again. A PDF-bookmark
  math warning was removed with texorpdfstring.

These are finite regressions and author proof checks, not independent
verification of a general PDE theorem or a characteristic trace estimate.
Build receipts and logs are in build/pdf-build.json and the named build
logs; selected renders are build/import-review-*.png and import-final-*.png.

## Remaining gap and next proposition

For the paper, no additional estimate is being asserted beyond the stated
conditional hypotheses. General derivative-null sufficiency, removal of
PA from the negative results, and the fixed-graph 11/4 endpoint remain
separate questions.

For the derivative workbook, the immediate useful specialization is the
graph subclass of its existing general mass/energy system. On its smooth
solutions, NF07 sets the contracted-connection one-form V to zero and
replaces the Ricci correction by the explicit quadratic Ricci source.
The complete linearized equation must still be retained, either with its
graph-metric drift or with the conformal metric of NF04. The affine
diagnostic DF07 must remain beside this specialization: the stronger graph
curvature identity is not an identity of all null families.

A precise next target within DF09 is an approximation-uniform graph
characteristic product estimate on the constructed optical family:

    sup_H ||S||_{L4(H)} ||S(L,.)||_{L4(H)} <= C (E + F)^2,
    E = sup_t (||phi(t)||_{H3} + ||phi_t(t)||_{H2}),
    F = sup_H ||(L S, slashed-grad S)||_{L2(H)},
    S = coordinate Hessian of phi.

This is a target, not a conclusion of the slice energy. The phases,
initial-section trace constants, lapse/frame bounds, area distortion and
three-dimensional Sobolev constants must be specified and controlled
uniformly without assuming the curvature flux being sought. If available,
the exact Gauss identity immediately converts this product to R dot L
flux. The workbook's compatible Hessian parametrix representation (ME06)
and finite-difference stability (DF11) remain independent analytic inputs.
The minimal-surface 11/4 trace problem is pursued separately, as the user
requested; this task did not edit that repository.

## Files changed and preservation policy

Changed combined sources: papers/endpoint-obstructions.tex and
papers/combined/{covariant,introduction,null-families,discussion}.tex.
Added nine TeX modules: conformal-weak, conformal-statements,
conformal-converse, null-algebra, affine-variational, graph-curvature,
variational-families, lorentz-lagrangians, minimal-structure.

Added checks/import_integration.py and wired it into scripts/dev.py.
Updated the preservation-report portion of checks/mass_energy.py only:
the task-11 combined freeze is historical after this authorized revision.
Its algebra tests are unchanged. The old hash file was verified before
editing, retained unchanged, and not reset. The original-artifact and
180-unit transfer check itself is unchanged.

Integrated references/combined.bib, references/manifest.json,
references/READING_MAP.md, notes/claim_ledger.json, notes/decisions.md (D027),
README.md, STATUS.md and AGENTS.md. Added agents/12_import_integration.md,
notes/12-integration-baseline.json and this review. Rebuilt only the
combined PDF. The standalone artifacts, archived workbook, current
derivative workbook and all three import packets are unchanged.
No agents, commits, installs, source downloads or neighboring-project edits.
