# 01. The disk calculation

First calculation, using only the assigned problem and the local derivation
instructions. This note concerns local fields. There is no assumption about
a continuation of the fields to a solution outside the disk.

## Result and norms

Write \(G(v)=\int_0^v V(w)\,dw\), \(F(s)=\int_0^s f(u)\,du\).
For \(0<\lambda\le\lambda_0\) both initial pairs in the question have
their indicated ordinary Sobolev orders exactly for
\[
                         0<\alpha<1/2.
\]
Their norms are then comparable to \(\lambda\). For every \(\alpha>0\)
and every sufficiently small \(t>0\) the two evolved pair norms, in the
same orders as their respective data, are each comparable to
\[
              \lambda L^{\alpha+1},\qquad
 L=\log(K/r),\qquad h(r)/r=1/(\lambda t).
 \tag{1}
\]
The lower estimate applies to each component separately and to every
full-space extension. For fixed \(\lambda\) this is growth of order
\(\lambda^{-1/\alpha}t^{-1-1/\alpha}\). Each individual positive
slice is smooth up to its boundary.

Here the intrinsic \(k+\sigma\) norm uses all \(L^2\) derivatives through
order \(k\) and the stated double integrals for order \(k\). The full
space norm is the inhomogeneous Fourier \(H^{k+\sigma}(\mathbb R^2)\)
norm. On the full space, applying Plancherel to translated differences
and integrating the translation vector gives the multiplier
\(c_\sigma|\xi|^{2\sigma}\), by scaling and rotation. Thus restriction
of any extension bounds the intrinsic norm from above by a universal
multiple of the extension norm. The infimum over extensions defines the
restriction norm. For the converse upper comparison one may use the
Sobolev extension theorem for a fixed smooth ball (bounded extension
from \(W^{k+\sigma,2}\) with the difference norm). Translation and
dilation transfer that estimate uniformly here since the radii are in
\([1/2,1]\). No extension constant is used for the lower bounds.
Constants below may depend on \(K,\chi,\alpha,V\) and the differentiation
order. The smallness of \(\lambda_0\) may depend on these fixed inputs.

## An upper estimate including separated pairs

Put \(x=s-t,\ R=1-t\), so that the disk has sections
\(|z|<B(x)=\sqrt{x(2R-x)}\), \(0<x<2R\). For a function \(W(x)\)
and a pair \(0<x<u<2R\), write \(d=u-x\). The integrated kernel satisfies
\[
 \int_{-B(x)}^{B(x)}\int_{-B(u)}^{B(u)}
 (d^2+(z-z')^2)^{-1-\sigma}\,dz'\,dz
 \le C_\sigma\sqrt{x}\,d^{-1-2\sigma}.
 \tag{2}
\]
Indeed the inner integral is bounded by integrating the difference over
the line, then scaling by \(d\). For \(2x\le u\le3x\) near zero this
bound has the right order. One can take \(|z|\le c\sqrt{x}\) and
\(|z'-z|\le c d\) inside the two sections. Counting two full section
lengths at kernel size \(d^{-2-2\sigma}\) would overcount close pairs.

For locally absolutely continuous \(W\) we have
\[
 [W]^2_{\sigma,D_t}
       \le C_\sigma\int_0^{2R} v^{5/2-2\sigma}|W'(v)|^2\,dv.
 \tag{3}
\]
For \(d<x\) use \(|\Delta W|^2\le d\int_x^{x+d}|W'|^2\).
At fixed intermediate \(v\) and \(d\) the length of possible \(x\)'s
is at most \(d\), with \(d\le v,\ \sqrt{x}\le\sqrt v\). This gives
\(\sqrt v\int_0^v d^{1-2\sigma}\,dd\). For \(u\ge2x\) use
\[
 |\Delta W|^2\le\log(u/x)\int_x^u v|W'(v)|^2\,dv.
\]
After exchanging integrals the additional weight multiplying
\(v|W'(v)|^2\) is bounded by
\[
 C\int_0^v\!\sqrt{x}\int_v^\infty
       u^{-1-2\sigma}\log(u/x)\,du\,dx
       = C_\sigma' v^{3/2-2\sigma}.
\]
Both computations are uniform in the radii here. The second one uses
\(\sigma>0\). A bound by the two absolute values of \(W\) loses the
logarithmic cancellation in this calculation.

## Initial differentiations and the borderline

The small inverse branch gives \(|f|\lesssim\lambda h\) and
\(f'=-\lambda b/V'(f)\). The highest derivatives in the first pair
are \(f'\) and \(-V(f)f'\). Those in the second are
\(F''=f'\) and \((-G(f))'=-V(f)f'\), with all derivatives involving
\(z\) zero. Each relevant expression has the form
\[
              W=\lambda P(f)b,\qquad
   P(v)=-1/V'(v)\quad\text{or}\quad P(v)=V(v)/V'(v).
\]
Both factors are smooth and bounded away from zero on a fixed branch.
All required lower and top \(L^2\) norms are \(O(\lambda)\), by
boundedness of \(h\), the bounded integration interval for \(F\),
and \(\int_0^{1/2}\sqrt{s}\, b(s)^2 ds<\infty\).

With \(\ell=\log(K/s)\) near zero,
\[
 W'=-\lambda P(f)\alpha\,\ell^{\alpha-1}/s
                         +O(\lambda^2\ell^{2\alpha}).
 \tag{4}
\]
The relative error is \(O(\lambda s\ell^{\alpha+1})\), with fixed
\(\alpha>0\). On a uniform small interval the sign is fixed and
\(|W'|\asymp\lambda\ell^{\alpha-1}/s\). Away from the tip the derivative
is \(O(\lambda)\). By (3) the deciding integral for an upper bound is
\[
              \lambda^2\int_0^{s_0}
                 s^{1/2-2\sigma}\ell^{2\alpha-2}\,ds .
 \tag{5}
\]
For a lower bound integrate (4) over ratios \(2\le u/s\le3\),
getting \(|W(u)-W(s)|\gtrsim\lambda\ell^{\alpha-1}\).
Use the interior pairs after (2) and integrate over \(u\) of length
\(s\). This recovers (5) with a possibly smaller \(s_0\).
In particular the fractional threshold is \(3/4\). At \(3/4\) the
integral is a constant times \(\int^\infty \ell^{2\alpha-2}d\ell\),
which diverges also for \(\alpha=1/2\) (logarithmically in \(\ell\)).
This applies to all four top seminorms. At lower fractional orders all
fixed exponents here work and above the threshold none work. The
constant-profile case \(\alpha=0\) is outside the problem and would
remove the leading term in (4).

## Inversion and the scalar potential

Let \(M(y)=h(y)/y\). Strict decrease of \(b\) initially and
monotonicity thereafter give \(M(y)>b(y)\) for every \(y>0\).
Thus \(M\) decreases strictly from infinity to zero. For each \(t>0\)
there is a unique positive \(r\) as in (1). With
\[
 x=X(t,y)-t=y(1-M(y)/M(r)),\qquad
 J=X_y=1-b(y)/M(r)
\]
we have \(x<0\) for \(0<y<r\), and \(J>0\) for \(y\ge r\).
The latter branch maps onto \(x\ge0\), with smooth inverse even at
\(x=0\) for fixed \(t>0\). For \(t=0\) use \(y=s\).
Since \(0<V(f)\le1\), \(s-t\le y\le s\). At every fixed interior
initial point the inverse and its derivatives extend smoothly to
\(t=0\). A backward straight characteristic from \(D_t\) stays in
\(D_\tau\) for \(0\le\tau\le t\) by the triangle inequality. Its
longitudinal excess over \(\tau\) is \(y-\tau\lambda h(y)>0\).
There is no need to continue through a fold.

We obtain \(a_s=f'/J,\ a_t=-V(a)a_s\), hence
\(\partial_t a=\partial_s(-G(a))\). A potential with the required
constant and traces is
\[
       \phi(t,X(t,y),z)=F(y)+t\{f(y)V(f(y))-G(f(y))\}.
 \tag{6}
\]
Its label derivative is \(fJ\). Subtracting \(V(f)\phi_s\) from
its derivative at fixed label gives \(\phi_t=-G(a)\).
This proves compatibility, including the initial velocities.
The top expressions on the evolved slice now read
\[
              W(t,s)=\lambda P(f(y))\, b(y)/J(t,y).
 \tag{7}
\]

## Two positive-measure families of labels

Substituting \(u=r e^{-w}\) gives
\[
 M(r)=\int_0^\infty e^{-w}(L+w)^\alpha dw
       =L^\alpha(1+\alpha/L+O(L^{-2})).
\]
Taylor's formula on \(0\le w\le L/2\) and the exponential tail justify
the expansion for all fixed \(\alpha>0\). For \(y=qr,\ 2\le q\le3\)
it follows uniformly that
\[
 \begin{split}
 x &= (r/L)\{\alpha q\log q+O(L^{-1})\},\\
 J &= L^{-1}\{\alpha(1+\log q)+O(L^{-1})\},\\
 \frac{W(t,X(t,qr))}{\lambda L^{\alpha+1}}
   &= \frac{P(0)}{\alpha(1+\log q)}
         +O(L^{-1}+\lambda r L^\alpha).
 \end{split} \tag{8}
\]
Here \(h(qr)=O(r L^\alpha)\). Replacing the inverse-speed factor by
its value at zero has a small error relative to the oscillation on
separated label intervals. No affine speed assumption occurs.

Use \(q\in[2,9/4]\) and \(q'\in[11/4,3]\). The leading values in
(8) are strictly separated. Put \(\delta=r/L\). Each image interval
has length comparable to \(\delta\) since \(ds=Jr\,dq\) and
\(ds'=J'r\,dq'\), where \(J'\) here denotes the second Jacobian.
Both distances to the moving tip are comparable to \(\delta\), as is
\(|s'-s|\), by (8) or integration of \(J\) across the gap. The full
section widths are of order \(\sqrt{\delta}\). Take
\[
                  |z|\le c\sqrt{\delta},\qquad
                  |z'-z|\le c\delta
\]
with \(c>0\) small. Both points lie strictly inside \(D_t\) and their
distance is comparable to \(\delta\). These pairs have measure
\(\gtrsim \delta^2\sqrt{\delta}\,\delta\). Consequently
\[
 [W]^2_{\sigma,D_t}
   \gtrsim \lambda^2 L^{2\alpha+2}\delta^{3/2-2\sigma}.
 \tag{9}
\]
At \(3/4\) there is no remaining power of \(\delta\). The estimate holds
for every time with \(\lambda t\) sufficiently small, uniformly for
the stated small amplitudes. Using \(\sqrt r\) for the allowed width
or using \(r\) for the image length would change this count.

## Upper check and the meaning in time

For completeness, at \(3/4\) the upper estimate (3) has weight \(x\).
As \(x\le yJ\) on the increasing branch, (7) gives
\[
 \int x |W_x|^2 dx
 \le\int_r^2 y|W_y|^2dy
 \lesssim \lambda^2\int_r^2 y\,|b'|^2 J^{-4}dy
       +\lambda^4\int_r^2 y b^4 J^{-2}dy .
 \tag{10}
\]
Indeed \((b/J)_y=b'/J^2\). Throughout, \(J\gtrsim1/L\).
The second integral without its prefactor is \(O(L^2)\).
On \(\ell=\log(K/y)\ge L/2\), put \(v=L-\ell\). For large \(L\),
\(J\gtrsim(1+v)/L\), by the expansion of \(M(r)\) and the mean
value theorem on \([L/2,L]\). The first integral without its prefactor
therefore costs at most
\(C L^{2\alpha-2} L^4\int_0^\infty(1+v)^{-4}dv\).
On the remaining support \(J\gtrsim1\) and the cost is at most
\(C(1+\int_{\log(4K)}^{L/2}\ell^{2\alpha-2}d\ell)\).
The \(L^2\) terms follow even from
\(\sup |W|\lesssim\lambda L^{\alpha+1}\), (6), and boundedness
of \(a,G(a)\). This proves (1) on the disk. The asymptotic relation
\(L\sim(\lambda t)^{-1/\alpha}\) needs only the expansion for \(M(r)\).
A fixed positive time gives finite norms for each fixed amplitude.
There is no boundedness uniform down to \(\lambda=0\) on evolved slices.

For a fixed amplitude the intrinsic norms raised to a power \(p>0\)
have divergent time integral near zero precisely when
\(p\ge\alpha/(1+\alpha)\), including equality. In particular even
\(L^1_t\) fails for any common full-space field agreeing almost
everywhere on the open tube in the indicated orders. Spatial weak
derivatives then agree locally on almost every slice by Fubini and
distributional differentiation. For a compact exhaustion, first fix
\(0<\varepsilon<T\) in the small-time range. The closed pair families
above over \([\varepsilon,T]\) have compact projections strictly
inside the tube, since \(r(t)\) is continuous and positive there.
Only after estimating on these interiors let \(\varepsilon\downarrow0\).
There is no divergence on a single compact subset away from zero.
This conclusion uses agreement on the tube. It supplies no convergence
or comparison principle for a Cauchy problem by itself.
