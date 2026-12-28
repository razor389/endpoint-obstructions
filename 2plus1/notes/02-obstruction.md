# 02. Ordinary endpoints, selection and characteristics

The [first calculation](01-fractional-cap.md) is preserved separately.
All statements below are for two space dimensions, signature \((-++)\),
in the original time slicing. Data are compactly supported and the norm
is the sum of the inhomogeneous full-space \(H^r,H^{r-1}\) norms. Use
\(r=7/4\) for the scalar and \(r=11/4\) for the potential. The hypotheses
on the coefficients and the solution class are those of the
[overview](../README.md).

**Main result, including the continuation.** In both the proper
class and the continuous endpoint class without selection the scalar
criterion is conformality, with the same local or all-data quantifier
as in the question. The proof without selection uses
[the continuation, Sections 8–12](03-scalar-comparison.md).
For the homogeneous gradient problem this note gives necessity
of the cubic null identity on a neighborhood of zero for universal
small-data solvability. The [gradient continuation](04-gradient-sufficiency.md)
gives a separate derivation of sufficiency, including an all-data
version with the identity throughout the admissible ball.
The [directional estimates](05-directional-estimates.md) and
[packet calculation](06-packets-and-flux.md) check the energy
argument and pursue lower orders. The [physical estimates](07-physical-estimates.md)
and [displacement estimates](08-displaced-packets.md)
continue that argument. Section 15 of the eighth note gives
the combined gradient range (48c), with a strict lower boundary.
These are author derivations.
Section 8 spells out the quantifiers.
The strongest smooth lifespan bound for the original data is (47).

| Hypothesis used on the negative side | Conclusion for a defective background | Proof |
|---|---|---|
| Smooth common-slab approximation with interior smooth convergence of the data | Forced endpoint growth on the prescribed \(D_t\), with each positive slice smooth there | Sections 1–4, 6 |
| The same approximation on further moving disks | No locally square-integrable top integer derivative across the fold on a positive time interval | Section 14 |
| Exact mollifications | Smooth lifespans tend to zero for a single ordinary datum, so there is no selected distribution | Section 13 for the original profile, Section 5 for (16) |
| Continuous endpoint solution with traces, without selection | Nonexistence for general defective gradient symbols and general defective scalar metrics | Section 9 and [the scalar comparison](03-scalar-comparison.md) |

The first two comparisons are conditional on a common slab. The
third row proves its failure for the prescribed approximations by a
separate argument. Section 15 records the remaining gaps.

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
Here \(\eta_\epsilon(x)=\epsilon^{-2}\eta(x/\epsilon)\) for a fixed
nonnegative smooth compactly supported kernel of mass one.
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
both variables in each summand. The same substitutions bound the
extension in \(L^2\) by the input \(L^2\) norm and give the analogous
upper bounds for every lower derivative. Cut off inside each larger
chart, pull back and sum. This gives a bounded extension supported,
for instance, in \(B(0,4)\) for the disk centered at \(e_1=(1,0)\).
Scaling gives uniform constants on any fixed range of radii bounded
above and away from zero. No disk of radius tending to zero needs
an extension.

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
the causal velocities of unit time component are
\(c+H^{1/2}\overline{B_1}\), with support function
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
mean value formula, extracting \(w\) or \(\partial w\). The fixed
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

### Smooth lifespans used below

Each fixed convolution has a positive smooth existence time by
the classical local theory for smooth symmetrizable hyperbolic
systems. To check applicability even with shift, set \(v=U_t\),
\(z_i=U_i\), evolve \(U_t=v\), and use
\[
 \begin{split}
   v_t+2c^i\partial_i v+(c^i c^j-H^{ij})\partial_i z_j &= B,\\
   (z_i)_t+c^j(\partial_j z_i-\partial_i z_j)-\partial_i v &=0 .
 \end{split}
\]
Here \(B\) is the smooth scalar source from Section 3 or zero,
and the coefficients have exactly the stated dependence on \(U\)
or on \((v,z)\). At frozen principal level change \(v\) to
\(w=v+c^i z_i\). The equations have principal parts
\(Dw-H^{ij}\partial_i z_j,\ Dz_i-\partial_i w\).
The form \(w^2+H^{ij}z_i z_j\), together with \(U^2\), symmetrizes
and is uniformly positive on compact state ranges. Taking the
spatial exterior derivative of the second equation gives homogeneous
transport of the curl with smooth zeroth order terms. It starts at
zero, so \(z=\nabla U\) is preserved. The convolved data are smooth
and compactly supported with a strict initial range margin, as
needed for local existence. None of these facts supplies a common
lower bound in the convolution parameter. We use the supremum of
smooth admissible times, with no assertion that the solution is
defined at that supremum.

## 5. A different profile forces collapse for the exact mollifications

Here is an independent obstruction with a change of datum. We first give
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
All lower derivative estimates needed for membership hold by the same \(L^2\)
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
Restrict to the small one-sided branch where \(V(a)\le1\).
With \(b_0=|V'(0)|>0\) shrink it so that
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

## 7. Endpoint products and the conformal direction

Here are elementary estimates at the actual indices. In two dimensions
\(H^{3/4}\hookrightarrow L^4\), for example by Fourier
Hausdorff-Young and \(\langle\xi\rangle^{-3/4}\in L^4\).
A bounded \(m\) with \(\nabla m\in L^4\) satisfies
\[
  \|m w\|_{H^{3/4}}\le
       C(\|m\|_\infty+\|\nabla m\|_4)\|w\|_{H^{3/4}} .
 \tag{28}
\]
In the difference integral use
\(\|(\Delta_h m)w\|_2\le |h|\|\nabla m\|_4\|w\|_4\)
for \(|h|\le1\), where \(\Delta_h\) denotes translation minus identity.
For larger \(h\) use \(2\|m\|_\infty\|w\|_2\).
The other difference falls on \(w\) with a bounded coefficient.
This proves (28) including constant parts of coefficients.

For \(U\in H^{7/4}\) with compact state range in a smooth chart,
\(m=M(U)\) satisfies (28) continuously in \(U\). Use uniform
convergence, \(H^{3/4}\) convergence of the spatial derivatives and
\(\nabla m=M'(U)\nabla U\) in \(L^4\). The same reasoning and (28)
applied to the derivative give continuity of
\(M(U)-M(0)\) in \(H^{7/4}\) when the chart contains zero, with its
\(L^2\) bound by the mean value theorem on the relevant compact
range. For curves in \(C_tH^{7/4}\cap C^1_t H^{3/4}\) the time
chain rule into \(H^{3/4}\) follows by applying (28) to the mean
value formula for time differences. Smooth extensions of state
functions off compact subcharts may be used. These arguments also
work componentwise on the gradient ball.

It follows that the scalar flux is well-defined and continuous in
\(H^{3/4}\) before taking its distributional divergence. For
\(\phi\in C_tH^{11/4}\cap C^1_tH^{7/4}\) the state is continuous in
\(H^{7/4}\) and the terms \(\phi_{ti},\phi_{ij}\) are continuous in
\(H^{3/4}\). The admissible state stays in a compact subball locally
in time, by spatial decay, continuity and time compactness. Formula
(28) applies to \(q^{0i}/q^{00},q^{ij}/q^{00}\). Thus the solved
equation defines \(\phi_{tt}\) distributionally by a \(C_t H^{3/4}\)
right hand side. No gradient-dependent volume or connection term
belongs to this equation.

Suppose \(g(u)=\theta(u)g(0)\) on an interval \(J\subset I\)
containing zero in its interior, with \(\theta>0\). In three spacetime
dimensions
\[
 \det g(u)=\theta^3\det g(0),\qquad
 A(u)=\theta^{1/2} A(0),\qquad
 \Psi(u)=\int_0^u\sqrt{\theta(v)}\,dv .
 \tag{29}
\]
The weak scalar equation becomes the constant coefficient equation
\(q(0)^{ab}\partial_{ab}w=0\) for \(w=\Psi(u)\).
The chain rules just proved show the equivalence in both directions
as long as the range stays in the chart. For physical data \((F,G_0)\)
use the linear data \((\Psi(F),\Psi'(F)G_0)\). In the frame translating
by \(c(0)t\) the linear equation is \(w_{tt}-H(0)^{ij}w_{ij}=0\)
for the translated field, with the velocity adjusted by
\(c(0)\cdot\nabla w(0)\). Its Fourier solution uses
\(\cos(t\mu),\sin(t\mu)/\mu\), \(\mu=\sqrt{H(0)[\xi,\xi]}\), with
the value \(t\) at zero. The multipliers give bounded continuous
evolution in the stated norm pair on every bounded time interval
and uniqueness there, including for distributional solutions with
these continuous traces (localize in frequency and solve the linear
ODE). Transforming back preserves the time derivative order.

When \(F\) has range compact in \(J\), the range of the linear solution
stays compact in \(\Psi(J)\) for a short time by uniform spatial
continuity in time. At the same time the linear solutions for
\[
    \big(\Psi(\eta_\epsilon*F),\
       \Psi'(\eta_\epsilon*F)(\eta_\epsilon*G_0)\big)
 \tag{30}
\]
converge in the full continuous norm pair by (28) and composition.
For all sufficiently small \(\epsilon\) they stay in one compact
subinterval of \(\Psi(J)\) on the same time interval, by the embedding
of \(H^{7/4}\) and the initial margin. Apply \(\Psi^{-1}\) to each.
The smooth solutions have precisely the prescribed convolved traces
and converge in the continuous norm pair to the solution for
\((F,G_0)\). This proves proper solvability, local uniqueness in
the continuous class in the chart, and local continuous dependence.
If conformality holds only near zero take the data norm small enough
for the initial margin. If it holds on \(I\) take \(J=I\) for each
admissible datum with compact initial range. This argument does not
require that \(\Psi(I)\) be the whole line.

## 8. Consequences and quantifiers

At a scalar state, if \(q'\) vanishes as a quadratic form on the null
cone of \(q\), then \(q'=\gamma q\). In a basis reducing \(q\) to
\(\operatorname{diag}(-1,1,1)\), evaluate \(q'\) at \((1,n)\)
and \((1,-n)\), \(|n|=1\). The mixed entries vanish, and the spatial
form is constant on the circle, equal to minus the time entry.
On an interval \(\gamma=(q^{00})'/q^{00}\) is smooth. Integration
gives conformality with a positive factor on every such interval
containing zero. Thus failure of local conformality supplies defective
states arbitrarily close to zero, even if every derivative of the
defect vanishes at zero.

* **Scalar.** Universal proper local solvability for sufficiently
  small admissible data at \(7/4,3/4\) is equivalent to conformality
  near zero. Universal proper local solvability for all data with
  initial range compact in \(I\) is equivalent to conformality on
  \(I\). Necessity follows from Sections 4 and 6, or independently
  from Sections 5 and 6. Sufficiency is (29)–(30).
* **Gradient.** Universal proper local solvability for sufficiently
  small admissible data at \(11/4,7/4\) implies
  \[
    (\partial_{p_c}q^{ab})(p)\xi_a\xi_b\xi_c=0
    \quad\text{for every sufficiently small }p
    \text{ and every }q(p)\text{-null }\xi .
  \]
  Otherwise choose a sequence of defective states tending to zero
  and use Section 6. The all-data version requires the identity
  throughout \(B_\rho\), using the larger cutoff there. For the
  converses see [the energy argument](04-gradient-sufficiency.md),
  Sections 10 and 13. Its hypotheses use the identity on an open
  set containing the initial state range.

The negative assertions use one datum per obstruction, with a common
support ball for the small-data family. For the monotone profile every
selected distribution must coincide with the smooth plane on the open
tube and cannot be \(L^1_t H^r_x\) up to zero. For (16) **no distribution**
has the stated selection property, since the exact smooth lifespans
tend to zero. This second proof uses planar initial agreement in the
interior and the order of characteristics. It requires no compactness
of the approximants. Section 13 proves collapse also for the original
profile, using a different family of disks. All the data estimates
use the ordinary norms with no logarithmic multiplier.

## 9. Further result for the gradient problem without selection

There is a local comparison with a smooth potential on every fixed
interior (12) even for an **unselected** potential in the continuous
endpoint class. The key is an algebraic correction in three spacetime
variables. A direct quadratic energy would have a term bounded only
by \(C|\partial h|\,|h|^2\), with \(h\) the difference of the gradients.
Bounding \(\partial h\) in \(L^\infty\) is unjustified. The following
correction adds one power of \(h\).

### A polynomial identity

For a fixed nondegenerate symmetric three by three matrix \(Q\), the map
\[
  (J_3,m_2)\ \longmapsto\
  \tfrac12(\partial_{h_b}J_3^a+\partial_{h_a}J_3^b)-m_2 Q^{ab}
 \tag{31}
\]
from vector homogeneous cubics and scalar homogeneous quadratics in
\(h=(h_0,h_1,h_2)\) to symmetric matrices of homogeneous quadratics
is invertible. Both dimensions are \(3\cdot10+6=6\cdot6\).
For the kernel let \(E^{ab}=m_2 Q^{ab}\) be a symmetric gradient.
Commuting the polynomial derivatives, denoted by commas, gives
\[
 E^{ab}_{,cd}+E^{cd}_{,ab}-E^{ad}_{,cb}-E^{cb}_{,ad}=0 .
\]
Write \(M^{cd}=\partial_{h_c}\partial_{h_d}m_2\). Contract with
the inverse of \(Q\) on \(a,b\). In dimension three the result is
\(M^{cd}+Q^{cd}\operatorname{tr}(Q^{-1}M)=0\).
A second trace gives zero trace and then \(M=0\).
Thus \(m_2=0\). The remaining symmetric gradient is zero, implying
all second derivatives of \(J_3\) vanish by adding two differentiated
symmetric gradients and subtracting the third with permuted indices.
Homogeneity gives \(J_3=0\). This proves (31), with smooth dependence
of the inverse on \(Q\).

### Relative energy on a fixed interior

Work in the comparison frame with the symbol normalized here as
\(Q(p)=q(p)/(-q^{00}(p))\), so \(Q^{00}=-1\) (opposite sign to
(11)'s operator). Let \(P=\partial U\) be the smooth reference,
\(p=\partial\phi\) the candidate state and \(h=p-P\).
Put \(T=(1,c(P))\), and use
\[
 J_2^a(P,h)=\tfrac12 T^a Q(P)[h,h]
                       -(T\cdot h) Q(P)^{ab}h_b .
\]
Its time component is
\(\tfrac12((T\cdot h)^2+H(P)[h_x,h_x])\).
The spatial components are
\(c J_2^0-(T\cdot h)H(P)h_x\), so (13) holds with margin \(\kappa\)
for the reference. The symmetric \(h\)-gradient of \(J_2\) is
\(-(T\cdot h)Q(P)\). Apply (31) with \(Q=Q(P)\) and target
\(-(T\cdot h)dQ(P)[h]\). For \(J=J_2+J_3\) this gives
\[
 \operatorname{sym}\nabla_h J
     = ( -T\cdot h + m_2 )\, Q(P+h)+O(|h|^3).
 \tag{32}
\]
All coefficients are smooth on the reference range. For \(|h|\)
sufficiently small the time component remains comparable to
\(|h|^2\) and the lateral flux remains nonnegative, since the
correction is cubic and (12) is strictly inside the enclosing cone
in the sense of (13).

By Section 7, \(p\in C_tH^{7/4}\) and \(\partial_{t,x}p\in C_tH^{3/4}\).
In particular local products and the chain rule in (32) are ordinary
first-order Sobolev ones. The tensor \(\partial_a h_b\) is symmetric,
and the two equations hold almost everywhere, giving
\[
 Q(p)^{ab}\partial_a h_b
       =-(Q(p)-Q(P))^{ab}\partial_a P_b .
\]
Consequently differentiation of the current, including its dependence
on \(P\), gives
\[
         |\partial_a J^a|
             \le C_U\big(|h|^2+|h|^3|\partial_{t,x}h|\big).
 \tag{33}
\]
There is no derivative of \(p\) hidden in \(C_U\).

On each disk of (12) use the simultaneous \(L^2,H^{7/4}\) extension
in Section 2. Since \(7/12>1/2\), Fourier embedding in \(L^4\)
and interpolation give
\[
 \|h\|_4^3\le C\|h\|_2^2\|h\|_{H^{7/4}},\qquad
 \int |h|^3|\partial_{t,x}h|
    \le C\|\partial_{t,x}h\|_4\|h\|_{H^{7/4}}\|h\|_2^2 .
 \tag{34}
\]
The two norms multiplying the energy are bounded on the fixed
interior. The spatial norms here are intrinsic on the disk. The
estimate follows by extending \(h\), interpolating at one third of
\(7/4\), and using both extension bounds, including the \(L^2\)
bound in terms of the **local** \(L^2\) norm.

The initial state agrees exactly on the base. Continuity into bounded
continuous functions gives a short interval of small \(|h|\).
Integrate (33) on the moving disks. The current is continuous and
locally \(W^{1,4}\) up to the faces, so the divergence identity follows
also by smooth approximation on fixed truncated domains and the trace
formula. By (34) and Gronwall the energy stays zero. Continuity extends
this equality to the entire fixed interior. Equality of the potentials
follows from the initial constant, or just use their equal gradients
for the lower bound. Exhausting the tube and using (15) proves that
for the monotone data with a gradient defect there is no admissible
\(C_t H^{11/4}\cap C^1_t H^{7/4}\) solution with the traces, even
without \(\mathrm{PA}_{11/4}\).

This proof also works for \(p\in L^\infty_tH^{7/4}_x\) with the
solved equation, the prescribed state trace and admissible range.
Indeed the coefficient functions are smooth on a neighborhood of the
closed ball. The equation and the gradient identities give
\(\partial_t p\in L^\infty_t H^{3/4}_x\). The Lipschitz representative
in \(H^{3/4}\), interpolated with the uniform \(H^{7/4}\) bound, is
continuous in \(H^s\) for \(1<s<7/4\), sufficient for the pointwise
bootstrap. The bounds in (34) then hold almost everywhere. After (22)
all these local regularities follow by the spatial linear maps,
translations and the constant chain rule for time derivatives.

### Further self-check at state order \(3/2\)

In fact (34) reaches the ordinary order \(3/2\) on the gradient
state. Suppose \(p=\partial\phi\) is continuous up to the base,
admissible with the prescribed state trace and locally in
\(L^2_t H^{3/2}_x\) up to the base. Use the same solved equation,
now with products of bounded coefficients and locally
\(L^2_tL^4_x\) derivatives. The spatial derivatives of \(p\) have
this integrability by \(H^{1/2}(\mathbb R^2)\hookrightarrow L^4\).
For a direct check on the full space, decompose \(f\) into dyadic
pieces \(f_N\) including the low ball. Then
\[
 \|f^2\|_2\lesssim
     \sum_{M\le N} M\|f_M\|_2\|f_N\|_2
   = \sum_{M\le N}(M/N)^{1/2}
           (M^{1/2}\|f_M\|_2)(N^{1/2}\|f_N\|_2)
   \lesssim\|f\|_{H^{1/2}}^2 .
\]
The first bound uses the spatial Fourier support of \(f_M\)
and the last uses the summable dyadic kernel. The gradient
identities and solved equation then give the same time-space
integrability for \(\partial_t p\). These properties persist under
the time-preserving linear frame change.

On each fixed strict disk interpolate at \(1/3\) between \(L^2\)
and \(H^{3/2}\) using Section 2's extension with fractional part
\(1/2\). This gives
\[
          \|h\|_4^3\lesssim\|h\|_2^2\|h\|_{H^{3/2}} .
\]
Consequently the coefficient of \(\|h\|_2^2\) in the integrated
version of (33) is bounded by
\(C_U(1+\|\partial h\|_4\|h\|_{H^{3/2}})\), integrable in time.
The continuous current now has local \(W^{1,2}\) regularity,
sufficient for integration, and continuity of the state gives
the same smallness bootstrap. Gronwall gives exact comparison.
In particular \(p\in L^\infty_t H^{3/2}_x\) with the admissible
range and state trace suffices for this conclusion without a
separate continuity assumption. In that case
\(\partial_t p\in L^\infty_tL^4_x\) locally, so interpolation
of local \(L^2\) continuity with the uniform \(H^{3/2}\) bound
gives continuity in \(H^s\) for \(1<s<3/2\), hence in space and
time. The symbol is smooth even on a neighborhood of the closed
ball, as assumed.

The lower bound (15) alone would be insufficient at this weaker
regularity. Instead apply the comparison to the strict interiors
in Section 14. Their center velocities are constant, so translation
by the center velocity reduces each to a fixed-center disk with
strict margin by (49). Equality of gradients on the countable union
forces (51) for \(\phi_{ss}\) on almost every small positive slice,
which is incompatible even with local \(L^2\) integrability there.
Thus the same ordinary \(H^{11/4}\times H^{7/4}\) data exclude
solutions in this larger state class. For (16) the continuous
state contradiction of Section 12 suffices.

There is even a dyadic variant of this check. Retain the continuous
state and the traces, but assume only local \(L^2_t B^{3/2}_{2,\infty}\)
up to the base. Here the spatial norm takes the supremum of the
dyadic \(L^2\) norms times frequency to the power \(3/2\), including
the low ball. Assume the local bound on a neighborhood of the
closed disk, using spatial cutoffs. The solved equation gives
\[
       |\partial_t h|\le C_U(|\nabla_x h|+|h|)
\]
almost everywhere by subtraction and smoothness on the state ball.
Thus the current still has locally integrable weak derivatives.
At each time extend the restriction of \(h\) on the disk by the
reflection of Section 2 using matching through order two. This
extension composed with restriction is uniformly bounded on
full \(L^2\) and \(H^2\). Hence it is bounded on the stated Besov
space. Indeed at frequency \(N\), input frequencies \(J\le N\)
cost \(C N^{-2}\sum_{J\le N}J^{2-3/2}\) per unit Besov norm, and
the rest cost \(C\sum_{J>N}J^{-3/2}\). Both sums are dyadic.
Write \(E=\|h\|_{L^2(D)}\) on the disk and choose \(M\ge E\)
bounding the extended Besov norm with \(M\in L^2_t\). The extended
\(L^2\) norm is at most \(C E\). For \(E>0\) split the extension
at a dyadic \(K\asymp(M/E)^{2/3}\). Bernstein and geometric sums give
\[
  \|h\|_\infty\lesssim K E+K^{-1/2}M\lesssim M^{2/3}E^{1/3},
 \quad
  \|\nabla h_{\le K}\|_\infty\lesssim K^{1/2}M,\quad
  \|\nabla h_{>K}\|_2\lesssim K^{-1/2}M .
\]
Consequently
\[
 \int_D |h|^3|\nabla h|
  \lesssim E^2\|h\|_\infty K^{1/2}M
          + E\|h\|_\infty^2 K^{-1/2}M
  \lesssim M^2 E^2 .
\]
At \(E=0\) the integral vanishes. The extra \(|h|^4\) from
the time derivative is controlled by boundedness of the state.
This gives the same Gronwall argument with an integrable
coefficient, including the lateral sign by continuity. If the
state norm is essentially bounded in time, continuity follows
from local \(L^2\) time continuity and interpolation into spatial
\(H^s\), \(1<s<3/2\), just as above. These improvements concern
the possible solution class. They use the original ordinary data.

## 10. Unselected scalar comparison in a special class

For the scalar model let \(w=\int_0^u V(v)^{-1}dv\).
The equation is exactly
\[
        (-\partial_t^2+\partial_s^2+\partial_z^2)w
                  +\partial_s^2 F_1(w)=0,\qquad
        F_1'(w)=V(u(w))^2-1 .
 \tag{35}
\]
This follows by using the density in each flux. More generally the
following argument applies when in the comparison frame
\[
        A(u)=a_0(u)\{Q_0+b_1(u)\,l\otimes l\},
 \tag{36}
\]
with \(a_0>0\), constant Lorentz \(Q_0\) of the chosen signature,
\(Q_0^{00}<0\), and constant vector \(l\).
Take \(b_1(z_*)=0\) by absorbing its background value in \(Q_0\),
and suppose \(Q_0\) and the reference cones are enclosed as in
Section 3. They are so after (22)–(25) for a defective background.
Use \(w' (u)=a_0(u)\) and \(F_1'(w)=b_1(u(w))\).
Then (35) holds with \(\Box_0=Q_0^{ab}\partial_{ab}\) and
\(D=l^a\partial_a\) in place of the two indicated operators
\(\Box_{\rm flat}\) and \(\partial_s\), respectively. If (36) is
local in state, stay inside its chart by continuity from the base
and the comparison below.

Let \(w_0\) be the transformed smooth reference, \(H_0=w-w_0\),
\(B_0=F_1(w)-F_1(w_0)\). On a fixed interior (12) the difference
and its first time derivative have zero traces at the base.
Solve the auxiliary **linear** equation
\[
               \Box_0 v=-D B_0,\qquad (v,v_t)|_{t=0}=0 .
\]
For this step cut off \(B_0\) to zero outside a slightly larger
smooth reference interior, keeping it unchanged on a neighborhood
of (12). For a local chart first fix a time interval of the
pointwise bootstrap and take the larger interior sufficiently close.
The source is \(C_t H^{3/4}\) by (28), so Duhamel's formula gives
\(\partial v\in C_tH^{3/4}\).
On (12), \(Dv-H_0\) solves the homogeneous constant-coefficient
equation with zero traces. Even if \(l^0\ne0\), the second time
derivative of \(v\) at the base vanishes there by the source and
initial traces. Finite propagation gives
\[
                              Dv=H_0 .
 \tag{37}
\]
For instance convolve the homogeneous difference spatially on the
slightly larger interior. The convolved equation recovers two
classical time derivatives, the convolved traces vanish on the base
of (12), and (13) applies. Pass to distributions. The extra interior
exists for each fixed (12) by strict inclusion and continuity.

Here the other components of \(\partial v\) need only be controlled
in energy. Set \(p=\partial v\) and
\[
 W(w_0,h)=\int_0^h (F_1(w_0+y)-F_1(w_0))\,dy,\qquad
 Q_r=Q_0+F_1'(w_0)l\otimes l,\quad T=(1,c(Q_r)).
\]
Use the current
\[
 J^a=T^a\{\tfrac12 Q_0[p,p]+ W(w_0,H_0)\}
           -(T\cdot p)\{Q_0^{ab}p_b+l^a B_0\}.
 \tag{38}
\]
Because of (37), its quadratic part is the current \(J_2\) of
Section 9 with \(Q_r\), including the positive factor \(-Q_r^{00}\).
The error is at most \(C |H_0|\, |p|^2\), so smallness of the
**scalar difference alone** gives coercivity and nonnegative lateral
flux. Differentiating formally, the terms with derivatives of \(p\)
cancel by symmetry, \(W_h=B_0\), (37) and the auxiliary equation.
The remaining terms have size \(O_{w_0}(|p|^2)\) since
\(W_{w_0}=O(H_0^2)\).

To justify this without taking products of second derivatives of
\(v\) with rough factors, replace \(v\) by its spatial smoothing
\(v_j\). In the current use \(H_j=Dv_j=(H_0)_j\) and
\(B_j=F_1(w_0+H_j)-F_1(w_0)\). The equation now has residual
\(D(B_j-(B_0)_j)\to0\) in \(C_t L^2\) on (12). This follows from
the strong convergence of the scalar difference and its first
derivatives there, by (28), on a slightly larger interior. The
equality in (37) holds on such an interior by the same constant
coefficient argument. The differentiated current has just the
additional term \(-(T\cdot\partial v_j)\) times this residual.
Its integrated cost tends to zero. The initial energy vanishes,
and \(H_j\) stays uniformly small whenever \(H_0\) is sufficiently
small, by uniform convergence. Gronwall and passage to the limit
give \(\partial v=0\), hence \(H_0=0\). As in Section 9 continuity
closes the pointwise bootstrap.

Thus for (35), and under (36) at a defective background, the
monotone data exclude even unselected scalar solutions in
\(C_t H^{7/4}\cap C^1_t H^{3/4}\) satisfying the weak equation and
the given traces. This argument uses no gradient chart for the
rough auxiliary \(v\).

## 11. A direct check on the gradient equation in the source leads

Use the model in [Ohlmann v2, (12)–(13)](https://arxiv.org/pdf/2107.03732v2#page=4).
With our sign put \(m=\operatorname{diag}(-1,1,1)\),
\(l=(-1,1,0)\), \(D=\partial_s-\partial_t\), \(v=D\phi\).
The reduced symbol is \(q=m+v\,l\otimes l\). Its cubic at the
background zero on \(\xi=(-1,1,0)\) equals \(8\). It meets the
hypotheses on a sufficiently small ball. In fact one can use
**zero initial displacement** here. This is an additional test
independent of the source's extension or localization.

On planes, \( (1-v)v_t+(1+v)v_s=0\). Write
\(V(v)=(1+v)/(1-v)\), set
\[
        v_0=-\lambda h/(2-\lambda h),\qquad
                   (\phi,\phi_t)|_{t=0}=(0,-v_0).
\]
The velocity has the ordinary \(H^{7/4}\) bound by the first note
and Section 2, and \(V(v_0)=1-\lambda h\). On \(v\le0\) the covariant
metric \(m^{-1}-v(m^{-1}l)\otimes(m^{-1}l)\) has causal velocities
inside the unit disk because \(l\) is null for \(m^{-1}\).
Let \(v\) be the first note's plane with this speed. Recover
\[
 \phi(t,s)=-\int_0^t v(\tau,s+t-\tau)\,d\tau,\qquad
 \phi_s=\int_{v_0(s+t)}^{v(t,s)}\frac{dw}{1+V(w)} .
\]
The backward line stays in the disk and the second identity follows
by differentiating \(v\) along it. The gradient is small since
\(\phi_t=\phi_s-v\). In \(\phi_{ss}\) the term \(v_s/(1+V(v))\)
has the separated leading values of (8) in the first note. The other
term, from \(s+t\), is \(O(\lambda(1+|\log t|^\alpha))\) on the
bands, negligible for fixed \(\lambda\). Thus (15) and Section 9
give the ordinary endpoint obstruction, also without selection.
For (16) replace \(h\) by \(h_*\) in the same zero-displacement
data. Section 5's planarity argument needs here only the transported
\(v\) and the cone bound on its range. Its initial convolution is
nonpositive on each fixed interior base for small enough scales.
The same strict crossing proves (20). These calculations use the
homogeneous reduced potential equation only. Further edition and
norm comparisons are in [the source note](sources.md).

## 12. A positive-time check on the modified datum

One can also separate the two tests on the **same** datum (16).
Fix any large \(n\) of Section 5, set \(d=m/8\), and take \(\kappa\)
as there. The bound \(d/2\gg Ke^{-4N}\) removes every deeper bump
on \(y\ge d/2\), so \(b_*\le B\) on that half-line. On
\(0\le t<T_*\) the label map is smooth with
\(J\ge\gamma=1-t/T_*>0\), and \(X(t,d/2)\le t+d/2\).
Hence its image contains the whole diameter of (12), and the plane
from the first note with \(f_*,h_*\) is smooth on every truncation
through \(t_0<T_*\). Smaller labels outside this branch play no role.
The reference cones satisfy (25) or the model bound throughout.

The two endpoints of the plateau have distinct scalar values or
distinct longitudinal components of the gradient, yet approach the
same point \((T_*,T_*+m,0)\) strictly inside (12). Therefore any
comparison forcing the plane on all the truncations already rules
out a continuous extension of that state over the crossing.
In particular Sections 9 and 10 exclude unselected solutions in their
respective classes also for (16). For the continuous class use
equality on each truncated disk and continuity. The same reasoning
for the \(L^\infty_t H^{7/4}\) gradient state uses its continuous
representative. There are crossings arbitrarily near zero for this
one datum.

There is a stronger norm calculation on a compact positive-time
neighborhood. For the scalar put \(W_1=u_s\), for the potential
\(W_1=\phi_{ss}\), in the comparison coordinates. The image of
\([y_1,y_2]\) has length \(\gamma(y_2-y_1)\), lies a distance
\(O_n(\gamma)\) from \(s=T_*+m\), and satisfies
\[
  |W_1|\ge c_n/\gamma,\qquad
  \int_{\text{diameter}} |W_1(t,s)|\,ds\le M_n<\infty .
\]
The first assertion is (7) of the first note with \(J=\gamma\).
For the second the same Jacobian cancels in \(ds\), leaving at
most \(\int |f_*'|dy\). In Section 11 the formula for \(\phi_{ss}\)
gives the same bounds after adjusting constants, since \(s+t\)
stays away from zero near this crossing. The cross section has a
fixed positive interior width here, depending on \(n\).

Start a second interval \(\gamma\) to the right of the image and
give it length \(A\gamma\), \(A>1+2M_n/c_n\). For all sufficiently
small \(\gamma\) it still fits in the same interior neighborhood.
By the integral bound at least length \(\gamma\) of that interval
has \(|W_1|\le c_n/(2\gamma)\). For pairs from the two sets keep
\(z\) in a fixed small central interval and \(|z'-z|\le\gamma\).
Both points stay inside (12). Their distance is \(O_n(\gamma)\)
and the measure of these pairs is \(\gtrsim_n\gamma^3\).
Thus
\[
 [W_1]^2_{3/4,(12)_t}\gtrsim_n
       \gamma^{-2}\gamma^3\gamma^{-7/2}=\gamma^{-5/2}.
 \tag{39}
\]
Here \((12)_t\) denotes the spatial disk at time \(t\).
The field norm is at least \(c_n\gamma^{-5/4}\) as \(t\uparrow T_*\).
The constants may deteriorate arbitrarily with \(n\).

Consequently even for smooth data perturbations that merely converge
in every \(C^j\) on compact subsets of the base, any common-slab
distributional limit agreeing by Section 3 cannot belong to
\(L^1_{\rm loc}((0,T);H^r)\). For any positive slab length choose
one crossing strictly within the slab and apply Sections 3 and 4
on countably many truncations approaching it. This test needs no
exact planarity of the perturbations. The proof of (20) uses exact
planarity on interior bases and rules out the common smooth slab
itself for the prescribed mollifications. Neither (39) nor (15)
assigns any value to a singular solution after a crossing.

## 13. Returning to the monotone datum with a moving center

The failed fold calculation in Section 4 concerns the **fixed**
enclosure \(D_t\). There is a separate smooth lifespan proof even
for the original monotone datum. A smaller disk can follow the
fastest longitudinal characteristic at its left tip. It needs
one-sided control of the longitudinal speed as one moves into the
disk. Uniform closeness in value alone would leave a positive error
at arbitrarily small angles.

**Claim.** For the monotone data from Sections 1–2 and 6, with any
of the stated defects and each fixed sufficiently small \(\lambda>0\),
the exact spatial mollifications satisfy
\[
       T_{\rm sm}(\epsilon)
              \le \frac{C}{\lambda\,\log^\alpha(1/\epsilon)}
              \quad\text{for all sufficiently small }\epsilon .
 \tag{40}
\]
Here \(T_{\rm sm}\) is the supremum of times of smooth admissible
existence from zero. Constants and the smallness threshold may
depend on the fixed background, defect, branch and kernel. This
does not follow from (15). We prove it by contradiction to smoothness,
using no bound for derivatives uniform in \(\epsilon\) during evolution.

### Transported variables and the favorable sign

Use the frame of Section 6 or the model frame. On a planar part
of a smooth solution, denote the two transported variables of
Sections 5–6 by \(R,L\), with speeds \(v=v_+\) and \(w=v_-\).
For clarity, the state on such a part is \(Z=Z(R,L)\), meaning the
scalar \(u\) or the transformed covector with fixed transverse entry.
Normalize the variables so that on the simple-wave segment
\[
              L=0,\qquad R=v=V(a).
\]
This is a separate smooth reparametrization of the plus invariant,
since \(V'(0)\ne0\). In the scalar case, before reparametrization
\(R=P_0(u)\) on the segment, with the primitive chosen as in Section 6.
In the potential case \(R=a\) there in the chart of that section.
Choose a small rectangle around \((1,0)\) containing the segment
in its interior. Shrink the amplitude if necessary. Throughout this
rectangle \(v-w\) and \(v_R\) have positive lower bounds. In fact
\(v_R=1\) on the segment. The full support function
\(S(R,L,n)=S(Z(R,L),n)\) consequently has \(S_R\ge0\) on a
fixed angular neighborhood of \(e_1\), by \(S(R,L,e_1)=v(R,L)\).
All relevant functions are smooth with bounded derivatives there.
For the scalar the primitive need only be defined on the planar
strip, with its additive constant fixed on the base.

Use \(D_+=\partial_t+v\partial_s,\ D_-=\partial_t+w\partial_s\).
Differentiate \(D_+R=D_-L=0\). Choose smooth bounded \(H_+,H_-\)
by one-variable integration on the rectangle so that
\[
  (H_+)_L=\frac{v_L}{v-w},\qquad
  (H_-)_R=\frac{w_R}{w-v}.
\]
With \(Y=e^{H_+}R_s,\ Z_-=e^{H_-}L_s\) we get the exact identities
\[
 D_+Y=-e^{-H_+}v_R Y^2,\qquad
 D_-Z_-=-e^{-H_-}w_L Z_-^2 .
 \tag{41}
\]
For example \(D_+L=(v-w)L_s\), which cancels the mixed product
in \(D_+R_s\). Thus on a planar moving strip from which both families
can be followed backwards to the base, for times at most one,
\[
       R_s\le C_1,\qquad |L_s|\le C_1
 \tag{42}
\]
if the base positive part of \(R_s\) and the base \(|L_s|\) are
sufficiently small. The first weighted slope is nonincreasing,
and the second stays small by the scalar quadratic ODE bound
\(|Z_-(t)|\le |Z_-(0)|/(1-Ct|Z_-(0)|)\).
The negative part of \(R_s\) can be arbitrarily large.

### Exact initial control

Let \(a_\epsilon=\sqrt{\epsilon}\), \(r_0=1/4\).
Use a base disk of radius \(r_0\) with left tip
\((a_\epsilon,0)\), center \((a_\epsilon+r_0,0)\).
Its distance to the complement of \(D_0\) is \(a_\epsilon\) for
small \(\epsilon\). The transformed kernel has radius at most
\(C\epsilon\), so its traces on this disk are exactly planar up to
the allowed affine terms. Uniformly on the moving sequence of bases,
\[
  (R,L)=(1-\lambda h,0)+o(1),\qquad
              (R_s,L_s)=(-\lambda b,0)+o(1).
 \tag{43}
\]
Indeed on sampled longitudinal coordinates \(s\ge a_\epsilon/2\)
up to a fixed bounded upper endpoint the simple state and its first
derivative are bounded by \(C(1+|\log\epsilon|)^M\), and its
second derivative by \(C a_\epsilon^{-1}(1+|\log\epsilon|)^M\)
for some fixed \(M\), by (4) of the first note. Here the simple
state for this estimate is \(f\) or the curve \(Z(f)\).
The scalar velocity and its first derivative have the latter
bound, with only a logarithmic power for the velocity itself.
Thus convolution errors for the scalar value, its first spatial
derivative and the velocity, or for the gradient state and its first
spatial derivative, are \(O(\sqrt{\epsilon}(1+|\log\epsilon|)^M)\).
Smooth changes of state cost only further logarithmic powers.
For the scalar integrate the primitive derivative error on the
base interval of length \(2r_0\), matching its constant at one
point. This proves (43) in that case too. In particular (42) has
uniform base bounds, while at the left tip
\[
                 Y(0)\le -c_1\lambda b(a_\epsilon).
 \tag{44}
\]

### Moving disk and control of the full boundary

Write
\[
 g_+(Z)=c(Z)+H(Z)e_1/\sqrt{H(Z)[e_1,e_1]} .
\]
This **velocity vector** attains the support \(S(Z,e_1)\), and its
first component equals \(v\). The transverse component matters even
though the eventual strip problem is one-dimensional.
For a hypothetical smooth solution choose an auxiliary
\(0<\eta<1\), independent of the convolution notation, and let its
left tip \(b_0(t)\in\mathbb R^2\) solve
\[
 \dot b_0=g_+(Z(t,b_0))+\eta e_1,\qquad b_0(0)=(a_\epsilon,0).
\]
Use the **actual** solution state here. Give the disk radius
\(r_d(t)=r_0-C_2t\) and center \(b_0(t)+r_d(t)e_1\).
We choose \(C_2\) fixed and work only up to
\(T_0=\min(1,r_0/(2C_2))\). At a boundary point with inward normal
\(n\) its position is \(x=b_0+r_d(e_1-n)\).
The outward conormal is
\[
 \big(C_2(1-n_1)+n\cdot \dot b_0,\ -n\big).
\]
By the same flux computation as (13) the margin needed for the
transverse zero-data energy is
\[
 \mathcal M=C_2(1-n_1)+n\cdot g_+(Z_b)+\eta n_1-S(Z(t,x),n),
              \qquad Z_b=Z(t,b_0).
 \tag{45}
\]

On any planar interval with the bounds (42), the two estimates
\[
 \begin{split}
   S(Z_b,n)-n\cdot g_+(Z_b)&\le C_3(1-n_1),\\
   S(Z(t,x),n)-S(Z_b,n)&\le C_4(1-n_1)
 \end{split} \tag{46}
\]
hold uniformly. The first is Taylor's theorem on the circle, since
the nonnegative difference vanishes at \(e_1\) and has vanishing
first angular derivative there. For the second near \(e_1\), at
fixed \(n\) integrate
\(S_R R_s+S_L L_s\le C\) over the diameter interval from the tip
to the longitudinal coordinate of \(x\). That interval has length
\(r_d(1-n_1)\). This uses only the upper bound on \(R_s\), since
\(S_R\ge0\). Away from \(e_1\) use boundedness and
\(1-n_1\gtrsim1\) on the remaining compact set. Choose
\(C_2\ge C_3+C_4+1\). Then (45) is at least
\((1-n_1)+\eta n_1\ge\eta\). The constants are chosen before
\(\eta\) and independently of the large negative slope.

Here is the continuation argument to justify using planarity in
(46). Start with a small full-state neighborhood of the ideal
segment, compactly inside the hyperbolic chart, and require
\(\mathcal M>\eta/2\) on the boundary. Initially (43) and (46) on
the base give these conditions. As long as they hold, the homogeneous
equation for the transverse derivative from Section 5 and its flux
give planarity on the whole disk. The projected strip is
\[
        b_0^1(t)\le s\le b_0^1(t)+2r_d(t).
\]
Although the transverse center moves, on this strip the same
one-dimensional equations hold since the scalar or the state
is independent of \(z\). For an affine potential subtract its
constant transverse slope times \(z\) before taking the restriction.
At the left endpoint (45) makes the boundary speed larger than
\(v\), and at the right endpoint smaller than \(w\). Both backward
families thus reach the base. The transported values in (43) keep
the state uniformly close to the ideal segment and strictly inside
the neighborhood. In the scalar case one can first transport the
unreparametrized primitive variables, which are defined throughout
the planar strip, to ensure that the reparametrization stays in
its rectangle. In the gradient case take the full-state neighborhood
small enough that its planar states lie in the chart.
Equation (41) now gives (42), and (46) improves the margin to
\(\eta\). Continuity closes the argument as long as the assumed
smooth solution exists up to \(T_0\). The tip ODE continues as well,
since its velocity stays bounded. This establishes (41) up to the
tip by smoothness from the interior.

### Contradiction on a smooth slab

Let \(c_2=\inf e^{-H_+}v_R>0\) on the chosen rectangle.
Suppose a smooth solution exists through
\[
             T_\epsilon=\frac{3}{c_2 c_1\lambda b(a_\epsilon)}
                    < T_0 .
\]
For this **fixed** smooth solution, \(|\partial_s Y|\) in the
moving disks is bounded by some \(M_\epsilon<\infty\) independently
of the auxiliary \(\eta\). All disks stay in a common compact spatial
set by the tip speed bound. The formula for \(Y_s\) uses only bounded
chart functions and finitely many derivatives of that solution.
In the scalar case spatial derivatives of the primitive are given
by the flux and its derivative, and its values are confined by the
transported invariants. No bound uniform in \(\epsilon\) is needed.

Along the tip equation (41) yields
\[
       \frac{d}{dt}Y(t,b_0^1(t))
            =-e^{-H_+}v_R Y^2+\eta\,\partial_s Y .
\]
Choose \(\eta\) so small that
\(\eta M_\epsilon< c_2(c_1\lambda b(a_\epsilon))^2/2\).
By (44) the slope remains negative and decreases with
\(Y'\le-c_2Y^2/2\). Integrating \( (1/Y)'\ge c_2/2\) contradicts
finite negative \(Y\) by time \(2/(c_2 c_1\lambda b(a_\epsilon))\).
This proves (40), since
\(b(\sqrt\epsilon)=\log^\alpha(K/\sqrt\epsilon)\) for small
\(\epsilon\). The auxiliary speed surplus was chosen after assuming
a fixed smooth solution, so no uniform smooth stability across a
shrinking margin has been used.

In particular the original monotone data also exclude **every**
distribution with \(\mathrm{PA}_r\). Section 4 remains a distinct
conditional argument for data approximations smooth on compact
interior bases, including ones that lose exact planarity. The
moving-tip argument in this section requires exact planarity of
the approximating traces on the interior bases. The original fold
still lies outside \(D_t\).

### Leading upper constant and an extra model check

In fact the argument gives, with the parameter of the initial
speed profile in this time slicing,
\[
 \limsup_{\epsilon\downarrow0}
       \lambda\log^\alpha(1/\epsilon)\,T_{\rm sm}(\epsilon)\le1 .
 \tag{47}
\]
Choose the additive function in \(H_+\) so that \(H_+(R,0)=0\).
Now \(L=o(1)\) everywhere in the moving disk by transport, and
\(v_R(R,0)=1\) throughout the reference interval by our choice
of coordinate. Thus \(e^{-H_+}v_R=1+o(1)\) uniformly there.
For any fixed \(0<\beta<1\) repeat the base estimate with
\(a_\epsilon=\epsilon^\beta\), for which the error in (43) is
\(O(\epsilon^{1-\beta}(1+|\log\epsilon|)^M)\).
Then \(Y(0)=-(1+o(1))\lambda b(a_\epsilon)\).
Given \(0<\nu<1/3\), take \(\epsilon\) small, and in the
contradiction argument take
\(\eta M_\epsilon<\nu(1-\nu)^2\lambda^2 b(a_\epsilon)^2\).
This gives \(Y'\le-(1-2\nu)Y^2\) while
\(Y\le-(1-\nu)\lambda b(a_\epsilon)\), which persists.
The resulting upper constant is at most
\(\beta^{-\alpha}/[(1-2\nu)(1-\nu)]\).
Send \(\nu\downarrow0\) and then \(\beta\uparrow1\).
There is no matching lower lifespan estimate here.

For Section 11 with zero displacement the same argument needs only
\(R=V(v)\) where now \(v=D\phi\). On the planar strip
\(R_t+R R_s=0\), so \(Y=R_s\) satisfies \(D_+Y=-Y^2\).
The symbol depends on \(R\) alone, \(S_R(R,e_1)=1\), and (43)
follows from the mollified initial velocity. This proves (47) for
that test as well.

## 14. What the moving disks see on each positive slice

There is a second use of the geometry of Section 13 which requires
only smooth convergence of the two initial traces on compact subsets
of the base. In particular it applies to hypothetical common-slab
sequences with transverse errors in their data. This time the moving
disk is prescribed by the **reference**. It reaches a different
region from \(D_t\). The distinction matters even at integer order.

Fix a small positive label \(a<1/8\), now independent of mollification,
and \(|z_0|<\sqrt a/2\). Start with the disk of radius \(r_0=1/4\)
centered at \((a+r_0,z_0)\). Its closure lies inside \(D_0\) since
\[
                 (1-r_0-a)^2+z_0^2 < (1-r_0)^2 .
\]
Write \(Z_a\) for the plane state at that label,
\(g_a=g_+(Z_a)\), \(V_a=V(f(a))\). On the time interval
\[
    0\le t<\min\left(\frac{r_0}{2C_2},\ \frac{1}{\lambda b(a)}\right)
\]
use radius \(r_d(t)=r_0-C_2t\) and center
\[
                  (a,z_0)+t g_a+r_d(t)e_1 .
 \tag{48}
\]
Its left tip has \(s=X(t,a)=a+tV_a\).
On \(y\ge a\) one has \(J\ge1-\lambda t b(a)>0\).
The inverse on this half-line therefore supplies a smooth reference
on every closed time truncation of the disk. It is the increasing
branch. The formulas for the field and potential, including their
affine backgrounds, still solve the equations there. They agree on
overlaps since at fixed \(t\) any two such half-lines use the same
inverse wherever both are defined.

For completeness, at a point of this disk the state is on the
simple segment with speed \(V(f(y))\le V_a\).
For \(n\) in a fixed neighborhood of \(e_1\), support on the
segment increases with its speed coordinate, as in Section 13.
Hence \(S(Z,n)\le S(Z_a,n)\) there. Elsewhere use boundedness
and \(1-n_1\gtrsim1\). The first inequality of (46) is unchanged.
It follows, enlarging \(C_2\) once if needed, that
\[
         C_2(1-n_1)+n\cdot g_a-S(Z,n)\ge0
 \tag{49}
\]
for every inward unit normal \(n\) and every reference state on the
disk. Keep the center (48) and reduce the radius by \(d+\kappa t\).
This adds a uniform \(\kappa\) to the margin, since (49) applies
also to the states on the smaller disk. The proof in Section 3
uses only this strict inequality, the lower radius bound (now one
can use \(r_0/4\)) and smoothness on the fixed truncation. All disk
extension and embedding constants transfer to this fixed range by
dilation. It proves local smooth convergence inside (48). No
comparison is made at a fold. For the zero-displacement case of
Section 11, support depends only on \(v\), and the same argument
applies. Its potential formula integrates over \(s+t-\tau\ge
X(\tau,a)\) on this branch.

Use countably many rational labels and transverse translations as
above and countably many interior truncations. On their open union
any common distributional limit equals the reference. At each
sufficiently small \(t>0\) let \(a_c=a_c(t)\) solve
\(\lambda t b(a_c)=1\) in the uncut part, and put
\[
  s_c=X(t,a_c)=t+a_c-h(a_c)/b(a_c)<t,\qquad
  z_c=t\,g_{a_c}^{\,2},
\]
where the superscript 2 is the transverse component.
For labels \(a\downarrow a_c\) from above the disks (48) are
defined at \(t\). Their union over the countable choices contains
\[
       s_c<s<s_c+r_0/4,\qquad |z-z_c|<\sqrt{a_c}/4 .
 \tag{50}
\]
Indeed for a point strictly inside (50) choose \(a>a_c\) so close
that the longitudinal excess over the tip is positive and less
than the radius, and \(z-tg_a^{\,2}\) lies strictly in the allowed
translation interval. Approximate that translation by a rational
one within the positive half-width of the section. This uses a
family of initial disks. A single tangent disk has vanishing width
at its tip.

At this fixed \(t\), \(J(t,a_c)=0,\ J_y(t,a_c)=-\lambda t b'(a_c)>0\).
Thus \(s-s_c\asymp_t(y-a_c)^2\), while \(f'(a_c)\ne0\).
On (50) the square of the longitudinal derivative \(u_s\) or
\(\phi_{ss}\) has divergent integral at the left end. In labels
the divergence is exactly
\[
              \int_{a_c}^{a_c+\delta}
                        \frac{|f'(y)|^2}{J(t,y)}\,dy=\infty .
 \tag{51}
\]
The width in (50) is positive for this fixed time. In Section 11
the extra term from \(v_0(s+t)\) is bounded near the edge for fixed
\(t>0\), and the leading factor remains nonzero.
Consequently even a locally square-integrable representative of
this **integer** derivative on the whole open slab is impossible
for such a distributional limit. Equality of the distributional
derivatives on the open union and Fubini give equality for almost
every time simultaneously on all its sections. Choose a compact
positive time interval within the small-time range and a spatial
ball containing (50) there. Equation (51) contradicts local square
integrability on that compact set. The same proof excludes a
slice representative in \(L^1_{\rm loc,t} H^k_{\rm loc,x}\) with
\(k=1\) or \(2\), respectively. For an actual smooth approximating
sequence surviving on a common slab the spatial \(L^2\) norms of
these derivatives on that ball must tend to infinity at **each**
such fixed time, by Fatou on the open union. This last statement
does not require a distributional limit.

The plane on the original \(D_t\) still has finite norm at each
positive time. Its left endpoint \(t\) is strictly to the right of
\(s_c(t)\). Formula (51) concerns a larger region reached by a
different comparison, and uses only the smooth side of the fold.
It does not continue any solution through it.

## 15. Remaining implications and the original scalar gap

The two requested **proper** necessity statements and the scalar
converse close under the stated hypotheses. The continuation below
also removes selection from both endpoint obstructions. The
gradient converse requires a separate estimate, linked below.

**Original scalar gap, now addressed.** The first missing
step in the argument above was comparison of a continuous endpoint weak solution
with a smooth interior plane for a scalar density outside (36).
Sections 3 and 13 compare smooth solutions. The general gradient
argument uses the extra spatial derivative of its state. A concrete
test for the scalar gap is
\[
             A(u)=\operatorname{diag}(-1,1+u,1-u),\qquad |u|<1/2 .
\]
It comes from \(g=|\det A| A^{-1}\) in three spacetime dimensions.
At zero the derivative on the null cone is \(\xi_1^2-\xi_2^2\),
which changes sign. A multiple of a fixed square modulo the
background form, as required by (36), cannot give it.

Already against the zero reference, for smooth compact fields the
energy
\[
  E=\tfrac12\int\big(u_t^2+(1+u)u_s^2+(1-u)u_z^2\big)
\]
has derivative \(\tfrac12\int u_t(u_s^2-u_z^2)\). An estimate of
this derivative by a bounded function of the endpoint norms times
\(E\) fails even for smooth traces. Take a compact smooth \(f\)
with \(g_1=f_s^2-f_z^2\) nonzero and traces
\[
            u=N^{-3/4}f(Nx),\qquad u_t=N^{1/4}g_1(Nx).
\]
The endpoint norms stay bounded, the energy is comparable to
\(N^{-3/2}\), and its derivative is a positive constant times
\(N^{-5/4}\). This disproves that direct energy estimate. It
gives no example of nonuniqueness.

The initial attempt at comparison for this sign-changing example
went as follows. Write \(D_\pm=\partial_s\pm\partial_z\).
The equation is
\(\Box_{\rm flat}u+\tfrac12 D_+D_-(u^2)=0\).
On a flat interior cone for two fields with matching traces, the
zero-data solution of
\(\Box_{\rm flat}v=-D_-(u^2-U^2)/2\) has \(D_+v=u-U\) by the
constant-coefficient argument of Section 10. The current (38) now
differentiates in the wrong direction for the cancellation.
The available bound on the other first derivatives of \(v\) from
Duhamel is \(H^{3/4}\), short of Section 9's state estimate.
The [continuation](03-scalar-comparison.md) keeps this failed
estimate visible, proves a comparison for this example by a
second potential, then handles arbitrary scalar curves in Sections
8–12 by a separate frequency estimate. In particular the scalar
equivalences in Section 8 of the present note hold also for
admissible weak solutions with the indicated traces in the
continuous endpoint class, omitting the selection requirement.
The conformal construction already supplies such solutions.

**Gradient sufficiency.** If the cubic vanishes at every nearby
state on its null cone, applying (24) along (23) gives constant
speed on each such simple curve. The inverse-speed construction
then stops. Proving existence for general data from this degeneracy
would require a separate argument. Neither the failure of the plane
construction nor the comparison in Section 9 supplies existence.

For a first test of what remains, put \(m=\operatorname{diag}(-1,1,1)\),
let \(e=(1,0,0)\), and take \(J^{12}=1,\ J^{21}=-1\) with all
other entries zero. The symmetric reduced symbol
\[
       q^{ab}(p)=m^{ab}+e^a J^{bc}p_c+e^b J^{ac}p_c
\]
has \(q^{00}=-1\) and positive spatial Schur complement. Its cubic
vanishes for every covector by skew symmetry of \(J\), while its
mixed coefficients vary with \(p\). The equation reads
\[
 \Box_{\rm flat}\phi+
       2(\phi_2\phi_{t1}-\phi_1\phi_{t2})=0 .
\]
On writing \(p_j=\partial_j\phi\), differentiation produces both
the original principal interaction on \(p_j\) and
\(2((\partial_2 p_j)\phi_{t1}-(\partial_1 p_j)\phi_{t2})\).
The latter is a spatial null form. A useful next calculation is
to estimate the high-frequency energy of \(p_j\) on a common
short interval for the exact smooth mollifications, exploiting the
angular cancellation in this term **and** the mixed principal
coefficients. In particular a product of collinear plane waves
tests none of the interaction between distinct directions.
The zero-difference argument in Section 9 of the scalar continuation
cannot give this estimate with nonzero rough data. Even a uniform
bound would still require a passage to continuous endpoint
solutions with traces and selection.

**Continuation of the gradient test.** The [fourth note](04-gradient-sufficiency.md)
retains the mixed example, treats the two characteristic modes for
a general symbol and derives a corrected energy bound (35).
Section 10 there treats the original traces and selection, Sections
11–13 treat variations, uniqueness and localization, and Section 14
records the strict range obtained by varying the powers. These
are author calculations and self-checks. The obstruction in the
first energy count at \(30/11\) is addressed in the
[fifth note](05-directional-estimates.md). The
[sixth note](06-packets-and-flux.md) continues the test of
separated frequencies in its Section 4 and derives the
energy estimate independently of that product bound.
Section 13 there states the resulting range and hypotheses.
The [seventh note](07-physical-estimates.md) takes up (61a),
retains the failed parameter choices and gives a further
range. Its Section 12 specifies the solution implications and
Section 19 gives a spatial test. The [eighth note](08-displaced-packets.md)
continues this test, applies the transverse current to the
background and records the next limiting estimate in (44c)–(47c).

All conclusions concern the stated equations and solution classes.
The arguments give upper lifespan bounds for the exact data
regularizations, with no claim about extensions beyond a shock,
uniqueness in unrelated weak classes or priority.
