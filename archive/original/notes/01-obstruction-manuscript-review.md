# Review record: standalone obstruction manuscript / 2026-09-29 / primary agent

## Claim and status

The user requested a full writeup and separate PDF for the proposed general
obstruction. The resulting manuscript is
[covariant-obstruction.tex](../papers/covariant-obstruction.tex), with
[its own PDF](../build/covariant-obstruction.pdf).

Theorem 1.2 is M11 (fixed-state obstruction) and Theorem 1.3 is M12
(arbitrarily small data with fixed support). Their conditional tags specify
the approximation class PA; no missing optical estimate is assumed in their
displayed proofs. Corollary 1.4 records their necessary-conformality
consequences. Lemmas 2.1, 2.2, and 7.1 give the smooth identities M09, M01,
and A03. Proposition 9.1 expands the classical-persistence consequence
attached to M10. L02 and L03 remain targeted source inputs.

This is an authoring-agent expansion and verification, not independent
mathematical review. No claim status was promoted. The original derivation
notes, failed shortcut, and review history are preserved.

## Assumptions and conventions

The equation is precisely the covariant Box_g(phi) phi=0, with N=0,
g smooth in the undifferentiated scalar, signature (-+++), and q00<0.
All supports and inhomogeneous H2 x H1 norms are in the original coordinates.
No lapse or shift normalization or coordinate change of the unknown is used.

Definition 1.1 states PA: a distributional limit of smooth exact solutions
on each common compact time interval, with spatially mollified initial
data. The proof only needs local smooth convergence of the initial data
away from the singular tip. A proper endpoint solution must separately
satisfy the PDE and its initial traces. No nonlinear weak-limit passage is
inferred. PA is not asserted for all endpoint distributional solutions.

The optical dictionary is explicit in Section 5: u_opt=-y, mu=J/B,
L=-mu q du_opt, Lt=1, and U=(N-T)/nu gives g(L,U)=-2 with general lapse.
The full generator includes transverse shift drift; its spatial determinant
is J. No curvature-sign identity is needed. Both TeX roots load `slashed`,
and the standalone screen-derivative macro uses `\slashed{\nabla}`.

## Derivation or obstruction

The manuscript supplies the following arguments without relying on the
originating notes for omitted proof steps:

1. The full covariant simple-wave cancellation, including the determinant
   and inverse-metric derivative terms, and pointwise cone rigidity.
2. A tangent enclosing velocity ball for a one-sided state interval,
   retaining general lapse, shift, and transverse support-point motion.
3. A logarithmic datum with finite weighted initial H2 x H1 norm, extended
   compactly in the original space while keeping its scalar range admissible.
4. Inversion of only the outgoing positive-J branch. The exact Hessian and
   both spatial volume factors yield local H2 norm at least
   c lambda ell(t)^(alpha+1), diverging for every sufficiently small t>0
   as t tends to zero.
5. The complete covariant difference equation and high-smooth energy
   comparison on fixed compact spacelike caps. The massive stress includes
   the zero-order norm with nonnegative outgoing lateral flux. The proof
   spells out the second-time-derivative reduction and bootstrap constants.
6. Distributional local agreement under PA and an almost-every-time
   restriction argument, contradicting the essential L-infinity H2 bound.
7. A uniform-radius state-window choice and explicit amplitudes paying
   the lambda/m and lambda^2/m^3 costs, giving one support ball near zero,
   even for infinitely flat cone change.
8. Strong endpoint convergence of smooth regularizations and an upper
   classical lifespan 1/k_epsilon tending to zero. This is a separate
   obstruction to common-time smooth persistence.

The folded branch and its caustic are not placed inside the comparison
domain. The local solution has finite norms at each positive time, with
divergence toward the initial tip. This is the same corrected mechanism as
the originating proof, not a revival of its failed shortcut.

## Derivative and frequency ledger

| Quantity | Derivatives, measure, and constants |
|---|---|
| Initial profile and velocity | f'' and (vf')'; actual transverse section measure bounded by C y dy; alpha<1/2 |
| Evolved Hessian | Exact lambda b'/(v' J^3) and quadratic J^-2 remainder; fixed field-window bounds before t tends to zero |
| Spatial volume | Area comparable to y/ell and longitudinal Jacobian comparable to 1/ell, both retained |
| Smooth comparison | m>=5 spatial commutations; H^(m+1) x H^m difference; fixed comparison solution through order m+2 |
| Two time derivatives | Equation and q00<0 control w_tt in H^(m-1), with no extra derivative of the varying difference |
| Boundary | Strict cap margin persists under a small C0 bootstrap; massive stress current is future causal |
| Uniform localization | Fixed radius, extension operator, and enclosing support; amplitudes absorb small v'(a,e) |
| Approximation order | Fix each compact cap first, pass to the smooth limit there, then exhaust the local domain |
| Frequency summation | None; direct spatial Sobolev integrals and smooth integer product estimates |

## Sources

The manuscript reuses the previously inspected primary passages; no new
source was downloaded or additional full-proof source audit claimed.

- Lindblad1998, published MRL 5 (1998), 605–622: Definition 1.1, p. 606;
  Lemma 1.7 and Theorem 1.8, p. 608; Appendix I, pp. 618–621. The source
  operator and infinite-at-positive-time conclusion are distinguished from
  the present covariant equation and small-time norm divergence.
- LuYao2022, arXiv:2211.15567v1, 28 November 2022: Theorem 26(ii) and
  Lemma 27(i), p. 15, construction (37), p. 16; Theorem 1(ii), p. 1.
  Previously supplemental, now included in the shared bibliography and its
  manifest without broadening the targeted verification scope.
- Speck2014, arXiv:1407.6320v1: Section 1.4, equations (1.4.1a)–(1.4.1c),
  (1.4.4), Remarks 1.4.1–1.4.2, pp. 8–10, and regularity discussion p. 2.
  Only the reference-state null condition and high-regularity scope are used.

## Verification

See [the build report](../build/OBSTRUCTION_MANUSCRIPT_REPORT.md) and
`build/pdf-build.json` for actual commands, output paths, page counts, hashes,
log checks, and rendering scope. The structural audit checks the two TeX
documents separately; references in one cannot satisfy a missing reference
in the other. There are 19 bibliography entries and 36 ledger claims.
All 28 existing regression groups passed, including 36 finite numerical
cases in the proper-obstruction suite. No new PDE test is claimed.

The user suggested the neighboring `timelike-minimal-11-4` setup. Its
Makefile, `.latexmkrc`, `scripts/dev.py`, log checker, and build documentation
were inspected read-only. This project now has a native Python helper with
Make optional, retaining its pdflatex/biber recipe and providing separate
document selection. No neighboring project file was changed.

## Remaining gap and next proposition

Independent review is still required before treating M11/M12 as reviewed
theorems. The first recommended review is Lemma 7.2: verify the compact-cap
bootstrap and massive-stress boundary sign with general shift, followed by
the exact Hessian/volume calculation and uniform field-window argument.

Extending the obstruction to arbitrary distributional endpoint solutions
without PA requires E03, a weak–strong local uniqueness estimate on the cap.
Section 10 states the needed H1 x L2 difference-energy control and records
why the direct rough bulk estimate yields E^(3/4), rather than a Gronwall
bound proportional to E. No such estimate is assumed or proved here.

## Changes integrated

- Added `papers/covariant-obstruction.tex`, its PDF, this review, and the
  manuscript build report.
- Added `scripts/dev.py`; changed the Makefile and legacy Bash wrapper to
  use it; extended the audit to separate document roots and manuscript links.
- Updated README, STATUS, the originating proof's link, claim-ledger
  manuscript pointers, decisions (D017), the reading map, bibliography,
  reference manifest, and PDF/report ignore exceptions.
- Rebuilt the original workbook as well as the separate manuscript. No
  existing workbook theorem was changed; no agent was launched or commit made.
