# 02. Ordinary endpoints, selection and characteristics

The [first calculation](01-fractional-cap.md) is preserved separately.
All statements below are for two space dimensions, signature \((-++)\),
in the original time slicing. Data are compactly supported and the norm
is the sum of the inhomogeneous full-space \(H^r,H^{r-1}\) norms. Use
\(r=7/4\) for the scalar and \(r=11/4\) for the potential. The hypotheses
on the coefficients and the solution class are those of the
[overview](../README.md).

Write \(A^{ab}=\sqrt{|\det g|}\,q^{ab}\) in the scalar equation
\(\partial_a(A^{ab}(u)\partial_b u)=0\), \(q=g^{-1}\).
The gradient equation is \(q^{ab}(\partial\phi)\partial_{ab}\phi=0\)
in the solved form for \(\phi_{tt}\). In both cases \(q^{00}<0\).
Admissibility means scalar values in the open interval \(I\ni0\)
or covectors \((\phi_t,\nabla\phi)\in B_\rho(0)\), respectively.

Recall that \(\mathrm{PA}_r\) on \((0,T)\) requires, for each
\(0<\tau<T\), a sequence of smooth admissible full-space solutions on
\([0,\tau]\) for the **original two traces** convolved with the prescribed
spatial kernels \(\eta_{\epsilon_j}\), \(\epsilon_j\downarrow0\).
The distributional limit on the open shorter slab must be the given
distribution. There is no bound on these solutions, and the sequence
can depend on \(\tau\). Proper solutions also solve the equation, are
admissible, have the stated traces and belong to
\(C_t H^r\cap C^1_t H^{r-1}\) up to zero.

## 1. The model equations and a check of the disk estimates

For the scalar metric \(\operatorname{diag}(-1,V^{-2},1)\) the density
is \(1/V\). For \(u=a\) the flux components are
\[
 (-u_t/V,Vu_s,u_z/V)=(a_s,V(a)a_s,0).
\]
Their divergence vanishes by differentiating \(a_t+V(a)a_s=0\) in \(s\).
For the reduced symbol \(\operatorname{diag}(-1,V(p_1)^2,1)\), use (6)
of the first note. The full gradient is \((-G(a),a,0)\), and
\(\phi_{tt}=V(a)^2 a_s,\ \phi_{ss}=a_s,\ \phi_{zz}=0\).
Both planes solve their respective equations classically on the open
tube and smoothly to every compact interior part of its base. Both
unit-time causal velocity sets are
\(\{(v_s,v_z):v_s^2/V^2+v_z^2\le1\}\). They lie in the unit disk
since \(0<V=1-\lambda h\le1\). This assertion concerns the reference
states. An arbitrary compact extension need not have this cone bound.

For \(V(v)=1+v\) one gets \(f=-\lambda h\). For \(V(v)=e^v\) one gets
\(f=\log(1-\lambda h)\), \(G(v)=e^v-1\),
\(f'=-\lambda b/(1-\lambda h)\), and \(-V(f)f'=\lambda b\).
The two tests give the same \(J=1-\lambda t b\), including the
inverse-speed correction in the nonlinear example.

**Self-check.** In (3) of the first note the separated-scale constant
after scaling out \(v\) is bounded by
\(\int_0^1 a^{1/2}\int_1^\infty b^{-1-2\sigma}
(\log b+|\log a|)\,db\,da<\infty\).
At the endpoint the weight on the squared derivative is exactly \(v\).
Estimating a difference by the sum of its absolute values would instead
test \(\int^\infty \ell^{2\alpha}d\ell\), a failed upper estimate.
For the evolved lower bound, both longitudinal Jacobians are of order
\(1/L\), and on the chosen bands \(s-t\asymp r(t)/L=\delta\).
Here and below \(r(t)\) is the positive label root in the first note,
distinct from the regularity index \(r\). A common transverse interval
of length \(c\sqrt{\delta}\) fits, with differences of size \(c\delta\).
The measure \(\delta^{7/2}\) cancels exactly the kernel
\(\delta^{-7/2}\). The bands are separated in the leading value of
\(b/J\), and the factor \(P(f)\) changes by \(O(\lambda r(t)L^\alpha)\)
from \(P(0)\). The estimates survive these checks. The first note's
initial trace assertion is local away from the tip. Continuity in
endpoint norms at zero would contradict its lower bound.

## 2. Compact extension and admissibility

Here is a direct extension argument, also specifying the upper comparison
used in the first note. Work first on the unit disk. Use a finite smooth
partition with interior patches and boundary charts flattening the
circle. Each patch is supported away from the other faces of its chart.
For \(k=0,1,2\) and \(\sigma=3/4\), the cost of localization and smooth
bi-Lipschitz changes on these fixed patches is bounded by the intrinsic
norm of order \(k+\sigma\). In detail, the highest derivatives use
distance comparison and bounded Jacobians in both variables. Products
by smooth coefficients use
\(|m(x)-m(y)|\lesssim\min(1,|x-y|)\).
For lower derivatives their fractional norms are bounded by \(H^1\)
on the disk or half boxes. On a bounded convex set this follows by
integrating the gradient along the segment, splitting its parameter at
\(1/2\), and changing the nearer endpoint variable with Jacobian bounded
below. Equivalently, for each translation \(d\) the squared difference
integrated over admissible starting points is bounded by
\(|d|^2\|\nabla w\|_2^2\) by convexity and translation, then integrate
in \(d\). Zero extension across faces at positive distance from the
support adds only a bounded \(L^2\) cost.

On the flat half-space, extend a localized function \(w\) from \(x_2>0\)
to \(x_2<0\) by
\[
 \sum_{j=1}^{k+1}c_j w(x_1,-jx_2),\qquad
 \sum_{j=1}^{k+1}c_j(-j)^l=1\quad(0\le l\le k).
\]
The Vandermonde system is invertible. Matching through \(k-1\) gives
the weak derivatives through \(k\) without surface terms (use the
\(H^1\) trace of each lower derivative, or integrate on normal lines).
For \(l\) normal differentiations the new coefficients still sum to
one. Thus a cross-boundary difference at order \(k\) is a sum of
interior differences. For \(x_2>0>y_2\) the distance to
\((y_1,-jy_2)\) is at most \(j|x-y|\), giving an **upper** bound by
interior integrals after changing \(y\). On the reflected side change
both variables in each summand. Lower \(L^2\) bounds for the extension
operator follow by the same substitutions. Cut off inside each larger
chart, pull back and sum. This gives a bounded extension supported,
for instance, in \(B(0,4)\) for the disk centered at \(e_1=(1,0)\).
The same constants up to fixed factors work on radii in \([1/2,1]\)
by scaling. No small cap of radius tending to zero needs an extension.

Apply this construction to the field or potential and separately to its
velocity. In particular the gradient data use the extension of \(F\),
so the spatial state is its actual gradient. With \(0<\alpha<1/2\)
the cost is \(C_V\lambda\). Since \(H^{7/4}(\mathbb R^2)\) embeds into
bounded continuous functions (Fourier Cauchy-Schwarz), the extended
scalar or the whole extended potential gradient has supremum norm
\(O_V(\lambda)\). Choose \(\lambda\) small enough for a compact interior
range. Nonnegative unit-mass convolution keeps these ranges inside the
respective interval or ball, using commutation with the spatial gradient.
The scalar velocity has only \(H^{3/4}\) regularity and needs no
pointwise range restriction.

## 3. Smooth comparison inside the tube

We give the energy argument with shift to make its later use precise.
In the model \(c=0,\ H=\operatorname{diag}(V^2,1)\). In general put
\[
 c^i=q^{0i}/q^{00},\qquad H^{ij}=c^i c^j-q^{ij}/q^{00},\qquad
 Q=q/q^{00},\qquad
 Q(\tau,\xi)=(\tau+c\cdot\xi)^2-H[\xi,\xi].
 \tag{11}
\]
The Schur complement gives \(H>0\). Inverting this form shows that
the causal velocities of unit time component are \(c+H^{1/2}\overline
B_1\), with support function
\(S(n)=c\cdot n+\sqrt{H[n,n]}\) for \(|n|=1\). A possibly spacelike
coordinate time vector causes no problem.

Fix \(0<t_0<1/2\) within a common smooth lifespan. For \(d,\kappa>0\)
small use closed moving disks
\[
       |x-e_1|\le1-d-(1+\kappa)t,\qquad 0\le t\le t_0.
 \tag{12}
\]
Take the final radius \(>1/3\). Any fixed compact part of the open
tube through \(t_0\) fits for sufficiently small \(d,\kappa\).
The reference \(U\) is smooth on a neighborhood relative to \(t\ge0\)
and has \(S(n)\le1\) in all directions. The mollified data converge
in every \(C^m\) on the base since it is a compact subset of \(D_0\).
We assume smooth solutions \(U_j\) on the slab only for this comparison.

Write \(P=Q^{ab}\partial_{ab}\), \(D=\partial_t+c\cdot\nabla\),
with coefficients evaluated on the smooth solution being estimated.
For a scalar \(v\) use
\[
 E(v)=\tfrac12\{(Dv)^2+H[\nabla v,\nabla v]+v^2\},\qquad
 \mathcal F=cE-(Dv)H\nabla v .
\]
The time component controls \(|\partial_{t,x}v|^2+v^2\) on compact
coefficient ranges. Direct differentiation, using
\(D^2 v=P v+H^{ij}v_{ij}+(Dc)\cdot\nabla v\), gives
\[
 \begin{split}
 \partial_t E+\operatorname{div}\mathcal F
 ={}&(Dv)(Pv+v)+(\operatorname{div}c)E
     +(Dv)(Dc)\cdot\nabla v-(Dv)(\partial_i H^{ij})v_j\\
 &+\tfrac12(DH^{ij})v_i v_j-H^{ij}v_i(\partial_j c^l)v_l .
 \end{split}
\]
The outward lateral conormal, up to a positive factor, is
\((1+\kappa,n)\), \(n=(x-e_1)/|x-e_1|\). The flux in the moving-domain
identity is bounded below by
\[
       (1+\kappa)E+n\cdot\mathcal F
          \ \ge\ (1+\kappa-S(-n))E .
 \tag{13}
\]
In particular it is nonnegative while the solution coefficients have
\(S\le1+\kappa/2\). The sign of the shift here follows from testing
the **opposite** normal velocity. The symbol on the conormal is
negative for \(q\) under this strict inequality.

For smooth scalar solutions divide the expanded divergence equation by
\(A^{00}\), giving \(P(U)U=B(U,\partial U)\) with
\[
       B(v,p)=-\frac{(A^{ab})'(v)}{A^{00}(v)}p_a p_b .
\]
For smooth potentials \(P(\partial U)U=0\), so \(B=0\).
Set \(Z_j=U_j\) or \(\partial U_j\), respectively, and similarly \(Z\).
For \(w=U_j-U\) the exact equation is
\[
 P(Z_j)w=(Q(Z)-Q(Z_j))^{ab}\partial_{ab}U
                 +B(U_j,\partial U_j)-B(U,\partial U).
 \tag{14}
\]
Use all ordinary spacetime derivatives \(\partial^\gamma\), \(|\gamma|\le m\)
with \(m\ge4\), and sum the integrals of \(E(\partial^\gamma w)\).
Call this sum \(\mathcal E_m\). It controls all jets of \(w\) through
\(m+1\) in slice \(L^2\) and through \(m-1\) in \(L^\infty\) by
the two-dimensional \(H^2\) embedding, uniformly for the disk radii
here. On a bootstrap interval of small jets in supremum norm and
\(\mathcal E_m\le1\), the coefficients stay in a fixed compact
hyperbolic range, (13) holds by taking the jets sufficiently small,
and the first coefficient derivatives in the identity are bounded.
The scalar case needs first derivatives of \(U_j\) there, the
gradient case needs second derivatives.

For clarity, in
\((\partial^\beta Q(Z_j))\partial^{\gamma-\beta}\partial^2 w\),
\(1\le|\beta|\le|\gamma|\), the last jet has order at most \(m+1\).
The differentiated coefficient has jets of order at most \(m\)
for the scalar and \(m+1\) for the gradient. Count one unit for
each derivative above the first on any jet, zero for orders zero and
one. The total count in the product is at most \(m+1\), even for
gradient dependence. Two jets of order at least \(m\) would cost
\(2(m-1)>m+1\). Put at most one high jet in \(L^2\) and the others
in \(L^\infty\). For the coefficient difference use the integral
mean value formula, extracting \(w\) or \(\partial w\); the fixed
reference may be differentiated through \(m+2\). The scalar quadratic
term has the same bound by expanding the difference first, with
jets through \(m+1\). Each product has a difference factor, so the
sum of the commuted right hand sides in \(L^2\) is
\(O_{U,d,\kappa,m}(\mathcal E_m^{1/2})\). This argument commutes
no connection depending on the gradient.

At the base the spatial derivatives and those with one time derivative
converge by the two traces. Recover every higher time jet by solving
for \(U_{tt}\) and differentiating. At time order \(j\ge2\) this
uses time orders at most \(j-1\) on the right, including derivatives
of the gradient coefficients. Spatial differentiations are harmless
on the fixed smooth base. Thus \(\mathcal E_m(0)\to0\).
Integration and (13) give
\(\mathcal E_m(t)\le\mathcal E_m(0)e^{Ct}\). Continuity and the
supremum bounds close the bootstrap up to \(t_0\) for large \(j\).
Taking \(m\) as large as needed proves smooth convergence on fixed
compact interiors. No constant from this argument is required to
remain bounded as \(d,\kappa\downarrow0\).

## 4. What the limit is forced to do

Fix one shorter slab of positive length \(<1/2\) and a sequence
witnessing \(\mathrm{PA}_r\). Testing inside (12) and exhausting the
tube identifies the distribution there with the plane. If this
distribution is in \(L^1_t H^r_x\) near zero, its spatial weak
derivatives through \(k=\lfloor r\rfloor\) are locally integrable.
By a countable cover by interior boxes and Fubini there is a **single**
full-measure set of times with equality of the field and all these
derivatives almost everywhere on \(D_t\). On each such slice the
exceptional pairs lie in the union of the two products with a null set
as one factor. The diagonal has zero measure as well. Hence the
full-space difference norm bounds the plane's interior double integral
on that same slice. The scalar uses \(u_s\), the potential
\(\phi_{ss}\). For either field the forced inequality is
\[
       \|U_{\rm lim}(t)\|_{H^r(\mathbb R^2)}
           \gtrsim_V \lambda L^{1+\alpha}
           \asymp_V \lambda^{-1/\alpha}t^{-1-1/\alpha}.
 \tag{15}
\]
Only the field norm is needed. This excludes even \(L^1_t H^r_x\)
up to zero, hence \(L^\infty_t H^r_x\) and proper solutions.
The same bound holds for an \(H^r\)-valued representative locally
integrable away from zero. One can first restrict the closed pair
bands to \([\varepsilon,t_0]\) inside a shorter slab, apply the smooth
comparison on a fixed interior, and only then send \(\varepsilon\)
to zero. In particular any smooth sequence surviving on such a common
slab has divergent integrated endpoint norms along the sequence,
by the lower bound on every truncated interval and Fatou's lemma.
Distributional convergence of the smooth sequence is unnecessary for
that last assertion.

For this specific monotone profile the formal fold at a small label
\(y\) has \(t=1/(\lambda b(y))\) and
\(s-t=y-h(y)/b(y)<0\). Trying to force an interior positive-time
shock by that calculation fails. Equation (15) by itself gives no
upper bound on smooth lifespans, and it does not identify an
unselected weak solution.

## 5. A different profile forces collapse for the exact mollifications

There is a stronger obstruction with a change of datum. We first give
the argument for the two models. Its ingredients for a general cone
are verified below. The idea is to arrange a positive gap between
a crossing and the left boundary of the disk. An abrupt rise to a
large slope on a comparable longitudinal scale can cost the **square**
of that slope in the critical seminorm. We spread the rise and fall
over logarithmic scales.

### One fixed datum

Fix \(0<\alpha<1/2\). Let \(N_n=4^n\) starting sufficiently far out,
\(0\le\psi\le1\) smooth supported in \((1,2)\), equal to one on
\([5/4,3/2]\). Replace \(b\) by
\[
 b_*(y)=\sum_n N_n^\alpha
             \psi\big(\log(K/y)/N_n\big),\qquad
 h_*(y)=\int_0^y b_*(u)\,du,\qquad V(f_*)=1-\lambda h_* .
 \tag{16}
\]
The whole support lies in \(0<y<1/4\) apart from the limit point zero.
There is no monotonicity assumption on \(b_*\). It is smooth for \(y>0\),
\(0\le b_*\le C\ell^\alpha,\ |b_*'|\le C\ell^{\alpha-1}/y\)
near zero, and \(h_*\lesssim y\ell^\alpha\).
In fact
\(\int y|b_*'|^2dy=\|\psi'\|_2^2\sum N_n^{2\alpha-1}<\infty\).
Consequently (3) and the upper estimate in (4) of the first note
apply to both top derivatives with \(b_*\). The inverse-speed error
costs at most \(C_V\lambda^4\int y b_*^4dy\) in the squared seminorm.
All lower estimates needed for membership hold by the same \(L^2\)
bounds. Use exactly the two initial pairs from the first problem with
this substitution, and extend once as in Section 2. The data cost
\(O_V(\lambda)\), independently of how far out the sum starts.
There is one datum for each equation and amplitude, independent of
the mollification parameter.

For a fixed \(n\), abbreviate \(N=N_n,\ B=N^\alpha\) and set
\[
 y_1=K e^{-3N/2}<y_2=K e^{-5N/4},\qquad T_*=(\lambda B)^{-1}.
\]
Both labels and the interval between them have \(b_*=B\).
The predicted crossing has excess
\[
 m=y_i-h_*(y_i)/B>0,\qquad i=1,2 .
 \tag{17}
\]
Indeed the current bump contributes at most
\(B(y_i-Ke^{-2N})\), the deeper bumps together contribute at most
\(C K e^{-4N}(4N)^\alpha\), and the shallower ones do not enter.
The excesses agree by the exact plateau. Thus \(m\ge K e^{-2N}/2\)
for large \(n\). Take \(n\) large enough also for \(T_*<1/16\),
\(y_2<1/8\). The two lines \(s_i(t)=y_i+V(f_*(y_i))t\)
meet at \(T_*\) and thereafter reverse order.

Choose \(0<\theta<1\) so that \(\theta y_2<m/4\), and write
\(T_n=(1+\theta)T_*\). For \(0\le t\le T_n\),
\(s_i(t)-t\ge m-\theta y_2>3m/4\).
Use (12) with \(d+\kappa T_n<m/4\), taking \(\kappa<1\).
These lines stay strictly inside its diameter. The right end
\(2-d-(1+\kappa)t\) is far away. An error bounded in position by
\[
       \min\{m/4,\ \theta(y_2-y_1)/4\}
 \tag{18}
\]
still keeps the lines inside and preserves the strict reversal at
\(T_n\). All choices so far precede the choice of mollifier scale.

### Why exact convolution cannot avoid the crossing

Suppose there is a smooth solution on \([0,T_n]\). On the base of
(12), for sufficiently small convolution radius, the initial data
are **exactly planar**, because the sampled points lie inside \(D_0\).
They converge there in every \(C^j\) for fixed \(n,d\). They will
generally fail the simple-wave relation, for example convolution of
\(V(f)f'\) need not give \(V(\eta_\epsilon*f)(\eta_\epsilon*f)'\).
We need stability of characteristic speeds, without a uniform
derivative bound on the evolving solutions.

First work on an initial interval where the state stays in a small
open neighborhood of the compact simple-wave state segment and
\(S\le1+\kappa/2\). This is possible with a smaller interior
neighborhood at the base since the segment has \(S\le1\).
For \(w=\partial_z u\) or \(w=\partial_z\phi\) the differentiated
smooth equation is linear homogeneous in \(w,\partial w,\partial^2 w\)
with smooth coefficients, principal operator \(P\), and zero Cauchy
data there. In the scalar case differentiation of (14)'s underlying
equation gives zeroth and first order terms. In the potential case
it gives a first order term with a factor \(\partial^2\phi\).
The energy and (13) at order zero give \(w=0\) in (12).
The constants may depend on the entire smooth solution on this compact
set. Only uniqueness for zero data is being used. Hence it suffices
to follow the diameter, whose transverse sections are connected.

For the scalar model on this diameter define a primitive \(v\) by
\[
                 v_s=-u_t/V(u),\qquad v_t=-V(u)u_s .
\]
The divergence equation is exactly its compatibility condition on
the simply connected moving strip. Then \(R=(u+v)/2,\ L=(u-v)/2\)
are transported by \(+V(u),-V(u)\), respectively. Choose the
integration constant so that the ideal initial primitive is \(f_*\)
and the actual one agrees at a fixed base point with that value.
The derivative error tends uniformly to zero on an interval of length
at most two. Thus \(R(0,y)=f_*(y)+o(1),\ L(0,y)=o(1)\) uniformly.

For the potential model take \(a=\phi_s,\ b_0=\phi_t\). They obey
\(a_t=(b_0)_s,\ (b_0)_t=V(a)^2 a_s\).
The quantities \(R=(G(a)-b_0)/2,\ L=(G(a)+b_0)/2\)
are transported by \(+V(a),-V(a)\). Initially
\(R=G(f_*)+o(1),\ L=o(1)\). The inverse of \(G\) is smooth here.
These \(R,L\) denote transported variables only in this argument.

Both characteristic speeds are bounded in absolute value by
\(1+\kappa/2\) on the bootstrap interval, so the backward curves
from the diameter reach its base. The suprema of the initial errors
therefore control \(L\) on the whole strip and the error in \(R\)
along each right-going characteristic from its own base value.
It follows that the states everywhere are \(o(1)\) from the reference
segment, and the speed along the right-going curve from \(y\) is
\[
                         V(f_*(y))+o(1)
 \tag{19}
\]
as long as it stays inside. The bounds depend only on initial errors
and smooth state functions, uniformly in the duration of the bootstrap
interval. Planarity transfers the state bounds to the entire disk.
Choose the initial errors sufficiently small for the states to stay
strictly inside the chosen neighborhood and \(S<1+\kappa/2\) with
a fixed margin. Continuity closes the argument through \(T_n\)
under the smooth-existence assumption. This reasoning never inverts
a folded plane solution.

Finally take the errors in (19) times \(T_n\) smaller than (18).
A first exit of either right-going curve from \(y_1,y_2\) is then
impossible. At \(T_n\) their order is reversed, contradicting
uniqueness of the smooth characteristic ODE. We have shown
\[
 \forall n\ \text{sufficiently large}\quad
 \exists\epsilon_n>0\quad
 0<\epsilon<\epsilon_n\ \Longrightarrow\
 \text{no smooth solution on }[0,T_n].
 \tag{20}
\]
In particular the supremal smooth lifespans for the exact mollifications
of this **fixed** datum tend to zero, since \(T_n\to0\). No control
of \(\epsilon_n\) uniformly in \(n\) is used. This excludes
\(\mathrm{PA}_r\) even for an arbitrary distribution, by failure of its
common-time existence requirement. It also gives smooth data tending
to zero in the ordinary norms with lifespans tending to zero by choosing
amplitudes tending to zero, then \(n\), then a sufficiently fine
mollification. The latter sequence alone would not prove (20).

## 6. Arbitrary background and direction

Use a scalar background \(z_*\in I\) and a nonzero null covector
\(\xi_*\) with \(\partial_z q(z_*)[\xi_*,\xi_*]\ne0\), or a gradient
background \(p_*\) with a nonzero null covector such that
\[
             (\partial_{p_c}q^{ab})(p_*)\xi_{*a}\xi_{*b}\xi_{*c}
                      \ne0 .
 \tag{21}
\]
The gradient small-data argument uses \(p_*\) close to zero. In
particular the background can be cut off with the range control below.

### A fixed time slicing and a tangent enclosing disk

Evaluate \(c_*,H_*\) of (11) at the background. The spatial part
\(\xi_{*x}\) is nonzero since \(q^{00}<0\). Change the overall sign
if necessary to have
\(\xi_{*0}+c_*\cdot\xi_{*x}=-\sqrt{H_*[\xi_{*x},\xi_{*x}]}\).
Choose \(M=H_*^{1/2}O\) with \(O\) orthogonal so that
\(M^T\xi_{*x}=a e_1,\ a>0\). Set
\[
 x=W t+B X,\quad W=c_*-Me_1,\quad B=2M,\quad X=(s,z),\qquad
 \mathcal L=\begin{pmatrix}1&0\\ W&B\end{pmatrix}.
 \tag{22}
\]
Time has not changed. In these coordinates the covector becomes
\(2a(-1,1,0)\) and the background velocity ball has center \(e_1/2\)
and radius \(1/2\). Thus its support is \((1+n_1)/2\). This leaves
a quadratic gap to the unit circle except at \(e_1\). Simply normalizing
to the whole unit ball would leave no such gap for transverse changes.

In this section put hats on transformed quantities. The transformed
symbol is \(\widehat q=\mathcal L^{-1}q\mathcal L^{-T}\), evaluated
at the same scalar or at \(p=\mathcal L^{-T}\widehat p\) in the
gradient case. The transformed density matrix for the scalar is
\(|\det\mathcal L|\mathcal L^{-1} A\mathcal L^{-T}\).
In particular \(\widehat p_*=\mathcal L^T p_*\). Contractions in
the two defect tests transform by the chain rule, preserving
nonvanishing under (22) and rescaling the null covector.

Let \(v_\pm(Z)=\widehat c^1\pm\sqrt{\widehat H^{11}}\), with \(Z\)
the transformed state. These are the two simple speeds for the
diameter. In the scalar case set \(Z(a)=z_*+a\),
\(V(a)=v_+(Z(a))\). In the gradient case solve the smooth ODE
\[
 Z(0)=\widehat p_*,\qquad Z'(a)=(-v_+(Z(a)),1,0),\qquad
 V(a)=v_+(Z(a)).
 \tag{23}
\]
Then \(Z(a)=\widehat p_*+(-G(a),a,0)\). In both cases \(V(0)=1\).
For \(k(a)=(-V(a),1,0)\) differentiate
\(\widehat q(Z(a))[k(a),k(a)]=0\). This gives
\[
 2\widehat q(Z(0))[dt,k(0)]\,V'(0)
             =d\widehat q(Z(0))[Z'(0)] [k(0),k(0)] .
 \tag{24}
\]
The denominator is nonzero by simplicity. On the right the scalar
direction is \(1\) and the gradient direction is \(k(0)\).
Thus precisely the indicated defect gives \(V'(0)\ne0\).

Write \(\widehat S(a,n)\) for the full support at \(Z(a)\).
Restrict to the small one-sided branch where \(V(a)\le1\);
with \(b_0=|V'(0)|>0\) shrink it so that
\(V(a)-1\le-b_0|a|/2\). Smoothness on the unit circle yields
\[
 \begin{split}
 \widehat S(a,n)-1
 &\le -\tfrac14|n-e_1|^2-b_0|a|/2+C|a|\,|n-e_1|\\
 &\le -b_0|a|/2+C^2 |a|^2 .
 \end{split}
 \tag{25}
\]
Indeed the change of support from \(a=0\) differs from its change
at \(e_1\) by at most the mixed derivative bound times arc distance,
comparable with chord distance. Shrink the branch again. Now the
**entire** velocity set stays inside the unit disk along the segment,
including at its endpoint. Nearby perturbed states have
\(\widehat S\le1+\kappa/2\) in a sufficiently small neighborhood
for any fixed \(\kappa>0\). The size of this branch can deteriorate
with the defect. The matrices in (22) and their inverses remain
uniformly bounded over a compact hyperbolic background set and all
directions, independently of the defect.

### Planes, traces and cutoff costs

For the original profile, take the scalar reference \(z_*+a(t,s)\).
Its first two fluxes in the new coordinates are
\[
       J^0=C(a)a_s,\quad J^1=V(a)C(a)a_s,\quad
       C=\widehat A^{01}-V\widehat A^{00}.
\]
The relation for \(J^1\) is the null equation. The divergence is
\(\partial_s(C(a)(a_t+V(a)a_s))=0\), since the transverse flux
is independent of \(z\). For the gradient take the affine function
\(\widehat p_*\cdot(t,X)\) plus (6) of the first note. The Hessian
of the latter is \(a_s k(a)\otimes k(a)\) and its gradient is
\(Z(a)-\widehat p_*\). This proves the exact reduced equation.
In both cases (25) verifies the comparison hypothesis for (15).
All constructions of the **initial** traces also apply to (16).

To specify the data in the original coordinates let
\((E_0,E_1)\) denote the compact extensions of just the perturbation
pair in Section 2, using the speed from (24), and put \(X=B^{-1}x\)
at \(t=0\). Their contributions to the physical traces are
\[
                 E_0(X),\qquad E_1(X)-(B^{-1}W)\cdot\nabla E_0(X).
 \tag{26}
\]
Add \((\zeta(x)z_*,0)\) in the scalar case and
\[
               \big(\zeta(x)p_{*x}\cdot x,\ \zeta(x)p_{*0}\big)
 \tag{27}
\]
in the potential case. Choose a single smooth \(0\le\zeta\le1\)
equal to one on a ball containing the images of \(B(0,4)\) under
all the spatial maps in the chosen compact family, with support in
a fixed larger ball. Formula (26) follows from differentiating at
fixed physical \(x\). In particular the initial potential yields
the **physical** state by applying \(\mathcal L^{-T}\) to the plane
gradient in the interior. On any fixed time slice, translation and
the uniformly bounded linear maps in (22) compare the full-space
\(H^r\) norms in both directions by Fourier substitution. Hence the
lower bound using the transformed spatial derivatives still forces
(15) for the physical field. No nonvanishing of the physical time
component of the selected null covector is needed.

The background costs in the two trace norms are bounded by
\(C|z_*|\) and \(C|p_*|\), respectively. In (27), \(x\nabla\zeta\)
is bounded and all higher cutoff derivatives have fixed compact
support. Multiplication of these smooth cutoffs by affine functions
has fixed finite norms per unit coefficient. The perturbation costs
at most \(C_{*,\xi_*}\lambda\) by (26), with the same bound on the
scalar or full gradient supremum. For small-data counterexamples
first fix a compact background neighborhood and this support ball.
Choose a defective background small enough for the required norm
and range margins, then a direction and branch, then \(\lambda>0\)
small enough for (25), the norm budget and the post-extension range.
There is no requirement for a uniform inverse-speed estimate as
\(V'(0)\to0\). For an arbitrary scalar background the segment
between \(0\) and \(z_*\) is compact in \(I\), so small perturbations
are admissible there too. The scalar all-data argument need only use
one fixed defective background.

For the gradient problem one can also localize **any** fixed
\(p_*\in B_\rho\) if small norm is not required. Use in (27) a radial
cutoff equal to one through radius \(R\) and of the form
\(\zeta_0(\log(|x|/R)/M_0)\) beyond it, smooth and constant at the
ends, vanishing from \(R e^{M_0}\) on. Then
\(|x||\nabla\zeta|\le C/M_0\), and the state of the cutoff background
has norm at most \(|p_*|+C|p_{*x}|/M_0<\rho\) for sufficiently
large \(M_0\). Take \(\lambda\) after this choice. No uniform small
norm for these larger cutoffs is asserted.

Mollification always acts in physical space. After (22), at the
base the convolution kernel becomes
\(|\det B|\,\eta_\epsilon(B\,\cdot)\) for each transformed trace,
since (26) is undone by a constant combination with spatial derivatives.
It still has mass one and shrinking support. In particular the
gradient plane retains its exact affine transverse slope in the
interior even for a nonsymmetric kernel. The affine part may acquire
a constant in the displacement, immaterial for the gradient. These
facts give all the hypotheses for Sections 3 and 4 in the new frame.

### Stability of the crossing for general symbols

For the profile (16) the proof of Section 5 through the zero-data
energy applies with \(w=\partial_z u\) or
\(w=\partial_z\phi-\widehat p_{*2}\). In the latter case no
undifferentiated potential enters the equation, so subtracting the
constant is allowed. This gives a scalar plane or a potential affine
in \(z\) with constant transverse slope. It remains to verify the two
transported variables. Suppress hats on coefficients in this paragraph.

For the scalar use the primitive
\[
 v_s=A^{00}u_t+A^{01}u_s,\qquad
 v_t=-A^{01}u_t-A^{11}u_s .
\]
Let \(D_0(u)=\sqrt{(A^{01})^2-A^{00}A^{11}}>0\) and
\(P_0(u)=\int_{z_*}^u D_0(w)\,dw\). With \(c^1=A^{01}/A^{00}\),
\[
  (\partial_t+c^1\partial_s)P_0=(D_0/A^{00})v_s,\qquad
  (\partial_t+c^1\partial_s)v=(D_0/A^{00})\partial_s P_0 .
\]
Thus \(R=(P_0+v)/2,\ L=(P_0-v)/2\) have speeds \(v_+,v_-\)
because \(A^{00}<0\). On the ideal base
\(A^{01}-V A^{00}=D_0\), so choose the primitive with ideal value
\(P_0(z_*+f_*)\). The actual base errors in \(R,L\) tend to zero
uniformly as in Section 5. Invert \(P_0\) to recover the scalar.

For the gradient take \(U=(\phi_s,\phi_t)\) in the new coordinates
and keep the transverse slope fixed. The exact system is
\[
 U_t+
 \begin{pmatrix}0&-1\\q^{11}/q^{00}&2q^{01}/q^{00}\end{pmatrix} U_s=0 .
\]
The two right eigenvectors are \((1,-v_\pm)\). Locally choose a first
integral \(R\) of the minus vector field and \(L\) of the plus field.
For example, follow the integral curves of each field to a common
line of constant first coordinate and use their second coordinates
there as labels. Smooth ODE dependence and transversality give
independent differentials, left eigenvectors for \(v_+,v_-\),
respectively. They are transported by those speeds. On (23) the
minus-speed variable \(L\) is constant and \(R\) is a smooth local
coordinate. Translate \(L\) to zero and reparametrize \(R\) to equal
\(a\) on (23). Shrink the initial branch to this chart before choosing
\(\lambda\). Its smooth inverse gives the uniform state control and
(19) from the transported initial errors. In both problems the two
speeds lie in the projected causal interval, so the backward
characteristics stay in (12). This completes (20) for both general
defects, in the original time variable.
