# Review record: Gate 0 follow-up / 2026-09-29 / primary agent

## Claim and status

- M04: **identity**, exact covariant and reduced planar null systems.
- M05: **conditional**, small smooth compact data with a classical
  lifespan-or-norm-inflation alternative for the default covariant model.
- M06: **conditional**, obstruction to a common-time continuous H2 x H1
  solution map with the explicitly stated local classical consistency property.
- L01: **established_source**, targeted Lindblad 1998 statements and mechanism.

M02 remains a target for an as-yet viable nonconformal class. The original
cylinder diagnostic F01 is unchanged. A proposed proof is supplied, but a
second mathematical reviewer has not inspected M04--M06.

## Assumptions and conventions

The user reconfirmed Box_{g(phi)} phi=0, N=0, rather than a homogeneous reduced
operator. Use c(phi)=1+phi^2, original 3+1 coordinates, signature (-+++),
L=partial_t+c partial_1, U=partial_t-c partial_1, Lt=1 and g(L,U)=-2.
Characteristic labels are auxiliary; solution norms stay in the original
coordinates. Data are smooth and compactly supported on R3 and small in the
inhomogeneous H2 x H1 topology. No full curvature flux is assumed.

## Derivation or obstruction

The complete argument is in [01-background-transfer.md](01-background-transfer.md).
It derives the squared incoming derivative from the full covariant equation,
chooses a smooth logarithmic profile whose speed is affine on its smallest
cap, bounds the full weighted H2 x H1 data norms, and uses smooth Sobolev
extension to obtain global compact data. An explicit shrinking ellipsoid
is a domain of dependence because c(Phi) is bounded above by c_a.
The lower bound keeps both the longitudinal Jacobian and the shrinking
transverse area. No Taylor truncation or transverse cutoff residual is used.

The explicit parameters alpha=1/4, a_n=1/n, epsilon_n=K exp(-n^12) give
initial norm O(1/n), test time O(1/n), and an H2 lower bound c n^5.
For global classical solutions this gives a lifespan alternative; it does
not assert they all reach the test time. For rough solution maps, local
agreement with classical solutions is a stated hypothesis. The note explains
how a proper-smooth-approximation class can obtain that agreement from local
high-regularity difference energy, with n fixed before the approximation limit.

The failed unregularized fixed-cone attempt is retained in section 7.

## Derivative and frequency ledger

| Quantity | Derivatives / measure / role |
|---|---|
| f'' | Two spatial derivatives; initial cross-section area is O(y) |
| (c(f)f')' | One spatial derivative of initial velocity; includes f'' and 2f(f')^2 |
| b_epsilon' | Integral of y times its square is uniform precisely for alpha<1/2 |
| Phi_11 | Two original-coordinate derivatives; cap size k^2/(f^3 delta^2) |
| Spatial volume | dx^1=delta dy, transverse area O(delta y), both retained |
| Smooth difference energy | High-order local argument on each compact cap; constants may depend on n; no endpoint stability estimate inferred |

There is no dyadic l1 summation or unmentioned frequency weight. Smooth
extension has uniform H2/H1 operator bounds; higher norms need not be uniform.
The local comparison uses outflow/strictly spacelike cap boundaries and zero
initial difference (or smooth convergence there). It imports no exterior
boundary forcing into the comparison region.

## Sources

Lindblad, *Counterexamples to local existence for quasilinear wave equations*,
MRL 5 (1998), 605--622. User-supplied published 18-page file:
`lindblad_quasilinear_counterexamples.pdf`. Hash, precise page/statement list,
and convention dictionary are in the research note and manifest.
Pages 605--612 and 618--622 were visually read; 613--617 were not audited.
In particular, Theorem 1.2 is for its displayed model, and Proposition 2.1
distinguishes exponential concentration at positive labels from finite-label
collapse. We do not claim an automatic lower-order perturbation theorem.

The publisher PDF was attempted again and remained inaccessible through web
opening before the user supplied the file. The JSTOR issue confirms the
1996 bibliography, whose theorem text remains unreviewed. The 1994
announcement, 1998 ICM account, and Ettinger--Lindblad 2017 introduction were
consulted only as context before reading the supplied original. No theorem
about our exact operator is attributed to those sources.

## Verification

- `make check`: attempted; unavailable because make is not on PATH.
- `python scripts/audit_project.py`: passed (15 TeX files, 101 labels,
  18 bibliography entries, 27 claims).
- `python checks/verify_identities.py`: all ten original groups passed.
- `python checks/first_session_regressions.py`: all four groups passed.
- `python checks/background_transfer.py`: all four new groups passed.

The new checks directly differentiate the full fixed-coordinate cap solution,
verify the null equations and Hessian, and check the exact area, Jacobian,
integrated lower-bound factor, logarithmic integrability, and n^5 scaling.
They do not prove the Sobolev extension theorem, local consistency for a
rough class, or unrestricted distributional nonexistence.

The local PDF was hashed using Get-FileHash and rendered using Windows.Data.Pdf
through `build/render-source-page.ps1`; no OCR package was installed. This
follow-up changed no TeX, so it did not rerun make pdf. The first-session PDF
and its slashed-package notation remain as previously built.

## Remaining gap and next proposition

First obtain independent mathematical review of the uniform smooth extension,
actual-metric domain-of-dependence comparison, and (T.20). Then either accept
the obstruction with its exact solution-class scope or identify a failed step.
For a broader rough class the precise extra obligation is local classical
consistency; do not silently equate distributional existence with that property.
No conclusion about another nonconformal model follows without a new test.

## Changes proposed / integrated

New: this review, `notes/01-background-transfer.md`,
`checks/background_transfer.py`, the local rendering helper, page previews,
and `build/background-transfer-verification.json`.
Updated: Makefile, README, STATUS, notes/01-model-obstructions.md,
notes/claim_ledger.json, notes/decisions.md, references/READING_MAP.md,
references/manifest.json, and the build report. Changes in D010/D011 preserve
the earlier failed calculation and the user's confirmed covariant scope.
No TeX theorem was promoted, no source PDF was added by the agent, no
additional agents ran, and no commit was made.
