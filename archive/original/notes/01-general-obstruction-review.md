# Review record: general obstruction / 2026-09-29 / primary agent

## Claim and status

The user accepted characteristic collapse as the relevant mechanism and
asked to prioritize the general covariant obstruction. The current proof
draft is [01-proper-obstruction.md](01-proper-obstruction.md).

- **M09, identity:** full covariant simple-wave cancellation survives the
  review, with general lapse and shift.
- **M10, conditional:** the fixed-state flow obstruction survives. Section 8
  of the new proof also gives a classical-lifespan obstruction to a
  common-time theory with smooth persistence, without an abstract LC axiom.
- **A03, identity:** (P.24) is the complete covariant difference identity.
- **M11, conditional:** at any state with a varying characteristic speed,
  one compact endpoint datum admits no locally bounded H2 proper solution
  satisfying the explicit smooth-approximation clause PA.
- **M12, conditional:** if cones change arbitrarily close to zero, such
  data can be arbitrarily small, with a fixed support bound.

M11/M12 include proposed analytic proofs. Their conditional tag refers to
the stated solution meaning, not a missing curvature estimate. This was
an authoring-agent review; no second agent or mathematical reviewer ran.
No claim of novelty or unrestricted distributional nonexistence is made.

## Assumptions and conventions

Dimension 3+1, signature (-+++), original coordinates, N=0, smooth g(phi)
on an interval I containing zero, and q00<0. Data use inhomogeneous
H2(R3) x H1(R3). The planar spatial covector e has Euclidean unit length.
The larger root v(phi,e) is the support speed of the actual future causal
velocity ellipsoid. The optical function is u=-y and mu has the workbook
normalization; the generator has Lt=1. General transverse drift is retained.
No coordinate representation of the unknown is changed.

PA is the property of being a distributional limit of smooth solutions on
each compact time interval, with mollified initial data
or, more generally, initial convergence in every smooth seminorm where the
original data are smooth. It is defined explicitly in the proof; it is not
deduced from mere endpoint regularity. A proper endpoint solution must also
satisfy the PDE and initial traces. The proof already excludes a bounded-H2
PA limit, without assuming or inferring the nonlinear equation for that
limit. The classical-persistence formulation is kept separate.

## Derivation or obstruction

The general smooth-cap proof was checked at the following interfaces:

| Interface | Review outcome |
|---|---|
| Full operator | q' and determinant terms give exactly P_v v' + P_z; deleting the connection terms changes the equation |
| Tangent enclosing cone | Explicit inequality (P.4) controls transverse support-point motion as well as longitudinal support loss |
| Smooth extension | One bounded smooth-domain operator suffices; translations of a fixed ball make the support/extension constants uniform |
| Strong endpoint convergence | Weighted b, b' convergence in (C.10) is enough for the original smooth-cap sequence |
| Affine speeds | The smooth cap needs the velocity derivative; the rough profile instead has a nonzero b' term in its spatial Hessian |
| Smooth local comparison | (P.24)--(P.28) include the full difference, top commutators, spacelike boundary and high-energy bootstrap |
| Very small v'(a,e) | Shrinking the one-sided state interval by (P.29) keeps the spatial comparison radius fixed |

The new proof avoids an extra continuity-of-the-flow assumption. On the
unregularized logarithmic datum it uses the outgoing invertible portion of
the characteristic map, beyond its positive return to the supporting plane.
Writing r(t) for that return label and ell=log(K/r(t)), the band
2r(t)<=y<=3r(t) has J comparable to 1/ell and longitudinal distance from
the supporting plane comparable to y/ell. The Hessian in (P.20) has a
dominant b' term. Retaining the area and longitudinal Jacobian yields

    ||Phi(t)||_{H2(D_t)} >= c lambda ell(t)^(1+alpha) -> infinity as t -> 0+.

The initial H2 norm is finite for 0<alpha<1/2. The local field is smooth
inside its causal domain. PA forces equality with it there, by smooth
comparison on compact spacelike caps. The lower bound holds at every
sufficiently small positive time, so it also contradicts an essential
L-infinity-in-time bound; exceptional slices cannot avoid it.

For M12 the comparison radius and initial extension operator are uniform.
Only the one-sided field interval and the positive amplitude lambda depend
on the selected background. Formula (P.30) records all inverse-speed
derivative costs. The amplitude is chosen before the small-time limit for
each datum; no uniform high-derivative bound is assumed.

The failed earlier shortcut is preserved. The present argument never places
the zero of the unregularized Jacobian inside the comparison cone: it uses
the outgoing inverse branch and divergence toward the initial tip instead.

## Derivative and frequency ledger

| Quantity | Derivatives, norm, and dependence |
|---|---|
| Initial f'' and (vf')' | Two scalar derivatives / one velocity derivative; integrability uses the actual transverse y dy weight |
| Evolved Hessian | Original-coordinate second derivative; dominant term lambda b'/(v' J^3), not J^-2; quadratic remainder displayed |
| Volume | Area comparable to y/ell and ds=J dy comparable to dy/ell; both retained |
| Extension | Full H2 and H1 bounded linear operators, uniform in direction and chosen small background |
| Comparison | Spatial commutations through m>=5; at most m+1 derivatives on the difference; fixed local solution through m+2; no rough estimate |
| Boundary | Massive scalar stress keeps the zero-order energy flux nonnegative even with large coordinate shift |
| Approximation | A compact causal cap is fixed first; constants may grow as it approaches the initial tip; only then is the smooth approximation limit taken |
| Frequencies | Direct Sobolev integrals; no positive frequency weight or l1 summation |

## Sources

The supplied published Lindblad 1998 scan was visually re-read at pp. 606,
608, and 618--621: Definition 1.1; Lemma 1.7 and Theorem 1.8; Appendix I,
including (3.6)--(3.8) and the quasilinear comparison paragraph. The opposite
Box sign and reduced-operator convention are unchanged from L01's dictionary.
His norm is infinite at positive times in Theorem 1.8. Our local norm is
finite at each positive time but unbounded as time tends to zero. We do not
attribute our general coefficient result to his model theorem.

The extension input is the already checked Lu--Yao arXiv:2211.15567v1,
Theorem 26(ii), p. 15, and (37), p. 16 (L03). No additional source PDF,
package, or software was downloaded. See the source map and manifest for
the exact version and inspection scope.

## Verification

The actual commands/results are in `build/PROPER_OBSTRUCTION_REPORT.md`.
The five new regression groups include the covariant difference identity,
rough Hessian, leading logarithmic coefficients, both volume factors,
36 high-precision numerical cases, and a uniform-radius shift example with
g'(0)=0. These finite checks do not prove the PDE theorem or replace the
analytic remainder estimates and smooth comparison argument.

## Remaining gap and next proposition

The next review should challenge (P.20)--(P.23) and the smooth comparison
lemma before promoting this draft to a reviewed theorem. The intended
general obstruction no longer needs an abstract local-consistency axiom
once PA is chosen as the solution meaning.

To extend the conclusion to every endpoint distributional solution, an
additional **weak--strong local uniqueness** statement is needed (E03):
an admissible u in C_t H2 intersect C1_t H1, agreeing initially with a
smooth v on a compact spacelike cap, must equal v throughout that cap.
A sufficient estimate would bound the H1 x L2 difference energy by its
initial value, with constants depending on the smooth v, the endpoint norm
of u, coefficient bounds and the cap geometry, but not higher norms of u.

The naive rough energy does not supply that estimate. For the bulk term
containing a coefficient derivative and two difference derivatives,

    integral |du| |dw|^2 <= ||du||_6 ||dw||_(12/5)^2
                         <= ||du||_6 ||dw||_2^(3/2) ||dw||_6^(1/2).

With only a bounded endpoint norm, this is proportional to E^(3/4), where
E is the squared H1 x L2 difference norm, rather than a Gronwall bound
proportional to E. This diagnoses the missing argument; it does not disprove
weak--strong uniqueness or justify assuming it. The PA obstruction is
complete as a proposed proof without solving this further problem.

## Changes proposed / integrated

Added the proper-obstruction proof, this review, and
`checks/proper_obstruction.py`. Updated the general-cone note with a link to
the strengthened result; integrated A03, M11 and M12 into the ledger and
updated the README, STATUS, source map/manifest, Makefile and decisions.
The historical noncollapse discussion is retained but is not an active
requirement. No new claim was promoted to the TeX workbook or committed.
