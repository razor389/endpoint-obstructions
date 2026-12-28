# Review record: derivative concentration and smooth lifespan / 2026-09-30 / primary agent

This completes the two focused checks requested after the
[comparison/localization review](08-comparison-localization-review.md).
Both arguments survive this author review. The
[derivative manuscript](../papers/derivative-obstruction.tex) now includes
the positive limiting concentration coefficient, the precise PA order of
limits, explicit weighted convergence of the smooth data, and the exact
interior margin of the curve approaching collapse. The
[separate PDF](../build/derivative-obstruction.pdf) is 13 pages.
The original covariant work is preserved.

## Claim and status

- **DD04 — conditional:** the third-derivative band lower bound and its
  contradiction with an L-infinity((0,T);H3) limit satisfying PA3.
  The sharper band asymptotic below is a consequence of the same fixed
  construction, with a proof added as equation (5.9).
- **DD06 — conditional:** compact smooth data converge strongly in
  H3 x H2 to the obstructing datum, and any corresponding smooth
  full-space solution has classical lifespan at most T_epsilon ->0.
- DD01 supplies the exact potential; DD02 supplies the common extension
  and admissible initial gradients; DD03 supplies local smooth comparison.

No fatal defect or new hypothesis was found. Two details are now explicit:
T_epsilon must be smaller than the comparison interval T0, and the
limiting collapse point is on the lateral boundary, although every
evaluating point before collapse is strictly inside. Neither changes
the stated theorem. These are author checks; independent review remains
pending and the claim statuses are unchanged.

## Assumptions and conventions

The equation remains q^{ab}(partial phi) phi_ab=0 in fixed 3+1
coordinates, with q smooth, symmetric and Lorentzian, signature (-+++),
and q00<0 on the specified gradient ball. General lapse and shift remain.
Fix the state p_*, direction e, compatible curve p'=(-V,e), one-sided
interval I with |V'|>=m>0, radius R, and amplitude lambda>0.
All of these are fixed before t tends to zero or epsilon tends to zero.

The profile is b0(y)=chi(y)[log(K0/y)]^alpha, 0<alpha<1/2,
H0(y)=integral_0^y b0, f=V^{-1}(V0-lambda H0), with f(0)=0.
The characteristic map is
X(t,y)=V0 t+y-lambda t H0(y), J=1-lambda t b0(y).
Spatial measures and Sobolev norms are Euclidean in the original
coordinates. The label y is an auxiliary inverse map, not a new
coordinate representation of the unknown.

## Derivation or obstruction

### 1. The band belongs to the outgoing branch

Because H0(y)>y b0(y), H0(y)/y is strictly decreasing from infinity to
zero. Thus r=lambda t H0(r) has exactly one positive solution. At r,
J=1-r b0(r)/H0(r)>0, and monotonicity of b0 makes X increasing on
[r,infinity). This establishes injectivity of the chosen branch.

Write ell=log(K0/r) and

\[
 \mathcal A_\alpha(L)=\int_0^\infty e^{-z}(L+z)^\alpha\,dz.
\]

The Taylor remainder has the global bound

\[
 |\mathcal A_\alpha(L)-L^\alpha-\alpha L^{\alpha-1}|
 \le\alpha(1-\alpha)L^{\alpha-2}.
\]

For sufficiently small y, H0(y)/y=A_alpha(log(K0/y)) exactly.
In particular lambda t A_alpha(ell)=1. On y=r exp(u), with
log 2 <= u <= log 3, the resulting expansions are uniform:

\[
 J=\frac{\alpha(1+u)}{\ell}+O(\ell^{-2}),\qquad
 \frac{X-V_0t}{y}=\frac{\alpha u}{\ell}+O(\ell^{-2}).
\]

Both leading coefficients have positive lower bounds on this compact
interval. Since r=K0 exp(-ell), the band has 3r<1/4 and
0<X-V0t<2R(1-t) for every sufficiently small t. Its transverse
sections therefore lie inside the actual comparison ball D_t.

### 2. The extra derivative and its remainder

The potential identity partial_e Phi=c_*+f(y(t,e.x)) gives

\[
 \partial_e^3\Phi
 =-\frac{\lambda b_0'}{V'(f)J^3}
   -\frac{V''(f)\lambda^2b_0^2}{V'(f)^3J^2}.
\]

This is an identity for the third derivative of the scalar potential.
Set L_y=log(K0/y). The absolute ratio of the second term to the first is

\[
 \frac{|V''(f)|}{|V'(f)|^2}
       \frac{\lambda J y L_y^{\alpha+1}}{\alpha}
 \le C_\alpha(V_2/m^2)\lambda y\ell^\alpha\longrightarrow0
\]

uniformly on the band, for the fixed datum. The upper bound on |V'|
controls the leading term from below; the lower bound m controls the
remainder. These different uses must not be interchanged.
No estimate uniform as m->0 is needed in this limit.

### 3. Both volume factors and a positive limiting coefficient

Put d=X-V0t. The exact transverse area is
A_t(X)=pi(2R(1-t)d-d^2), while ds=J dy. Transverse shift changes
the section's center and contributes no further determinant.
On the band the two factors are respectively comparable to y/ell
and dy/ell. Squaring the leading third derivative therefore gives
growth lambda^2 ell^{2alpha+2}.

Keeping the coefficients gives a sharper verification. Let
B_t={x in D_t: 2r<=y(t,e.x)<=3r}. Uniformly in the above u interval,

\[
 \frac{y\partial_e^3\Phi}{\lambda\ell^{\alpha+2}}
   \to\frac1{\alpha^2 V'(0)(1+u)^3},\qquad
 \frac{\ell A_t(X)}y\to2\pi R\alpha u,\qquad
 \ell J\to\alpha(1+u).
\]

Here f(r exp(u))->0 and the remainder ratio tends to zero.
Since dy=y du, multiplying and integrating on the fixed compact
u interval proves

\[
 \frac{\int_{B_t}|\partial_e^3\Phi|^2\,dx}
      {\lambda^2\ell^{2\alpha+2}}
 \longrightarrow
 \frac{2\pi R}{\alpha^2 V'(0)^2}
       \int_{\log2}^{\log3}\frac{u}{(1+u)^5}\,du>0.
\]

This proves the lower bound for every sufficiently small positive time,
not merely a selected time sequence. Directional third derivatives
are controlled by the Cartesian H3 norm uniformly for unit e. Each
fixed positive-time slice still has finite H3 norm.

### 4. PA identification uses the limits in the right order

Fix one datum and one tau<min(T,T0), and choose its PA3 sequence.
On each fixed compact cap, the mollified data converge smoothly and
DD03 identifies the smooth limit with Phi. Distributional convergence
then identifies U=Phi throughout the open comparison domain.

If U belongs to L-infinity((0,T);H3), its third spatial derivatives
are represented in L-infinity_t L2_x. Distributional equality gives
their almost-everywhere equality with those of Phi. A countable
interior cover and Fubini give one common full-measure set of times.
On that set the global H3 bound controls the band integral, which
diverges as t->0. Since the lower bound holds for every sufficiently
small t, this contradicts the essential time bound.

Thus the order is: fix datum and tau; take the approximation limit on
fixed caps; establish almost-every-time equality; then use t->0.
Uniform constants on caps reaching the initial tip are unnecessary.
There is no passage to a weak nonlinear product or endpoint difference
estimate in this argument.

### 5. Strong convergence of the smooth regularizations

Let M_epsilon be the convolution of max(y,epsilon) with an even
nonnegative smooth kernel of radius epsilon/4 and integral one.
Convexity and its zero first moment imply

\[
 \max(y,\epsilon)\le M_\epsilon(y)
       \le\max(y,\epsilon)+\epsilon/4,\qquad 0\le M_\epsilon'\le1.
\]

It is exactly epsilon on the chosen core [0,epsilon/2] and exactly y
for y>=2epsilon. Define b_epsilon=chi(y)
[log(K0/M_epsilon(y))]^alpha on the cutoff support, zero outside.
Then 0<=b_epsilon<=b0, its maximum is [log(K0/epsilon)]^alpha,
and it agrees with b0 beyond 2epsilon.

Dominated convergence gives b_epsilon->b0 in both L2(y dy) and
L4(y dy). On [0,2epsilon], with L_epsilon=log(K0/epsilon),

\[
 \int y|b_\epsilon'|^2\,dy
 \le C_\alpha L_\epsilon^{2\alpha-2}\to0,\qquad
 \int_0^{2\epsilon}y|b_0'|^2\,dy
 =\frac{\alpha^2}{1-2\alpha}
      [\log(K_0/(2\epsilon))]^{2\alpha-1}\to0.
\]

The derivatives agree outside that interval, proving their weighted
L2 convergence. The primitives satisfy
||H_epsilon-H0||_infinity <= C epsilon L_epsilon^alpha ->0.
Their difference is generally a nonzero constant past 2epsilon;
the potential and velocity data are not identical there.

On the fixed inverse-speed interval, f_epsilon->f uniformly, so
1/V'(f_epsilon) and V''(f_epsilon)/V'(f_epsilon)^3 converge uniformly.
Also b_epsilon^2->b0^2 in weighted L2. Substitution into the exact
first- and second-derivative formulas for f_epsilon yields weighted
L2 convergence through f_epsilon''. For the velocity, use
V'(f_epsilon)(f_epsilon')^2=lambda^2 b_epsilon^2/V'(f_epsilon).
This checks its top derivative as well.

Ball slicing followed by the same fixed extension gives strong global
H3 x H2 convergence. The supports remain fixed. The gradient data
converge uniformly by H2 embedding and hence remain admissible for
all sufficiently small epsilon.

### 6. Classical collapse approaches a finite boundary point

Set k_epsilon=lambda[log(K0/epsilon)]^alpha and T_epsilon=1/k_epsilon.
Choose epsilon so T_epsilon<T0<1/2. On the full label half-line,
(X_epsilon)_y>=1-k_epsilon t>0 for t<T_epsilon, so the smooth inverse
branch covers D_t. Its states remain in the same interval I and the
same causal enclosure applies.

For y0=epsilon/4, define

\[
 x_\epsilon(t)=tW(p_*,e)+(1-k_\epsilon t)y_0e,\qquad
 j_\epsilon=1-k_\epsilon t.
\]

Using W(p_*,e)=b+Re, the exact squared interior margin is

\[
 R^2(1-t)^2-|x_\epsilon(t)-(Re+bt)|^2
 =j_\epsilon y_0[2R(1-t)-j_\epsilon y_0]>0.
\]

Thus every evaluating point before collapse is inside D_t. Its limiting
point (T_epsilon,T_epsilon W(p_*,e)) is finite and lies on the lateral
boundary. The curve need not be a null generator when transverse
velocity varies with the state.

The global smooth data agree exactly with the local data on the initial
ball. Smooth uniqueness on each fixed cap therefore forces agreement
for as long as a full-space solution exists before T_epsilon. Along
the curve,

\[
 |\partial_e^2\Phi_\epsilon|
 =\frac{k_\epsilon}
        {|V'(f_\epsilon(y_0))|(1-k_\epsilon t)}
 \longrightarrow\infty.
\]

A full-space solution smooth past T_epsilon would have bounded second
derivatives near the finite limiting point, a contradiction. Thus its
classical lifespan is at most T_epsilon->0. A uniform comparison
constant as the curve approaches the boundary is not used.

These tailored smooth regularizations are not identified with the
spatial mollifications in PA3. The smooth-lifespan assertion and the
rough PA nonexistence argument have separate approximation proofs.

## Derivative and frequency ledger

| Quantity | Count, norm, and measure | Dependence / limits |
|---|---|---|
| Initial potential | f'' is the third spatial derivative, in L2(y dy) | alpha<1/2; fixed m, lambda for each datum |
| Initial velocity | -V f''-V' f'^2 is the second derivative | Both weighted terms retained |
| Concentration | Third derivative of Phi, with J^{-3} leading term and J^{-2} remainder | Remainder ratio tends to zero after fixing datum |
| Physical mass | A_t(X) J dy; Euclidean spatial volume | Both shrinking factors retained |
| PA limit | Distributional derivatives, then almost-every-time slices | Approximation limit before t->0 |
| Smooth data limit | Weighted L2 of b', L4 of b, uniform primitive and coefficients | epsilon->0 for fixed inverse interval |
| Classical blowup | Second derivative of Phi_epsilon | Fixed epsilon, then t up to T_epsilon |
| Frequency sums | None | No dyadic weights, l1 loss, curvature flux, or ray trace assumption |

## Sources

This pass derives the estimates locally and makes no new source-derived
claim. The simultaneous H3/H2/smooth extension remains the input already
checked in Lu–Yao arXiv:2211.15567v1, Theorem 26(ii), Lemma 27(i),
printed p. 15, and construction (37), p. 16; see the
[reading map](../references/READING_MAP.md) and manifest.
No primary source was reopened or downloaded for this pass, and no
broader source-proof audit is asserted.

## Verification

- 'python scripts/dev.py check' passed the document audit and all
  39 regression groups: 28 earlier groups and 11 derivative groups.
- Added an exact general-shift check of the collapsing curve's interior
  margin and finite boundary endpoint.
- Added 12 integrated band diagnostics at 70 decimal digits, with
  alpha=1/4 and 2/5, ell=80,240,720, and negative affine / positive
  quadratic speed profiles. They integrate the full third-derivative
  formula, including its remainder and both volume factors. Ratios to
  the finite-time leading expression, retaining (1-t), run from about
  1.0394–1.0417 at ell=80 to 1.00435–1.00460 at ell=720.
  The earlier 36 high-precision covariant diagnostics also passed.
- 'python scripts/dev.py pdf --document derivative' rebuilt only the
  derivative PDF, now 13 pages, using the approved installed TeX Live
  build outside the sandbox. Final LaTeX/biber logs are clean, with
  no undefined citations/references or overfull boxes; slashed is loaded.
- Rendered and visually inspected pages 7, 10, 11, and 12, covering the
  band limit, PA passage, strong regularization, and boundary-collapse
  argument. The displayed formulas are readable without clipping.
- The final metadata audit passed with 17 TeX files, 252 labels, 19
  bibliography entries, and 42 claims. All nine original-file SHA256
  comparisons passed; see the
  [preservation receipt](../build/derivative-growth-preservation.json).

The symbolic and numerical checks are finite regressions, not proofs
of the analytic assertions. No agent was launched, software installed,
global setting changed, third-party PDF downloaded, or commit made.

## Remaining gap and next proposition

The two requested focused checks are complete. No unresolved analytic
estimate was located in these arguments under their stated hypotheses.
Independent mathematical verification remains pending. In particular
the fixed-datum time thresholds and cap constants are not claimed
uniform over vanishing null defects, nor are such bounds needed.

The consolidated proposition for independent verification is exactly
Theorem 1.2 / Corollary 1.3: if the actual-cone cubic is nonzero at
gradient states arbitrarily near zero, there are arbitrarily small
compact H3 x H2 data, with fixed support and admissible gradients,
having no L-infinity((0,T);H3) PA3 limit for any T>0. Its dependencies
are DD01–DD03 and the checked band argument above. Proposition 7.1
is a separate checked consequence. No additional estimate is deferred
as an ingredient of these stated proofs.

Existence or uniqueness without PA, sufficiency for general nonlinear-null
families, and a literature-priority claim are outside these conclusions.

## Changes proposed and integrated

Expanded Sections 5 and 7 of the derivative manuscript and added two
regression groups. Added this review, linked it from the task and review
index, and updated README/STATUS, DD04/DD06 review annotations, and D023.
The theorem statements, solution classes, and claim statuses are unchanged.
The original covariant source/PDF/proof notes, bibliography, and workbook
PDF remain protected by preservation hashes.
