# Gate 0 review — 2026-09-29

Follow-up: [01-background-transfer.md](01-background-transfer.md) supplies
the exact null reduction, a logarithmic-cap localization construction, and
a proposed conditional R3 endpoint obstruction. It also reviews the user's
Lindblad 1998 copy. The first-session calculations and then-open transfer
gap below are retained as the historical audit; see M04--M06 for the update.

Reviewer: primary agent, executing task 01 locally; no additional agents.
Claims M01, M02, M03, F01. Smooth calculations below are **identity** or
**diagnostic**; the endpoint question M02 remains **target**.

## Exact class and decision

The broad candidate is the fixed-coordinate, four-dimensional equation
\(\Box_{g(\phi)}\phi=N^{ab}(\phi)\partial_a\phi\partial_b\phi\), with
smooth symmetric coefficients on a compact field interval \(J\Subset I\),
\(g(0)=m\), signature \((-+++)\), and uniform spacelikeness of the original
\(t\)-slices. Reference-null means \(G(0)=\lambda_0 m\) and
\(N(0)=n_0m^{-1}\), where \(G=g'\). Genuine nonconformality means that
\(G(a)\) is not proportional to \(g(a)\) somewhere in the allowed range.
It does not mean null structure holds at those other field values.

The particular class actually tested here is

\[
 g=-dt^2+c(\phi)^{-2}(dx^1)^2+(dx^2)^2+(dx^3)^2,
 \qquad c(\phi)=1+\phi^2,\qquad N=0.
\]

**Decision:** this class fails an all-background classical-null test. It has
not passed Gate 0 as an unrestricted \(H^2(\mathbb R^3)\times H^1\) class.
The calculation does not, by itself, disprove endpoint LWP. No alternative
genuinely nonconformal class is certified to survive the endpoint obstruction
test in this session. A conditional optical result on a prescribed smooth
slab is still a coherent next target.

## Full covariant expansion and frozen interaction — M03, identity

The determinant is \(|\det g|=c^{-2}\). Direct differentiation gives

\[
 \Box_g\phi=-\phi_{tt}+c^2\phi_{11}+\Delta_\perp\phi
 +\frac{c'}c(\phi_t^2-|\nabla_\perp\phi|^2)+cc'\phi_1^2.
\tag{M.1}
\]

Thus \(q=\operatorname{diag}(-1,c^2,1,1)\) and the complete reduced source is

\[
 B=H=\operatorname{diag}(-c'/c,-cc',c'/c,c'/c).
\tag{M.2}
\]

For a constant background \(a\), write \(c_a=c(a)\), \(d_a=c'(a)\),
and \(\phi=a+v\). The first variation is precisely
\(q_a^{ab}\partial_{ab}v=0\). Its *quadratic* correction is

\[
 q_a^{ab}\partial_{ab}v=
 -2c_ad_a v v_{11}-\frac{d_a}{c_a}v_t^2
 -c_ad_a v_1^2+\frac{d_a}{c_a}|\nabla_\perp v|^2
 +O(v^2\partial^2v)+O(v|\partial v|^2).
\tag{M.3}
\]

The Taylor remainders in (M.3) have smooth bounded coefficient functions on
\(J\); this notation asserts no endpoint estimate. Each displayed quadratic
term has two derivatives in total. For a nonconstant background solution
\(A\), the exact first variation instead reads

\[
 q(A)^{ab}\partial_{ab}v
 =-q'(A)^{ab}v\partial_{ab}A
   +B'(A)^{ab}v\partial_aA\partial_bA
   +2B(A)^{ab}\partial_aA\partial_bv.
\tag{M.4}
\]

Take \(L_a=(1,c_a,0,0)\) and the characteristic covector
\(\xi=(-c_a,1,0,0)\). Then

\[
 G(a)(L_a,L_a)=-2d_a/c_a=-4a/(1+a^2),\quad
 q'(a)(\xi,\xi)=2c_ad_a,\quad B(a)(\xi,\xi)=-2c_ad_a.
\tag{M.5}
\]

For parallel waves \(v=f(x^1-c_at)\), the quadratic right side of (M.3) is
\(-c_ad_a(f^2)''\), not zero. This includes the Christoffel-generated terms.
There is no angular null factor on this actual background cone. The factor
\(a\) is small but fixed; it cannot absorb an unbounded frequency factor.
Conversely, failure of a null symbol is not a proof that the full nonlinear
flow fails to exist, or fails to be continuous in the requested topology.

## What localization proves, and the exact transfer gap

A background \(a\) on all of \(\mathbb R^3\) is not in inhomogeneous \(H^2\).
Choose \(\eta\in C_c^\infty\) equal to one on a fixed ball and use
\(a\eta\) instead. Its \(H^2\) norm is \(|a|\|\eta\|_{H^2}\).
Perturbations supported strictly inside the plateau see (M.3) until the
domain of dependence reaches the cutoff. No coordinate change is involved.
This transfers the *local coefficient calculation*, using smooth finite
propagation; it is not a rough-solution uniqueness argument.

A valid endpoint obstruction transfer would still require all of:

1. Smooth compactly supported three-dimensional data in a common bounded
   admissible \(H^2\times H^1\) set (or a convergent sequence at one datum).
2. An exact solution mechanism for (M.1), retaining both terms in (M.2),
   on domains where the cutoff cannot interfere.
3. Quantitative shrinking lifespans or blowup of the *solution* \(H^2\times H^1\)
   norm, with the relevant uniqueness/smooth-approximation class specified.
4. Uniform control of all Taylor and localization errors. Replacing (M.1)
   by its quadratic jet is not an exact reduction of counterexamples.

The simple wave \(\phi_t+c(\phi)\phi_1=0\) supplies a compression mechanism:
\(x^1=y+c(f(y))t\), \(J_c=1+tc'(f)f'\). If \(c'(f)f'<0\), the planar
Jacobian can vanish. To turn this into an endpoint example on \(\mathbb R^3\)
one still has to balance transverse localization against the domain of
dependence and the full Sobolev norm. The cylinder family already in the
workbook does not perform that balance.

The original 1996/1998 Lindblad texts were sought through their primary
publisher locations. The 1996 JSTOR issue verifies title, author, and pages;
the full PDF was unavailable. The 1998 publisher PDF returned a fetch error
(including 403); its indexed introduction is not a theorem check. Neither
entry is upgraded to theorem-level verification. The accessible 1994 author
announcement was inspected as context, not substituted for either original
proof. See the access log in `references/READING_MAP.md`.

## Independent rigidity and source removal — M01, identity

At any state choose a Lorentz-orthonormal basis. If a symmetric form \(A\)
vanishes on all null vectors \((1,\omega)\), comparing \(\omega\) and
\(-\omega\) gives \(A_{0i}=0\). Constancy of
\(A_{ij}\omega_i\omega_j=-A_{00}\) on the unit sphere gives
\(A_{ij}=-A_{00}\delta_{ij}\). Hence \(A=\lambda g\). Applied at every
state, \(g'=\lambda g\), so
\(g(a)=\exp(\int_0^a\lambda(s)\,ds)m\). Thus all-state degeneracy forces
fixed cones. This argument is algebraic and independent of the source.

The dual argument gives \(N=nq\) if the source vanishes on the actual null
covectors at every state. Choose
\(F'(a)=\exp(-\int_0^a n(s)\,ds)\), \(F(0)=0\). Then
\(\Box_gF(\phi)=(F''+nF')q(d\phi,d\phi)=0\).
On compact admissible field ranges this is a smooth invertible change of the
dependent variable. It does not change spacetime coordinates or remove cone
change. In particular, it does not turn (M.5) into an all-state null identity.

## Cylinder check — F01, diagnostic

For the supplied \(f_\epsilon=a\chi+\delta\epsilon^{3/2}h(y/\epsilon)\),
the concentrated \(f_\epsilon''\) has \(L^2(dy)\) size \(O(\delta)\),
while \(f_\epsilon'\) is uniformly bounded. Thus \(J_c\) is bounded above
and below on a common short interval. Direct differentiation of
\(\phi_1=f'/J_c\) gives
\(\phi_{11}=(f''-tc''(f)(f')^3)/J_c^3\); change of variable
\(dx^1=J_c\,dy\) proves the asserted uniform cylinder \(H^2\) bound.
On \(y=0\), \(p=0\) and
\(R_{LULU}=4c(a)c'(a)\delta\epsilon^{-1/2}\), whereas
\(R_{LALB}=0\) for transverse screens. This tests a full-curvature-flux
lemma, not endpoint LWP. There is no uncontrolled frequency summation in
this explicit one-parameter calculation.

## Review handoff

Changed: this note; proposed ledger M03 and M01/M02 review updates integrated
centrally. Proof: (M.1)--(M.5), elementary cone rigidity, and cylinder scaling.
Remaining gap: items 1--4 above. Tests: the original simple-wave and warped
curvature regressions were run; the audit's final command record is in
`00-review.md`. No source theorem is asserted beyond the passages actually
read. Next model task: retrieve the original counterexample statements and
prove or refute a solution-level transfer for (M.1).
