# Review record: derivative comparison and localization / 2026-09-30 / primary agent

This follows the [initial extension review](08-derivative-extension-review.md).
It is a further author review, not independent verification. The revised
[manuscript](../papers/derivative-obstruction.tex) and
[PDF](../build/derivative-obstruction.pdf) retain the same theorem
statements and PA3 solution class. The original covariant obstruction is
preserved.

The subsequent [concentration and smooth-lifespan review](08-growth-persistence-review.md)
completes the focused checks listed below. The verification and
next-proposition section of this note record the earlier review pass.

## Claim and status

DD02 (compact admissible H3 x H2 data), DD03 (smooth comparison), and the
use of these claims in DD04 (PA3 nonexistence) remain **conditional**.
No new coefficient or solution hypothesis is added. No fatal defect was
found in these steps. The revision fills in previously compressed estimates
and corrects an ambiguity: the contradicted H3 bound is uniform on (0,T),
not merely locally bounded away from t=0.

## Assumptions and conventions

The equation is the reduced scalar equation

\[
 q^{ab}(\partial U)\partial_{ab}U=0
\]

in the original 3+1 coordinates. The smooth symmetric q is Lorentzian
with q00<0 on a neighborhood of a closed convex gradient ball. Write
h=q^{-1}, gamma=(h_ij), beta=-gamma^{-1}(h_0i), and
nu^2=-h_00+h_0i gamma^{ij}h_0j. Thus

\[
 h=-\nu^2dt^2+\gamma_{ij}(dx^i-\beta^i dt)(dx^j-\beta^jdt),
 \qquad N=\nu^{-1}(\partial_t+\beta^i\partial_i).
\]

The comparison uses the massive scalar stress tensor with signature
(-+++). No curvature identity, null-frame change, time normalization, or
change of coordinates for the unknown is involved. The earlier optical
normalization u_opt=-y, mu=J/B, Lt=1 remains unchanged. The existing
slashed-derivative macro still uses the slashed package.

## Derivation or obstruction

### Smooth comparison: no circular coefficient estimate

Fix a compact strict cap with balls

\[
 B_s=B(x_*+b(s-t_*),\,r_c+(R+\eta)(t_*-s)).
\]

Its closed base lies in the interior of the initial tangent ball. Its
radii stay bounded above and below by positive constants. The fixed
local solution Phi is smooth on the closed cap, with bounded derivatives
of every finite order there. Constants may diverge as the cap approaches
the singular initial tip; that limit is never interchanged with the
smooth-approximation limit.

For w=U_j-Phi, define the exact coefficient

\[
 A^{ab\gamma}=\int_0^1q^{ab}_{p_\gamma}
   (\partial\Phi+\theta\partial w)\,d\theta,\qquad
 a_U^\gamma=A^{ab\gamma}\Phi_{ab}.
\]

Then q_U^{ab}w_ab=-a_U^\gamma w_gamma. Bootstrap
Z_m=||w||_{H^{m+1}(B_s)}+||w_t||_{H^m(B_s)} <= kappa <=1, m>=5.
This controls the gradient difference in C0. The ellipsoid support
function beta(p).n+nu(p)sqrt(gamma^{ij}(p)n_i n_j) is Lipschitz on a
fixed compact state set. Choose kappa small relative to the state's
distance from the admissible boundary and the cap margin eta. The
segment defining A stays admissible and the cap remains strictly
outgoing for h(dU_j).

Crucially, before differentiating a coefficient in time, solve

\[
 w_{tt}=-\frac{2q_U^{0i}}{q_U^{00}}\partial_iw_t
        -\frac{q_U^{ij}}{q_U^{00}}\partial_{ij}w
        -\frac{a_U^\gamma}{q_U^{00}}w_\gamma.
\]

All displayed coefficients have bounded spatial H^m norms under the
bootstrap; q00 stays away from zero. H^{m-1} multiplication gives
||w_tt||_{H^{m-1}}+||partial^2 w||_{H^{m-1}} <= C Z_m. Consequently
all second derivatives of U_j are bounded in L-infinity, including U_tt.
This does not assume a bound on a time derivative of q in advance.

Commute the reduced equation with spatial derivatives through order m.
The source terms consist of partial_x^I(a_U dw) and
[partial_x^I,q_U]partial^2 w. The former costs at most m+1 derivatives
of w and m+2 derivatives of the fixed Phi. The latter is bounded by

\[
 C\bigl(\|\nabla_xq_U\|_\infty
             \|\partial^2w\|_{H^{m-1}}
       +\|\nabla_xq_U\|_{H^{m-1}}\|\partial^2w\|_\infty\bigr)
 \le C Z_m.
\]

Only now convert each commuted equation to Box_h z=F+c_U dz, where

\[
 c_U^\gamma=
 \left(q^{a\gamma}_{p_\delta}
       +\tfrac12 q^{a\gamma}\partial_{p_\delta}\log|\det h|\right)
       (\partial U_j)\,\partial_{a\delta}U_j.
\]

Its L-infinity norm is controlled by the solved equation. This
coefficient is not commuted. This order prevents an artificial extra
derivative of the contracted connection.

### Exact boundary sign with general shift

For z=partial_x^I w let
Q_ab=z_a z_b-h_ab(q^{cd}z_c z_d+z^2)/2 and J^a=-Q^a_b N^b.
The coordinate slice density is

\[
 \sqrt{|\det h|}J^0=\sqrt{\det\gamma}Q(N,N),\qquad
 Q(N,N)=\tfrac12((Nz)^2+\gamma^{ij}z_i z_j+z^2).
\]

It is positive even when the coordinate vector partial_t is spacelike.
For the outward covector zeta=(R+eta-b.n,n), set
a=zeta(N), sigma=sqrt(gamma^{ij}n_i n_j). The cone margin gives
a-sigma >= eta/(2nu)>0. Let E_n be the spatial unit vector dual to n
and E_A two orthonormal transverse vectors; write u=Nz and v=E_n z.
Direct contraction gives

\[
 \zeta_aJ^a
 =\tfrac{a-\sigma}{2}(u^2+v^2)
  +\tfrac{\sigma}{2}(u-v)^2
  +\tfrac a2\left(\sum_A(E_Az)^2+z^2\right)\ge0.
\]

The divergence identity is
D_a J^a=-(Box_h z-z)Nz-Q^a_b D_a N^b. The deformation tensor uses
only the already bounded second derivatives of U_j. Stokes' theorem
therefore gives the explicit outgoing-flux inequality

\[
 E_m(s)\le E_m(0)+C\int_0^s E_m(r)\,dr,\qquad E_m\simeq Z_m^2.
\]

The constants depend on the fixed cap and Phi, not j. Initial smooth
convergence makes C exp(Ct_*/2) Z_m(0)<kappa/2 for large j; continuity
closes the bootstrap. Repeating at any fixed order proves smooth local
agreement. This is DD03, a smooth comparison estimate, not an endpoint
difference estimate.

### Uniform compatible localization

Choose a uniform ODE interval in the inner gradient ball before choosing
m, the lower bound for |V'|. Uniform compact-state bounds fix C0, M,
V2, and R>=max(1,C0). Only the one-sided state width shrinks:
d<=m/(1+M^2). The extension operator and cutoff are translations of
fixed objects on B(0,R), with support in B(0,R+L). After translation
by Re their supports lie in B(0,2R+L), independently of m and e.

With ||g||_Y^2=integral_0^{2R} y|g|^2 dy, the profile obeys

\[
 \|f\|_\infty\le\lambda\|H_0\|_\infty/m,\quad
 \|f'\|_Y\le\lambda\|b_0\|_Y/m,\quad
 \|f''\|_Y\le\lambda\|b_0'\|_Y/m+
                 V_2\lambda^2\|b_0^2\|_Y/m^3.
\]

The potential P(y)=integral_0^y f has top derivative f'', while the
velocity's second derivative is -V f''-V'(f')^2. The latter extra term
costs lambda^2/m, absorbed by lambda^2/m^3 because m<=1.
The transverse section area is at most C_R y. All weighted norms above
are finite for 0<alpha<1/2, including the singular b0' term.

Extending the potential, rather than gradient components, preserves
spatial compatibility. The cutoff affine part contributes both
chi_e p_*^sp and (p_*^sp.x) grad chi_e to its gradient. Both terms cost
C|p_*| on the fixed support. Hence the extension satisfies

\[
 \|F\|_{H^3}+\|G\|_{H^2}
 \le C\left(|p_*|+\lambda/m+(1+V_2)\lambda^2/m^3\right)
\]

with C independent of m. Sobolev embedding controls (G,grad F).
Choose r_* first so the background contribution is less than rho/8;
then choose lambda so the remainder is less than rho/8, the requested
norm tolerance is met, and lambda||H0||_infinity<=md/2. This works for
arbitrarily small positive m and d. The two data use the same nonnegative
mollifier, so convolution preserves the convex gradient range.

### The initial-time distinction

The theorem already excludes L-infinity((0,T);H3) PA3 limits. The old
abstract and proof phrase "locally bounded H3" could instead mean
L-infinity_loc((0,T);H3), which is not contradicted by growth as t->0.
Both passages now specify the theorem's actual norm. The inverse branch
remains smooth at every fixed positive time. No theorem hypothesis or
conclusion was strengthened.

## Derivative and frequency ledger

| Term | Norm and derivative count | Constants / approximation |
|---|---|---|
| Difference energy | w in H^{m+1}, w_t in H^m; spatial slice measure | m>=5; fixed compact cap |
| Solved w_tt | H^{m-1}; all coefficients in H^m | No prior time-coefficient derivative bound |
| Commutator | L2; at most m+1 derivatives of U_j | The two-time part uses the solved equation |
| Difference source | H^m of a_U dw | m+1 derivatives of w, m+2 of fixed Phi |
| Conversion / deformation | L-infinity; at most second derivatives of U_j | Never commuted further |
| Lateral flux | Positive massive stress contraction with outward covector | Gradient bootstrap preserves eta/2 |
| Potential / velocity data | f'' and -V f''-V' f'^2 in L2(y dy) | Fixed support; explicit inverse-m costs |
| PA limit | Distributional agreement on each fixed cap | No weak nonlinear product passage |
| Frequencies | No dyadic decomposition | No positive weight or hidden l1 summation |

## Sources

Reopened the primary
[Lu–Yao arXiv:2211.15567v1](https://arxiv.org/pdf/2211.15567v1),
Theorem 26(ii) and Lemma 27(i), printed p. 15, and construction (37),
p. 16. They provide a common compact extension for W^{3,2}, W^{2,2},
and C^k. Uniformity in e here follows separately by translation of a
fixed ball/operator. The full half-space construction was not audited.
This follow-up inspection is recorded in the reading map and manifest.
No additional Lindblad or minimal-surface theorem is attributed by this
review; their earlier targeted inspections remain as recorded.

## Verification

- The native make-check equivalent, 'python scripts/dev.py check', passed
  the three-document audit and all 37 regression groups: 28 earlier
  groups and nine derivative groups, including two added in this review.
  The earlier 36 high-precision logarithmic cases also passed.
- The new finite cases directly compute the massive current for an
  anisotropic metric with nonunit lapse and large shift making partial_t
  spacelike. They check the slice density and three outward normals.
  Other cases differentiate the coefficient density in spacetime for
  two full gradient/Hessian jets, including time-gradient dependence,
  and check the normalized w_tt equation.
- 'python scripts/dev.py pdf --document derivative' rebuilt only the
  derivative PDF, now 12 pages. The sandbox run encountered the known
  TeX Live AppData access failure; the approved external build passed.
  The final LaTeX and biber logs have no warnings, undefined references,
  undefined citations, or overfull boxes; slashed is loaded.
- Rendered and visually inspected PDF pages 5, 6, 8, and 9: the weighted
  localization bounds, gradient range, solved time derivatives, energy,
  and boundary-flux formulas are readable without clipping.
- The final metadata audit passed with 17 TeX files, 249 labels, 19
  bibliography entries, and 42 claims. SHA256 comparison verified that
  all nine protected original files still match the pre-extension
  baseline; see [the preservation receipt](../build/derivative-review-preservation.json).

Finite symbolic checks test algebraic regressions; they do not prove the
Sobolev estimates or the nonexistence theorem. No agent was launched,
third-party PDF downloaded, global setting changed, or commit made.

## Remaining gap and next proposition

No additional analytic assumption was needed for DD02/DD03 in this
focused pass. Independent mathematical verification remains pending;
the current author review does not promote the claims.

The next focused check is the following quantitative part of DD04:
for every fixed constructed datum with |V'|>=m>0, there are c>0 and
t_0>0 such that

\[
 \int_{D_t\cap\{2r(t)\le y(t,e\cdot x)\le3r(t)\}}
       |\partial_e^3\Phi|^2\,dx
 \ge c\lambda^2\ell(t)^{2\alpha+2},
 \qquad 0<t<t_0.
\]

Section 5 supplies the attempted calculation: the exact J^{-3} term,
the V'' J^{-2} remainder, the transverse area, and ds=J dy. The decisive
uniform band remainder ratio is bounded by
C(V2/m^2)lambda y ell^alpha ->0 only after fixing the datum.
Review that order of limits together with the PA almost-every-time
identification and the strong smooth regularizations in Proposition 7.1.
This is a check of the existing conditional claim, not an additional
assumption on q. Removing PA and proving sufficiency for arbitrary
nonlinear-null families remain separate and are not the present task.

## Changes proposed and integrated

Revised only the derivative manuscript's comparison/localization proof
and the ambiguous boundedness wording; added two regression groups and
this review note. Updated README/STATUS links, DD02/DD03/DD04 review
annotations, the extension review index, the task's review-file ownership,
source inspection records, and decision D022. No claim status changed.
The original covariant manuscript, PDF, proof notes, bibliography, and
workbook PDF are protected by the preservation-hash check.
