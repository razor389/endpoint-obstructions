# Paper III, geometric variant — null surfaces at the ordinary endpoint

Research derivation, 28 December 2026. This continues
[the first geometric calculation](paper-III-geometry.md) separately
from [Paper III](../paper-III.tex). No lower-regularity question
is considered. The estimates below concern the actual metric of
a smooth solution. They use an assumed bound on the ordinary
state norm. They do not use the modified energy theorem of
Paper III to obtain that bound. Sections 12–15 subsequently
derive a candidate independent bootstrap for the state and
variation. The [shorter research draft](../paper-III-geometric-variant.tex)
extracts that argument, with its own numbering. See Section 16
below for the author self-check. Sections 1–6, 8–9 and 11 also
study the geometry of the unsmoothed solution. The latter
results are separate from the proposed bootstrap. Section 7
records a different, hybrid calculation.

## 1. The implication to test

Let \(p=d\phi,\ h_{ab}=\partial_a p_b\), with \(x^0=t\). The
Hessian is the coordinate Hessian. On a slab \([0,t_*]\),
\(0<t_*\le1\), suppose
\[
 q^{ab}(p)h_{ab}=0,\qquad
 \sup_t\|p(t)\|_{H^{7/4}(\mathbb R^2)}\le\varepsilon.
 \tag{1}
\]
Use smooth Sobolev solutions for now. The state can be a perturbation
of a constant gradient after affine subtraction. Assume \(q\)
smooth symmetric of signature \((-++)\) with \(q^{00}<0\) and
\(dq(p)[k](k,k)=0\) for every \(q(p)\)-null covector throughout
a fixed open neighborhood of the small state ball. Divide by
\(-q^{00}\), keeping the name \(q\). This preserves the equation,
cone and identity. Use \(g=q^{-1}\) after this normalization.
Constants are uniform on compact state charts with uniform
hyperbolicity, smooth bounds and range margins. All uses of
smallness below are independent of higher smooth norms.
The potential orders corresponding to (1) are
\(H^{11/4}\times H^{7/4}\) with the Fourier weights
\(\langle\xi\rangle^{11/4},\langle\xi\rangle^{7/4}\).

**Ray estimate.** On every full-metric null ray, for either branch,
one has on every interval \(I\) of length \(\ell\le1\)
\[
 \boxed{\ \|Tp\|_{L^2(I)}+\|Lp\|_{L^2(I)}
                    \le C\varepsilon \ell^{1/4}.\ }            \tag{2}
\]
The norm is in the original time along the ray. In particular
the absolute integral asked for in (G12) is bounded by
\(C\varepsilon^2\ell^{1/2}\). In fact for a sufficiently small
adapted null sheet through the ray, the same bound in (2)
holds with a supremum over a fixed interior arc **inside**
the time norm. A single full-space bound on \(p(t)\) at
individual times would not give a trace of its derivative on
a ray. The equation enters twice, in constructing the sheet
and in its characteristic energy inequality.

### Recheck of the geometric identities

Write \(b^j=q^{0j},\ H^{jl}=q^{jl}+b^j b^l\), positive definite.
For sign \(i=\pm1\), spatial unit covector \(n=(\cos\theta,\sin\theta)\),
\(e=n^\perp=\partial_\theta n\), set
\[
 \gamma=b\cdot n+i\sqrt{H[n,n]},\quad k=(\gamma,n),\quad
 s_0=(q^\sharp k)^0,\quad L=(1,V)=q^\sharp k/s_0,\quad T=(0,e).
\]
The ray equations for \(\omega(p,\xi)=|\xi|\gamma(p,n)\),
\(\xi=r n,\ r>0\), are \(x'=V=-\omega_\xi,\ \xi'=\omega_x\).
The latter partial derivative holds \(\xi\) fixed. The shift
is unrestricted and \(s_0=-i\sqrt{H[n,n]}\) is separated from
zero even when \(\gamma=0\). If \(w(A)=dq[w](k,k)\), the identity
gives \(A=a L+d T\). Set \(m=g(T,T)>0\) and take the other
null vector \(U\perp_g T,\ g(L,U)=-2\). Then \(h(T,T)=mh(L,U)\)
by (1). With \(P(t)=p(t,x(t))\) the ray equations become
\[
 (\log r)'=-h((0,n),A)/(2s_0),\qquad
 \theta'=-h(T,A)/(2s_0)=C_c P'_c,\qquad
 C_c=-\frac{aT^c+dmU^c}{2s_0}.                              \tag{3}
\]
These use the actual state and Hessian, with no smoothing.

In a family labeled by \(y\), \(\xi\cdot x_y\) is conserved by
homogeneity. If initially zero, write \(x_y=j e\), and set
\[
 B=\theta_y-C_c P_{c,y},\quad
 D_c=\partial_{p_c}+C_c\partial_\theta,\quad
 F_{cd}=D_c C_d-D_d C_c,\quad
 \beta=e\cdot V_\theta=1/(s_0m).
\]
For the last equality differentiate \(q(k,k)=0\) twice in
\(\theta\), using \(q(k_\theta,k_\theta)=1/m\).
Differentiating \(x'=V\), then (3), gives
\[
 \begin{split}
 j'&=\beta B+\lambda j,\qquad \lambda=(e\cdot D_c V)Tp_c,\\
 B'&=\mu B+\mathcal K j,\qquad
 \mu=(\partial_\theta C_d)Lp_d,\quad
 \mathcal K=F_{cd}(Tp_c)(Lp_d).
 \end{split}                                                 \tag{4}
\]
Indeed the terms containing \(P_{ty}\) cancel in \(B'\).
The remaining state derivatives of \(C\) occur antisymmetrically
after substituting \(P_y=jTp\) and \(\theta_y=B+C P_y\).
In particular \(|\lambda|+|\mu|\lesssim |Tp|+|Lp|\) and
\(|\mathcal K|\lesssim |Tp|\,|Lp|\). This is the place where
the removal of third derivatives is decisive.

## 2. Bootstrap the surfaces and traces together

For \(0\le t\le t_*\) let \(M(t)\) be the supremum over **all**
initial points, angles and branches of
\[
 \left(\int_0^t (|Lp|^2+|Tp|^2)(s,x(s))\,ds\right)^{1/2}.
\]
Smoothness and bounded speed give each ray through the full
slab. Indeed the angular and logarithmic radial equations are
bounded by a constant depending on the smooth solution.
Boundedness of \(h\) also gives continuity of \(M^2\), independently
of compactness of the parameter set. Start with \(M(t)\le\eta\)
for a sufficiently small fixed \(\eta\). No estimate of the
lifespan in smooth norms is being used.

At any prescribed initial ray take a transverse arc \(|y|\le4\)
through that point, parameterized by arclength. Solve on the
initial slice
\[
 x_y=e(\theta),\qquad
 \theta_y=C_c(p,\theta)\partial_y p_c,\qquad
 (x,\theta)|_{y=0}=(x_0,\theta_0).
 \tag{5}
\]
The ordinary differential equation is smooth with bounded
right side for each smooth datum. Its angle stays within
\(C\varepsilon\) of the central angle. To see this use the
spatial inequality
\[
 \|p(t)\|_\infty+[p(t)]_{C^{3/4}}\le C\varepsilon .
 \tag{6}
\]
For the seminorm sum
\(\varepsilon D^{-3/4}\min(1,D|x-x'|)\) over dyadic spatial
frequencies \(D\ge1\). On any arclength arc the same estimate
holds in its parameter. For smooth paths and \(\sigma=3/4\)
\[
 \left|\int_a^b f\,dg-f(a)(g(b)-g(a))\right|
 \lesssim [f]_{C^\sigma}[g]_{C^\sigma}|b-a|^{2\sigma}.
 \tag{7}
\]
Bisect left sums repeatedly, with ratio \(2^{1-2\sigma}<1\).
Apply this to (5) and absorb \(C\varepsilon[\theta]_{C^\sigma}\)
on the fixed interval. This use of Young integration is uniform
even when the ordinary derivative of the angle is large.

Evolve each ray separately. In (4) initially \(j=1,\ B=0\).
The time integrals of \(|\lambda|+|\mu|\) are \(O(\eta)\)
and that of \(|\mathcal K|\) is \(O(\eta^2)\) by the bootstrap.
Integrating first the second equation with an integrating factor
and then the first gives
\[
 \sup |B|\lesssim\eta^2\sup |j|,\qquad
 \sup |j-1|\lesssim\eta\sup|j|+\sup|B|.
\]
Thus \(j=1+O(\eta)\), \(B=O(\eta^2)\) uniformly. By (3) the
angle changes by \(O(\eta)\) in time. In particular the sheet
is embedded. Projection onto \(e_0=e(\theta_0)\) has derivative
\(j e\cdot e_0\) close to one on every time slice. Writing
\(z=e_0\cdot(x-x_c(t))\), with \(x_c\) the central ray, it is a
graph in direction \(n_0=n(\theta_0)\) over at least \(|z|<3\).
Its spacetime conormal is \(k/(n\cdot n_0)\) for this graph
orientation, since it annihilates \(L,T\). Graph measure
\(dt\,dz\) is uniformly comparable to \(dt\,dy\).

On this same sheet \(\theta_y=B+C\partial_y p\). Apply (6)–(7)
again, now with \(x_y\) bounded by two, to get
\[
 [\theta(t,\cdot)]_{C_y^{3/4}}+
 [V(t,\cdot)]_{C_y^{3/4}}\lesssim\varepsilon+\eta^2 .          \tag{8}
\]
The norms are on the arc. No derivative of \(B\) is used.
The bootstrap over all initial rays allowed us to build this
sheet about any one of them without an assumption on a
foliation by parallel initial planes.


## 3. Dyadic characteristic energy on the actual sheet

For spatial \(D\ge2\) dyadic let \(p_D\) be a smooth radial
Littlewood–Paley difference, \(p^D\) the corresponding low pass
to \(D\), and put
\[
 z=D^{-|\alpha|}\partial_x^\alpha p_D,\qquad 0\le|\alpha|\le2 .
\]
Use the symmetric hyperbolic completion with right side
\(B^l(p)\partial_l p\). On a test state \((v,\alpha')\) its
frozen formula is
\[
 (2b^l\partial_l v+q^{lj}\partial_l\alpha'_j,\quad
 \partial_j v+b^l(\partial_l\alpha'_j-\partial_j\alpha'_l)).
\]
The extra term vanishes on spatial gradients. With
\(w=v-b\cdot\alpha'\), the principal part in
\(\partial_t-b\cdot\nabla\) is
\((H^{lj}\partial_l\alpha'_j,\nabla w)\). Hence
\(A_0[(v,\alpha')]=w^2+H[\alpha',\alpha']\) is a positive
symmetrizer. In the \(n\) direction the matrix \(B(n)\)
has eigenvalues
\(b\cdot n,\ b\cdot n\pm\sqrt{H[n,n]}\). For the chosen
extreme eigenvalue \(\gamma\) its eigenspace is spanned by \(k\).

We need only
\[
 \|z\|_2\lesssim\varepsilon D^{-7/4},\qquad
 \|\partial_t z-B^l(p^D)\partial_l z\|_2
                    \lesssim\varepsilon^2 D^{-3/2}.
 \tag{9}
\]
To verify the second estimate write the multiplier defining
\(z\) as \(\Delta_D\). The residual is
\([\Delta_D,B^l(p^D)]\partial_l p+
 \Delta_D((B^l(p)-B^l(p^D))\partial_l p)\).
The spatial and time gradients of \(p^D\) cost at most
\(C\varepsilon D^{1/4}\) in supremum by (6) in bands and
\(\|p_t\|_{H^{3/4}}\lesssim\varepsilon\). For this last bound
use the equation, composition in \(H^{7/4}\) and its multiplier
property on \(H^{3/4}\). The latter follows by interpolation
between the algebra property and multiplication on \(L^2\).
The composition bound follows for example by telescoping over
low passes. A band increment at \(K\) has \(L^2\) norm
\(O(\varepsilon K^{-7/4})\) and three spatial derivatives
bounded in \(L^2\) by \(C\varepsilon K^{3-7/4}\) by the product
rule. For the full \(H^{7/4}\) norm use the actual band sizes
\(\|\widetilde p_K\|_2\) in place of \(\varepsilon K^{-7/4}\),
where the tilde allows a fixed band enlargement. Sum against
\(\min(1,(K/J)^3)\) at output \(J\), by sequence convolution
after putting the weight \(J^{7/4}\) on the output. Constants
in the coefficient are separated.

The coefficient difference in the residual has \(L^\infty\)
and \(L^2\) bounds \(C\varepsilon D^{-3/4}\) and
\(C\varepsilon D^{-7/4}\). On input frequencies \(K\ge cD\)
use the first bound and \(\|\partial p_{\ge cD}\|_2\lesssim
\varepsilon D^{-3/4}\) for spatial derivatives. Below \(cD\)
use the second and \(\|\nabla p_{<cD}\|_\infty\lesssim
\varepsilon D^{1/4}\). For the commutator, on \(K\ge cD\)
the kernel first moment \(O(D^{-1})\) times the Lipschitz
bound \(C\varepsilon D^{1/4}\) suffices. Below \(cD\), with
\(c\) sufficiently small, \(\Delta_D\) on the input vanishes
and the coefficient must have frequency at least \(c'D\).
Use its \(L^2\) tail \(C\varepsilon D^{-7/4}\) and the preceding
low input supremum. This proves (9) including all large inputs
returning to the band. All estimates on the normalized
differentiated cutoffs use the same kernel bounds.

Use the current
\[
 J^0=z^t A_0(p^D)z,\qquad
 J^l=-z^t (A_0B^l)(p^D)z .
\]
By symmetry of the matrices and (9),
\[
 \int_I\|\partial_a J^a\|_{L^1_x}\,dt
       \lesssim\varepsilon^3\ell D^{-7/2+1/4}.
 \tag{10}
\]
The important point is to use smoothed coefficients in the
current but the full characteristic graph as boundary.
If the current were evaluated with \(p\), then \(i k_a J^a\)
where \(i\in\{+1,-1\}\) is the real branch sign, would be
nonnegative and comparable to
\[
 |v+V\cdot\alpha'|^2+|e\cdot\alpha'|^2,\qquad
 z=(v,\alpha').
\]
Indeed \(i A_0(\gamma-B(n))\) has a uniform gap off \(k\),
and these two functionals have common kernel exactly
\(\mathbb R k\). The use of \(p^D\) in place of \(p\) costs
at most \(C\varepsilon D^{-3/4}|z|^2\) pointwise. For each
fixed time,
\[
 \int_{\rm graph}|z|^2\,dz_{\rm graph}\lesssim D\|z\|_2^2.
\]
Here the integration variable denotes the projected graph
coordinate. At each fixed projected coordinate use the full
one-dimensional supremum in the other spatial coordinate
by band limitation and Cauchy–Schwarz, then integrate. Thus
the total mismatch costs at most the right side of (10).
Using the entire time-one high derivative norm of the true
metric instead would have no uniform justification.

Integrate the current to one side of the graph with a
nonnegative cutoff in the projected variable \(z_{\rm graph}\)
equal to one on \([-2,2]\), supported in \((-3,3)\).
Its spacetime derivatives are bounded since \(x_c'\) is bounded.
One can truncate also at large normal distance and pass to
the limit by spatial integrability. The endpoint integrals
and cutoff terms cost \(C\varepsilon^2 D^{-7/2}\).
The sign of the boundary is immaterial after taking the absolute
value of the current integral, since the true signed flux is
nonnegative. Restricting to \(|y|\le 1\) gives
\[
 \int_I\!\!\int_{-1}^1
  \big(|v+V\cdot\alpha'|^2+|e\cdot\alpha'|^2\big)\,dy\,dt
  \lesssim \varepsilon^2D^{-7/2}
                    (1+\varepsilon\ell D^{1/4}).
 \tag{11}
\]
All fields in this integral are restricted to the sheet.
Neither the sheet nor its curvature has been frequency truncated.

## 4. From the sheet to its generators

Write \(G_y z=(v+V\cdot\alpha',e\cdot\alpha')\) on the sheet,
suppressing time. At a label \(y_0\) with \(|y_0|\le1/2\)
fix the row \(G_{y_0}\) and apply the rescaled one-dimensional
Sobolev inequality on \(|y-y_0|\le c/D\) to
\(G_{y_0}D^{-1}\partial_l p_D(t,x(t,y))\) for \(l=1,2\).
Its derivative in \(y\) uses \(x_y=j e\) and **no** derivative
of the frozen row. Thus the square of the value at \(y_0\)
is bounded by \(C D\) times the local integral of the sum of
squares of \(G_{y_0} D^{-|\alpha|}\partial^\alpha p_D\)
for \(1\le|\alpha|\le2\).
Replace the frozen row inside this integral by \(G_y\). By
(8) the error on each normalized input before squaring is
\[
 C(\varepsilon+\eta^2)D^{-3/4}\,
       \varepsilon D^{-3/4}.
\]
Here one must retain the length \(O(D^{-1})\) in integrating
the squared error. For the main term enlarge to the fixed
arc in (11). The resulting bound is independent of \(y_0\)
at each time, so the supremum in \(y_0\) precedes integration
in time.

Since \(\partial_l p_0=\partial_t p_l\) and
\(\partial_l p_j=\partial_j p_l\), multiplying back by \(D\)
gives
\[
 \begin{split}
 &\|Lp_{l,D}\|_{L^2_I L^\infty_{|y|\le1/2}}+
   \|Tp_{l,D}\|_{L^2_I L^\infty_{|y|\le1/2}}\\
 &\quad\lesssim
 \varepsilon D^{-1/4}(1+\varepsilon\ell D^{1/4})^{1/2}
 + C\varepsilon(\varepsilon+\eta^2)\ell^{1/2}D^{-1/2}.
 \end{split}                                                 \tag{12}
\]
The worst power in this upper bound is \(-1/8\). This summable
margin pays for smoothing the metric in the current. Dropping
the good projection and using just a spatial slice bound on
the ray would instead cost \(\varepsilon D^{1/4}\).

Sum (12) for \(D>\ell^{-1}\). This costs at most
\(C\varepsilon\ell^{1/4}\), as the term with the extra
\(D^{1/8}\) also has \(\ell^{1/2}\). Below that scale use
\(C\varepsilon\ell^{1/2} D^{1/4}\) from the spatial Bernstein
bound and the kinematic equation, including the bottom ball.
This proves (2) for both spatial components of \(p\).

For the remaining component use the **unprojected** equation
after summation. Indeed
\[
 Tp_0=e^l Lp_l-V^l Tp_l,\qquad
 Lp_0=(2b+V)^l Lp_l+
       \big(H-(b+V)\otimes(b+V)\big)^{lj}\partial_l p_j .
\]
The matrix in parentheses kills \(n\), since
\(V=-b-i Hn/\sqrt{H[n,n]}\), and is symmetric. The last term
therefore uses only \(Tp_j\). This proves (2) in full.

In particular \(M(t)\le C\varepsilon\) whenever \(M(t)\le\eta\).
Choose \(\eta\) first for the geometric margins, then
\(\varepsilon\) small enough that \(C\varepsilon<\eta/2\).
Continuity closes the bootstrap. No step invoked an existing
rough solution, the variation estimate, or regularity of the
unadapted plane congruences. The proof also works for an
arbitrary central ray begun at an intermediate time, by solving
the smooth ray equations back to the initial slice.


## 5. Consequences for the genuine null geometry

### Ray quantities and vertex cones

On the five-dimensional space of symmetric \(q\)-trace-free
Hessians, the common kernel of \(h\mapsto(h(L,\cdot),h(T,\cdot))\)
is the line spanned by \(k\otimes k\). In the frame \(L,T,U\)
the only remaining entry is \(h(U,U)\). Thus any bounded smooth
linear functional of \(h\) killing that line has the same
\(L^2(I)\) bound as (2), with its own constant. This includes
\((\log r)'\) by (3) and the linearized drift in (G10).
By Cauchy–Schwarz the absolute time integral is
\(O(\varepsilon\ell^{3/4})\). This recovers (G7) and strengthens
(G8) without any angular phase denominator.

If the data of (4) are \(j_0,B_0\) at time \(t_0\), then for
\(t-t_0=\ell\ge0\),
\[
 \begin{split}
 \sup |j|&\lesssim |j_0|+\ell |B_0|,\\
 \sup |B-B_0|&\lesssim
 \varepsilon\ell^{3/4}|B_0|+\varepsilon^2\ell^{1/2}|j_0|,\\
 |j(t)-j_0-\ell\beta(t_0) B_0|
       &\lesssim\varepsilon\ell^{3/4}(|j_0|+\ell |B_0|).
 \end{split}                                                  \tag{13}
\]
Indeed integrate first with diagonal integrating factors. The
two diagonal \(L^1\) bounds are \(O(\varepsilon\ell^{3/4})\)
and \(\|\mathcal K\|_1\lesssim\varepsilon^2\ell^{1/2}\).
Absorb \(C\varepsilon^2\ell^{3/2}\sup|j|\), and use
\(\operatorname{osc}\beta\lesssim\varepsilon\ell^{3/4}\)
by (2)–(3). The bounds also hold backwards with signed time
in the leading term and absolute time in bounds.

From a vertex vary the initial angle \(\alpha\) with the point
fixed. Then \(j_0=0,\ B_0=1\). The wavefront map \(X(t,\alpha)\)
satisfies
\[
 X(t,\alpha)=X_0+\ell V(p_0,\alpha)+
                    O_{C^1_\alpha}(\varepsilon \ell^{7/4}).    \tag{14}
\]
For the derivative use \(X_\alpha=j e\) and (13). For the
value integrate \(X'=V\). Here \(p_0\) is the state at the
vertex. The constant-state velocity indicatrix is
\(-b-i Hn/\sqrt{H[n,n]}\), a uniformly bi-Lipschitz image of
the circle since it is the composition of the direction map
of \(H^{1/2}\) and an invertible affine map. The error in
(14) has angular Lipschitz constant \(O(\varepsilon\ell^{7/4})\).
Consequently each positive-time section is embedded with chord
distances comparable to \(\ell|n(\alpha)-n(\alpha')|\).
There is no collapse of the differential or crossing for this
vertex family. This statement is about this wavefront. It does
not require a theorem identifying a causal boundary in a rough
Lorentzian geometry. The other sign gives the same geometric
family after reversal of the initial conormal.

### Initial optical data for a whole family

Work in a fixed bounded chart in \(x\) with center \(x_*\)
and central Euclidean direction \(n_*=n(\alpha)\). Radii in
the construction may be any fixed sufficiently large constants,
chosen before smallness. Start on the initial slice on the line
\(x(a,0)=x_*+a n_*\). Choose \(\theta(0,0)=\alpha\) and
\(\theta_a=C_c\partial_a p_c\) on the line. From each of
its points solve (5) in \(y\). On a fixed square of labels
\((a,y)\) the solution is smooth and
\(|\theta-\alpha|\lesssim\varepsilon\) by (6)–(7).
All statements in this paragraph are at initial time.

The missing derivative is across the curves. Set
\[
 x_a=R n+S e,\qquad Q=\theta_a-C_c\partial_a p_c .
\]
Here \(\partial_a p\) differentiates the pullback. Differentiation
of (5) as for (4) gives
\[
 R_y=-Q-C_c(Np_c) R,\quad S_y=-\theta_y R,\quad
 Q_y=(\partial_\theta C_c)Tp_c\,Q+F_{cd}(Np_c)(Tp_d)R,
 \qquad N=(0,n).
 \tag{15}
\]
For example \(x_{ay}=-n\theta_a\) gives
\(R_y=-\theta_a+\theta_y S\), and the terms in \(S\) cancel
in the curvature by antisymmetry. Initially on the line
\(Q=0,\ R=1+O(\varepsilon),\ S=O(\varepsilon)\).

Here a spatial trace is available. Each curve is a uniformly
Lipschitz graph over \(e_*=n_*^\perp\), with bounded change from
arclength. Along it
\[
 \|\nabla p(0,x(a,\cdot))\|_{L^2_y}
 \lesssim\sum_{D\ge1}D^{1/2}\|\nabla p_D(0)\|_2
 \lesssim\varepsilon\sum_{D\ge1}D^{-1/4}.
 \tag{16}
\]
This uses the same one-coordinate Bernstein bound as for the
mismatch in (11). Thus (15) gives
\(Q=O(\varepsilon^2),\ R=1+O(\varepsilon),\
 S=O(\varepsilon)\), by the integral equations.
The position differential is close to the fixed orthonormal
columns \(n_*,e_*\). In particular the initial label map is
injective by integrating on segments in the convex square.
The inverse label \(u(0,x)=a\) has gradient \(n/R\).
At a fixed spatial point of this chart one has the row estimate
\[
 \left|\nabla_x\theta-C_c\nabla_x p_c\right|
                       \lesssim\varepsilon^2                 \tag{17}
\]
at the initial time, by its values \(0,Q\) in the two label
directions. Assigning the same angle on the initial line
without transporting it would start (15) with an uncontrolled
\(Q\).

### Evolution and ordering of the sheets

Launch the rays with initial covectors \(n/R\) from these
data. With the notation \(X(t,a,y)\) for position,
\(X_y=j e\) with \(j=1+O(\varepsilon)\), by (13).
Homogeneity and (3) give
\[
 \xi\cdot X_a=1,\qquad
 \xi\cdot X_y=0,\qquad r=1+O(\varepsilon),\qquad
 |\theta-\alpha|\lesssim\varepsilon.                          \tag{18}
\]
This proves local invertibility without estimating the
potentially large shear \(e\cdot X_a\).

For a common chart put \(x_c=x_*+t V(0,\alpha)\),
\(z=e_*\cdot(X-x_c)\). Uniformly on bounded label squares
\[
 X=x_c+a n_*+y e_*+O(\varepsilon),\qquad z_y=1+O(\varepsilon).
\]
For labels in \([-A,A]^2\) take \(|z|<A-1\) and invert
\(y\mapsto z\) at each \(a\). At fixed \(z\),
\[
 \partial_a\big(n_*\cdot(X-x_c)\big)\big|_z
                 =1/(r\,n\cdot n_*)=1+O(\varepsilon).
\]
Thus the images are ordered, cover the interior square of
radius \(A-2\) in these coordinates, and the inverse label
\(u(t,x)=a\) is single valued there. Equations (18) imply
\(\nabla u=\xi\), and \(u_t=-\xi\cdot V=\omega(p,\xi)\)
by Euler homogeneity. This is a uniform smooth eikonal chart for
each smooth solution, with bounds on its first derivatives
independent of all higher smooth norms. By taking \(A\)
larger than the desired box radius plus the speed bound and
a fixed margin, one obtains charts on a common fixed spacetime
box for all initial angles and both branches. The proof uses
the nonlinear null identity for the actual symbol throughout.


## 6. Angular parametrization and compactness

Denote the Eulerian direction of the initial chart with parameter
\(\alpha\) by \(\Theta_0(x,\alpha)\), using a lift near \(\alpha\).
Take the boxes sufficiently large that rays from any of the
smaller boxes, traced to time zero, land inside all initial
charts with a fixed interior margin. This requires only the
uniform speed bound. The choice of center \(x_*\) is common.
All estimates are local to these boxes.

**Initial angle.** At fixed \(x\),
\(\partial_\alpha\Theta_0=1+O(\varepsilon)\).
To verify the parameter derivative first vary \(\alpha\)
at fixed \(a\) on the initial reference line. There
\(x_\alpha=a e_*\). Differentiating the angular equation
along the line gives, with subscripts indicating pullbacks,
\[
 \partial_a(\theta_\alpha-C p_\alpha)
   =\partial_\theta C_c\,p_{c,a}(\theta_\alpha-C p_\alpha)
                   + F_{cd}p_{c,\alpha}p_{d,a}.
\]
The initial difference at \(a=0\) is 1. By (16) on the line
it stays \(1+O(\varepsilon)\). Along \(y\) equations (15) hold
also with variation \(\partial_\alpha\) in place of
\(\partial_a\) and the corresponding initial values. They
give bounded \(x_\alpha\) and
\(\theta_\alpha-C p_\alpha=1+O(\varepsilon)\).
Subtract the spatial differential on \(x_\alpha\) by (17).
This proves the claim for the fixed spatial point. Periodicity
up to a full turn then gives an orientation preserving circle
diffeomorphism for every \(x\).

**Transported angle.** Write \(\mathfrak a_0(x,\theta)\) for
the inverse parameter and let \(\mathfrak a(t,x,\theta)\)
be its backward transport by the position and direction ray
equations. At fixed \((t,x)\) vary the terminal angle with unit
speed. Apply (13) backwards with \(j(t)=0,B(t)=1\). At the
initial point \(X_0\), \(j(0)=O(1)\), \(B(0)=1+O(\varepsilon)\).
Differentiating the inverse relation there gives
\[
 \mathfrak a_\theta(t,x,\theta)
 =\frac{B(0)-(\nabla\Theta_0-C_c\nabla p_c)(0,X_0)\cdot
                  j(0)e(0)}{\partial_\alpha\Theta_0(X_0,\mathfrak a)}
 =1+O(\varepsilon).
 \tag{19}
\]
All initial fields in this expression are at the corresponding
direction. The lift of \(\mathfrak a\) differs from \(\theta\)
by \(O(\varepsilon)\) by (3), (2) and the initial construction.
It is again a circle diffeomorphism, with inverse the Eulerian
angle \(\Theta(t,x,\alpha)\) of the optical functions above.
Likewise, a terminal variation with \(j(t)=1,B(t)=0\) gives
\[
 |(e\cdot\nabla_x+C_c Tp_c\,\partial_\theta)\mathfrak a|
                 \lesssim\varepsilon^2                       \tag{20}
\]
by (13) and (17). This is control along the corrected
direction field. The raw spatial gradient need not be bounded.

### Connecting points at one time

Call a path in spatial position and angle horizontal if
\(n\cdot dx=0\). Use as length the integral of
\(|j|+|B|\) along the path, with
\(x'=je,\ B=\theta'-C_c\,dp_c/ds\) in its path parameter
\(s\). This time-slice definition agrees with the variation
coordinates of (4). A pure rotation at a fixed point has its
usual length. The spatial arcs (5) on that slice have length
equal to arclength. Ray transport in either time direction
sends such paths to horizontal paths of length at most a
constant times their original length by (13). For a path of
length \(h\le1\), parametrization by this length and (6)–(7)
give
\[
 |\Delta x|\le h,\qquad
 |\Delta\theta|\lesssim h+\varepsilon h^{3/4}.
 \tag{21}
\]

At equal angles, two positions at distance \(d_0\ll1\) can be
connected by such a path of length \(O(d_0^{3/7})\).
Here are details to avoid assuming uniform derivatives of the
spatial curves in their starting points. Take
\(b_0=d_0^{3/7},\ l_0=d_0^{4/7}\). Starting at angle \(\theta\),
travel a signed distance \(s_1\) on (5), rotate to the fixed
angle \(\theta+b_0\), and travel a signed distance \(s_2\)
on a second such curve. Finally rotate to the required common
angle. The endpoint displacement for \(|s_i|\le K l_0\) is
\[
 M(s_1,s_2)^t+E(s_1,s_2),\qquad
 M=(e(\theta),e(\theta+b_0)),\quad
 |E|\lesssim\varepsilon(K l_0)^{7/4}.
\]
Indeed the deviation from initial angle on each arc is at most
\(C\varepsilon |s_i|^{3/4}\) by (7). Since
\(\|M^{-1}\|\lesssim b_0^{-1}\) and \(l_0^{7/4}=d_0\), choose
\(K\) large fixed, then \(\varepsilon\) small. For the target
displacement \(d\), the continuous map
\(s\mapsto M^{-1}(d-E(s))\) maps the closed square to itself.
Brouwer gives the desired lengths. Rotations cost \(O(b_0)\)
in total. An extra pure rotation allows unequal endpoint angles.
All paths can be kept inside slightly enlarged charts.

By (19)–(20), \(\mathfrak a\) is uniformly Lipschitz in this
length. At equal angles one can bound its net increment by
\(C\varepsilon d_0^{3/7}\). In fact the sum of the signed
rotation angles is bounded by the sum of the angle changes
on the two arcs, \(O(\varepsilon l_0^{3/4})\), while the
error from (19) is at most \(O(\varepsilon b_0)\).
By inversion \(\Theta\) has spatial \(C^{3/7}\) seminorm
\(O(\varepsilon)\) and angular Lipschitz bound \(1+O(\varepsilon)\).
For time increments follow a single ray for the time difference,
then use bounded speed and the spatial estimate. This proves
the same \(3/7\) modulus in time.

### The radial covector and the rough limit

The following modest positive Hölder exponent suffices for
compactness. First, \(R\) in (15), hence the initial radial
factor \(1/R\), is uniformly \(C^{1/4}\) in the labels including
\(\alpha\). To see this, \(x\) is Lipschitz in the three labels
by (15) and the angle variation estimate on the initial slice.
The pullback angle has \(3/4\) modulus by (7), using the
bounded corrected derivatives on each label segment.
On curves with nearby parameters \((a,\alpha)\) at distance
\(d_1\), the \(L^2_y\) difference of a band of \(\nabla p\)
is bounded by
\[
 C\varepsilon D^{-1/4}\min(1,Dd_1).
\]
Use (16) for the first bound and integrate the derivative in
the parameters along their straight segment for the second,
using (16) with one extra spatial derivative and bounded
parameter derivative of the position. Summing gives
\(O(\varepsilon d_1^{1/4})\). Products in (15) are estimated
in \(L^1_y\) by Cauchy–Schwarz. The initial data of that
system have the indicated modulus, and its integral equation
and Gronwall give the modulus for \(R\). In the \(y\) variable
itself use the \(L^2_y\) bound on \(R_y\). Inversion to initial
spatial position for fixed \(\alpha\) is uniformly Lipschitz,
also in the parameter since \(x_\alpha\) is bounded.

Consider two terminal oriented points connected by horizontal
length \(h\ll1\). At every earlier time the bound (21) holds
with \(C h\). The two initial parameters differ by \(O(h)\)
by (19)–(20). For the integrals of the radial right side in
(3), use the fact that
\[
 h_{\rm Hess}((0,n),A)=n_l(a Lp_l+d T p_l),
\]
where \(h_{\rm Hess}\) denotes the Hessian, to distinguish it
from the path length. On bands \(D>D_0\) equation (12) on
the two rays separately bounds the tails in \(L^1_t\) by
\(C\varepsilon D_0^{-1/8}\). On lower bands, the spatial
distance \(O(h)\) and the angle and state distances
\(O(h^{3/4})\) cost
\[
 C\varepsilon(h D_0^{5/4}+ h^{3/4}D_0^{1/4}).
\]
Use spatial Bernstein and \(\partial_t p_l=\partial_l p_0\)
for the differentiated spatial components. Taking
\(D_0\simeq h^{-8/11}\) gives \(O(\varepsilon h^{1/11})\)
for the difference of the two integrals. The initial radial
values also differ by at most \(C h^{1/4}\). Thus at a fixed
optical parameter the radial factor is uniformly \(C^{3/77}\)
in position, using the connecting paths and the modulus of
\(\Theta\). In the parameter itself it is uniformly \(C^{1/11}\).
The estimate on (3) along one ray and bounded speed give the
same \(3/77\) modulus in time. No optimization of these
auxiliary exponents is intended.

It follows that the optical functions are uniformly bounded in
\(C^{1,3/77}\) in spacetime on smaller fixed boxes. Indeed
their spatial derivatives are \(r n\) and the time derivative
is \(r\gamma\). The gradients are also equicontinuous in
\(\alpha\). The values at the center at time zero are fixed.
Consequently for smooth backgrounds satisfying (1) and converging
in \(C_t H^{7/4}\), there is a subsequence giving \(C^1\)
optical functions for the limiting metric, simultaneously
for all parameters on the box, with the same lower gradient
bound and bi-Lipschitz angular map. Use compactness and the
uniform convergence of the metric, with no assertion of
uniqueness of rough geodesic flows. This is conditional on a
converging family of backgrounds. It does not construct the
rough background itself.


## 7. A geometric replacement for the low-frequency energy correction

Here is one application to the *proof* of Paper III. It uses
the screen identity behind (3), and does not require derivatives
of an optical phase across the leaves. It replaces the diagonal
construction in Section 4 of the paper. The rest of this version
still uses the Weyl estimates and the three-wave correction of
Sections 5–7 there. I separate this hybrid argument from the
question of an entirely physical-space proof.

### Reduction to a single mixed entry

Use (4.1)–(4.3) of Paper III, including its normalization of the
operator and the Weyl product with the left generator. Use
\(y=\xi/N\) for a normalized frequency on a fixed annulus.
At a fixed background \(P\), a spatial derivative array of a
curl-free state determines a compatible symmetric trace-free
Hessian by the kinematic and solved time equations. This is
also the substitution in the definition of \(\mathcal B_i\)
in (4.3). Write \(\mathcal J=(d,\nabla_y d)\) for the prescribed
jet of the two weights at this point. Then
\[
 \mathcal B_i
   =E^c_i(P,y;\mathcal J) h(L,\partial_c)
                +K_i(P,y;\mathcal J) h(T,N_s),\qquad
 N_s=(0,n),\quad n=y/|y| .
 \tag{22}
\]
Here \(E_i,K_i\) are smooth in \(P,y\), linear in the jet,
and independent of \(N\). This can be taken as their definition
by linear algebra. The form kills \(k\otimes k\) by (4.4).
Alternatively, at that jet the angular, radial and action drifts
of (G10) are all zero, as are \(Lp\) and the frequency force.
Once \(h(L,\cdot)\) is fixed, \(h(T,T)=m h(L,U)\) is fixed.
The remaining two components are \(h(T,U)\) and \(h(U,U)\).
The second is invisible by the zero on \(k\otimes k\), and
\(h(T,N_s)\) determines the first since \(k(N_s)=1\).
This proves (22), including smooth dependence on the state,
as all frame inversions are uniform. In fact by (G11),
\[
 K_i=\frac{d_{\rm scr}}{2s_0}(2d_i-y\cdot\nabla_y d_i),
 \qquad A=aL+d_{\rm scr}T .
\]
To see the coefficient test \(h=k\otimes w+w\otimes k\)
with \(w(L)=0,\ w(T)=1\). The explicit formula is optional.
No second angular zero is assumed.

### A spatial primitive in the screen direction

Use the Fourier total variation norm \(W\) and common
majorants of Section 3.2 of Paper III. In particular all
bounds on families below put the parameter supremum inside
the spatial Fourier integral, and the absolute Fourier
moment on a product is distributed over the factors.
Take the same dyadic \(L_{\rm cut}\simeq N^{18/25}\) as in
(3.7), writing \(L\) here for the vector field. For a band
\(D\le L_{\rm cut}\), write
\(P_D=p_{\le D}\) in this section, distinct from the band
\(p_D\). Evaluate all frame entries at \((P_D,n)\).
Take \(a_*=9/50,\ \delta=D^{-a_*}\).
With an even smooth scalar cutoff \(\chi=1\) through 1
and zero from 2 in absolute argument, use the spatial multiplier
\[
 \mathcal R_{D,n}(\eta)=
  \widetilde\psi_D(\eta)\left(1-\chi\left(
        \frac{e\cdot\eta}{\delta|\eta|}\right)\right)
           \frac{n\cdot\eta}{e\cdot\eta}.
 \tag{23}
\]
Set it to zero near the excluded line and take the smooth
annular enlargement \(\widetilde\psi_D=1\) on the input band.
It is real and even. There are no spectral projectors on the
low input. \(T=e\cdot\nabla_x\) is constant for this frequency
parameter. On the complement of the excluded sector the
following identity is the mechanism for solving the transport
problem:
\[
 h_D(T,N_s)
 =m U^c L\big(\mathcal R_{D,n}p_{c,D}\big)
                     +\text{summable error},                 \tag{24}
\]
where \(h_D\) is the actual Hessian of the band potential.
Here and below the sector part is included in the error when
using the full left side. The \(mU^c\) is outside the derivative.
The identity integrates *across the screen* in the frozen frame
and does not divide by a difference of characteristic roots
from two different directions.

Indeed by Hessian symmetry, applying \(\mathcal R_{D,n}\)
to \(h_D(T,T)\) yields the far part of \(h_D(T,N_s)\).
On the near part use \(h_D(T,N_s)=T(n\cdot\nabla\phi_D)\).
The multiplier is \(O(D\delta)\), and the two angular sectors
give a square-root area gain \(\delta^{1/2}\) by Fourier
Cauchy. On every \(c\delta\)-ball in \(y\) the common majorant
mass of this part is at most
\(C\varepsilon D^{1/4}\delta^{3/2}\).
Use the exact identity
\[
 h_D(T,T)=m U^c Lp_{c,D}+m\,q(P_D)^{ab}(h_D)_{ab}.
\]
The last contraction has \(W\) bound
\(C\varepsilon^2D^{-1/2}\) by (3.12), since it is the negative
top-row residual. To recall the count, on inputs through \(CD\)
the coefficient difference \(O_W(\varepsilon D^{-3/4})\)
or the cutoff commutator with a normalized first moment
\(O(\varepsilon D^{1/4}/D)\) multiplies \(O_W(\varepsilon D^{1/4})\).
On \(K\gg D\) the coefficient must also be at \(K\),
giving \(\sum_{K\gg D}C\varepsilon^2 K^{-1/2}\).
The residual costs at most \(C\varepsilon^2 D^{-1/2+a_*}\)
after (23). Commuting (23) past \(mU^c L^a\) on
\(\partial_a p_{c,D}\) costs at most
\[
 C D^{-1+2a_*}\cdot\varepsilon D^{1/4}
                    \cdot\varepsilon D^{1/4}.
\]
This uses the global input derivative of (23) along the shift
segment, the common first moment of the coefficient and the
band \(W\) bound, including the time derivative. It allows
arbitrary coefficient shifts. All three errors in (24) sum
since \(1/4-3a_*/2,\ -1/2+a_*,\ -1/2+2a_*<0\).
For the term \(h(L,\cdot)\) in (22), using \(Lp_D\) in place
of its solved-jet version costs just the top-row residual.


### Construction and derivative count

Start with the weights \(d^0\) of (4.1). Starting at a fixed
large dyadic \(D_0\), for \(D\le L_{\rm cut}\) use only the
previous increments at \(K\le D^{3/4}\) in the input weight
\(d^{\rm old}\), including \(d^0\) always. Take as
\(\mathcal J_D\) its values and the centered differences
\[
 \frac{d^{\rm old}(y+\delta e_j)-d^{\rm old}(y-\delta e_j)}
             {2\delta}
\]
in the two fixed coordinate directions \(e_j\). The use of
a delayed weight is to keep its spacetime derivative cheap.
A centered difference avoids asking for arbitrarily high
frequency derivatives of earlier increments. Choose \(D_0\)
so that \(\sum_{D\ge D_0}D^{-a_*}\) is less than a small
fraction of the inner annular radius. All weights are extended
by zero and remain in a single fixed enlarged annulus.
Add
\[
 w_{D,i}=-E_i^c(P_D,y;\mathcal J_D)p_{c,D}
    -K_i(P_D,y;\mathcal J_D)\,
              m U^c\mathcal R_{D,n}p_{c,D}.                 \tag{25}
\]
Set \(d=d^0+\sum w_D\). The frame entries in the last summand
are at \(P_D,n\), outside the multiplier. All increments are
real. This construction is the same for solution and variation
with their respective initial weights. It only uses band states
and the spatial multiplier (23).

For total order \(k'\) in spatial moments and time derivatives
(at most two time derivatives), and \(j\le3\) derivatives in
\(y\), the increments satisfy
\[
 \begin{array}{ll}
 C\varepsilon D^{k'-3/4+(1+j)a_*} &\text{globally},\\
 C_c\varepsilon D^{k'-3/4+(1/2+j)a_*}
                      &\text{on a ball of radius }c D^{-a_*}.
 \end{array}                                                  \tag{26}
\]
These are common majorants. The coefficient estimates follow
from Lemma 3.2 of the paper, applied to smooth functions on
the compact state chart, and the explicit input estimates
are the Fourier bounds (3.10)–(3.11). For clarity, \(p_{tt}\)
has norm \(O(\varepsilon)\) in \(H^{-1/4}\) by differentiating
the system, using \(H^{7/4}\) multiplication on \(H^{-1/4}\)
and \(H^{3/4}\subset L^4\) for both factors of the product.
Thus each time derivative costs at most one band power on the
explicit input even for sector bounds.

To verify the recursion, suppose earlier partial sums with
\(j\le3\) have bounds \(C_0 D^{k'}\) through any fixed required
moment count. The centered differences are bounded for \(j=0\)
using one derivative and cost at most \(C D^{j a_*}\) times
this bound for \(1\le j\le3\) by direct differences.
On a shell \(|e\cdot n_\eta|\simeq\theta\gtrsim\delta\)
the multiplier after \(j_1\) derivatives costs
\(C\theta^{-1-j_1}\), including the cutoff. The input pays
\(C\varepsilon D^{k'-3/4}\) globally and gains
\(\theta^{1/2}\) locally because on the specified direction
ball the union of allowed input sectors lies in an enlarged
pair of sectors. Summing the shell bounds and distributing
derivatives over factors gives (26) with constants proportional
to \(C_0\). In this argument the explicit input is restricted
before any convolutions. Smooth state coefficients admit
common majorants by expanding a smooth extension in a Fourier
series in state, exactly as in Lemma 3.2. Since
\(-3/4+4a_*<0\), summing the global estimates for \(j\le3\)
closes the induction with \(C_0\) fixed sufficiently large
and \(\varepsilon\) small for the fixed orders in use. Higher
spatial moments needed for leakage estimates are fixed in
advance. No high norm enters smallness.

### Audit of the resulting diagonal and the interface with Paper III

In the diagonal expression (4.3), let \(L_{\rm full}\) denote
the transport vector evaluated at \(p_{\le L_{\rm cut}}\)
and keep \(L_D\) for its value at \(P_D\).
The frame substitution for the actual time derivative is
bounded as in Lemma 4.2 by the low-ball version of (3.12).
Split the spatial derivative array into bands. Bands below
\(D_0\) give bounded terms. The solved-jet map is smooth
in the state and linear on the array. For each high band
replace that state by \(P_D\) at cost
\(C\varepsilon^2 D^{1/4-3/4}\) in the common majorant.
Replace the jet by \(\mathcal J_D\) at cost
\[
 C\varepsilon D^{1/4}
 \left(D^{-2a_*}+
          \varepsilon D^{(3/4)(-3/4+2a_*)}\right).           \tag{27}
\]
The first term uses the symmetric difference with three
globally bounded weight derivatives. The second is the tail
of (26) with one \(y\) derivative. The exponents after
including \(D^{1/4}\) are \(-0.11\) and \(-0.0425\).

On differentiating (25) by \(L_{\rm full}\), replacing the
velocity by its \(D\)-version costs
\(C\varepsilon^2D^{-3/4+1/4+a_*}\) by (26). The derivatives
on the explicit inputs now cancel (22) by (24), with the
already estimated residuals. A derivative on a state
coefficient costs at most \(C\varepsilon D^{1/4}\),
and a derivative on \(\mathcal J_D\) at most
\(C\varepsilon D^{(3/4)(1/4+2a_*)}\). For the latter, bound
the centered derivative by the true first derivative and sum
(26) through \(D^{3/4}\). Both multiply input size at most
\(C\varepsilon D^{-3/4+a_*}\). The worse exponent is
\(0.4575-0.57=-0.1125\). Thus the diagonal is bounded on
each direction ball of radius \(c L_{\rm cut}^{-a_*}\)
by one common majorant. The crude global higher moments are
bounded by \(C_{k'} L_{\rm cut}^{k'+3}\) directly from the
uncombined diagonal. This is the conclusion of Lemma 4.2
with the new weights.

For the subsequent operator arguments the precise interface is
as follows.

* At order zero (26) gives globally bounded derivatives through
  three in \(y\), and \(O(\varepsilon)\) perturbation of
  \(d^0\). At order one it gives
  \(C\varepsilon L_{\rm cut}^{1/4+(1+j)a_*}\) through \(j=2\).
  At order two without \(y\) derivatives it gives
  \(C\varepsilon L_{\rm cut}^{5/4+a_*/2}\) locally. Multiplying
  by the dual frames preserves all these bounds by the
  product rule. These are precisely (5.2), including the
  local gain needed with two shifts on the left generator.
* The off-diagonal correction (5.4) uses the same two roots
  and the actual time derivative. Terms dropped against the
  high source in (5.7) still have the decays
  \(L_{\rm cut}^{1/4+a_*-3/4}\) and
  \(L_{\rm cut}^{-1/2+2a_*}\). Positivity is after summing
  annuli with bounded overlap, by the perturbative bound above.
* The exchange (6.5) requires a real symmetric energy symbol,
  and (6.7) requires \(S e_i=d_i\ell_i^t\). Both are unchanged.
  The two closures and (7.4) use global first and second
  frequency derivatives and the first spacetime order of
  the value and first frequency derivative. These follow
  from (26). In particular no derivative of a true eikonal
  foliation enters a trilinear commutator.

Thus, taking the supporting arguments of Sections 3 and 5–10
of Paper III as inputs, (22)–(27) supply a second way to obtain
the two smooth estimates and hence the conclusions at the same
ordinary orders. This is a replacement proof of the low
correction, not an independent proof of all of Paper III.
In particular the high trilinear correction is still needed
in this argument. The ray estimate (2) and the optical charts
are independent geometric results, not assumptions in (25).


## 8. Removing the subsequence and identifying the limiting cone

The compactness statement in Section 6 can be strengthened.
This section concerns a limit of smooth backgrounds satisfying
(1) with common smallness and converging in \(C_t H^{7/4}\).
The conclusion is geometric. No choice of a solution map for the
background is part of its proof.

### Canonical optical charts for the specified initialization

Fix the box center, reference lines, angular initial values and
normalization of Sections 5–6. Initial phase values for two smooth
backgrounds satisfy, on smaller fixed boxes,
\[
 \sup_{x,\alpha}|u_1(0,x,\alpha)-u_2(0,x,\alpha)|
                  \le C\|p_1(0)-p_2(0)\|_\infty .              \tag{28}
\]
Here and below use enlarged boxes by fixed amounts to avoid edges.
To prove (28) interpolate between the two states on the initial
slice, parameterized by \(s\). The interpolating states need
no spacetime evolution. Write \(f=p_2(0)-p_1(0)\) and
\(P=p_s(0,X)\) for this pullback. On the reference line
\(X_s=0\). The corrected variation
\(Q=\theta_s-C\partial_s P\) starts at \(-C f(x_*)\), and
satisfies
\[
 Q_a=(\partial_\theta C_c)P_{c,a} Q+F_{cd} f_c P_{d,a}.
\]
By (16) it is \(O(\|f\|_\infty)\). Along (5) use
\(\partial_sP=f+\nabla p_s X_s\). Equations (15) for the
normal and tangential entries of \(X_s\) and for \(Q\) acquire
the respective additional right sides
\(-C f,\ 0,\ F_{cd} f_c Tp_d\), all at \(X\).
The same integral bounds give \(X_s=O(\|f\|_\infty)\)
uniformly. Initial label inversion proves (28). The correction
removes any need for a trace estimate on a derivative of \(f\)
in this stability bound.

For the evolved phase difference use the elementary transport
identity
\[
 (\partial_t-\bar v\cdot\nabla)(u_1-u_2)=
       \omega(p_1,\nabla u_2)-\omega(p_2,\nabla u_2),\quad
 \bar v=\int_0^1\omega_\xi(p_1,(1-s)\nabla u_2+s\nabla u_1)\,ds .
\]
Both covectors are close to the same \(n(\alpha)\), so their
segment stays off zero. The transport speeds have a uniform
bound. Integrating back to the enlarged initial box proves
\[
 \sup |u_1-u_2|\le C\sup_t\|p_1(t)-p_2(t)\|_\infty .          \tag{29}
\]
This identifies the only possible compactness limit in Section 6.
In particular the full family converges in \(C^1_{t,x}\)
uniformly in angle, including two interleaved approximating
families. The construction depends on the stated optical data,
not on which approximants converge to the specified background.

### The angular derivative provides a second coordinate

Set \(w=\partial_\alpha u\) for a smooth chart. Differentiating
the eikonal equation and its spatial gradient gives
\[
 Lw=0,\qquad T w=r\,\partial_\alpha\Theta=1+O(\varepsilon).
 \tag{30}
\]
The second identity uses (19). We need compactness of \(w\)
itself to pass to rough limits.

On the initial slice at labels \(a,y\), denote by \(X_\alpha\)
the derivative of the position at fixed labels. Implicit
differentiation of \(u(0,X,\alpha)=a\) gives
\(w(0,X,\alpha)=-n\cdot X_\alpha/R\).
The numerator is precisely the normal entry of the angular
variation in (15). It has the same uniform \(1/4\) modulus
in labels as \(R\) in Section 6. In detail, on the reference
line \(X_\alpha=a e_*\), and the corrected angle satisfies
the linear equation just before (19). For two angles at
distance \(d_1\), the \(L^2_a\) difference of the gradients
along the lines is \(O(\varepsilon d_1^{1/4})\) by (16) and
its bandwise differentiated version. The pulled back angle
and state have \(3/4\) modulus by the bounded corrected
derivative and (7). Thus differences of coefficients and
sources in the linear equation are \(O(d_1^{1/4})\) in
\(L^1_a\). Along one line, its source and coefficient are
bounded in \(L^2_a\), giving at least a \(1/2\) modulus in
the starting label. This verifies the initial values needed
for the difference argument of Section 6 along \(y\). It proves
the asserted bound on \(w(0)\) in labels and hence in
\((x,\alpha)\).

For two terminal points of orientations \(\theta,\tilde\theta\)
over \(x,\tilde x\), their initial positions along the backward
rays differ by at most
\[
 C\big(|x-\tilde x|^{3/7}+|\theta-\tilde\theta|\big)
\]
locally, by (13) and the connecting paths. Apply this to
\(\theta=\Theta(t,x,\alpha)\) and its counterpart, then
use \(Lw=0\). The initial modulus gives a uniform modulus
for \(w(t)\) in \(x,\alpha\). For time increments follow
the ray and use bounded speed. Compactness and (29) now
give convergence of \(w\) for the full sequence. Indeed any
uniform limit must be the angular derivative of the same
limiting \(u\) by integration over angle intervals. Thus
\(u\) is jointly \(C^1\) in spacetime and angle. No mixed
classical derivative of the limiting phase is assumed.

For each fixed \(t,\alpha\), points on one leaf are uniquely
identified by their \(w\) value. To see this use
\(z=e(\alpha)\cdot(x-x_c)\) on the graph at fixed \(u\).
Equation (30) says \(dw/dz=r\partial_\alpha\Theta/
(e\cdot e(\alpha))=1+O(\varepsilon)\) there. Integrate
before passing to the limit. The graphs converge by (29)
and the uniform strictly positive normal derivative of \(u\).
The two-sided difference inequality survives. All applications
can be made in larger boxes so that the intermediate part of
the graph remains in the chart.

### Rays and causality in the limit

Use the plus branch. In this paragraph a causal curve means
an absolutely continuous graph of the original time with almost
everywhere velocity in
\[
 \mathcal V(t,x)=-b(p(t,x))+H(p(t,x))^{1/2}\overline{B_1}.
\]
This follows by inverting the normalized symbol. Along any such
curve, \(u(t,x(t),\alpha)\) is nondecreasing for **every**
\(\alpha\) since
\[
 \gamma(p,n)+n\cdot x'\ge0,\qquad
 \text{with equality precisely at } x'=V(p,n).
 \tag{31}
\]
If equality of the phase holds between two times for one
parameter, the phase is constant throughout. Moreover, for
each intermediate time the phase difference as a function
of the parameter has a minimum of zero there. Its derivative
vanishes, so \(w\) also stays constant. This argument uses only
joint \(C^1\), circumventing differentiation of a rough
transport equation for \(w\).

It follows that the integral curve of this optical velocity
field from a prescribed point is unique on the box. Existence
follows by compactness of the smooth rays, or by continuous
ordinary differential equation existence. Indeed every such
curve has constant \(u,w\) and these two values identify at
most one point on each time slice. By (19) in its integrated
form, any initial null direction selects exactly one parameter.
Smooth rays with converging initial data and directions converge
to that curve, since all subsequential limits solve the same
optical ordinary differential equation by uniform convergence.
This is uniqueness for these optical generators. For a merely
continuous metric we do not define a classical Hamilton equation
by evaluating distributional Christoffel symbols on a curve.

Fix a vertex and a later slice, within a sufficiently large
chart. Denote the circle of these endpoints by \(\Gamma\).
It is a Jordan curve by the chord bounds of (14), which pass
to the limit. Its angular parametrization by initial **direction**
is used here. The set of endpoints reachable by causal curves
is the closed Jordan region bounded by \(\Gamma\), and each
boundary point is reached by exactly one causal curve.
Here is a verification.

1. Choose the fixed box large compared with all possible causal
   displacements. The set \(K\) on the later slice where all
   phase differences from the vertex are nonnegative contains
   every reachable endpoint. It is compactly inside the box.
   Indeed on its outer part take the parameter \(n(\alpha)\)
   opposite the displacement and use
   \(\nabla u=n(\alpha)+O(\varepsilon)\) and bounded \(u_t\).
   Any boundary point of \(K\) has equality for some parameter
   by compactness of the circle. At that parameter the angular
   derivative of the difference vanishes. The point therefore
   has the same \(u,w\) as the corresponding optical endpoint
   and belongs to \(\Gamma\). Conversely each generator endpoint
   is in \(K\) with equality at its parameter. Nonzero spatial
   phase gradient makes it a boundary point. This also proves
   uniqueness of a causal curve reaching it by (31).
   The unbounded exterior component is disjoint from \(K\)
   because \(K\) is compact and its boundary is \(\Gamma\).
2. For a smooth background the interior is reachable. For
   each smooth generator write its velocity as
   \(-b+H^{1/2}c_\alpha(t)\) along that generator with
   \(|c_\alpha|=1\). Solve from the same vertex with the
   controls \(\rho c_\alpha(t)\), \(0\le\rho\le1\), evaluating
   the coefficients at the new position. Smooth dependence
   gives a continuous disk of reachable endpoints, constant
   in \(\alpha\) at \(\rho=0\). Its boundary runs once around
   the Jordan curve. Every interior point belongs to the
   image by nonzero winding number.
3. In the limiting geometry the smooth boundary curves converge
   uniformly. This follows by the convergent-initial-direction
   assertion and compactness of the circle. Every fixed interior
   point is interior for all sufficiently late smooth curves by
   stability of the winding number. Take smooth causal paths
   to it and extract a uniformly converging subsequence by
   bounded speed. For each constant spatial covector \(m_0\)
   the integrated inequality
   \[
    m_0\cdot(x(t)-x(s))
     \le\int_s^t(-b\cdot m_0+\sqrt{H[m_0,m_0]})(r,x(r))\,dr
   \]
   passes to the limit. Differentiating first for a countable
   dense set of covectors, then taking closure, gives the
   velocity inclusion. Thus the interior is reachable here too.

The boundary interpretation also makes the geometric rays
independent of the auxiliary reference lines. Another such
construction gives a boundary generator for its initial
direction. Equality for a parameter of the first construction
at that endpoint forces the same velocity all along the curve
by (31), and thus the same direction at the vertex by continuity
and strict convexity. The parameter of the first construction
is unique for this direction.


### Good traces and the differential of the limiting cone

There is a stronger passage to the limit in (14). Along converging
smooth generators, \(Lp_l,Tp_l\) for \(l=1,2\) converge strongly
in \(L^2_t\). Indeed for each finite spatial cutoff the assertion
is uniform convergence, by the spatial multiplier bounds,
\(\partial_t p_l=\partial_l p_0\), and convergence of positions
and directions. The uniform \(L^2_t\) tail above \(D_0\) is
\(O(\varepsilon D_0^{-1/8})\) by (12). These directions converge
because the optical parameters converge by the uniform inverse
angle bounds and the gradients converge. The two algebraic
formulas at the end of Section 4 now give the same assertion
for the time component. They specify a trace of the good
derivatives of the limiting state on that generator, independent
of the converging approximants. This does not assign values to
all first derivatives of the state on a curve.

In particular the state on a generator has time derivative
equal to the limiting \(Lp\) in \(L^2_t\), by the fundamental
theorem of calculus. The angular and radial equations (3)
hold in the same sense, using the formula for the radial
right side in Section 6, with prescribed convergent initial
logarithmic radii. In (4) the coefficients converge in
\(L^1_t\), including the curvature term by strong \(L^2_t\)
convergence of both factors. The linear integral equations
therefore give uniform convergence of \(j,B\) for converging
initial values. For a vertex, take \(j_0=0,\ B_0=1\). This
proves convergence of \(X_\alpha=j e\) even for varying
initial angles tending to any fixed angle. By compactness
of the circle the convergence is uniform in angle and the
limit is continuous. For example, failure of uniform
Cauchy convergence would give two subsequences with a common
converging sequence of angles contradicting this assertion.
Integration in the initial angle proves (14) in its full
\(C^1_\alpha\) sense in the limit.

## 9. An optical dispersive estimate in the plane

Use the plus charts on a fixed box and allow fixed enlargements
as above. Here \(\alpha\) is always the parameter of the family,
not the physical direction at a given point. All estimates hold
for the smooth backgrounds of (1) and for the limits of Section 8.
For two spacetime points with \(s<t,\ \tau=t-s\), put
\[
 f_\alpha=u(t,x,\alpha)-u(s,y,\alpha).
\]
Then
\[
 \big|\{\alpha\in\mathbb S^1: |f_\alpha|\le h_0\}\big|
       \lesssim \min(1,(h_0/\tau)^{1/2})\quad (h_0>0).         \tag{32}
\]
This estimate needs neither a second angular derivative of \(u\)
nor a uniform spatial Hessian bound.

### Proof by three ordered directions

It is enough to take \(h_0\le\tau\). Cover the circle by a fixed
number of short angular intervals. For three parameters
\(\alpha<\beta<\gamma\) in one interval assume all three phase
differences have absolute value at most \(h_0\).
The \(\beta\) generator from \((s,y)\) ends at \(X_\beta\)
at time \(t\). Along that generator and for \(\nu=\alpha,\gamma\)
one has
\[
 \begin{split}
 L_\beta u_\nu
 &=r_\nu\sqrt{H[n_\nu,n_\nu]}
     \left(1-\frac{H[n_\beta,n_\nu]}
       {\sqrt{H[n_\beta,n_\beta]H[n_\nu,n_\nu]}}\right)\\
 &\simeq|\nu-\beta|^2 .
 \end{split}                                                 \tag{33}
\]
Here \(u_\nu\) denotes the phase at parameter \(\nu\),
\(n_\nu=n(\Theta(t',x',\nu))\) at the point of evaluation.
The shift cancels. The bracket is half the squared chord
distance of the normalized images of the two directions
by \(H^{1/2}\). Use the two-sided angular bounds from (19)
and uniform ellipticity. Thus
\(u_\nu(t,X_\beta)-u_\nu(s,y)\ge c\tau|\nu-\beta|^2\).

Project \(x\) along \(n(\beta)\) to a point \(\bar x\) on the
same \(\beta\) leaf at time \(t\) as \(X_\beta\). The displacement
is \(O(h_0)\) since the derivative of \(u_\beta\) in that
direction is bounded below. The graph joining \(X_\beta\)
to \(\bar x\) stays in the enlarged box by the small slope
and the original speed and box bounds. On that graph the
derivatives of \(u_\alpha\) and \(u_\gamma\) in increasing
arclength in the \(e_\beta\) direction are
\[
 r_\nu\sin(\Theta(t,x',\nu)-\Theta(t,x',\beta)),
                 \qquad \nu=\alpha,\gamma .
\]
They have opposite fixed signs. At least one of the two phases
does not decrease from \(X_\beta\) to \(\bar x\). Its difference
from its value at \((s,y)\) is at most \(C h_0\) by the
projection bound. Consequently
\[
 \min(\beta-\alpha,\gamma-\beta)\lesssim (h_0/\tau)^{1/2}.
\]
In each interval a maximal subset separated by more than a
sufficiently large constant times \((h_0/\tau)^{1/2}\) has
at most two points. The corresponding enlarged neighborhoods
cover the sublevel set there. This proves (32).

### Consequence for optical superpositions

Let \(\psi\) be smooth and supported in \(1/2<\lambda<2\).
For \(D\ge1\) and a bounded measurable amplitude \(a(t,x,\alpha)\)
independent of the radial variable, define
\[
 \mathcal T_D F(t,x)=\int_{\mathbb S^1}\int_0^\infty
 e^{\mathrm i\lambda u(t,x,\alpha)}
 a(t,x,\alpha)\psi(\lambda/D) F(\lambda,\alpha)
                      \lambda\,d\lambda\,d\alpha .
\]
Here \(\mathrm i^2=-1\). The input norm below uses
\(\lambda\,d\lambda\,d\alpha\). On the box,
\[
 \|\mathcal T_D F\|_{L^4_t L^\infty_x}
        \lesssim D^{3/4}\|a\|_\infty\|F\|_2 .                 \tag{34}
\]
For \(a=1\) the same bound for a first spacetime derivative
has power \(D^{7/4}\), by using a bounded first derivative
of \(u\) as amplitude and absorbing \(\lambda/D\) in the cutoff.

Indeed the kernel of \(\mathcal T_D\mathcal T_D^*\) has
absolute value bounded by
\[
 C D^2\|a\|_\infty^2\int_{\mathbb S^1}
             (1+D|f_\alpha|)^{-2}\,d\alpha
 \lesssim D^2\|a\|_\infty^2 (1+D|t-s|)^{-1/2}.
\]
Use radial integration by parts twice, then sum (32) over
dyadic sizes of \(1+D|f_\alpha|\), interchanging the two
points when necessary. This is at most
\(C\|a\|_\infty^2 D^{3/2}|t-s|^{-1/2}\).
The one-dimensional Hardy–Littlewood–Sobolev inequality gives
the operator bound from \(L^{4/3}_t L^1_x\) to
\(L^4_t L^\infty_x\). Pair against the same test function
to estimate the square of the adjoint norm. Duality gives
(34), since these integrable test functions norm the mixed
space on the box. For instance one can select a near maximizing
spatial average from a countable dense family in the unit
ball of \(L^1_x\) at each time.

The minus branch follows by negating the phase and reversing
the conormal, or by reversing the signs in (33) and the
monotonicity argument. The bound is a single-scale statement
for prescribed optical superpositions. It supplies neither
an estimate for the exact solution operator nor a summation
over the ordinary Sobolev endpoint.


## 10. An angular determinant identity and a slice energy bound

The absolute-value kernel in Section 9 is unsuitable for the
energy bound at one time. There is a separate cancellation in
two spatial dimensions. It gives, for \(a=1\) on a smaller box,
\[
 \|d_{t,x}\mathcal T_D F\|_{L^\infty_tL^2_x}
                    \lesssim D\|F\|_2.                       \tag{35}
\]
The determinant of two spatial phase gradients is an exact
spatial divergence after integration of one profile in its
scalar argument. Dividing that determinant by the separation
of the two parameters produces the Hilbert transform in angle
on the boundary term. The quotient of the two physical
directions by the parameter separation is variable. We will
keep its variation on every angular scale.

### Modulus of the angular differential

Uniformly on the charts,
\[
 \partial_\alpha\Theta=1+O(\varepsilon),\qquad
 [\partial_\alpha\Theta(t,x,\cdot)]_{C^\sigma}\lesssim 1,
                       \qquad \sigma=1/11.                   \tag{36}
\]
To prove the second bound first work with smooth backgrounds.
On the initial slice the two quantities
\(\nabla_x\Theta_0-C_c\nabla_x p_c\) and
\(\partial_\alpha\Theta_0\) are uniformly \(C^{1/4}\) in
\(x,\alpha\). The first is \(Q n/R\) by (15). The second is
the corrected angular variation minus the first row applied
to \(X_\alpha\). The \(1/4\) difference estimates in Sections
6 and 8 for (15) apply to all three entries of both variation
systems, including \(Q\) and the tangential entry. In the latter
equation \(\theta_y=C Tp\) and the coefficient differences
have exactly the \(L^2_y\) bound used there. These formulas
avoid differences of an unsmoothed pointwise derivative of
the initial state.

Compare two backward rays from the same point with terminal
angular separation \(h\ll1\). At all earlier times the
positions differ by \(O(h)\) and directions by \(O(h^{3/4})\)
by (13), (21). The states differ by \(O(\varepsilon h^{3/4})\).
For the \(L^2_t\) differences of \(Lp_l,Tp_l,\ l=1,2\),
one has the bound
\[
 C\varepsilon\big(D_0^{-1/8}+h D_0^{5/4}
                           +h^{3/4}D_0^{1/4}\big)
             \lesssim\varepsilon h^{1/11}.
\]
Indeed the tail in (12) is in \(L^2_t\) and the low frequency
calculation of Section 6 used supremum bounds. Again choose
\(D_0\simeq h^{-8/11}\), and use the formulas of Section 4
for the time component. The coefficients in (4) differ in
\(L^1_t\) by \(O(h^{1/11})\), so the same holds in supremum
for the differences of \(j,B\) in (19). The initial optical
parameters differ by \(O(h)\) by (19). Substitute all these
bounds in that formula, then invert the angular map, proving
(36). In the limit use uniform angular convergence of the maps
and compactness of their angular differentials, or take
angular difference quotients using (36).

### A local synthesis lemma

Fix a time and an angular interval \(I_0\) of length \(d_0\),
to be chosen small independently of \(D\). Suppress time.
Write \(g_\alpha(v)\) for arbitrary profiles with scalar
Fourier support in \(D/2\le|\lambda|\le2D\). Use the norm
\(\|g\|^2=\int_{I_0}\|g_\alpha\|_{L^2_v}^2\,d\alpha\).
For a fixed real smooth spatial cutoff \(\chi\) inside
the chart define
\[
 Z_\alpha(x)=r_\alpha(x)g_\alpha(u_\alpha(x)),\qquad
 M=\sup_{g\ne0}
 \frac{\sqrt D\ \|\chi\int_{I_0} Z_\alpha\,d\alpha\|_{L^2_x}}
      {\|g\|}.
\]
We claim \(M\lesssim1\) for a sufficiently small fixed \(d_0\).
It is finite for each \(D\) since
\(\|g_\alpha(u_\alpha)\|_{L^2(\mathrm{box})}
\lesssim\|g_\alpha\|_2\) by the uniform normal derivative
and bounded transverse length. The definition controls profiles
multiplied by any bounded function of the parameter alone,
including restriction to any smaller interval.

For clarity, a kernel \(K(x,\alpha,\beta)\) supported on
pairs at separation \(O(d)\) may be estimated by dividing
\(I_0\) into intervals of length \(d\) and restricting to
neighboring pairs of intervals. On each such rectangle suppose
it is a sum of separated terms
\[
 c_\ell(x)f_\ell(\alpha)h_\ell(\beta),\qquad
 \sum_\ell\|c_\ell\|_\infty\|f_\ell\|_\infty\|h_\ell\|_\infty
                  \le A_d.
\]
Then
\[
 \left|\int\chi^2\iint K(x,\alpha,\beta)
           Z_\alpha\overline{Z_\beta}\,d\alpha\,d\beta\,dx\right|
            \lesssim A_d M^2D^{-1}\|g\|^2 .                   \tag{37}
\]
Apply the definition twice on the two intervals and sum by
bounded neighbor count and Cauchy–Schwarz. A smooth kernel
with derivatives through order four bounded by \(A_d\) after
rescaling to unit size admits this expansion up to a constant,
by smooth cutoff and Fourier series on a larger square. So
does a one-variable factor uniformly \(C^{1,\sigma}\) after
rescaling, using Fourier decay \(O((1+|k|)^{-1-\sigma})\).
For the latter, integrate by parts once and difference the
derivative by half a wavelength. These constructions work
with \(x\)-dependent functions since the coefficient bounds
are uniform in \(x\). Products of expansions multiply the bounds.

Consider the continuous kernel with diagonal values by (36),
\[
 W(x,\alpha,\beta)=
 \frac{\sin(\Theta(x,\beta)-\Theta(x,\alpha))}{\beta-\alpha}.
\]
We have
\[
 \left|\int\chi^2\iint W Z_\alpha\overline{Z_\beta}
                   \,d\alpha\,d\beta\,dx\right|
                   \lesssim D^{-1}\|g\|^2.                    \tag{38}
\]
Indeed take \(G_\alpha'=g_\alpha\) by division by
\(\mathrm i\lambda\). The numerator times
\(Z_\alpha\overline{Z_\beta}\) equals
\(\det(\nabla G_\alpha(u_\alpha),
           \nabla\overline{G_\beta(u_\beta)})\),
where the gradients act on the compositions. Initially omit
\(|\beta-\alpha|<\kappa\). Integrate by parts in space on
the first factor. The term with two derivatives on the second
vanishes by antisymmetry. The remaining term pairs
\(G_\alpha(u_\alpha)\) against the truncated angular Hilbert
transform of \(\nabla\overline{G_\beta(u_\beta)}\), with
a bounded factor involving \(\nabla\chi^2\). Extend by zero
in angle. The truncated transforms are bounded on \(L^2\)
uniformly by the boundedness of the integrals of
\(\sin v/v\) on intervals of the positive axis. The two
spacetime-slice norms in \(L^2_{x,\alpha}\) on the box are
bounded by \(C D^{-1}\|g\|\) and \(C\|g\|\), respectively.
Let \(\kappa\) decrease to zero by boundedness of \(W\) and
integrability of the product. Density in the input and smooth
approximation, or the distributional divergence identity for
\(C^1\) functions, justify this argument in the limiting charts.


### Absorbing the angular error without a logarithm

Write \(b(x,\alpha)=\partial_\alpha\Theta(x,\alpha)\) in this
paragraph only. On the dyadic lengths \(d=2^{-j}d_0\) take
\(b_d(x,\alpha)\) to be the angular smoothing of \(b\) at
scale \(d\) with a fixed smooth compactly supported kernel
of integral one. At the top length use instead the constant
in angle \(b_{d_0}(x)=b(x,\operatorname{mid} I_0)\).
Let \(\rho_d=\rho((\beta-\alpha)/d)\) for smooth \(\rho=1\)
through radius 1 and zero from radius 2. Then on \(I_0^2\)
\[
 b_{d_0}-W=\sum_{d\le d_0}
 \left\{ \rho_{d/2}(b_d-b_{d/2})
                 +(\rho_d-\rho_{d/2})(b_d-W)\right\}.         \tag{39}
\]
This telescopes with remainder \(\rho_{d/2}(b_{d/2}-W)\)
tending uniformly to zero. The first term of each summand has
the separated expansion in (37) with \(A_d\lesssim d^\sigma\),
by (36) and the derivative bounds for angular smoothing with
the constant part subtracted. For the second, the angular
separation is comparable to \(d\). In one neighboring rectangle
choose a common center \(c\) and write
\[
 \Theta(x,\nu)-\Theta(x,c)=b(x,c)(\nu-c)+E(x,\nu).
\]
For \(|\nu-c|\le C d\), the rescaled one-variable
\(C^{1,\sigma}\) norm of \(E\) is \(O(d^{1+\sigma})\).
The sine of the difference of these two angle increments
has linear term \(b(x,c)(\beta-\alpha)\) and remainder of
separated norm \(O(d^{1+\sigma}+d^3)\). Indeed expand sine
in its absolutely convergent series in the algebra of separated
expansions, the full argument having norm \(O(d)\).
The factor \((\rho_d-\rho_{d/2})/(\beta-\alpha)\) costs
\(C/d\) by smooth rescaling, and
\(b_d-b(x,c)\) has rescaled smooth bounds \(O(d^\sigma)\)
on this rectangle. Thus the second term obeys the same
estimate as the first, uniformly down to arbitrarily small
angular scales. All one-variable cutoff extensions can be made
on fixed enlargements of the rescaled intervals using the full
angular charts.

Use (37)–(39) and \(b_{d_0}\ge1/2\) to conclude
\[
 \tfrac12 M^2\le C+C_\sigma d_0^\sigma M^2.
\]
The constants are independent of \(I_0,D\). Choose \(d_0\)
small and absorb. This proves the synthesis lemma. Multiplying
\(Z_\alpha\) by a factor uniformly \(C^{1,\sigma}\) in
\(\alpha\), with no spatial differentiability assumed, preserves
the bound by the one-variable expansion above. In particular
the components of \(n_\alpha\) and
\(\gamma(p,n_\alpha)\) are allowed. For a derivative in (35)
use
\[
 g_\alpha(v)=\int_0^\infty e^{\mathrm i\lambda v}
      \mathrm i\lambda\,\psi(\lambda/D)F(\lambda,\alpha)
                                      \lambda\,d\lambda .
\]
Plancherel gives \(\|g\|\lesssim D^{3/2}\|F\|_2\), so the
factor \(D^{-1/2}\) yields (35) after a fixed finite angular
partition. This argument depends essentially on keeping
\(r_\alpha\) inside \(Z_\alpha\). An arbitrary bounded amplitude,
as permitted in (34), does not pass through this proof.


### Summation and rough angular factors

In fact, with the same cutoff,
\[
 \left\|\chi\sum_D\int a(x,\alpha)r_\alpha
           g_{D,\alpha}(u_\alpha)\,d\alpha\right\|_{2}
 \lesssim_\nu
 \sup_x\|a(x,\cdot)\|_{H^\nu(\mathbb S^1)}
      \left(\sum_D D^{-1}\|g_D\|^2\right)^{1/2},
                    \qquad \nu>1/2.                         \tag{40}
\]
Here \(g_D\) has the support used above. First use \(a=1\)
and finitely many dyadic bands. Redefine \(M\) using the
sum of the profiles and the weighted square sum on the right.
The rectangle estimate (37) and the absorption step apply
verbatim with the new input norm, which squares additively in
disjoint angular intervals. In (38) for bands \(D,E\)
integrate by parts on the higher frequency primitive. The
bound is \(C\max(D,E)^{-1}\|g_D\|\|g_E\|\), since either
choice of primitive leaves a uniformly bounded angular Hilbert
transform. Relative to the two weighted norms the kernel is
\((\min(D,E)/\max(D,E))^{1/2}\), summable in dyadic ratios.
This gives a bound independent of the finite set. Partition
the circle as before. For general \(a\) expand in angular
Fourier series and use Cauchy–Schwarz at each \(x\) with
weights \(\langle k\rangle^{2\nu}\) on the coefficients.
On integrating the other factor use the bound for \(a=1\)
on each modulated input \(e^{\mathrm i k\alpha}g_{D,\alpha}\)
and sum \(\sum_k\langle k\rangle^{-2\nu}\). This proves (40)
and allows completion. The order of the supremum and angular
norm in (40) is important. Consequently (35) sums with the
ordinary squared energy weights for the radial inputs.

## 11. An angular trace on vertex cones

For the reduced operator we need a uniform angular factor
in (40). Pointwise Hölder regularity with exponent \(1/11\)
would be insufficient. We now use the whole past cone of each
point. All estimates in this section are on the original
spacetime and use the actual cone.

Fix a terminal point \((t,x)\), parameterize its backward
rays by terminal angle \(\vartheta\) on one branch and write
\(s\) for elapsed backward time. Quantities in the next
display are pulled back to \((t-s,X(t-s,\vartheta))\).
For \(1/2<\nu<5/8\) the claim is
\[
 \|Lp\|_{H^\nu_\vartheta L^2_s}+
 \|Tp\|_{H^\nu_\vartheta L^2_s}\lesssim_\nu\varepsilon,
                           \qquad 0<s<t.                     \tag{41}
\]
This uses an angular Sobolev norm on the complete family of
generators from a vertex. No spatial derivative of the
unrestricted Hessian is assumed in the data.

### Flux on shrinking sections

For a smooth background, (13)–(14) hold backwards, with
\(|X_\vartheta|=|j|\simeq s\) and
\(|B|\lesssim1\). On a strip \(J_\rho=\{\rho/2<s\le\rho\}
\cap(0,t)\), \(0<\rho\le1\) dyadic, apply the current of
Section 3 on the interiors of the closed wavefronts.
These interiors are smooth moving domains by (14), with
no spatial cutoff required. The spatial unit conormal is
\(n\) up to one fixed sign by continuity and \(X_\vartheta=j e\);
the spacetime conormal with that spatial normalization is
accordingly \(\pm k\), since \(k(L)=0\). The boundary measure
for this normalization is \(ds\,|j|\,d\vartheta\).
Each section is covered by a fixed number of graphs with
uniform slopes by (14) and the direction bound from (3).
Thus the one-coordinate Bernstein estimate for the mismatch
is uniform also on small sections, by extending the projected
integration to the line. Equations (9)–(11) give for each
normalized input there
\[
 \|G z\|_{L^2_{\vartheta,s}(J_\rho)}
      \lesssim\varepsilon \rho^{-1/2}D^{-7/4}
                          (1+\varepsilon\rho D^{1/4})^{1/2},
 \quad G(v,\alpha')=(v+V\cdot\alpha',e\cdot\alpha').           \tag{42}
\]
The two time boundaries are bounded by the full slice energy
even if one of the strips is truncated. The vertex itself is
excluded from each integration.

For \(l=1,2\) put \(Y_D=(Lp_{l,D},Tp_{l,D})=G\partial_l p_D\)
on this cone. On \(D\rho\ge1\), (42) and the same estimate
for the normalized second spatial derivatives give
\[
 \begin{split}
 \|Y_D\|_{L^2_{\vartheta,s}(J_\rho)}
   &\lesssim A_{\rho,D}:=\varepsilon \rho^{-1/2}D^{-5/8},\\
 \|\partial_\vartheta Y_D\|_{L^2_{\vartheta,s}(J_\rho)}
   &\lesssim (D\rho)A_{\rho,D}.                              \tag{43}
 \end{split}
\]
Indeed, differentiating the band at its moving point costs
\(C\rho D\) with its good projection still present. For the
other term use
\[
 |\partial_\vartheta G|\lesssim 1+\rho |Tp|,
 \qquad \|\nabla p_D\|_\infty\lesssim\varepsilon D^{1/4}.
\]
The first inequality follows from
\(\theta_\vartheta=B+C j Tp,\ \partial_\vartheta p=jTp\).
By (2), the contribution is bounded by
\(C\varepsilon D^{1/4}(\rho^{1/2}+
\varepsilon\rho^{5/4})\), at most the second bound in (43).
This term uses the full unprojected band in supremum and
does not assume a flux bound for its bad component.

By interpolation the \(H^\nu_\vartheta L^2_s\) contribution
is bounded by
\(C\varepsilon \rho^{\nu-1/2}D^{\nu-5/8}\).
Both strict signs in the choice of \(\nu\) enter here.
On \(D\rho<1\) use the crude supremum bounds with one extra
factor \(D\rho\) for the spatial differentiation, and the
same bound for the differentiated row. The \(H^1_\vartheta L^2_s\)
contribution is \(O(\varepsilon D^{1/4}\rho^{1/2})\),
summing in these strips to \(O(\varepsilon D^{-1/4})\).
The low ball uses the same argument. Summing proves (41)
for the spatial components.

On each time section the state and physical angle have
uniform \(3/4\) Hölder bounds in the terminal parameter by
(21) applied to the transported rotation, with local lifts
for the angle. Multiplication by such a coefficient is bounded
on \(H^\nu_\vartheta L^2_s\) for \(\nu<3/4\) by the fractional
difference integral. Use the formulas of Section 4 to finish
(41). One can also replace \(\vartheta\) by the optical
parameter \(\alpha\) through the fixed terminal point by the
bi-Lipschitz change from (19). The bounds pass to the traces
of Section 8 by the finite-band convergence and the uniform
estimates, or weak compactness.


### The actual reduced error

For a smooth solution write \(z=B/j\) on a leaf of the adapted
family. By (4), (41) and the initial data \(j=1,B=0\),
\[
 \sup_{t,x}\|z(t,x,\cdot)\|_{H^\nu_\alpha}\lesssim_\nu
 \varepsilon^2.                                               \tag{44}
\]
Here for each terminal point use its backward rays as in (41)
and evolve the two scalar variations forward along them. The
coefficients \(\lambda,\mu\) have \(L^1_s\) norms \(O(\varepsilon)\)
on each ray, with the same bound for their fractional angular
differences measured in \(L^2\) of angle pairs with weight
\(|\alpha-\alpha'|^{-1-2\nu}\) after taking the time integral
of the absolute difference. Indeed (41) uses \(L^2_s\) and
the remaining factors have \(3/4\) modulus. For \(\mathcal K\)
use the product difference, (41) on one factor and (2) on
the other, giving \(O(\varepsilon^2)\) in the same norm.
For \(\beta\) use the angular modulus. Subtract the integral
equations (4) on two rays and use the uniform integrating
factor bounds, \(j\sim1,\ B=O(\varepsilon^2)\). The differences
of \(j\) have bounded fractional seminorm. In the second
equation its difference is multiplied by \(\mathcal K\), so
the differences of \(B\) have seminorm \(O(\varepsilon^2)\).
The quotient and angular change preserve the estimate.

Write \(\Box_P=q^{ab}(P)\partial_{ab}\) for a prescribed
state \(P\). Differentiation of the eikonal equation gives
\(d^2u(X,L)=-r h(X,A)/(2s_0)\) for every \(X\), where \(d^2\)
is the coordinate Hessian. Since \(d^2u(T,T)=rT\Theta\),
\[
 \frac{\Box_p u}{r}
 =\frac{T\Theta}{m}+\frac{h(U,A)}{2s_0}
 =\frac{z}{m}+\frac{C_c Tp_c}{m}+\frac{h(U,A)}{2s_0}
 =\frac{z}{m}.                                               \tag{45}
\]
The cancellation of all the Hessian terms uses
\(h(T,T)=mh(L,U)\). By (40), (44) this proves
\[
 \left\|\Box_p\sum_D \mathcal T_D F_D\right\|_{L^\infty_tL^2_x}
 \lesssim \varepsilon^2
         \left(\sum_D D^2\|F_D\|_2^2\right)^{1/2}              \tag{46}
\]
for unit amplitudes on the box. The leading second derivatives
vanish by the eikonal equation. The assertion for rough limits,
if needed, uses the distributional definition
\(\Box_p v=\partial_a(q^{ab}(p)\partial_b v)-
(\partial_a q^{ab}(p))\partial_b v\). First take finite smooth
radial inputs and pass by \(C^1\) convergence of phases and
strong \(L^2_{\rm loc}\) convergence of coefficient derivatives
from the solved equation. Use completion by (35), (40), (46)
for the derivatives and the residual.

An estimate that loses a half power is easy to obtain in error
here. Using coarea for each direction and then absolute angular
integration gives \(C\varepsilon^2 D^{3/2}\|F_D\|_2\). The
determinant argument and (41) are needed for the stronger
bound just proved. Also (45) is for the reduced operator. In
the linearization one has the extra term
\(\partial_{p_c}q^{ab}(p)h_{ab}\partial_c v\). That term
has no such pointwise cancellation for a general phase.

## 12. Short intervals with flat initial optical data

We now give a separate route from the determinant lemma to
the two energy estimates. The reason to start afresh is to
synthesize arbitrary Cauchy data using the ordinary Fourier
transform at each starting time. For the actual metric,
initial planes are dangerous even on short fixed intervals,
as the example in the earlier geometric note shows. At a
prescribed spatial scale we can smooth the background,
allow a controlled error in its equation and shorten the
interval. We will use the resulting representation only for
a band of the background. The test wave in the eventual
energy argument has no frequency restrictions.

### Bounds for the smoothed equation

Let \(K\ge1\) be dyadic, \(P=p^{K}\) the spatial low pass,
\(h^P=dP\), \(E=q(P):h^P\), and write
\[
 \ell_K=c K^{-3/8},\qquad
 \nu=9/16,\qquad \sigma_0=1/32.
\]
The small constant \(c>0\) is fixed. In this and the following
sections work globally in space with smooth backgrounds as in
(1). For any fixed required integer \(a\ge0\),
\[
 \begin{aligned}
 \|\nabla^a h^P\|_\infty&\lesssim_a \varepsilon K^{a+1/4},\\
 \|\nabla^a E\|_\infty&\lesssim_a\varepsilon^2 K^{a-1/2},
 \qquad\|\nabla^a E\|_2\lesssim_a\varepsilon^2 K^{a-3/2}.
 \end{aligned}                                               \tag{47}
\]
The derivatives denoted by \(\nabla\) are spatial. To check
the low pass residual in detail, use
\(E=q(P):S_K h-S_K(q(p):h)\) with \(S_K\) the low pass.
Replacing \(q(p)\) by \(q(P)\) under the cutoff gives the
two bounds by the high and low input split of (9), using
\(h\in H^{3/4}\). For the low pass commutator, a first moment
alone with the entire \(L^2\) norm of \(h\) would lose a
power. On \(h_{\ge c_1K}\) use that moment and the
\(L^2\) tail \(O(\varepsilon K^{-3/4})\). On lower inputs,
\(c_1\) small, only coefficient frequencies \(\gtrsim K\)
contribute because the cutoff is constant near zero. Their
\(L^2\) bound is \(C\varepsilon K^{-7/4}\). For \(a\) derivatives
the same counts cost \(K^a\). More explicitly, in the first
part apply the differentiated cutoff to the commutator as
a kernel multiplying the coefficient difference, and bound
terms with \(j\ge1\) derivatives on the outside coefficient
by \(C_j\varepsilon K^{j-3/4}\) times the differentiated
low pass of the high input. In the second part use the
\(L^2\) coefficient tail with \(j\) derivatives bounded by
\(C_j\varepsilon K^{j-7/4}\), from the smooth composition
argument of Section 3 with more derivatives. This gives
the \(L^2\) bound for all \(a\). The scaled spatial \(H^2\)
inequality gives the supremum bound. The bottom ball follows
by bounded scales. The symmetry of \(h^P\) is exact.

### Short optical charts and their angular bounds

From any time \(t_0\) solve for both branches of \(q(P)\)
with \(u(t_0,x,\alpha)=x\cdot n(\alpha)\) on the whole plane,
through time \(\ell_K\) or the remaining slab. All the
frame quantities now use \(P\). Along the rays, in place of
(3)–(4), we have
\[
 \begin{split}
 \theta'&=C P'+f,\qquad f=-dm E/(2s_0),\\
 j'&=\beta B+\lambda j,\\
 B'&=(\mu+f_\theta) B+
 j\big(\mathcal K+f\,\partial_\theta C_c\,TP_c+
                         T_x f+f_\theta C_c TP_c\big).
 \end{split}                                                 \tag{48}
\]
Here \(T_x f\) differentiates the state and \(E\) in the
spatial direction \(e\) at fixed angle. Indeed
\(h^P(T,T)=m h^P(L,U)+m E\). Differentiate the new angular
equation and subtract \((C P_y)'\). The radial equation and
the conserved pairings are unchanged. The two diagonal
coefficients are \(O(\varepsilon K^{1/4})\), the lower left
one is \(O(\varepsilon^2 K^{1/2})\), and \(\beta\) is bounded.

For \(j(t_0)=1,\ B(t_0)=-C TP(t_0)\), the transverse
variation of the parallel initial family, integration gives
\[
 j=1+O(\varepsilon\ell_K K^{1/4}),\qquad
 |B|\lesssim\varepsilon K^{1/4},\qquad
 r=1+O(\varepsilon\ell_K K^{1/4}).
\]
Use the variables \(j,K^{-1/4}B\) in Gronwall, then the
equations separately. In particular the whole spatial map
from the initial plane is a smooth diffeomorphism. Its
Jacobian has absolute value \(|j|/r\) by conserved pairings,
and bounded speed makes it proper. A proper local
diffeomorphism of the plane onto the plane is a covering
and hence one-to-one. Surjectivity also follows from closed
and open image. The same calculation as (18) gives the
smooth eikonal. For terminal angle variation at a point,
\(j(t)=0,B(t)=1\). At elapsed backward time \(s\),
\[
 |j|\lesssim s,\quad j=-s\beta(t)+O(\varepsilon s^2 K^{1/4}),
 \quad B=1+O(\varepsilon s K^{1/4}),\quad
 \theta_\vartheta=B+C j TP=1+O(\varepsilon s K^{1/4}).        \tag{49}
\]
Use (48), \(\operatorname{osc}_{[t-s,t]}\beta\lesssim
\varepsilon s K^{1/4}\), and integrate first for \(j\).
The backward initial angle is the inverse parameter, so
\(\partial_\alpha\Theta=1+O(\varepsilon\ell_K K^{1/4})\)
at fixed \(t,x\). Also \(|\nabla_x\Theta|\lesssim
\varepsilon K^{1/4}\) on each phase chart. Indeed vary the
starting point of a backward ray at fixed terminal time
and fixed initial optical parameter. For the component
transverse to \(n\), \(T\Theta=B/j+C TP\) already gives this
bound. The normal component requires a separate argument
given below.


For a general initial position variation \(Y=\partial_v X\),
put \(B_v=\partial_v\theta-C\nabla P\,Y\).
In the derivation of (48) replace \(j TP\) by \(\nabla P\,Y\)
and \(j T_x f\) by \(\nabla_x f\cdot Y\) at fixed angle.
Thus
\[
 |B_v'|\lesssim\varepsilon K^{1/4}|B_v|+
                  \varepsilon^2 K^{1/2}|Y|,\qquad
 |Y'|\lesssim |B_v|+\varepsilon K^{1/4}|Y|.
\]
The initial angle is fixed. Hence for a unit initial variation
\(|B_v|\lesssim\varepsilon K^{1/4}\) and \(Y\) differs from
its initial value by \(O(\varepsilon \ell_K K^{1/4})\).
Invert the position differential to get the asserted full
spatial bound on \(\Theta\).

For application of (40) we check a uniform angular modulus for
\(\partial_\alpha\Theta\). On the backward vertex family,
all coefficients of (48) have angular derivatives bounded
by their respective size bounds above multiplied by
\(C(1+K\ell_K)\). This follows from (47), (49) and
\(|X_\vartheta|\lesssim\ell_K\). Differentiating the integral
equations gives
\[
 |\partial_\vartheta j|\lesssim s(1+K\ell_K),\qquad
 |\partial_\vartheta B|\lesssim
           \varepsilon s K^{1/4}(1+K\ell_K).
\]
For example the forcing in the first equation is at most
\(C(1+K\ell_K)\), and in the second it is bounded by
\(C\varepsilon K^{1/4}(1+K\ell_K)\) since
\(sK^{1/4}\lesssim1\). The additional derivative of \(C j TP\)
obeys the second bound. By interpolation, the inverse angular
derivative differs from 1 in \(C^{\sigma_0}\) by at most
\(C\varepsilon\ell_K K^{1/4}(1+K\ell_K)^{\sigma_0}\),
uniformly bounded. Inversion proves (36) with \(\sigma_0\)
in place of \(\sigma\), which suffices for the determinant
lemma.

### Uniform residual for every radial input scale

For the parallel initial family use the scaled variations
\((j,K^{-1/4} B)\) along the backward rays through any point,
solved forward from \(t_0\). For \(s\le\ell_K\) the system
matrix has size \(C K^{1/4}\), with angular derivative at most
\(C K^{1/4}(1+K s)\) by (49). This crude derivative would cost
too much on the full interval. We improve its angular Sobolev
bound using spatial traces on the backward wavefront with
arclength Jacobian comparable to \(s\).

In detail, any entry \(H_1=h^P\) or \(H_2=\nabla E\) on
that section satisfies, for \(Ks\ge1\),
\[
 \begin{array}{ll}
 \|H_1\|_{L^2_\vartheta}\lesssim
           \varepsilon s^{-1/2},&
 \|H_2\|_{L^2_\vartheta}\lesssim
           \varepsilon^2 s^{-1/2},\\
 \|\partial_\vartheta H_1\|_{L^2_\vartheta}
             \lesssim\varepsilon s^{1/2}K^{3/4},&
 \|\partial_\vartheta H_2\|_{L^2_\vartheta}
             \lesssim\varepsilon^2 s^{1/2}K .
 \end{array}
\]
Use \(|j|\simeq s\), finitely many graph pieces by (49),
and the spatial trace argument (16) on each band of \(H_1\).
For \(H_2\), use (47) and the scaled one-coordinate inequality
\(\|w\|_{L^2(\mathrm{graph})}\lesssim
 K^{1/2}\|w\|_2+K^{-1/2}\|\nabla w\|_2\), also with one
more derivative. For \(H_1\) the first bound alone wastes
low frequencies. Interpolating on each dyadic band \(M\lesssim K\)
with \(Ms\ge1\) gives
\(C\varepsilon s^{\nu-1/2}M^{\nu-1/4}\) in \(H^\nu_\vartheta\).
On \(Ms<1\) use the supremum bound and one angular
derivative costing \(Ms\), then sum. In total, including
\(sK<1\),
\[
 \|h^P\|_{H^\nu_\vartheta}\lesssim
          \varepsilon K^{1/4}(1+sK)^{\nu-1/2},\qquad
 \|\nabla E\|_{H^\nu_\vartheta}\lesssim
          \varepsilon^2 K^{1/2}(1+sK)^{\nu-1/2}.              \tag{50}
\]
For the second assertion interpolate the two bounds directly
and use (47) when \(sK<1\). Undifferentiated \(E\) has the
same estimate with one less power of \(K\), by the identical
trace argument. The state and angle have bounded first
angular derivatives by (47), (49). For products use the
fractional difference inequality with supremum bounds on
the undifferenced factors.

Consequently the matrix in scaled variables has
\(H^\nu_\vartheta\) norm bounded by
\(C K^{1/4}(1+K\ell_K)^{\nu-1/2}\), with an additional
\(\varepsilon\) in all entries except the upper right.
The scaled initial value is bounded in the same angular
space by \(C(1+K\ell_K)^{\nu-1/2}\), using (50) on the
initial section. Subtract the integral equations at two
angles, using the uniform pointwise bounds for the solutions
and the \(L^1_t L^\infty_\vartheta\) bound for the matrix.
This gives the same angular estimate for the scaled solution,
with \(\varepsilon\) on its second entry. In the analogue
of (45) the only extra term in \(\Box_P u/r\) is
\(-aE/(2s_0)\), from \(h^P(T,T)\). Hence
\[
 \sup_{t,x}\|\Box_P u/r\|_{H^\nu_\alpha}
 \lesssim\varepsilon K^{1/4}(1+K\ell_K)^{\nu-1/2}
 \lesssim \varepsilon K^{5/16}.                              \tag{51}
\]
In the last inequality we used \(1/4+(\nu-1/2)=5/16\).
This bound holds for the phase itself. It is uniform in the
radial frequency to be synthesized.

### Global energy representation on a short interval

In (40) one may now use the whole spatial plane. Take a
cutoff on a ball of radius \(R\ge1\) with first derivative
\(O(1/R)\). The coarea bound for each of the two factors in
(38) costs \(O(R^{1/2})\) in place of a fixed constant because
\(\partial_{n(\alpha)}u\) is uniformly positive. This is
paid for exactly by the derivative of the cutoff. The angular
absorption is independent of \(R\); let \(R\) tend to infinity.
Here we use (40) also for all positive dyadic radial scales
below one. Its proof was homogeneous in the band size and
the same dyadic ratio summation applies.

Denote by \(W(t,t_0)(f,g)\) the sum on the two branches of
optical plane waves
\[
 (2\pi)^{-2}\sum_\pm\int_{\mathbb R^2}
 e^{\mathrm i|\xi|u_\pm(t,x,\arg\xi)}
                                A_\pm(\xi)\,d\xi .
\]
Choose \(A_++A_-=\widehat f\). At the starting time the
other trace requires
\[
 \operatorname{Op}\!\big(\sqrt{H(P(t_0,x))[n,n]}\big) w
       = g-b(P(t_0,x))\cdot\nabla f,\qquad
 \widehat w=\mathrm i|\xi|(A_+-A_-).
\]
The operator here is left quantized, with \(n=\xi/|\xi|\).
It is a small bounded perturbation in \(L^2\) of the
invertible constant-state multiplier. Indeed expand the
difference in angular Fourier series. Its coefficients have
summable supremum bounds \(O(\varepsilon)\) by two angular
derivatives and each Fourier multiplier has norm one.
Thus the amplitudes exist and
\(\||\xi|A_\pm\|_2\lesssim\|\nabla f\|_2+\|g\|_2\).
Work in homogeneous energy modulo constants. With \(d\)
denoting the full spacetime gradient, (40) and (51) imply
\[
 \|d W(t,t_0)(f,g)\|_2+
 K^{-5/16}\|\Box_P W(t,t_0)(f,g)\|_2
                   \lesssim\|\nabla f\|_2+\|g\|_2 .          \tag{52}
\]
Use the radial profiles of (35) on a dyadic partition,
with total input square bounded by \(C\||\xi|A_\pm\|_2^2\).
For the gradient use the angular Lipschitz bound on \(k\).
Approximation by smooth annular amplitudes defines the
gradients continuously in time in \(L^2\). For these dense
inputs one can first use ordinary nonstationary radial
and angular integration at spatial infinity for each fixed
smooth metric and compact time interval. In fact
\(u=x\cdot n(\alpha)+O(1)\) and
\(\partial_\alpha u=X(t_0)\cdot e(\alpha)
=x\cdot e(\alpha)+O(1)\) by angular transport. Higher
parameter derivatives have at most linear growth by smooth
bounded ray equations on the interval. Thus repeated
integration by parts gives an integrable square majorant
for fixed inputs. Uniform energy bounds then justify completion.
The same argument gives measurability in the starting time,
using the Neumann series for the starting data.

Every smooth solution \(w\) of \(\Box_P w=F\) of finite
energy on \([a,b]\) of length at most \(\ell_K\) has there
the representation in derivatives
\[
 w(t)=W(t,a)(w(a),w_t(a))+\int_a^t W(t,s)(0,G(s))\,ds,
 \quad
 \|G\|_{L^1L^2}\lesssim
 \|F\|_{L^1L^2}+\varepsilon K^{5/16}(b-a)\|dw(a)\|_2 .        \tag{53}
\]
To see this, applying \(\Box_P\) to the integral gives
\(-G(t)\) plus the integral of the residual operators since
\(q^{00}=-1\). Their \(L^1L^2\) operator norm is at most
\(C\varepsilon K^{5/16}\ell_K\) by (51)–(52), less than
\(1/2\) for the chosen small constants. Solve by a Neumann
series. The distributional calculation follows first for
smooth inputs by integration on the time triangle and then
by density. Uniqueness for this smooth-coefficient energy
problem follows from the usual symmetric energy and spatial
regularization. Equivalently commute a spatial approximate
identity through the Lipschitz principal part in the first
order system. The commutators are uniformly bounded from
\(L^2\) to \(L^2\) by the first kernel moment with one
derivative and converge to zero by density. This proves
(53) without a frequency restriction on the forcing.


## 13. A null product with an unrestricted test wave

Use the collection
\[
 \mathcal N_q(\xi,\eta)=
 \big(q(\xi,\eta),(\xi_a\eta_b-\xi_b\eta_a)_{a<b}\big).
\]
Use \(q=q(p(t,x))\) unless otherwise indicated. For a smooth
finite-energy scalar test \(v\) on the original slab write
\[
 A(v)=\|dv\|_{L^\infty L^2}+\|\Box_p v\|_{L^1L^2},
 \qquad
 B(v)=\sum_{a=0}^2\|\mathcal N_q(dp_a,dv)\|_{L^2_{t,x}}.
\]
The principal estimate, including translations \(y\in\mathbb R^2\),
is
\[
 \boxed{\quad
 \|\mathcal N_q(dp_{a,K}(t,x-y),dv(t,x))\|_{L^2_{t,x}}
 \lesssim\varepsilon K^{-1/16}(1+K|y|)\, A(v).
 \quad}                                                       \tag{54}
\]
There is no derivative of \(dv\) in this bound other than
the reduced equation in the norm of the test. We give details
since using an unweighted restriction of the bad derivative
of \(v\) to an approximate characteristic would invalidate it.

### Algebra and the energy current

We use two elementary algebraic observations. A polynomial
homogeneous of degree \(r\) vanishing on the Lorentz cone is
a multiple of \(q(\xi,\xi)\), with smooth bounded dependence
on the coefficients on a compact chart. Divide in the time
variable by the normalized quadratic. The linear remainder
vanishes on both distinct roots at every nonzero spatial
frequency, hence identically. Next, for a multilinear
coefficient evaluated on one symmetric \(h\) and one or
two copies of a covector \(w\), suppose the polynomial at
\(h=\xi\otimes\xi,\ w=\xi\) vanishes on the cone. Its absolute
value is bounded by
\[
 C\left(\sum_a|\mathcal N_q(h_{a\cdot},w)|
                  +|q:h|\,|w|\right)|w|^{r-3},\quad r=3,4.   \tag{55}
\]
Indeed a permutation of indices to symmetrize changes the
expression by exterior products, since interchanging an index
of \(h\) with one of \(w\) yields such a product. The symmetric
part is the symmetrization of a multiple of \(q\) by the
division argument. Any contraction can be moved to the two
indices of \(h\) by the same exchanges. This also proves the
bound with smooth uniform constants for variable coefficients.

Take the current of Section 3 with \(z=dv,\ p\) in place of
\(p^D\). Its divergence satisfies
\[
 |\partial_a J^a|\lesssim |dv|
         \left(|\Box_p v|+\sum_c|\mathcal N_q(dp_c,dv)|\right).
                                                                    \tag{56}
\]
The principal residual row is \(-\Box_p v\), with the other
two zero. The coefficient derivative is linear in \(h\) and
quadratic in \(dv\). To apply (55), test \(h=k\otimes k\),
\(dv=k\) on each branch. It is the derivative in state
direction \(k\) of
\(k^t A_0(p)(\gamma-B(n,p))k\) with the covector fixed.
The derivative on \(A_0\) vanishes by the eigenvector
equation. The derivative of \(B(n,p)k\) is zero since the
top component differentiates to \(dq[k](k,k)=0\) and the
lower components use the vanishing curl. This proves (56)
as \(q:h=0\). Set
\[
 H_v^2=A(v)^2+A(v)B(v).
\]
Thus the integral of the absolute divergence over any part
of the slab, plus any slice energy, is \(O(H_v^2)\) since the
whole time length is at most one. We have not yet used a
bound on \(B(v)\). It is finite for smooth backgrounds.

### Averaging the error on shifted optical leaves

On a short interval of Section 12 use a phase of \(q(P)\)
with either branch and arbitrary initial time at the left
end or later, restricted to its forward portion \(J\).
For a fixed spatial translation \(z\), use the leaf
\(u(t,x-z,\alpha)=a_0\). Write \(k_z=(\gamma,n)\) there
for the smoothed conormal with unit spatial part. The
coefficient discrepancy between \(p(t,x)\) and \(P(t,x-z)\)
is at most
\[
 \Delta(z)=C\varepsilon K^{-3/4}(1+K|z|)^{3/4}.
\]
The signed flux of the true current on this leaf is bounded
below by
\(c_2 |\mathcal N_q(k_z,dv)|^2-C\Delta(z)|dv|^2\).
In fact for the frozen smoothed state the two forms have
common kernel \(\mathbb R k_z\) as in (11). Replacing the
matrices and the metric in the null form gives this inequality,
using also the uniform boundedness of the states. Integrate
(56) to one side of the moving graph, truncating at infinity
and passing to the limit. The flux is measured with spatial
arclength times \(dt\). Multiply by \(|g(a_0)|^2\), integrate
in \(a_0\), and use \(r\sim1\). This gives for any scalar
profile \(g\)
\[
 \int_{J\times\mathbb R^2}|g(u_z)|^2
                  |\mathcal N_q(k_z,dv)|^2
 \lesssim H_v^2\|g\|_2^2+
 \Delta(z)\int_{J\times\mathbb R^2}|g(u_z)|^2 |dv|^2,           \tag{57}
\]
where \(u_z=u(t,x-z,\alpha)\). One may first take smooth
profiles. In deriving the bound one uses the signed flux
before integration and the positive term on its lower bound.

Average in \(z\) with a nonnegative kernel bounded by
\(C_M K^2(1+K|z-y|)^{-M}\) for a sufficiently large fixed
\(M\). For fixed \(t,x,\alpha\),
\[
 \int K^2(1+K|z-y|)^{-M+1}|g(u_z)|^2\,dz
                        \lesssim K\|g\|_2^2.
\]
Integrate first in direction \(n(\alpha)\) by the positive
normal derivative, then transversely. Consequently the last
term of (57) after averaging is bounded by
\[
 C\varepsilon K^{1/4}|J|(1+K|y|)^{3/4}
                              A(v)^2\|g\|_2^2.
\]
This is affordable on \(|J|\le c K^{-3/8}\). The same averaging
without the discrepancy bounds the integral of the unprojected
product by \(C K|J| A(v)^2\|g\|_2^2\).
These arguments use the spatial averaging of the background
projection. They require no spatial cutoff on \(v\).

### Filtering the optical input

Let \(S\) be a smooth spatial projection or enlargement
at scale \(K\) with Schwartz kernel at that scale. For
\(W\) of (52) and its restriction to \(J\), we claim
\[
 \|\mathcal N_q((S dW)(t,x-y),dv(t,x))\|_{L^2(J\times\mathbb R^2)}
 \lesssim (1+K|y|) K^{1/2} H_v
                       (\|\nabla f\|_2+\|g_{\rm in}\|_2),     \tag{58}
\]
where \(g_{\rm in}\) is the second datum of \(W\).
Decompose the radial input dyadically at all scales \(D\).
For each angle the differentiated profile is
\(r k\,g_\alpha(u)\) with
\(\|g_\alpha\|_2\lesssim D^{1/2} a_D(\alpha)\), where
\[
 a_D(\alpha)^2=\int_{\lambda\sim D}
       |\lambda A(\lambda n(\alpha))|^2\lambda\,d\lambda .
\]
For \(D\le K\), use Cauchy–Schwarz in the convolution against
the absolute kernel, then (57) with the kernel average.
The bound for this angle is \(C(1+K|y|)H_v D^{1/2}a_D(\alpha)\).

For \(D>K\) one must gain a radial primitive without losing
the good projection. At the translated point, with spatial
derivative in the fixed direction \(n_*=n(\alpha)\), write
\[
 r k\,g_\alpha(u)
       =\frac{k}{n\cdot n_*}\partial_{n_*}G_\alpha(u),
       \qquad G_\alpha'=g_\alpha .
\]
Integrate by parts inside the convolution, keeping \(dv(t,x)\)
outside. The derivative of the kernel costs \(K\) with the
good direction retained. The derivative of \(k/(n\cdot n_*)\)
costs \(C\varepsilon K^{1/4}\) by Section 12 and (47).
For it use the unprojected averaged estimate. Thus the
previous angular bound is multiplied by at most
\[
 C D^{-1}(K+\varepsilon K^{1/4}(K|J|)^{1/2})\lesssim K/D .
\]
This step allows arbitrarily high radial inputs to give much
lower spatial outputs. Integrate in angle by Cauchy–Schwarz
and sum by
\(\sum_D D\min(1,K/D)^2\lesssim K\).
The amplitude bounds of (52) prove (58). The proof extends
to energy inputs by density, since the filtered derivatives
also converge in spatial supremum by Bernstein at fixed \(K\).

### Apply the representation to the background

For \(w=p_{a,K}\) on any short interval,
\[
 \|dw\|_{L^\infty L^2}\lesssim\varepsilon K^{-3/4},
 \qquad \|\Box_P w\|_{L^\infty L^2}
                         \lesssim\varepsilon^2 K^{-1/2}.     \tag{59}
\]
The first assertion includes time by the equation. For the
second one can differentiate \(\Box_P S_K\phi=E\) for
spatial derivatives, but a direct band argument covers all
three components. Indeed
\(\Box_p p_a=-dq[\partial_a p]:h\). Each factor of the
product is bounded in \(H^{3/4}\) by \(C\varepsilon\),
including smooth coefficient multiplication. Products then
have band \(L^2\) size \(C\varepsilon^2 K^{-1/2}\).
For separated bands put the lower through \(K\) in supremum
at cost \(C\varepsilon K^{1/4}\). For comparable bands at
\(D\gtrsim K\) put one in supremum and one in \(L^2\) to
sum \(C\varepsilon^2D^{-1/2}\).

In the commutator with the projection of \(p_a\), only
second derivatives with at least one spatial index occur
since \(q^{00}=-1\). At input \(D\) these have bounds
\(C\varepsilon D^{1/4}\) in \(L^2\) and
\(C\varepsilon D^{5/4}\) in supremum. Through \(C K\),
the commutator with \(q(P)\) costs the first kernel moment
times \(C\varepsilon K^{1/4}\) and the input \(L^2\) bound.
The coefficient difference \(q(p)-q(P)\) costs
\(C\varepsilon K^{-3/4}\) in supremum. Above \(C K\)
the coefficient must have frequency comparable to the
input, costing \(C\varepsilon D^{-7/4}\) in \(L^2\)
against the input supremum. This proves (59).

Apply (53) and (58) with \(S=1\) on the band of \(w\)
and supported on its fixed enlargement, including a low
ball for \(K=1\). Minkowski for the time integral and
\(\ell_K K^{1/4}\lesssim1\) give the bound
\(C(1+K|y|)\varepsilon K^{-1/4} H_v\) on each short interval.
There are at most \(C K^{3/8}\) intervals. Square summation
in time gives \(K^{-1/4+3/16}=K^{-1/16}\). With \(y=0\),
summing in \(K\) gives
\[
 B(v)\lesssim\varepsilon\big(A(v)^2+A(v) B(v)\big)^{1/2}
                  \lesssim\varepsilon A(v)
\]
where the last conclusion follows by solving the inequality
for \(B(v)\). Substitution proves (54). All estimates were
for the background obeying (1). No derivative of a rough
optical solution was invoked in this proof.


## 14. The two integrated energy estimates

First, (56) and \(B(v)\lesssim\varepsilon A(v)\) imply
\[
 A(v)\lesssim \|dv(0)\|_2+\|\Box_p v\|_{L^1L^2}.              \tag{60}
\]
Indeed integrate the current to each slice, use positivity
of \(J^0\), and absorb the small quadratic term. The drift
of the linearization
\[
 \mathcal L v=\Box_p v+dq(p)[dv]:h
\]
satisfies \(\|dq[dv]:h\|_{L^1L^2}\lesssim B(v)\) by (55),
nullity and \(q:h=0\). Thus
\[
 A(v)\lesssim\|dv(0)\|_2+\|\mathcal L v\|_{L^1L^2}.            \tag{61}
\]
This is the desired smooth variation bound. It also gives
bounds for lower frequency variations against arbitrarily
high backgrounds. The input is the gradient of the varying
potential, with both traces, and no positive Sobolev weight
on that gradient.

For the solution let \(v_D=\phi_D\), so \(dv_D=p_D\).
After affine subtraction the symbol is simply translated
in state. Write \(A_D=A(v_D)\). Take weights \(m_D>0\)
with \(m_1\simeq1\) and uniform constants in
\[
 (D/N)^{7/4}\lesssim m_D/m_N\lesssim (D/N)^5,\qquad D\ge N .
\]
We prove
\[
 \left(\sum_N m_N^2 A_N^2\right)^{1/2}
 \lesssim \left(\sum_N m_N^2\|p_N(0)\|_2^2\right)^{1/2}.       \tag{62}
\]
This gives the integrated a priori bound and uniform control
of tails. It allows the full range of weights used for the
smooth bootstrap and compactness in Paper III.

### Product estimates used for the commutator

Write \(h_D=d p_D\). We will need
\[
 \|q(p):h_D\|_{L^\infty_{t,x}}\lesssim\varepsilon^2D^{-1/2},
 \quad \|h_D\|_\infty\lesssim\varepsilon D^{1/4},\quad
 \|h_D\|_{L^1L^2}\lesssim D A_D .                             \tag{63}
\]
For the first bound subtract the low pass bounds (47) at
the two neighboring scales, adding the differences between
the full and smoothed coefficients against \(h^P\).
The second is Bernstein, and for the third use the spatial
derivatives of \(dv_D\) and the solved equation with source
\(\Box_p v_D\), part of \(A_D\). The first two include the
bottom ball using (47).

Here are two uses of (54) on products with translated factors.
Constants in what follows can be multiplied by a fixed
polynomial in \(1+N|y|\) for shifts of size at most \(|y|\)
when the lower scale is \(\lesssim N\). This is harmless
inside the Schwartz kernel at scale \(N\). We give the
precise reasoning.

* If \(D\lesssim N\), \(K\gtrsim D\), then
\[
 \|dq(p(x))[p_K(x-z)]:h_D(x-y)\|_{L^1L^2}
 \lesssim (1+N|y|+N|z|)^2\varepsilon D^{-1/16} A_K            \tag{64}
\]
  for translations \(y,z\). Indeed translate to the point
  \(x-z\) of the test \(v_K\). Replace the coefficient of
  the cubic contraction by its value there and apply (55).
  The null products are controlled by (54) with shift \(y-z\).
  For the trace use (63) and the difference between the
  metrics at the two points. Both coefficient errors are
  bounded using (6) by \(C\varepsilon(|y|+|z|)^{3/4}\)
  times \(C\varepsilon D^{1/4} A_K\). This is sufficient
  since \(D\lesssim N\). The same proof without shifts works
  for any \(D,K\), with no relation to \(N\).
* If \(K\le D\lesssim N\), \(l=1,2,\ |z|\le |y|\), then
\[
 \|dq(p(x))[\partial_l p_K(x-z)]:h_D(x-y)\|_{L^1L^2}
       \lesssim (1+N|y|)^2\varepsilon K^{-1/16}D A_D.         \tag{65}
\]
  This time translate to \(x-y\). Replacing the coefficient
  costs \(C\varepsilon^2 |y|^{3/4}K^{1/4}D A_D\) by (63).
  Use (55) with \(w=\partial_l p_K=dp_{l,K}\) and symmetric
  matrix \(h_D\). The trace factor costs
  \(C\varepsilon K^{1/4}\|\Box_p v_D\|_{L^1L^2}
     \lesssim\varepsilon K^{-1/16}D A_D\).
  For spatial rows \(h_{j\cdot,D}\), use
  \(\partial_j dv_D\) as a spatial convolution on \(dv_D\)
  with differentiated kernel on an enlarged band of scale
  \(D\). This costs \(D\) in absolute kernel mass. Move the
  coefficient of the metric null form to the point of the
  translated \(dv_D\) inside the integral. For the shift \(z'\)
  of this last convolution the error is bounded before kernel
  integration by \(C\varepsilon^2|z'|^{3/4}K^{1/4} A_D\).
  The remaining term uses (54) for \(v_D\) with relative
  shift of size at most \(|y|+|z|+|z'|\). The factor
  \(1+K|z'|\) is paid by the differentiated kernel. This
  proves the bound for all spatial rows.
  
  For clarity the time row can be eliminated algebraically.
  Write \(h_{0i,D}=h_{i0,D}\) and solve the trace for
  \(h_{00,D}\). Exterior products \(w_0h_{0i,D}-w_i h_{00,D}\)
  can also be estimated as follows, with \(q^{00}=-1\).
  Modulo errors bounded by the spatial-row exterior products,
  \[
   w_i h_{00,D}
   = 2b^j w_0 h_{ij,D}+q^{jk}w_j h_{ik,D}-w_i(q:h_D).
  \]
  In the first term one uses \(w_i h_{j0,D}=w_0 h_{ji,D}\).
  The metric product \(q(w,h_{i\cdot,D})\) controls
  \(-w_0h_{i0,D}+2b^j w_0 h_{ij,D}+q^{jk}w_j h_{ik,D}\)
  modulo the same spatial exterior products. This bounds the
  time-space exterior products. The purely spatial exterior
  products with row zero are bounded by
  \(w_i h_{j0,D}-w_j h_{i0,D}\) and the same exchanges.
  Finally \(q(w,h_{0\cdot,D})\) equals
  \(w_0(q:h_D)\) modulo the available exterior products.
  Thus no derivative of the test wave's equation is required.

### The sum over low and high inputs

Let \(\Delta_N\) denote the spatial band operator with kernel
\(k_N\). By the equation
\[
 \Box_p v_N=[q(p),\Delta_N]:h .
\]
First use \(h_D\) with \(D\le C_0 N\), \(C_0\) a fixed large
constant. In the kernel integral expand
\[
 q(p(x))-q(p(x-y))
 =dq(p(x))[p(x)-p(x-y)]+O(\varepsilon^2|y|^{3/2}).
\]
The chart is chosen convex for this expansion. By (63) the
total contribution of the remainder to the \(L^1L^2\) bound
is at most
\(C\varepsilon^2 N^{-3/2}\sum_{D\le C_0N}D A_D\).
This estimate alone does **not** suffice after weighting
if \(D\ll N\). The following refinement is necessary.

When \(D<c_0 N\) for a small fixed \(c_0\), the outside
coefficient term vanishes since \(\Delta_N h_D=0\).
Only frequencies \(\gtrsim N\) of \(q(p)\) matter in the other
term. More generally for \(D>C_0 N\) only frequencies
\(\gtrsim D\) matter there. For both cases put
\(M=\max(N,D)\), and take a smooth high pass
\(R_M=1-S_{\kappa M}\), with small fixed \(\kappa\) so that
\[
 \Delta_N(q(p):h_D)=\Delta_N((R_M q(p)):h_D).
\]
By increasing the separation constants we may assume
\(\kappa M\ge1\) in these separated cases. For such a high pass
\[
 R_M q(p)=dq(p)[R_M p]+\mathcal E_M,\qquad
 \|\mathcal E_M(t)\|_2
 \lesssim \varepsilon M^{-3/4}
  \sum_{J\ge c_3 M}\|p_J(t)\|_2
       +\text{contribution from lower bands}.                 \tag{66}
\]
We specify the lower bands and verify the bound next. The
point is to place the weight on an input of sufficiently
large scale also in the quadratic remainder.

For all scales the following uniform substitute for (66) holds,
with any fixed integer \(b_0>6\),
\[
 \|\mathcal E_M(t)\|_2
 \lesssim_{b_0}\varepsilon M^{-3/4}
 \left(\sum_{J\ge c_3 M}\|p_J(t)\|_2+
  \sum_{J<c_3 M}(J/M)^{b_0-3/4}\|p_J(t)\|_2\right).           \tag{67}
\]
Here is the check. Choose \(c_3\) small compared to \(\kappa\).
Telescope in the low passes through a largest \(J_*\sim c_3 M\)
so small that \(R_M p^{J_*}=0\). On adding the tail \(P_>=p-p^{J_*}\),
Taylor expand at \(p\). The quadratic term costs
\(C\varepsilon M^{-3/4}\|P_>\|_2\). Commuting \(dq(p)\)
past \(R_M\) on \(P_>\) costs the same by its \(3/4\) Hölder
bound and a kernel moment. For the low part telescope
\(q(p^{J_*})-q(0)\). Each increment has the form
\(a_J p_J\) with \(a_J\) an average of \(dq\) at intermediate
states. Its coefficient needs frequency \(\gtrsim M\) to
survive \(R_M\). For \(b_0\ge1\),
\(\|\nabla^{b_0}a_J\|_\infty
 \lesssim_{b_0}\varepsilon J^{b_0-3/4}\)
by the product rule and the band bounds, including the
bottom increment. Hence the coefficient tail costs at most
\(C_{b_0}\varepsilon M^{-b_0}J^{b_0-3/4}\) by smooth spatial
projection. This proves (67) with immaterial fixed adjustments
of the cutoff between the two sums. Bounded transition scales
can be included with a change of constants.


Choose \(\kappa\) dyadic. Then \(R_M p\) is exactly the
sum of bands \(K>\kappa M\). Use (64) at zero shifts and
the \(L^2\) boundedness of \(\Delta_N\) for the linear term.
The contribution of each separated pair \(N,D\) to
\(\|\Box_p v_N\|_{L^1L^2}\) is at most
\[
 C\varepsilon D^{-1/16}\sum_{K>\kappa M} A_K
 +C\varepsilon^2 D^{1/4}M^{-3/4}
           \sum_{J\ge1}\min(1,(J/M)^{b_0-3/4}) A_J .         \tag{68}
\]
The second term follows from (67) and the supremum bound
on \(h_D\). For \(D<c_0 N\) the sum of \(D^{-1/16}\)
is bounded and the sum of \(D^{1/4}N^{-3/4}\) is
\(O(N^{-1/2})\). For \(D>C_0 N\) put \(M=D\).
Before summing over such \(D\), the two weighted sums from
inputs \(K,J\) to \(M\) are bounded on \(\ell^2\) after
multiplication by \(m_M\). Indeed above \(M\) the weight
ratio decays with exponent \(7/4\), and below \(M\)
the exponent \(b_0-3/4-5\) is positive. The sum from \(M\)
down to \(N\) is bounded by the same \(7/4\) decay.
This accounts for inputs arbitrarily larger than the output.

It remains to use the Taylor expansion only for \(D\sim N\)
in the fixed intervening range. The remainder there costs
\(C\varepsilon^2 N^{-1/2}\sum_{D\sim N}A_D\).
For \(K\ge D\) in the linear term use (64) twice for the
two terms of the state difference. For \(K<D\) write
\[
 p_K(x)-p_K(x-y)=
        y^l\int_0^1 \partial_l p_K(x-sy)\,ds .
\]
Use (65) and the first moment of the kernel to cancel \(D\)
up to the fixed ratio \(D/N\). The factors polynomial in
\(1+N|y|\) are integrable against the rescaled Schwartz
kernel. The bound for each such \(D\) is
\[
 C\varepsilon\left(D^{-1/16}\sum_{K\ge D} A_K
                   + A_D\sum_{K<D} K^{-1/16}\right).
\]
Both terms are summable after weighting in the stated sense.
This includes \(N=1\) with its low ball. Altogether
\[
 \left(\sum_N m_N^2\|\Box_p v_N\|_{L^1L^2}^2\right)^{1/2}
                 \lesssim\varepsilon
                       \left(\sum_N m_N^2 A_N^2\right)^{1/2}.
\]
The sums are finite for smooth Sobolev solutions, using the
polynomial upper weight bound and higher smooth norms only
for finiteness. Applying (60) and absorbing proves (62).

## 15. Logical scope of the energy argument

Sections 10 and 12–14 give a candidate geometric replacement
for the smooth bounds used in Paper III. More precisely the
determinant lemma requires a bi-Lipschitz angular map with
uniformly Hölder first angular derivative, a spatial gradient
\(r n\) with \(r\sim1\), and the graph and box bounds in its
proof. Section 12 verifies these hypotheses independently
on the short intervals. The derivation of (48) uses the
identities of Section 1. The proof of (47) uses only the
elementary band estimates of Section 3. Sections 2, 4–9
and 11 are unnecessary for (60)–(62). In particular the
short-time proof does not use the full-metric geometric
theorem or the low-frequency replacement in Section 7.
It uses neither the Weyl calculus nor a trilinear energy.

The inequalities (61)–(62) are integrated solution bounds
and do not supply the pointwise differential inequalities
for the particular energies of Paper III. They give all
of the following implications on the same small-state chart.
Here is the continuation argument to specify the quantifiers.

* Fix a sufficiently small bootstrap value in (1). By (62)
  with \(m_D=D^{7/4}\), sufficiently small smooth initial
  states stay strictly below half that value on any part
  of the unit interval on which the bootstrap holds. For
  continuation apply (62) with \(m_D=D^5\) as well. The usual
  smooth strictly hyperbolic existence and continuation theorem
  applies to the symmetric system of Section 3. For clarity
  its spatial curl satisfies
  \(\partial_t(\partial_1p_2-\partial_2p_1)
     =\partial_l(b^l(\partial_1p_2-\partial_2p_1))\).
  This follows by writing the two curl corrections as
  \(-b^2(\partial_1p_2-\partial_2p_1)\) and
  \(b^1(\partial_1p_2-\partial_2p_1)\).
  Zero initial curl persists. The scalar is recovered from
  \(\phi(t)=F+\int_0^t p_0\,ds\), with \(\nabla\phi=p_{\rm sp}\)
  by the kinematic equations. For higher smooth orders
  the usual differentiated symmetric estimate continues them
  once \(H^5\) is bounded. Only the state is assumed small.
* On a straight segment of compatible smooth initial states
  in the small ball, differentiate the smooth flow. This can
  be done in lower smooth norms on closed subintervals by
  subtracting the smooth equations, using the symmetric
  estimate first on differences and then on the remainder
  after subtracting the linearization. The latter has zero
  data and a source quadratic in the size of the increment
  by the smooth product rule with two spare spatial
  derivatives. The constants in that justification can
  depend on high norms of the segment. The resulting bound
  (61) on the derivative in \(L^2\) is uniform. Integrating
  along the segment gives \(L^2\) Lipschitz stability of the
  state with no support condition.
* For any converging sequence of initial states in \(H^{7/4}\),
  choose dyadic block boundaries \(D_j\) increasing with
  \(j\) so the squared \(H^{7/4}\) tail above \(D_j\) is at
  most \(2^{-4j}\) uniformly in that sequence. On block \(j\)
  choose weight \(m_D=2^j D^{7/4}\), starting at \(j=0\).
  The ratios obey the stated bounds since successive dyadic
  weights increase by at most \(2^{11/4}\). Thus (62) gives
  uniform vanishing tails on the full interval. Combining
  with \(L^2\) stability proves strong convergence in
  \(C_t H^{7/4}\) for smooth approximations and independence
  of the sequence. Smooth approximations of a rough sequence
  can be chosen by spatial mollification for each member
  and the same weighted bound follows by taking limits.
  This proves continuous dependence, also by the same
  low frequency and tail argument. With potential traces
  converging in \(H^{11/4}\times H^{7/4}\), integrate \(p_0\)
  to recover the missing \(L^2\) of the potential. The
  resulting convergence is in
  \(C_tH^{11/4}\cap C^1_t H^{7/4}\), including both traces.
  The equation passes by the multiplier estimates in Section 3.
  In particular exact spatial mollifications of both data
  have the common interval and convergence. Higher state
  orders up to any fixed \(r<5\) follow with the same tail
  argument by increasing the block spacing if needed. Above
  that range classical persistence from a bounded \(H^r\)
  state with \(r>2\) applies.


### Uniqueness in the continuous class

Here and for localization we give the flow argument explicitly.
Denote the small state flow by \(\mathcal S_t\) and the
right side of the first order system on compatible states
by \(\mathcal F\). Choose a speed \(V\) strictly above
\(\sup_{p,n}(|b\cdot n|+\sqrt{H[n,n]})\) on the compact
charts in use. For concentric balls \(B_1\Subset B\) with
radii separated by more than \(VT\), \(T\le1\), the derivative
of the smooth flow satisfies
\[
 \|D\mathcal S_t(P_0)z\|_{L^2(B_1)}
                 \le C\|z\|_{L^2(B)},\qquad t\le T.            \tag{69}
\]
Cut off the variation by writing \(z=(g,\nabla f)\) and
replacing it by \((\chi g,\nabla[\chi(f-f_B)])\), where \(f_B\)
is the ball average. Use a cutoff supported inside \(B\)
and equal to one on a neighborhood of the closed \(VT\)
enlargement of \(B_1\). Its full \(L^2\) norm is controlled
by Poincaré. Smooth finite propagation for the linearized
system and (61) give (69). Indeed integrate its symmetric
energy on shrinking balls. The boundary has the correct sign
by the eigenvalues of Section 3, and smooth lower order terms
are absorbed by Gronwall only for this domain of dependence
assertion. Segment integration gives the corresponding local
Lipschitz bound on the two small flows also for rough data.

Let \(P(t)\) be a curl-free state path in the open small ball
in \(C_t H^{7/4}\cap C_t^1H^{3/4}\), solving \(P_t=\mathcal F(P)\)
on \(B\) only. Smooth it in space to \(P^\delta\).
For the smooth path, at \(0\le r\le t\le T\),
\[
 \frac{d}{dr}\mathcal S_{t-r}(P^\delta(r))
  =D\mathcal S_{t-r}(P^\delta(r))
              [P^\delta_r-\mathcal F(P^\delta)](r).
\]
The time derivative of the smooth evolution solves the
linearized equation started at its generator. The bracket
is an allowed compatible direction, since its spatial part
is a gradient. Integrate (69) applied to this formula.
The residual converges to zero in \(C_t L^2(B)\) by convergence
of the mollifications in both path norms and the multiplication
bound of Section 3. Thus \(P(t)=\mathcal S_t P(0)\) on \(B_1\).
The same argument works globally with (61). Every continuous
endpoint solution has the stated path regularity by the solved
equation. For data sufficiently small that the constructed
solution remains in half the small ball, a competing solution
cannot first exit it, by continuity and this identity. The
initial potential fixes the additive constant by integration.

### Localizing without an assumption on support

Fix admissible full-space potential data with initial state
range closure \(K_0\) compactly inside an open set of nullity.
The closure includes zero. Work on a compact neighborhood
inside that set, translating the symbol by \(p_*=(G(y),\nabla F(y))\)
for each center \(y\). The constants above are uniform for
these translated symbols. Choose the small-data radius also
so the evolved perturbations are strictly inside the state
margin. With \(x=y+RX,\ t=R\tau,\ R\le1\), use the two data
\[
 \chi(X)\frac{F(y+RX)-F(y)-R\nabla F(y)\cdot X}{R},
 \qquad \chi(X)(G(y+RX)-G(y)),
\]
where \(\chi=1\) through radius four and vanishes outside
radius five. Their norms are at most
\(C R^{3/4}\|p_{\rm in}\|_{\dot H^{7/4}}\).
Indeed after scaling the state, the high frequencies above
one are controlled in \(H^{7/4}\) and supremum by the
scaled homogeneous norm. For the low frequencies the integral
of \(|\xi||\widehat p_{\rm scaled}|\) on the ball of radius
two is bounded by that norm by Fourier Cauchy–Schwarz since
\(7/4<2\). Subtracting the center value therefore controls
the low part on bounded sets with every fixed derivative.
The first uncut trace vanishes at zero and has the controlled
spatial gradient. Integration along radii bounds its local
\(L^2\) norm, hence its local \(H^2\) norm is controlled.
This suffices for terms where the gradient falls on \(\chi\).
Choose \(R\) small, then a neighborhood of the data keeping
the subtracted values and charts fixed. For fixed \(R\) the
change of patch norms is bounded by \(C_R\) times the change
of the traces, uniformly in the center.

Undo the scaling by multiplying the perturbation potential
by \(R\) and adding \(F(y)+G(y)t+\nabla F(y)\cdot(x-y)\).
This solves the same homogeneous reduced equation on the
patch. Use a common time \(R T_0\) with \(T_0\le1,\ VT_0<1/2\).
For the exterior multiply both original traces by a smooth
cutoff zero inside radius \(A\) and one outside radius \(2A\).
The resulting pair is small for \(A\) large by density of
compact smooth data and the uniform multiplication bounds
for these dilates, and remains small in a data neighborhood.
Use that solution outside \(2A+R\) and a finite cover by
balls of radius \(R\) through radius \(2A+3R\).
Smooth solutions agree on overlaps by shrinking-ball
comparison on the original variables. Each backward domain
fits strictly within the regions of initial agreement. For
differences of smooth solutions the coefficient differences
are bounded by a constant times the state difference on the
compact ranges, by smooth extension. Equality of the states
along vertical segments gives equality of the potentials.
Pass to limits by a fixed smooth partition, equal to the
exterior one far out. This proves strong convergence, continuous
dependence and persistence for the glued solutions. Exact
mollification concerns the original pair before patching.
The common neighborhood and time precede the choice of
approximation. Local \(L^2\) stability from (69) with scaled
radii one and three, applied at every center on a lattice of
mesh \(R\), gives global \(L^2\) stability of state differences
by bounded overlap, since both sides have the same scaling.

At any time of agreement with another continuous endpoint
solution redo the construction at the common states. On
each rescaled patch subtract the common spacetime affine
function divided by the same scale and denote the rescaled
perturbation potential by \(f\). Use the compatible path
\((\chi f_\tau,\nabla_X(\chi f))\). Both paths stay in the
small ball for a short time uniform in the center by the
strict initial margins and continuity in the full-space
norms. More explicitly their changes are bounded by \(C_R\)
times the changes in the full traces plus \(C\tau|p_*|\)
from the affine term. The translated equations hold inside
radius four. The local path identity on radii one and three
therefore proves further agreement, for all centers.
A last-time argument proves uniqueness without selection.
For two solutions agreeing initially on an open ball,
mollify their traces with the same compact kernel. Apply
smooth finite propagation on each strictly smaller ball
and pass to the limit, exhausting the interior. The propagation
speed may be any strict upper bound on the causal speeds
on the charts covering both solutions.

These are positive implications for each such initial range.
A neighborhood of nullity at zero suffices for a uniform
small-data assertion. Nullity on the whole admissible ball
suffices for every datum whose range is compactly contained
there. No necessity is inferred from this calculation.


## 16. Author self-check and references for review

**Status.** This is an author calculation. No outside or blind
review has been done. The shorter draft makes a proposed proof
of the endpoint statement. It omits the logically independent
long-slab geometry and dispersion, the hybrid route of Section 7,
and unsuccessful estimates retained here. I find no outstanding
implication needed in the short proof after the repairs above.
This judgment is particularly sensitive to the following tests.
The equation numbers in the next list are those of the **draft**.

1. **Lemma 2, (8)–(11).** This is the first independent check
   I would request. Test the determinant proof with large spatial
   boxes and arbitrary finite radial sums before taking limits.
   The factor \(r_\alpha\) belongs in each input. The whole
   numerator of the divided difference, including that factor
   twice, gives a spatial divergence. Only the Hilbert transform
   of the unweighted expression survives on the boundary.
   Estimating the divided difference absolutely at that step
   would create a logarithm. The remainder in (11) must have
   separated norm \(O(d^\sigma)\) uniformly in position. Mere
   supremum smallness on a rectangle would not work. The
   rescaling, Taylor subtraction and one-dimensional Fourier
   decay give a proposed justification. The operator norm being
   absorbed is initially finite on every finite set of bands.
   No estimate for a general bounded angular amplitude in this
   lemma is claimed.
2. **Section 4, (12)–(18).** The smoothed gradient is still
   compatible and has a scalar trace error \(E\). The \(T_x f\)
   in (13) needs the spatial derivative of that error. Removing
   it or differentiating the unrestricted high frequency
   solution like a low pass would be incorrect. A backward
   vertex variation samples the coefficients for a forward
   plane variation. The former has \(j=0\) at its vertex,
   the latter \(j=1\) at launch. Both allow shift and either
   sign. In the flat test \(C=0\), \(j=1\) for the planes
   and the residual vanishes. In the skew example of the
   introduction \(C\ne0\) already at zero state in direction
   \(n=(1,0)\), with \(C=(-1,-1,0)\) on the plus branch.
   The initial \(B=-C TP\) term is necessary even on this
   small interval. The estimate \(K^{5/16}\) of the angular
   error is multiplied by length \(cK^{-3/8}\), giving
   \(cK^{-1/16}\) in the Volterra estimate. The bound applies
   to the complete superposition before any projection.
3. **Proposition 3, (19)–(24).** This is the second central
   audit I would commission. The test has no upper frequency.
   Only its null projections have a sign in the flux inequality.
   The bad square with the discrepancy must be averaged against
   the background kernel before estimating it. After that
   average at fixed center \(y\), the loss relative to \(H_v^2\)
   for a unit profile is at most
   \(C\varepsilon K^{-3/4}K\ell_K\), apart from a controlled
   polynomial in the translation. The high input primitive
   is taken only in the convolution variable, leaving the
   test unchanged. A single derivative of the normalized
   phase direction suffices. For a radial frequency \(D\)
   far above the background band, this gives the summable
   factor \(D^{1/2}K/D\), even for a low output. Check the
   signed coarea calculation for both real roots. The bound
   for \(B(v)\) follows by an inequality with a finite smooth
   quantity on both sides before any use of a solution estimate.
4. **Equations (25)–(32).** The variation drift is a cubic
   contraction using symmetry of the genuine Hessian.
   A non-gradient variation would need a different proof.
   On the nonlinear side, a crude second-order Taylor error
   in the commutator fails for low Hessian input and high
   output, as recorded just before (66) in this note.
   Equations (31)–(32) of the draft instead project the
   coefficient and telescope the low part before weighting.
   The replacement of the time row in (30) is important.
   Trading it directly for a time derivative of the wave
   source would cost regularity. Check the two translations
   in that equation separately. The loss polynomial is
   integrated against a spatial kernel of the proper scale.
5. **Section 7.** The proof uses integrated estimates,
   smooth differentiability only before approximation, and
   stability of the compatible gradient. Integration of the
   time component recovers the inhomogeneous potential and
   the additive constant. Equation (33) cuts off the potential
   after subtraction of its mean. The local residual identity
   needs that estimate on smooth directions, and does not
   compare a rough solution by a formal smooth energy.
   The small chart at a time of agreement may be different
   from the chart used for construction. Its lifespan in the
   uniqueness argument may depend on the competing path.

For the independent geometry part, the principal checks are
(11)–(12) on an actual sheet while the bootstrap includes all
rays, (15) across the initial curves, the use of the angular
derivative as a second coordinate in Section 8, and the
nondegenerate Jacobian on the annular part of each vertex
cone in (42). For (32) a segment must lie on the intermediate
parameter's leaf between its generator and the projected
endpoint. Enlarging the boxes and using the uniform graph
slope is part of the construction. None of these long-slab
estimates is a hypothesis of the proposed short proof.

### Targeted primary-source comparisons

* The closest precedent found for the one-sided bilinear
  strategy is [Klainerman and Rodnianski, *Bilinear estimates
  on curved space-times*, authors' text, Remark 3.2, Theorem 3.3
  and Section 4, pp. 8–10](https://web.math.princeton.edu/~seri/papers/bil.pdf#page=8).
  Their theorem estimates spatial null forms with a primitive
  optical parametrix and another smooth input through its
  hypersurface derivatives in three space dimensions.
  Section 4 separates this from controlling the error for
  exact solutions. The [published record](https://doi.org/10.1142/S0219891605000440)
  is J. Hyperbolic Differ. Equ. 2 (2005), 279–291. The draft
  cites the numbering of the authors' text. The shifted graph
  error, the planar determinant estimate and the short-interval
  inversion here need their own arguments.
* [Smith and Tataru, Annals 162 (2005), Lemmas 5.6 and 5.8,
  pp. 313–317](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n1-p05.pdf#page=23)
  concern characteristic energies and tangential Hessian
  decompositions. The field derivative spacetime control in
  their characteristic estimate differs from the use of a
  low pass only in the current in Section 3 of this note.
  Compare [Huali Zhang, arXiv:2512.08581v1, Lemma 5.4,
  p. 25](https://arxiv.org/pdf/2512.08581#page=25) for a
  planar symmetric hyperbolic Euler calculation with
  \(7/4<s_0\le s\le2\) and derivative spacetime control.
  Theorem 1.3 of that text includes separate specific vorticity
  hypotheses. The unknown and the threshold differ here.
* For trace geometry compare [Klainerman and Rodnianski,
  arXiv:math/0309459v1, Theorem 4.5, p. 29](https://arxiv.org/pdf/math/0309459#page=29).
  That sharp trace estimate has a decomposition hypothesis
  on the tangential derivative and concerns a null hypersurface
  in four-dimensional spacetime. The proof of (2) uses the
  planar screen and a frequency-by-frequency current on a
  full metric sheet.
* For the independent dispersive observation compare
  [Szeftel, arXiv:1301.0112v1, Theorem 2.7 and Proposition 3.1,
  pp. 7–8](https://arxiv.org/pdf/1301.0112#page=7).
  That localized operator is in three space dimensions with
  finite spatial exponent in the stated theorem. The planar
  sublevel proof in Section 9 uses the order of three angles.
  It is not an argument by extrapolation of spatial exponents.

These checks are comparisons at the indicated locations.
They are not an exhaustive priority search. In particular
the place of the determinant argument in the wider literature
on rough Fourier integral operators deserves its own source
audit before deciding whether to submit a separate paper.
