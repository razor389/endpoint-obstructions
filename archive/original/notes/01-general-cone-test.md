# General covariant cone-change test

2026-09-29. Primary-agent derivation; no independent reviewer.
M09: **identity**. M10: **conditional**, proposed proof for review.
This follows the construction audit and keeps \(N=0\). It does not assume
unit lapse, zero shift, or a changed coordinate representation of the unknown.

**Follow-up:** [01-proper-obstruction.md](01-proper-obstruction.md) supplies
a proposed stronger result: one rough datum excludes a locally bounded H2
limit of smooth solutions with mollified data (M11). Uniform localization
also gives arbitrarily small data if cones change arbitrarily close to zero
(M12). Its smooth comparison lemma proves the needed agreement for that
explicit approximation class. The fixed-state proof below and its original
scope are preserved; see the new review for the current remaining questions.

## Precise proposed proposition M10

Let \(I\subset\mathbb R\) be an open interval containing zero, and let
\(g(z)\), \(z\in I\), be a smooth Lorentzian metric family in the original
\(3+1\) coordinates. Assume every constant-\(t\) slice is spacelike, or
equivalently \(q^{00}(z)<0\), where \(q=g^{-1}\). Consider
\(\Box_{g(\phi)}\phi=0\).

For a fixed Euclidean unit spatial covector \(e\), let \(v(z,e)\) be the
larger root of
\[
 P(z,v):=q^{00}(z)v^2-2q^{0i}(z)e_i v
                         +q^{ij}(z)e_i e_j=0.       \tag{C.1}
\]
Suppose there is an admissible state \(a\in I\) with
\(\partial_zv(a,e)\ne0\). Then there is a compactly supported datum
\((F_*,G_*)\in H^2(\mathbb R^3)\times H^1(\mathbb R^3)\), with field
values in a compact subset of \(I\), for which the following three
properties cannot hold simultaneously:

1. A solution map is defined on a neighborhood of \((F_*,G_*)\) for a
   common positive time \(T\), taking values in
   \(C([0,T];H^2)\cap C^1([0,T];H^1)\).
2. The map is continuous at \((F_*,G_*)\) in that topology.
3. It satisfies local classical consistency (LC): on a smooth local
   solution's domain of dependence it agrees with that solution whenever
   the initial data agree on the base, throughout their common time interval.

There is no smallness assertion for this fixed-background datum. In
particular, this proposition alone does not obstruct a flow restricted to
arbitrarily small data near zero when its admissible values exclude \(a\).
Its proof uses collapsing simple waves, not global smooth approximants.

## 1. Exact simple waves for the full covariant operator (M09)

Suppress \(e\) in \(v\), and use the scalar \(s=e\cdot x\) only to
describe the planar ansatz \(\phi(t,x)=\psi(t,s)\). All norms and PDE
derivatives remain in the original coordinates. Put
\[
 \sigma(z)=\partial_z\log\sqrt{|\det g(z)|}.
\]
Direct expansion of the divergence-form operator gives
\[
 \Box_{g(\phi)}\phi
 =q^{ab}(\phi)\partial_{ab}\phi
  +\big(q'^{ab}(\phi)+\sigma(\phi)q^{ab}(\phi)\big)
                           \partial_a\phi\partial_b\phi.  \tag{C.2}
\]
Suppose \(\psi_t+v(\psi)\psi_s=0\). With
\(r=\psi_s\), \(h=\psi_{ss}\),
\[
 \psi_{ts}=-v h-v'r^2,\qquad
 \psi_{tt}=v^2h+2vv'r^2.
\]
Consequently (C.2) is exactly
\[
 P h+(P_vv'+P_z+\sigma P)r^2=0,                   \tag{C.3}
\]
because \(P(z,v(z))=0\). The derivative \(P_z\) here holds \(v\) fixed.
This is a cancellation in the complete covariant equation, including all
connection terms. It is generally false for the homogeneous reduced
operator. An actual-cone source \(N^{ab}=nq^{ab}\) also vanishes on this
ansatz, but no assertion for arbitrary sources is made.

## 2. A constant comparison cone with the right tangent plane

The future causal velocities with \(dt=1\) form a compact ellipsoid
\(K(z)\). To keep the lapse and shift explicit, write
\[
 h=(g_{ij}),\qquad \beta=-h^{-1}(g_{0i}),\qquad
 \nu^2=-g_{00}+g_{0i}(h^{-1})^{ij}g_{0j}>0.
\]
Then
\[
 K(z)=\beta(z)+A(z)\overline{B(0,1)},\qquad
 A=\nu h^{-1/2},\qquad
 v(z)=\max_{w\in K(z)} e\cdot w
       =e\cdot\beta+\nu\sqrt{e\cdot h^{-1}e}.       \tag{C.4}
\]
These are algebraic descriptions in the original coordinates. They are not
a normalization of the metric. The unique support point is
\[
 w(z)=\beta+\frac{\nu h^{-1}e}{\sqrt{e\cdot h^{-1}e}}.
\]
Choose a short closed one-sided interval \(I_a\subset I\) ending at \(a\),
so \(|v'|\ge m>0\) on \(I_a\) and \(v(z)\le v(a)=v_a\) there.
In particular \(v_a-v(z)\ge m|z-a|\).

There is a Euclidean ball of velocities \(\overline{B(b,R)}\), independent
of \(z\in I_a\), such that
\[
 K(z)\subset\overline{B(b,R)},\qquad e\cdot b+R=v_a.
 \tag{C.5}
\]
Here is the needed proof; bounding the speeds by an arbitrary larger ball
would lose the tangent plane and would not suffice.
For \(w=\beta+A u\), \(|u|\le1\), put
\(u_0=A^Te/|A^Te|\). Uniformly on \(I_a\),
\[
 |w-w(z)|^2\le\|A\|^2|u-u_0|^2
 \le \frac{2\|A\|^2}{|A^Te|}\,[v(z)-e\cdot w].
\]
The support point is Lipschitz in \(z\). Since
\(|z-a|^2\le (\operatorname{diam}I_a/m)[v_a-v(z)]\), this implies
\[
 |w-w(a)|^2\le C[v_a-e\cdot w],\qquad w\in K(z),\ z\in I_a.
\]
Choose \(2R\ge C\), and put \(b=w(a)-Re\). Then
\[
 |w-b|^2-R^2=|w-w(a)|^2-2R[v_a-e\cdot w]\le0,
\]
which proves (C.5). The constants may depend on \(g,a,e,I_a\), but not on
the smoothing parameter used below.

## 3. Smooth data converging strongly in the endpoint norm

Use \(b_\epsilon,h_\epsilon,B_\epsilon\) from (T.6), with
\(0<\alpha<1/2\). Choose a fixed \(\lambda>0\) sufficiently small that
\(v_a-\lambda h_\epsilon(y)\in v(I_a)\) for every \(y\ge0\), and set
\[
 f_\epsilon(y)=v^{-1}(v_a-\lambda h_\epsilon(y)),\qquad
 k_\epsilon=\lambda B_\epsilon\longrightarrow\infty.
 \tag{C.6}
\]
The inverse is taken on the selected interval, even if \(v'<0\). On the
core \(0\le y\le\epsilon\),
\[
 v(f_\epsilon)=v_a-k_\epsilon y,\qquad
 f_\epsilon'=-\frac{k_\epsilon}{v'(f_\epsilon)}.     \tag{C.7}
\]
Let \(\Omega=B(Re,R)\). Its section at \(s=y\) has Euclidean area
\(\pi(2Ry-y^2)\), for \(0<y<2R\). Prescribe
\[
 (\phi_0,\phi_1)=(f_\epsilon(s),-v(f_\epsilon(s))f_\epsilon'(s))
       \quad\hbox{on }\Omega.                     \tag{C.8}
\]
The weighted bounds (T.10)--(T.11) control this pair in \(H^2\times H^1\)
uniformly in \(\epsilon\). For example, differentiating
\(v(f)=v_a-\lambda h\) gives
\[
 f'=-\frac{\lambda b}{v'(f)},\qquad
 f''=-\frac{\lambda b'}{v'(f)}
            -\frac{v''(f)\lambda^2b^2}{v'(f)^3}.
 \tag{C.9}
\]
All coefficient bounds here are on the fixed interval \(I_a\).

Boundedness alone would be insufficient for the continuity contradiction.
In fact these data converge strongly. Define
\(b_0(y)=\chi(y)[\log(K/y)]^\alpha\) for \(y>0\) on the cutoff
support, and \(h_0(y)=\int_0^y b_0\). For \(y\ge2\epsilon\),
\(b_\epsilon=b_0\). On the remaining interval,
\[
 \int_0^{2R}y|b_\epsilon-b_0|^pdy\longrightarrow0
       \quad(p=2,4),\qquad
 \int_0^{2R}y|b_\epsilon'-b_0'|^2dy\longrightarrow0. \tag{C.10}
\]
The first limits follow from the integrable logarithmic powers. For the
last one, the derivative tail is at most
\(C[\log(K/\epsilon)]^{2\alpha-1}\), and the regularized transition
cost is at most \(C[\log(K/\epsilon)]^{2\alpha-2}\); both tend to zero.
Also \(\|h_\epsilon-h_0\|_\infty\to0\). Equations (C.9)--(C.10)
give strong convergence of \(f_\epsilon\) in \(H^2(\Omega)\) and of
\(-v(f_\epsilon)f_\epsilon'\) in \(H^1(\Omega)\).

Choose one compactly supported simultaneous smooth/Sobolev extension
operator \(E\) for this fixed ball (L03). Let \(\chi_0\in C_c^\infty\)
equal one near \(\overline\Omega\), with \(0\le\chi_0\le1\), and set
\[
 F_\epsilon=a\chi_0+E(f_\epsilon-a),\qquad
 G_\epsilon=E(-v(f_\epsilon)f_\epsilon').            \tag{C.11}
\]
These are smooth, have uniformly bounded compact support, and converge
strongly in \(H^2\times H^1\) to \((F_*,G_*)\). Decreasing the fixed
\(\lambda\) if necessary makes \(E(f_\epsilon-a)\) uniformly small in
\(H^2\) and hence in \(L^\infty\). Since the segment joining zero and
\(a\) is a compact subset of \(I\), every \(F_\epsilon\) and \(F_*\)
then has values in one compact subset of \(I\). This explicitly verifies
admissibility outside the ball as well as inside it.

## 4. Exact local solutions and causal localization

Define
\[
 X(t,y)=y+v(f_\epsilon(y))t,\qquad
 J=X_y=1-\lambda t b_\epsilon(y)\ge1-k_\epsilon t>0.
\]
It maps \([0,\infty)\) onto \([v_at,\infty)\). Let
\(\Phi_\epsilon(t,x)=f_\epsilon(y(t,e\cdot x))\). By (C.3), it solves
the full covariant equation on
\[
 D=\{0\le t<\min(1,k_\epsilon^{-1}),\quad
              |x-Re-bt|<R(1-t)\}.                  \tag{C.12}
\]
The left supporting plane of each slice is \(e\cdot x=v_at\), as required.
For every causal curve of this exact solution, (C.5) gives
\(|\dot x-b|\le R\). The triangle inequality then puts its entire
backward causal past in (C.12) back to \(\Omega\). Compact subsets admit
slightly faster comparison cones with strictly spacelike boundaries, as
in the construction audit. No exterior bound for an unrelated solution
metric is assumed in this inclusion.

The longitudinal map \(X\) need not itself describe the whole spatial
trajectory of a null generator when the metric has shift or mixed spatial
coefficients. Actual null generators have velocity \(w(f(y))\). Their
map from labels \((y,z^\perp)\) is
\[
 x(t)=\big(y+v(f(y))t\big)e+z^\perp
                     +t\big(w(f(y))-v(f(y))e\big).
\]
Its full three-dimensional Jacobian is still \(J\). Thus the shear in
transverse labels has not been mistaken for a change of the characteristic
speed or ignored in a cone normalization.
More explicitly, \(u=-y\) is optical and has
\[
 \mu=\frac{J}{-q^{00}(f)v(f)+q^{0i}(f)e_i}>0.
\]
The denominator is the positive time component of \(q\xi\); it is bounded
away from zero on \(I_a\). The normalized null generator is
\(L=q\xi/(-q^{00}v+q^{0i}e_i)\), with spatial part \(w(f)\).
This also identifies the vanishing determinant with inverse-foliation
collapse in the general metric.

## 5. A lower bound that does not require a curved speed function

Put \(\delta=1-k_\epsilon t\). For
\(\epsilon/2\le y\le\epsilon\),
\[
 s=v_at+\delta y,\qquad ds=\delta\,dy,\qquad
 \Phi_{ss}=\frac{f''}{\delta^2},\qquad
 \Phi_{ts}=-\frac{(v(f)f')'}{\delta^2}.
\]
If \(v\) is affine, \(f''\) vanishes on this core. A lower bound on the
spatial Hessian alone would then fail. Retaining the velocity norm fixes
this issue:
\[
 \Phi_{ts}+v(f)\Phi_{ss}
       =-\frac{k_\epsilon^2}{v'(f)\delta^2},\qquad
 |\Phi_{ts}|^2+|\Phi_{ss}|^2
       \ge c\frac{k_\epsilon^4}{\delta^4}.          \tag{C.13}
\]
The last constant uses bounded \(v,v'\) and nonvanishing \(v'\) on \(I_a\).
The Euclidean transverse area in (C.12) at this \(s\) is
\[
 A_t(X)=\pi\big(2R(1-t)\delta y-\delta^2y^2\big).
 \tag{C.14}
\]
For \(t\le1/2\) and sufficiently small \(\epsilon\), it is bounded
below by \(c_R\delta y\). Integrating (C.13) with this area and
\(ds=\delta dy\) proves
\[
 \|\Phi(t)\|_{H^2(D_t)}+\|\Phi_t(t)\|_{H^1(D_t)}
       \ge c\frac{k_\epsilon^2\epsilon}{\delta}.
 \tag{C.15}
\]
The directional derivatives \(\partial_s=e\cdot\nabla\) are bounded by
the original-coordinate Sobolev norms because \(|e|=1\). Choose
\[
 t_\epsilon=\frac{1-\epsilon}{k_\epsilon}\longrightarrow0,
 \qquad \delta=\epsilon.
\]
The right side of (C.15) tends to infinity, while the global initial data
converge strongly by (C.11).

If a common-time continuous flow satisfying LC existed near \((F_*,G_*)\),
its solutions for these smooth data would equal \(\Phi_\epsilon\) in
\(D\) up to \(t_\epsilon<T\), regardless of earlier classical failure
elsewhere. Their full endpoint norms would therefore be unbounded, contrary
to continuity at \((F_*,G_*)\). This proves the stated **conditional**
implication. A claim about a weaker solution concept must separately prove
LC; no arbitrary rough uniqueness or weak product passage was used.

## 6. Consequence for the coefficient-family question

The roots in (C.1) are simple, and implicit differentiation gives
\[
 v'(a,e)=-\frac{q'^{ab}(a)\xi_a\xi_b}
                    {2(q^{00}(a)v(a,e)-q^{0i}(a)e_i)},
 \qquad \xi=(-v(a,e),e).                            \tag{C.16}
\]
As \(e\) varies, these covectors and their multiples cover one sheet of
the null cone; changing the sign covers the other. Thus \(v'(a,e)=0\)
for every \(e\) exactly when \(q'(a)\) vanishes on all null covectors.
The algebraic cone-rigidity lemma M01 then gives \(q'(a)=\rho(a)q(a)\),
equivalently \(g'(a)=-\rho(a)g(a)\).

Consequently, if M10 is confirmed and LC is part of the intended endpoint
theory at **every** admissible compactly supported datum, its necessary
coefficient condition is conformality throughout \(I\). Integrating the
scalar proportionality gives a positive scalar multiple of one fixed
metric on the connected interval. This is a proposed classification
obstruction with its solution-class hypothesis displayed, not an already
reviewed theorem excluding all conceivable weak theories.

Families conformal on the actually sampled field interval but nonconformal
elsewhere are not genuinely cone-changing examples in that interval.
Restrictions on the data, a theorem only near zero whose field range misses
\(a\), and sources outside the stated covariant class require separate
arguments. No claim of a noncollapse counterexample follows here.

## Review handoff

- **Files/claims:** this note, M09--M10; companion audit M07--M08;
  regression file `checks/construction_review.py`.
- **Derivatives/frequencies:** full \(H^2\times H^1\) integrals with the
  actual section area; no frequency decomposition or hidden summation loss.
  The combined bound (C.13) is essential for affine characteristic speeds.
- **Boundary/approximation:** comparison boundaries are strictly spacelike
  on compact subsets; smooth energy has outgoing flux. All constants are
  fixed before \(\epsilon\to0\). LC is an explicit hypothesis; its proper
  approximation justification fixes each smooth profile before taking an
  approximation limit, as in the companion audit.
- **Sources:** (C.1)--(C.16) are local derivations, not attributed to Speck
  or Lindblad. The extension uses Lu--Yao Theorem 26(ii), with exact version
  and reading scope in the companion audit and source manifest.
- **Verification:** see `build/CONSTRUCTION_REVIEW_REPORT.md`. Symbolic
  checks of cancellation, support-ball algebra and cap derivatives are
  finite regressions, not a proof of the full proposition.
- **Remaining gap:** independent mathematical review of the enclosing cone,
  strong convergence, and LC interface before using the proposed general
  consequence to retire M02. A stronger obstruction arbitrarily near zero
  for every family changing cones arbitrarily near zero would additionally
  require uniform choices as \(a\to0\); that is not asserted here.
