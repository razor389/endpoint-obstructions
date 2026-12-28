# Angular summation on moving balls and transverse flux

This continuation uses [the fourth note](04-gradient-sufficiency.md)
for numbered formulas and [the fifth note](05-directional-estimates.md)
for lettered formulas. It concerns the homogeneous reduced potential
equation with \(p=\partial\phi\), in the given \(2+1\) slicing.
Keep \(q(p)\) smooth, symmetric Lorentz of signature \((-++)\),
\(q^{00}<0\), with (1) on an open set containing the initial
state range. Use the normalization \(q^{00}=-1\) and the shifted
roots (2). The calculation is a derivation and self-check. The
selection and solution conventions are those in the
[overview](../README.md).

Sections 1–3 give the estimate on the least input, (7a).
Section 4 treats an actual product and is independent of the
energy conclusion. Sections 5–8 give a proof path with fixed
rational parameters through \(r=66/25\). Sections 9–11 give
the further range (47a), including \(21/8\). Section 12
replaces the remaining global derivative estimates. Section 13
gives the combined range (60a) and the strict lower boundary.
The argument is an author proof attempt, pending independent
review. The [seventh note](07-physical-estimates.md) continues
from (61a) below and gives the updated range in (94b).

## 1. What is being tested

The immediate question after (AQ) is how to retain the gain
for a low sector at \(D\) against high energy at \(N\gg D\).
There is a specific failure in trying to freeze both generators
in the same ball. For coefficients in \(L^1_t C^\tau_x\),
freezing in a ball of radius \(R\) over an interval of size
\(T\) and coefficient mass \(O(T)\) costs \(J T R^\tau\)
at frequency \(J\). If the cost is order one at \(D\), it is
of order \(N/D\) at \(N\). Even the uniform error bound in
the equation for a single \(N\)-band can deteriorate with
\(N\). We separate two ways of using the difference of velocities.

First, the low sector itself is a sum of narrower ones. There
is an extra summation estimate because two balls which meet
at two times cannot have very different directions. This
will apply **uniformly in the other frequency** in (AB) and
(29), without a bound for a product of two half-waves.
Second, for an actual product we can test a one-dimensional
flux across the sector, keeping the high generator variable.

As before put \(s=r-1=1+\sigma\). We work on a smooth bootstrap
interval \([0,t_*]\subset[0,1]\) with
\(\|p(t)\|_{H^s}\le\epsilon_0\), on the original full-space
inhomogeneous Sobolev scale. In the calculations below one may
take \(0.616\le\sigma\le2/3\). We use \(W_0=U\) or \(Z\)
with \(B_J=\epsilon_0 J^{-s}\) or
\(B_J=\sup_{[0,t_*]}\|Z(t)\|_2\), respectively. Here \(U\)
is the two-component wave state of (2) and \(Z\) is its
variation in (38). The only hypothesis about higher Hölder
regularity for the next two sections is
\[
        \int_0^{t_*}\|p(t)\|_{C^\tau_x}\,dt\le C_\tau\epsilon_0,
                      \qquad \sigma\le\tau<1 .                  \tag{1a}
\]
We derive the exponents used for (1a) from the bootstrap itself.

## 2. The finer angular partition

Let \(J\) be a large dyadic frequency, put
\(\rho=J^{-d}\), \(T=J^{-k}\), \(R=T\rho\), and assume
\[
   \max\{(1-\tau d)/(1+\tau),\ 1-\tau+\tau d,\ 1-\sigma\}
                         < k < 1-2d,\qquad d>0 .                \tag{2a}
\]
The condition will be used with \(d\) close to
\(\tau/(2+\tau)\) from below. Indeed the first two lower
bounds agree with \(1-2d\) at that upper endpoint. We
will have \(2d<\sigma\), as required for the third one.

Partition time by the integral of \(1+\|p\|_{C^\tau}\) at
mass \(T\), as for (AL). There are at most \(C_\tau/T\)
intervals \(I\) of length at most \(T\). On one such interval
write \(P=P_{\le J}p\). Divide the \(J\)-annulus into
angular sectors indexed by \(\alpha\) of width comparable
to \(\rho\), with uniformly spaced centers \(n_\alpha\).
Use smooth sum partitions with uniform scaled symbol bounds
and bounded overlap. We allow a preliminary partition into
larger sectors \(\beta\) of width \(\delta\ge\rho\), or
one whole annulus. In particular we want to estimate
\[
              V_\beta=\pi_\beta\Delta_J W_0
                      =\sum_\alpha V_{\beta\alpha},
                 \qquad V_{\beta\alpha}=\pi_\alpha V_\beta .
\]
Include fixed enlargements when needed. There are only
boundedly many \(\beta\)'s for a given \(\alpha\).
The products of sector symbols have uniform scaled
derivative bounds on the finer rectangles. The support
and kernel proof of (AL) applies to this family.

For branch \(i=\pm\), place a grid of mesh \(R\) at the
start of \(I\) and let its centers \(X_{\alpha c}\) move by
\[
 X_{\alpha c}'=-v_i(p_{\alpha c},n_\alpha),\qquad
       p_{\alpha c}(t)=P(t,X_{\alpha c}(t)).
\]
Suppress the branch in the subscripts. The speed and the
small integrated Lipschitz bound
\(\int_I\|\partial_x P\|_\infty\,dt
\lesssim \epsilon_0 T J^{1-\sigma}\) imply bounded overlap
and coverage at every time for fixed \(\alpha,i\) with
a suitable fixed enlargement. Use the cutoffs \(\chi_{\alpha c}\)
in (X) of the fifth note with inner balls covering space.
Choose bounded nonnegative functions \(h_{\alpha c}(t,x)\)
forming a partition of unity in \(c\) supported in those
inner balls. These will only be used to reconstruct the
output. We never differentiate them.

For each \(\beta,\alpha,i,c\) take
\[
 w_{\beta\alpha i c}=\ell_i(p_{\alpha c}(t),D_x)V_{\beta\alpha},
 \qquad
 u_{\beta\alpha i c}=\widetilde\pi_{\alpha,J}
                         (\chi_{\alpha c} w_{\beta\alpha i c}),
\]
where \(\ell_i\) has a broad annular extension, and
\(\widetilde\pi_{\alpha,J}\) is an enlarged smooth sector
projection with gap at least \(c_0 J\rho\) around the
original support. The order of the row and physical cutoff
matters as in (W). Write \(F_{\beta\alpha i c}\) for the
residual of \(u_{\beta\alpha i c}\) under
\(\partial_t-\mathrm i\omega_i(p_{\alpha c}(t),D_x)\).
We use the packet bound in the following form.
\[
 \left(\sum_{\beta,\alpha,i,c}\|u_{\beta\alpha i c}(t_0)\|_2^2
       \right)^{1/2}
 +\int_I\left(\sum_{\beta,\alpha,i,c}\|F_{\beta\alpha i c}(t)\|_2^2
       \right)^{1/2}\,dt
                  \lesssim_\tau B_J .                           \tag{3a}
\]
Here \(t_0\) is the left end of \(I\). In particular the time
integral is **outside** the square norm for the sources.
For verification, (X),(AL) before integration give the
instantaneous square norm bounded by \(C B_J\) times
\[
 J^{1-\sigma}
 + (J^{1-\tau}\rho^{-\tau}+J R^\tau)
                         (1+\|p(t)\|_{C^\tau})
 +\rho/R+1/(JR^2).
\]
Projecting the output more tightly commutes with the frozen
generator and costs a bounded \(L^2\) multiplier. The first
term includes differentiation of the rows along the centers,
the next two cover the sector commutator and the spatial
freezing, and the last two follow by cancelling the center
velocity in the cutoff commutator. Each time integral is
bounded under (2a). The initial bound follows by overlap
after the common annular kernel majorant in (X). This proves
(3a) using the earlier equation estimates only.

## 3. Summing packets by counting directions

For fixed branch, write \(v_i(p,n)=b(p)+i H(p)n/
|H(p)^{1/2}n|\) with \(i\) denoting its real sign.
For unit vectors \(n,m\),
\[
 c|n-m|^2\le i\,(v_i(p,n)-v_i(p,m))\cdot(n-m)
                 \le C|n-m|^2.                                \tag{4a}
\]
Indeed for \(u=H^{1/2}n,\ w=H^{1/2}m\) the middle expression
is \((|u|+|w|)(1-\widehat u\cdot\widehat w)\), with hats
indicating unit vectors here. The constants are uniform by
compactness of the positive Schur complements. This checks
the sign for either branch even when both time roots have
the same sign.

Suppose packets at directions \(n,m\) have centers \(X,Y\)
both within \(C_0R\) of \(y\) at \(s_0\) and of \(x\) at
\(t\). Put \(h=|t-s_0|>0\). Throughout the intervening
interval,
\[
                 |X-Y|\lesssim R+h|n-m|
\]
by the Lipschitz bound in Section 2 and Gronwall. Integrate
the difference of the ODEs, projected onto \((n-m)/|n-m|\)
if the directions differ. Use (4a) at the state of \(X\).
The contribution from using the state of \(Y\) instead in
the second velocity is at most
\(C(R+h|n-m|)\int_I\|\nabla P\|_\infty\).
For large \(J\) absorb the part proportional to \(h|n-m|\).
Thus
\[
                         |n-m|\lesssim R/h .                    \tag{5a}
\]
This argument uses the shift at a common state in (4a) and
keeps the difference of shifts in the Lipschitz error.
For each fixed direction the number of possible centers
is bounded. Hence for fixed \(x,t,y,s_0\) and branch the
number of contributing labels \((\alpha,c)\) in the two
inner covers is at most
\[
                C\min(\rho^{-1},1+T/h) .
\]
When \(h=0\) the first bound suffices. The count is uniform
even if we use only a subset of the sectors.

For each \(\beta\), sum the frozen propagators with output
multipliers \(h_{\alpha c}(t,x)e_i(p_{\alpha c}(t),n_\alpha)\).
More precisely the input is an \(\ell^2_{\alpha i c}\) family
of \(L^2_x\) functions. On each use a smooth enlarged sector
multiplier equal to one on the support of \(u_{\beta\alpha i c}\)
and its source. Propagate from any common starting time in \(I\)
by the phase integral of the corresponding \(\omega_i\), multiply
by the indicated output, and sum. Call the resulting operator
\(\mathcal S_\beta\). It may be restricted to any remaining
subinterval. In its composition with its adjoint there are
only diagonal terms in the packet labels, since the input
space is a direct sum. Each spatial kernel is bounded by
\(C J^2\rho\) by Fourier area and bounded amplitudes. Its
output factors at both times require the two cover conditions
of (5a). Thus the composite kernel is bounded by
\[
          C J^2\rho\min(\rho^{-1},1+T/|t-s_0|).
\]
In particular the time convolution bound over \(I\) is
\(C J^2\rho T(1+|\log\rho|)\). By duality against
\(L^2_t L^1_x\), as for (Y), we obtain
\[
 \|\mathcal S_\beta\|_{\ell^2 L^2_x\to L^2(I;L^\infty_x)}
               \lesssim J (\rho T)^{1/2}(1+|\log\rho|)^{1/2}.
                                                                    \tag{6a}
\]
There is no need to dualize a general functional on
\(L^\infty\). Smooth inner partitions and band-limited
terms allow spatial evaluation on a countable dense set
and approximation by \(L^1_x\) tests. Equivalently prove
(6a) first for finite labels and use completion. Duhamel
with (6a) for each starting time, followed by Minkowski
in \(\beta\), gives the same bound times \(C_\tau B_J\)
for the reconstructed sum in \(\ell^2_\beta L^2(I;L^\infty)\)
by (3a).

### Reconstruction check

At each point use
\(\sum_i e_i(P(t,x),n_\alpha)\ell_i(P(t,x),n_\alpha)=I\).
The row and column replacement by \(p_{\alpha c}(t)\) on its
inner ball costs \(C R^\sigma\) in the matrix by (V).
There may be different centers for the two branches. Replacing
the constant-direction row by the multiplier row costs another
\(C\rho\) on the sector. Finally the error from deleting the
output projection on the inner ball is bounded by
\(C_m (JR\rho)^{-m}\) times the Fourier \(L^1\) norm of
\(V_{\beta\alpha}\), since the translated cutoff must shift
by at least \(c_0J\rho\). Here
\(JR\rho=J^{1-k-2d}\) grows by (2a). For every \(\alpha\)
the input Fourier norm is at most \(C J\sqrt{\rho}
\|V_{\beta\alpha}\|_2\). Summing directions by Cauchy,
using at most \(C/\rho\) of them per \(\beta\), and summing
squares over \(\beta\), gives the total instantaneous error
\[
                 C_m J(\rho+R^\sigma+(JR\rho)^{-m})B_J .
\]
Take \(m\) sufficiently large. We have
\((k+d)\sigma>d/2\) here. The error over \(I\) is bounded
by the right side of (6a) times \(C B_J\). In particular
there is no multiplicity of spatial centers in this step.

Summing squares over the time intervals gives
\[
 \left(\sum_\beta\|\pi_\beta\Delta_J W_0\|_{L^2_tL^\infty_x}^2
       \right)^{1/2}
       \lesssim_\tau J^{1-d/2}(1+\log J)^{1/2} B_J.             \tag{7a}
\]
This proof bounds the complete annulus or any coarser sector
grid at the same cost. It preserves a square sum even when
different packets use different frozen coefficients. Taking
absolute values in the synthesis map itself before composing
with the adjoint would lose this estimate.

### Strict iteration and a first improvement

For \(0.616\le\sigma\le 2/3\), let \(\tau_c(\sigma)\) be the
positive root
\[
  2\tau^2+(3-2\sigma)\tau-4\sigma=0,\qquad
           \tau_c=\sigma+\frac{\tau_c}{2(2+\tau_c)} .            \tag{8a}
\]
It lies in \((0.75,0.82)\), and \(2\tau_c/(2+\tau_c)<\sigma\).
For \(\tau\) between \(\sigma\) and this root, \(d\) may
approach \(\tau/(2+\tau)\) strictly from below in (2a).
Use (7a) on the whole annulus and recover \(p\) by the fixed
angular multiplier on that annulus. Summing the bands gives
\[
       \|p\|_{L^2_t C^{\tau'}_x}\lesssim_{\tau'}\epsilon_0
            \qquad\left(\tau'<\sigma+\frac{\tau}{2(2+\tau)}
                     \right)
\]
by taking \(d\) sufficiently close to its upper bound.
A band contributes at most
\(C\epsilon_0 J^{\tau'-\sigma-d/2}(1+\log J)^{1/2}\).
As in (AI), start with \(\tau=\sigma\) from the ordinary
state norm and take finitely many strict improvements to
reach every \(\tau'<\tau_c\) above \(\sigma\). This is an
a priori estimate using no higher norm of the solution.
The logarithm of (7a) remains in the proof and is absorbed
only at a **strictly** smaller exponent.

As a first application, retain the energy proof through (AG)
of the fifth note, changing just (Z) and the treatment of
the two near terms. For a sector grid of width \(J^{-a}\)
with \(a<d\), (7a) permits every \(\nu<(d-a)/2\) in (Z).
Hence \(1-\sigma-3a/2<\nu\) is feasible if
\(a>1-\sigma-d/2\). Take \(d\) close to
\(\tau_c/(2+\tau_c)\) and \(a\) just below
\((4\sigma-2)/3\). The strict compatibility condition is
\[
                       4\sigma+3\tau_c(\sigma)>5 .              \tag{9a}
\]
Indeed at the limit \(d/2=\tau_c-\sigma\).
For these exponents choose \(b\) as in (AO). All the other
conditions used for (AG) hold in this range. For example
(9a) implies \(\sigma>0.65\), so \(a\) can be chosen
above \(0.20\), with \(3a<\sigma,\ 1-\sigma-2a<0\),
and \(b<5/6\). Then the tail exponent
\(-\sigma-a/2+b(1-\sigma+2a)\) is negative.
The case \(\sigma=2/3\) can also use (AF) directly.
Thus (9a) improves (AP) on both the smooth energy and its
variation. The time gain in this argument is uniform in
\(N/D\) because it is taken on the least input alone.
This does not prove an arbitrary-ratio version of (AQ).

## 4. An actual product estimate at separated scales

There is a direct way to remove the freezing cost \(N/D\) for
a range of growing ratios. The statement here is independent
of the synthesis estimate except for the available exponents
in (1a). Let \(D\le N\), with the two frequencies denoted
by \(J=D,N\). Use \(\theta=D^{-a}\), \(T=D^{-k_0}\),
\(R=T\theta\), and the partition at mass \(T\) of (1a).
Take two sectors centered at \(n_D,n_N\), of aperture at most
a sufficiently small fixed fraction \(c_1\theta\), with
\[
          |i_D n_D-i_N n_N|\simeq\theta,\qquad i_D,i_N=\pm.
\]
Use smooth sector inputs \(V_J\) of \(U\) or a variation of
the same background. At each frequency use its own actual row
\[
        f_J=\ell_{i_J}(P^J(t,x),D_x)V_J,\qquad P^J=P_{\le J}p .
\]
As in (W) the notation uses left quantization with an enlarged
annular extension, and \(B_J\) is the corresponding band bound.
Assume
\[
 \begin{gathered}
   k_0+2a<1,\qquad (k_0+a)\sigma>a,\qquad
   N^{1-\sigma}+N^{1-\tau}\theta^{-\tau}\lesssim T^{-1}.
 \end{gathered}                                                   \tag{10a}
\]
Then on each interval \(I\) of the partition,
\[
             \|f_D f_N\|_{L^2(I\times\mathbb R^2)}
                 \lesssim (D/\theta)^{1/2}B_D B_N .             \tag{11a}
\]
For example take \(\sigma=0.64,\ \tau=0.775,\ a=0.22,\
k_0=0.49\). Condition (1a) follows by Section 3 for a
smooth solution in the stated bootstrap region, regardless
of whether a uniform lifespan at this order has been proved.
One can take \(N\le D^{1.3}\), since \(1.3(1-\sigma)=0.468\)
and \(1.3(1-\tau)+a\tau=0.463\). In contrast the cost of
freezing the \(N\) generator on the low moving balls at the
upper end is \(D^{1.3-0.49-0.71(0.775)}\), which grows.
Here the exponent \(k_0\) need not equal the exponent \(k\)
in the preceding angular summation estimate.

### Retaining the high generator

For each of the two components we use a slightly enlarged
sector projector \(\pi^+_J\), equal to one through an angular
and radial gap of at least \(c_2 J\theta\) in frequency and
still within a small multiple of \(c_1\theta\) in angle.
For \(u_J=\pi^+_J f_J\), the requisite scalar equation is
\[
   (u_J)_t=\mathrm i\, Q_J u_J+E_J,\qquad
   \|u_J\|_{L^\infty_t L^2_x}+\int_I\|E_J\|_2\,dt\lesssim B_J,
                    \qquad \|Q_J-Q_J^*\|_{2\to2}
                                        \lesssim J^{1-\sigma}. \tag{12a}
\]
The symbol of \(Q_J\) is \(\omega_{i_J}(P^J(t,x),\xi)\)
with a broad smooth annular cutoff equal to one on all
these sectors and a neighborhood of the original annulus.
It has kernel bounded by
\(C_m J^3(1+J|z|)^{-m}\) at displacement \(z\).
The adjoint difference follows by the mean value theorem
on the state at \(x\) and \(x-z\), since the symbol is real
and \(\|\nabla P^J\|_\infty\lesssim J^{1-\sigma}\).

To verify the equation before \(\pi^+_J\), apply the actual
row to the sector equation in (AL). Differentiating the row
costs \(C J^{1-\sigma}\) by the time bound in (X). In the
product of row and generator replace the state of the right
symbol at \(x-z\) by that at \(x\). Its difference is
\(O(|z| J^{1-\sigma})\) also after scaled frequency
derivatives, before multiplying by the order of the right
symbol. The left kernel's first moment gains \(1/J\) over
its order. The same calculation applies in the product of
\(Q_J\) with the row. Thus both errors have operator bound
\(C J^{1-\sigma}\) by kernel convolution. The two frozen
products agree by (2). The cutoffs can be matched since the
input is supported on the original annulus.

The commutator of \(\pi^+_J\) with \(Q_J\) costs at most
\(C J^{1-\tau}\theta^{-\tau}(1+\|p(t)\|_{C^\tau})\).
Indeed the kernel of \(\pi^+_J\) has absolute moment of
order \(\tau\) at most \(C(J\theta)^{-\tau}\), and the
difference of the right symbol between two spatial points
uses (1a), with uniform scaled frequency derivatives. This
also follows by expanding \(Q_J/J\) in its smooth directional
parameters. The band and original sector errors are bounded
by (AL). Integrating gives (12a) by (10a).

Deleting \(\pi^+_J\) at the end has the two estimates
\[
 \|(1-\pi^+_J) f_J\|_2\lesssim (J\theta)^{-\sigma} B_J,\quad
 \|(1-\pi^+_J) f_J\|_\infty
        \lesssim (J\theta)^{-\sigma}J\sqrt{\theta}\,B_J .        \tag{13a}
\]
Only a coefficient frequency \(\gtrsim J\theta\) can occur.
Sum its Fourier mass by the state series of Section 4 of
the fourth note, with the \(H^{1+\sigma}\) bound on each
composition minus its constant. For the second assertion
take Fourier \(L^1\) on the sector input. The same arguments
without the small factor hold on the full \(f_J\).

### The transverse current

Let \(e\) be the unit vector in the direction
\(i_N n_N-i_D n_D\). For \(|x-y|\le 2R\), put
\(v_D=v_{i_D}(P^D(t,x),n_D)\) and
\(v_N=v_{i_N}(P^N(t,y),n_N)\). By (4a) on the two signed
directions, and the state difference bound
\(C(R^\sigma+D^{-\sigma})=o(\theta)\), one has
\[
                (v_N-v_D)\cdot e\ge c\theta,\qquad
                |v_N-v_D|\le C\theta .                         \tag{14a}
\]
There is no assumed sign for an individual coordinate speed.
Use a nonnegative smooth \(\psi\) equal to one on the unit
ball and supported in the ball of radius two. Choose a large
fixed \(A\), set \(h=A/(D\theta)\), and define
\[
 K_h(s)=h^{-1}(1+(s/h)^2)^{-1},\qquad
 F_h(s)=\arctan(s/h),\qquad
 M(x,y)=\psi((x-y)/R) F_h(e\cdot(x-y)).
\]
Write \(W(x,y)=\psi((x-y)/R)K_h(e\cdot(x-y))\).
For large \(D\), \(h\ll R\) since \(D T\theta^2\)
grows by a power. With \(u=u_D,\ v=u_N\) consider
\[
               \mathcal J(t)=\iint M(x,y)|u(x)|^2 |v(y)|^2\,dxdy .
\]
Its absolute value is at most \(C B_D^2 B_N^2\).
The generator contribution to its derivative in the first
variable is the form of \(\mathrm i(M Q_D-Q_D^* M)\)
on \(u\) times the other density, and likewise in \(y\).
The adjoint errors and sources have time-integrated cost
\(C B_D^2 B_N^2\) by (12a). Taylor expansion of \(M\) to
first order in the commutator gives
\(-\nabla_x M\cdot(\partial_\xi Q_D)(x,D_x)\), and the
analogous term in \(y\). Indeed the kernel multiplier for
the first difference is \(\mathrm i z\) at displacement
\(z=x-x'\), giving the negative frequency derivative after
integration by parts. Replacing the velocity operators by
their central values gives the density coefficient
\[
          (v_N-v_D)\cdot e\, W
          +(v_N-v_D)\cdot(\nabla\psi)((x-y)/R) F_h(e\cdot(x-y))/R .
\]
The second term costs \(C\theta/R=C/T\). The first has the
desired sign. We justify both replacements at the width \(h\),
where using unweighted operator norms for the errors alone
would be too expensive.

For either spatial displacement \(z\), say in \(x\), we have
\[
 W(x-z,y)\le C(1+|z|/h)^2 W(x,y)+C |z|/(Rh).                    \tag{15a}
\]
Use the ratio bound on \(K_h\) and the Lipschitz bound on
\(\psi\), using \(\|K_h\|_\infty\le1/h\) for the difference
of cutoffs. It follows from \(2|u(x)u(x-z)|\le |u(x)|^2+
|u(x-z)|^2\) that a kernel error multiplied by \(W\), with
absolute kernel majorant \(H(z)\), has form bound
\[
 C\left(\int H(z)(1+|z|/h)^2\,dz\right)\mathcal D(t)
   + \frac{C}{Rh}\left(\int |z| H(z)\,dz\right)B_D^2 B_N^2,
 \qquad \mathcal D(t)=\iint W |u|^2|v|^2 .                     \tag{16a}
\]
The same proof works in \(y\).

On the slightly enlarged input sector the difference of the
velocity symbol and the central velocity has a kernel majorant
of mass \(C c_1\theta\) and absolute moments of order \(m\)
at most \(C_m c_1\theta(c_1 J\theta)^{-m}\). This follows
by subtracting at the central direction before scaling a
rectangle of dimensions \(J,c_1J\theta\), then differentiating
the scaled symbol. The constants are independent of small
\(c_1\) for a fixed choice of rescaled cutoffs. Insert this
cutoff equal to one on the support of \(u_J\).
Take \(A c_1\ge 1\). For the \(W\) term (16a) costs
\(C c_1\theta\,\mathcal D(t)+C (JRh)^{-1}B_D^2 B_N^2\).
For derivatives on \(\psi\) alone use the kernel mass at
cost \(C\theta/R\) in units of the norm product.

For the Taylor remainder use the broad generator kernel.
Along any intermediate point of the segment its cutoff
Hessian obeys
\[
 |M_{xx}(x-tz,y)|
 \lesssim h^{-1}(1+|z|/h)^2 W(x,y)
       +|z|/(Rh^2)+1/(Rh)+1/R^2,\qquad 0\le t\le1 ,
\]
by \(|K_h'|\lesssim K_h/h\) and (15a). The kernel gains
a factor \(|z|^2\). Using (16a) gives
\[
        C(Jh)^{-1}\mathcal D(t)
       + C\big(1/(J^2 R h^2)+1/(J R h)+1/(J R^2)\big)
                                               B_D^2 B_N^2 .
\]
Here and in (16a) we use physical time in \(\mathcal D\).
The parameter in the Hessian estimate is only a segment
parameter. Since \((Jh)^{-1}\le\theta/A\) and
\((JR)^{-1}\ll\theta\), all the uniform errors cost at
most \(C\theta/R\). First choose \(c_1\) small relative
to (14a), then \(A\) large relative to \(c_1\) and (14a).
The two weighted errors are absorbed. This proves after
integration
\[
                       \theta\int_I\mathcal D(t)\,dt
                                  \lesssim B_D^2 B_N^2 .         \tag{17a}
\]

To return to the diagonal, reproduce \(u\) with a rectangle
multiplier at \(D,D\theta\) in axes parallel and transverse
to the low central frequency. Its absolute kernel is bounded by
\[
   C_m D^2\theta (1+D|z_\parallel|+D\theta|z_\perp|)^{-m}.
\]
On \(|z|\le R\) this is bounded by \(C D K_h(e\cdot z)\)
for \(m\ge2\), with constants allowed to depend on \(A\)
and \(c_1\). Off that ball use the supremum of the kernel
with arbitrary polynomial decay in \(D\theta R\).
Cauchy in the convolution therefore gives
\[
 \int |u(y)|^2|v(y)|^2\,dy
    \lesssim D\mathcal D(t)
          + C_m D^2\theta(D\theta R)^{-m}B_D^2B_N^2 .
\]
Integrate and use (17a). Finally (13a) puts the low tail
in \(L^\infty_x\) or the high tail in \(L^2_x\), with
the other factor in the complementary space. Their ratio
to the bound in (11a) is at most
\(C (D T\theta^2)^{1/2}(D\theta)^{-\sigma}\), bounded
for \(\sigma>1/2\) and \(0<a<1/2\). This proves (11a).
In particular the phase error \(N T R^\tau\) is absent.
The last restriction in (10a) remains, from the sector
equations themselves, so this proof is not uniform in every
ratio on a prescribed low interval.

## 5. A different use of the time gain in the energy estimates

The product estimate (11a) still leaves arbitrarily large ratios
open. Here is a way to close the energy sum without inserting
(11a). Use the improved space bound on **one background factor**
in a number of the error terms, keeping the original Fourier
and angular bounds on others. The placements matter, especially
when a variation is the small input. We give the recalculation
for the concrete range
\[
                  16/25\le\sigma\le 2/3                         \tag{18a}
\]
which includes an ordinary potential order \(66/25\). This
subsumes the improvement (9a). The proof uses Sections 1–3
of this note and the energy construction of the preceding
two notes, independently of Section 4.

The **fixed** parameters in this count are exact rationals.
\[
              \tau=0.780,\quad a=0.2204,\quad b=0.765,\quad
                           c=0.828 .                            \tag{19a}
\]
Here \(L\simeq N^b\) is the background cutoff from (10) and
\(\delta_D=D^{-a}\) the cutoff in (16). The additional
division at \(\mu=N^c\) concerns the least frequency in
some trilinear errors, not the background cutoff. As before
the variation has its own lower cutoff \(M_*\simeq N^{1/2}\).
In (18a), \(\tau<\tau_c(\sigma)\) since
\(2\tau^2+(3-2\sigma)\tau-4\sigma<0\) already at \(16/25\).
Use
\[
     H(t)=1+\|p(t)\|_{C^\tau},\qquad \|H\|_{L^2(0,t_*)}\le C .
\]
For the near pieces we may choose a fine \(d>0.280\) in
(7a) by taking the input Hölder exponent just below \(\tau_c\).
In particular (Z) holds on the coarser \(\delta_J\) grid for
every \(\nu<(d-a)/2\). We have \(1-\sigma-3a/2<\nu\)
for some such choice. The inequality can be seen without
rounding from \(1-0.64-0.2204<0.280/2\).
Thus the near-angle improvement remains available. We cannot
use the entire earlier proof by just changing parameters.
For instance at \(\sigma=0.64\) the powers \(1-2\sigma+3a/2\),
\(1-2b\sigma\) and \(3a-\sigma\) are all positive.

We retain the notation \(E,f_N,m_N\) and \(G_*\) of the
fourth note. Write \(A_N=f_N/m_N\) in band norm bounds in
the following sections. We work on smooth solutions, permitting
the factor \(H(t)\) in **differential** bounds which will be
integrated before taking the supremum in time. We keep the
positivity estimates at each time in the original norms.

### Replacements for the source and residual bounds

The three principal changes for the background are
\[
\begin{split}
 \|\widetilde P_N T\|_2
       &\lesssim H N L^{-\tau} A_N,\\
 \|\widetilde P_N\mathcal E\|_2
       &\lesssim (1+H N L^{-\sigma-\tau})A_N,\\
 \|(\Delta_J U)_t-\mathrm i A(P,D_x)\Delta_J U\|_2
       &\lesssim H J L^{-\tau} A_J,\qquad J\gtrsim L .           \tag{20a}
\end{split}
\]
The last estimate is also available with \(A_J\) replaced
by \(C\epsilon_0 J^{-s}\). The coefficient \(P=P_{\le L}p\)
in the generator has no connection to the finer sector cutoff
of (2a).

Here is a product verification of (20a). A band \(K\) of any
smooth coefficient of \(p,P\), with its constant separated,
has supremum norm at most \(C H K^{-\tau}\) and \(L^2\)
norm at most \(C A_K\), by the mean-zero kernel and the
telescoping argument of Section 4 of the fourth note.
For undifferentiated factors of \(h=p-P\) use either
\(C\epsilon_0 L^{-\sigma}\) or \(C H L^{-\tau}\) in the
supremum norm. For differentiated inputs through \(K\) use
\(C\epsilon_0 K^{1-\sigma}\) or \(C H K^{1-\tau}\).
These estimates are true also after further partial summation
with smooth frequency cutoffs.

In \(B h^j\partial p\) for \(j=1,2\) put a largest frequency
\(K\gtrsim N\) in \(L^2\), leaving all other inputs at most
\(C K\) in the supremum norm. The differentiated input can
carry the high-pass cutoff. If the largest is on \(h\),
use the improved bound on the differentiated input and
\(K^{1-\tau}\lesssim K L^{-\tau}\). If it is differentiated,
use the improved bound on one \(h\). If it is on \(B\)
one has at least the same gains. This gives the factor
\(C H K L^{-\tau-(j-1)\sigma} A_K\). To justify the
bookkeeping with supremum norms, telescope the product of
partial sums, one slot at a time, so only the indicated
largest factor needs a band projection. The sum over \(K\)
uses \(\sigma>1/4\) as in (11). The purely low tail of
(10) is unchanged. For the commutator in (9) at comparable
frequency use \(J^{-1}\|\nabla F(P)\|_\infty\lesssim
H J^{-1}L^{1-\tau}\) from the smooth cutoff kernel.
For larger inputs the coefficient must be comparable to
the input and can be placed in \(L^\infty\) at cost
\(H K^{-\tau}\). For smaller inputs the coefficient at
\(J\) is in \(L^2\) and the differentiated input through
\(C J\) costs \(H J^{1-\tau}\). The difference term is
the product with \(j=1\). This proves (20a).

For the smooth variation the corresponding bounds are
\[
\begin{split}
 \|\widetilde P_N T_Z\|_2
        &\lesssim H N L^{-\tau} G_*,\\
 \|\widetilde P_N\mathcal E_Z\|_2
        &\lesssim H (N L^{-\sigma-\tau}+M_* N^{-\sigma})G_*,\\
 \|(\Delta_J Z)_t-\mathrm i A(P,D_x)\Delta_J Z\|_2
        &\lesssim H\,\lambda L^{-\tau}G_*,
               \quad M_*\lesssim J\lesssim\lambda,\quad
                       \lambda\gtrsim N .                       \tag{21a}
\end{split}
\]
In particular we do not require the stronger factor \(J L^{-\tau}\)
uniformly on a variation.

For \(B h^j\partial z\) in output \(N\) put the derivative
through \(C N\) in \(L^2\). The other factors cost at most
\(C H L^{-\tau-(j-1)\sigma}\) for \(j=1,2\).
For \(z_K\) with \(K\gg N\) use the projected product cost
\(C N\) on two \(L^2\)'s. If \(j=2\) the coefficient
\(B h^2\) at \(K\) costs \(C H K^{-s} L^{-\tau}\) in
\(L^2\) by the preceding telescope. The sum with \(K G_*\)
then costs at most \(C H N L^{-\tau-\sigma}G_*\).
If \(j=1\), use instead the minimum of the two bounds
\[
              C H G_*\min(K^{1-\tau},\,N K^{-\sigma}) .         \tag{22a}
\]
The first is from the coefficient supremum norm at \(K\),
the second from the projected product. Their sum over the
dyadic scales is at most \(C H G_* N^\gamma\), where
\[
                   \gamma=(1-\tau)/(1+\sigma-\tau)
                              <1-b\tau .
\]
The same minimum applies to \(Bz\partial p_K\) at \(K\gg N\),
using \(\partial p_K\) in \(L^\infty\), or \(B\partial p_K\)
in \(L^2\). For smaller differentiated backgrounds use the
supremum cost \(C H N^{1-\tau}\). For \(B h z\partial p\)
use \(H L^{-\tau}\) on \(h\) and the **ordinary** estimate
on the derivative, namely \(C N^{1-\sigma}\) through \(C N\)
or \(C N K^{-\sigma}\) above, with the projected product
as before. The omitted low variation terms are still bounded
as in (Q).

For the last line of (21a) the two products with one background
factor at output \(J\) cost, relative to \(C H G_*\), at most
\(J L^{-\tau}+J^{1-\tau}+J^\gamma\) by (22a) with \(N\)
replaced by \(J\). The commutator on inputs through \(C J\)
adds at most \(L^{1-\tau}\), and on higher inputs uses the
same minimum. All four costs are \(O(\lambda L^{-\tau})\)
in the stated range. These proofs keep the time gain on an
actual coefficient of the smooth background. They do not use
an improved fixed-time bound on the variation.

## 6. Low transport and the quadratic operators at (19a)

We record where the proof of (D) changes. Global summation
through **two** ordinary derivatives is unavailable at the bottom
of (18a). For (16) start the induction with global bounds through
one ordinary \(y\) derivative. This suffices for the smoothed
jet \(Z_D=(J_D,\partial_y J_D)\), since any additional derivatives
on the jet can go onto the kernel. The bound \(2a<\sigma\)
allows summation of the first derivatives. As in (D), for
\(j\) derivatives and total spacetime order \(h\) the increment
bounds are
\[
 C\epsilon_0 D^{h-\sigma+(1+j)a}\quad\text{globally},\qquad
 C\epsilon_0 D^{h-\sigma+(1/2+j)a}\quad\text{on a ball of radius }
                                                     C D^{-a}.  \tag{23a}
\]
The same bounds hold with an additional Euler derivative
\(E_y=y\cdot\partial_y\). To see this without a hidden
second global derivative, include the Euler derivative of
the jet in the induction. For a normalized bump \(\varrho_D\)
of radius \(\delta_D\), \(E_y(\varrho_D*f)-\varrho_D*(E_y f)\)
is convolution of \(f\) with
\(\operatorname{div}(z\varrho_D(z))\), of uniformly bounded
\(L^1\) norm. Apply this to the earlier weight and its first
derivatives, using \([E_y,\partial_j]=-\partial_j\).
Higher ordinary derivatives on either kernel cost
\(C_j\delta_D^{-j}\) as before. The ratio in (16) is
homogeneous of degree zero and (F) has degree one, so
this closes the same smallness induction for the enlarged
jet. From (23a) the second ordinary derivatives are bounded
**locally**, since \(5a/2<\sigma\). Globally they cost
at most \(C(1+\log L)L^{(3a-\sigma)_+}\).

In particular the local estimates for \(Z_D\) in Section 3
of the fifth note persist. The estimates below, unless stated
otherwise, hold with any fixed number of additional derivatives
scaled by \(L^{-a}\) in \(y\) on a ball of radius \(C L^{-a}\).
For increments at \(K\le L\) this follows by
\(L^{-a}\le K^{-a}\). For a smoothed earlier jet use the
kernel at \(D\). For (E) use the same Taylor remainder on
the enlarged ball for each scaled derivative.

### A local operator rule

A bound \(M_0\) on the symbol in \(L^\infty_x\) with those
scaled derivatives gives \(C M_0\) in the energy pairing on
the \(N\) band, modulo tails with arbitrary power gain in
\(N\), for the symbols considered here. Indeed divide both
high frequencies into squares of side \(N L^{-a}\).
On neighboring squares expand in the rescaled midpoint on
a fixed box into a summable Fourier series, as for (AB).
The exponentials translate the two high inputs, and each
spatial coefficient costs its supremum norm. Sum neighboring
pairs by Cauchy. The omitted terms have coefficient shifts
\(\gtrsim N L^{-a}\). All symbols used for this rule have
unrestricted absolute Fourier moments \(C_m L^{m+C}\)
by their original expressions and (23a). This includes
residuals before cancellation, computed using the band-limited
time derivatives from (C). Since \(b(1+a)<1\), the tail
can be bounded by Schur with any desired power gain. As
in (AB), either all the neighboring pairs are kept or the
cutoffs on the omitted pairs are summed before estimating
the tail. No derivative in \(x\) of an \(L^\infty\) symbol
is silently estimated by that same supremum norm.

### The diagonal

We now verify the changes to (E)–(H). The first term in
(14) and its principal cancellation with (16) are unchanged.
The near term (19) uses (AB),(AC) and (7a).
Outside the near term the target for the \(D\)-summation
is a time-integrable operator bound. The following checks
use the local operator rule.

* In (E) and in discarding the jet increments at \(K\ge D\),
  the factor multiplying the jet error is the actual
  \(\partial p_D\) in the array (14). It costs
  \(C H D^{1-\tau}\) in \(L^\infty_x\), with the frame
  matrices and their scaled derivatives bounded. The powers
  now are \(1-\tau-2a\) and \(1-\sigma-\tau+3a/2\).
  The input residual and velocity replacement, the change
  of background from \(P\) to \(P^D\), and derivatives on
  state factors in the amplitude can all retain the old
  worst global power \(1-2\sigma+a\).
* In (G), when a derivative hits the earlier jet use its
  original local bounds. At fixed \(x,y\) the remaining
  multiplier is a smooth annular-sector multiplier on the
  **one explicit input** at \(D\), with the state parameters
  frozen at that \(x\). At width \(\vartheta\gtrsim\delta_D\)
  its kernel has \(L^1\) cost \(C/\vartheta\) on the radial
  and undifferentiated parts, \(C\) on the tangential part
  by (F). This follows by rescaling the rectangle
  \(D,D\vartheta\), also after the scaled \(y\) derivatives.
  The signed distance and its scaled derivatives are
  \(O(\vartheta)\) there, and the product of the two
  tangential zeros is \(O(\vartheta^2)\). Use
  \(\|U_D\|_\infty\lesssim H D^{-\tau}\) by the annular
  reconstruction from \(p_D\). The resulting bound is
  \[
   C H D^{-\tau}
      (D^{1-\sigma+a/2}D^a+
                      D^{1-\sigma+3a/2}(1+\log D)).              \tag{24a}
  \]
* For the low commutator (H), fix a shell \(\vartheta\)
  in the **output argument of the multiplier** in (16).
  Freeze all its \(x\)-dependent parameters at the evaluation
  point. The commutation to be estimated is now of that
  constant multiplier \(m\) with a coefficient \(g(P^D)\)
  of the generator, on an annular order-one multiplier of
  \(U_D\). Its kernel has \(L^1\) cost \(C/\vartheta\)
  and first absolute moment \(C/(D\vartheta^2)\), with
  the same bounds for the scaled \(y\) derivatives.
  For coefficient frequencies below \(c D\vartheta\)
  the input can be restricted to a slightly enlarged angular
  sector since the commutator vanishes off it. The differentiated
  input there costs \(C D^{1-\sigma}\vartheta^{1/2}\)
  in supremum norm by (7). Use the kernel first moment
  and the derivative of the low coefficient, bounded by
  \(C H (D\vartheta)^{1-\tau}\).
  For the remaining coefficient use its supremum bound
  \(C H(D\vartheta)^{-\tau}\). In the order with \(m\)
  acting first use the sector bound on the input. When
  \(m\) acts last, bound the product in \(L^2\) and take
  \(C D\vartheta^{1/2}/\vartheta\) for the output multiplier
  from \(L^2\) to \(L^\infty\) by area. These arguments also
  bound the value at the evaluation point of each frozen
  commutator. Together the cost is
  \[
                C H D^{1-\sigma-\tau}
                              \vartheta^{-1/2-\tau}.             \tag{25a}
  \]
  Its sum is bounded by \(C H D^{1-\sigma-\tau+3a/2}\).
  This argument leaves the band derivative on the low
  input, without asserting a Fourier-mass improvement for
  the coefficient.

All the listed powers are negative in (18a). In particular
\(1-\sigma-\tau+3a/2\le-0.0894\), whereas the earlier power
with \(2\sigma\) in place of \(\sigma+\tau\) could have been
\(0.0506\). Thus the diagonal errors other than the near
term cost at most \(C H(t)\) in operator norm.

### Operator expansion

For the rest of the quadratic calculation keep the actual
Fourier majorants. In (I)–(J) the cancellation of order two
is algebraic. For order three the counting rule after (K)
still holds. If \(S\) has all three spacetime derivatives
its cost is at most \(C L^{3-\sigma+a/2}\). If all \(y\)
derivatives fall on an undifferentiated-in-spacetime \(S\),
the local bound at three derivatives is
\(C(1+\sum_{K\le L} K^{7a/2-\sigma})\). If \(S\) and the other
factors each have positive spacetime order, one gains
\(L^{-2\sigma}\) with at most \(5a/2\) lost. Consequently
the bound for the order-three remainder is
\[
 C N^{-2}(1+\log L)
                 (L^{3-\sigma+a/2}+ L^{3-2\sigma+7a/2}).        \tag{26a}
\]
Both terms decay for (19a). This does not need (AE).
The first two corrections have the same local bounds as
before by \(5a/2<\sigma\), and positivity follows from the
unchanged small zeroth-order perturbations. Pairing with the
source now uses (20a),(21a). In particular converting \(S^w\)
to left costs \(C N^{-1} L^{1-\sigma+3a/2}\) times the
source cost \(C H N L^{-\tau}\). This gives the required
strict power again. The Taylor errors are summable since
\(b(\sigma+\tau)>1\) and \(\sigma>1/2\). All errors charged
only to a global variation square here decay by a power of
\(N\), except the bounded operator errors, which are paired
with the band squares before summation.

## 7. Above the cutoff with a time-integrable coefficient

We use the same high exchange (25), closure, signs and time
correction (30) as before. The two large frequencies have
size \(\lambda\gtrsim N\), the least one has size \(\mu\),
and \(R_*=\max(1,\lambda/N)\). We continue to separate
the case \(\eta\) small relative to the high test, and
the case in which both nontest inputs are at least comparable
to the test and \(\mu=N\). Use \(\vartheta\) for a dyadic
angular width in the complementary region
\(\vartheta\gtrsim\delta_\mu\), allowing a single shell of
order one in the elliptic case. The argument below treats
the derivative of the coefficient and the commutations
separately. Replacing all the previous Fourier masses by
Hölder bounds would be unjustified.

### Common estimates and the near pieces

The quotient size on a shell is still \(C R_*/\vartheta\)
in global mass for the smooth energy. This uses only one
global derivative of the weight. As before the small
variation placement costs an extra \(N/\mu\) over the
small-background bound, absorbed by \((\mu/N)^s\) in
(41). For the small test variation apply (42) if the large
incoming signs differ and use ellipticity otherwise. This
removes \(R_*\) from the quotient bound in that placement.
To indicate the accounting, in the following table suppress
the band square \(A_N^2\) or the global variation square
\(G_*^2\), and bounded factors of \(\epsilon_0\). The
unrestricted block size includes the least-band Fourier
\(L^1\) cost. Where there is a small variation it also
includes the loss \(N/\mu\). The last two columns allow for
all remaining ratio costs in a **single** error estimate.
\[
\begin{array}{c|c|c}
 &\text{block bound}&\text{largest extra ratio}\\ \hline
 \text{small background}&\mu^{-\sigma}&1\\
 \text{small variation}&N^{-\sigma}&1\\
 \mu=N,\ \text{smooth energy}&
       N^{-\sigma}R_*^{-2s+1/2}&R_*^2\\
 \mu=N,\ \text{variation}&N^{-\sigma}R_*^{-s}&R_*
\end{array}                                                       \tag{27a}
\]
For the smooth energy one uses the envelope ratio from
Section 3 of the fourth note. Both ratio sums are geometric.
Use the shifted-sector Cauchy bound as in Section 5 of the
fifth note on a global majorant. This gains
\(\vartheta^{1/2}\), so the time correction itself still
has summable size, with the additional small factor
\(\epsilon_0\). When differentiating a band input, (20a)
and (21a) replace \(J L^{-\sigma}\) in the ordinary
principal substitution by at most \(C H\lambda L^{-\tau}\).
If a background is the least input use (20a) with its
ordinary band norm. Consequently the input residual costs
at most
\[
                C H N L^{-\sigma-\tau+a/2}                     \tag{28a}
\]
after summing in \(\mu,\lambda\). For a small variation one
sums \(N^{-\sigma}\mu^{a/2}\) through \(N\). The power of
\(N\) in (28a) is at most \(-0.001997\).

For the near trilinear term (29) retain the argument of
Section 9 of the fifth note, using (7a) on the least input.
One auxiliary series bound there required uniform summability
of Fourier coefficients in \(y\) of the first derivatives of
\(d\). Here the smoothing loss \(3a-\sigma\) can be positive,
so its earlier proof needs a change. We give one explicitly.

On a compact annulus the ordinary derivatives of \(w_K\)
in \(y\) of order \(j\), estimated in
\(L^1_{r_x}L^2_y\) after spatial Fourier transform, cost
at most
\[
                  C\epsilon_0 K^{-\sigma+(1/2+j)a}.             \tag{29a}
\]
Indeed expand (16) with the positive convolution majorants
before taking the \(L^2_y\) norm. For each explicit input
frequency, a shell of width \(\vartheta\) is supported on
an angular set of \(y\)-measure \(O(\vartheta)\) on the
annulus. Take this square-root gain by Minkowski, keeping the
other factors bounded by their global majorants and using
\(\delta_K^{-1}\) per jet derivative. Summation over shells
is geometric. This is a different use of the angular gain
from localizing the Fourier input in (23a). It uses only
one of the two gains. The argument for (29a) handles the
reflected conjugate in the real part of (16) as well.
Interpolate \(j=2,3\) as in Section 9 there. The absolute
sum of the \(L^\infty_x\) norms of the \(y\)-series coefficients
of \(\partial_y w_K\) costs at most
\(C K^{-\sigma+(5/2+\gamma)a}\) for any small \(\gamma>0\).
This is summable by (19a). The weight and its first
derivatives therefore admit the needed uniform series.
The price (AD) for a misplaced test direction still uses
the first global mixed moment, since
\(-\sigma-a/2+b(1-\sigma+2a)<0\). All other steps of the
near argument need only the bounded smoothed jet and its
scaled derivatives. In particular the integrated near
terms are bounded by the small supremum-square terms
in (AG), for both unknowns.

### Two localizations used in the complementary terms

In this section let
\[
       w=\min(L^{-a},\vartheta),\qquad B=Nw .
\]
All widths used below obey \(B\gtrsim N^{1-a}\).
The ratio \(L/B\) decays by a power since \(b+a<1\).
Coefficient frequencies of size greater than a fixed small
multiple of \(B\) can be discarded at arbitrary polynomial
gain in \(N\) using the unrestricted moments. The assertion
applies also to the separate frequency \(u_0\) of the extra
frozen generator in a commutation. Indeed its normalized
coefficients are smooth functions of \(P\), and the remaining
symbols use (23a) with finite moment bounds \(C_m L^{m+C}\).
One can smooth-cut the respective frequencies first. With
the larger ratio \(\lambda/N\), use the same homogeneous
factors as in (27a). No derivative of a cutoff at \(N\)
in a large input is taken without allowing the ratio in
that table. The tails can alternatively be bounded before
taking a multiplier difference by the separate terms and
one generator order \(\lambda\). For a small test variation
the bound without an extra \(R_*\) on the undifferentiated
quotient follows from (42) or ellipticity, including the
shifted arguments. The ratio sums therefore remain finite.

First, for a symbol already bounded by local Fourier majorants
near each weight argument, we may use the angular Cauchy gain
**in the following restricted situation**. The other inputs
are in two high bands and there is no arbitrary additional
shift. The total coefficient shift \(r_x\) is at most
\(c_0 B\). At fixed low variable and either fixed high
variable the other high one is determined up to that shift.
All weight arguments, including intermediate points in
(28), range over balls of radius \(C L^{-a}\), exactly
as in the first estimate in Section 5 there. In a row
or column estimate the low variable must be confined to a
sector of width \(C\vartheta\) about the fixed signed high
direction. For the small test one uses
\(|\xi-\xi'|\le c_0 N\vartheta\). For small \(\eta\)
one uses the signed-direction restriction with the actual
high argument, similarly within \(C\vartheta\). Thus first
integrate the local majorant in \(r_x\) for each such low
variable, then apply Cauchy to its Fourier \(L^1\) integral
on that sector. Schur on the two large factors gives the
local bound times \(\vartheta^{1/2}\) and the unrestricted
block size. The small shift restriction is essential to
this order of integration.

Second, when there is a small background at
\(\mu\le N^c\), we can spend an actual supremum norm
\(C H\mu^{-\tau}\) on it in (M) and (N).
In particular
\[
       \mu/N\lesssim L^{-a},\qquad c+ba<1 .                    \tag{30a}
\]
We detail the spatial localization for this substitution
next. This is where the second division of the low bands
enters.

### Closure and coefficient differentiations

In (M) the unexchanged test multiplier or the difference
(25) is closed **before** inserting the projections. Divide
the multiplier difference by the shift via the mean value
integral. Move each component of \(r_x\) onto the full
coefficient in \(x\) by Fourier inversion. This is exactly
the spatial derivative corresponding to that moment, with
no derivative on any of the three input functions. Equivalently
the spatial Fourier coefficient of this derivative at \(r_x\)
is \(\mathrm i r_x\) times the original coefficient there.
The test derivative costs \(1/N\) against at most \(\lambda\).
With the weight derivative this gives the local bound
\(C R_* L^{1-\sigma+3a/2}\) of (M).

For the time derivative of (30) and the second closure
we refine (N) to two **local** estimates.
\[
 \begin{array}{ll}
    C L^{1-\sigma+a/2}/\vartheta
                    &\text{frame, radial and undifferentiated terms},\\
    C L^{1-\sigma+3a/2}
                    &\text{tangential term}.
 \end{array}                                                       \tag{31a}
\]
As in (27a), allow the large ratio when present and the
small-variation factor. For the radial estimate use (23a)
with \(E_y\), and for the tangential one use the extra angle
in \((\eta/N)\cdot\partial_y d\) in (28). No such difference
is needed in the unexchanged terms. The angular zero of
the contractions and the quadratic size of the phase are
preserved under common state derivatives, so the same bounds
hold when a derivative hits a frame or a phase. Replacing
\(A(P,\xi)\) by \(A(P,\xi')\) in the conjugated generator
uses one spatial moment on the entire product. On the
retained shift range the divided difference is an integral
of smooth order-zero matrices on the annulus, so the
moment gives (31a) also for this second closure.

For \(\mu>N^c\), or a small variation at any \(\mu\), use
the local Schur argument above. On the first line of (31a)
the angular sum costs \(\mu^{a/2}\), bounded by \(C L^a\)
as \(b>1/2\). On the second line the angular sum with the
Cauchy gain is bounded. For (M) no angular gain or restriction
is needed. Thus the powers to check after (27a) are
\[
    L^{1-\sigma+3a/2} N^{-c\sigma},\qquad
    (1+\log N)L^{1-\sigma+3a/2} N^{-\sigma}.                    \tag{32a}
\]
Both decay, including the first which uses
\(b(1-\sigma+3a/2)-c\sigma\le-0.001611\).
The second allows even the count of low variation bands.

For small background \(\mu\le N^c\), keep the spatial
derivatives just described on the coefficients. Apply a smooth
spatial low-pass at \(c_0 B\) to the coefficient after those
derivatives. This costs a bounded \(L^1\) kernel, and the
remaining tail was treated above. We claim that the bounds
(M),(31a) on this part apply with the low factor in physical
\(L^\infty\), omitting the sector Cauchy gain. Here are the
rectangle and derivative checks.

* In (M) take \(\vartheta=1\) and high squares of side
  \(N L^{-a}\). The same applies to the opposite high
  branches of (31a) with elliptic denominator. By (30a)
  the two high arguments range over neighboring squares,
  and all normalized arguments of the weight vary by at
  most \(C L^{-a}\). Scaled differentiation in the low
  argument of size \(\mu\) through the closed test costs
  only \(C\mu/N\) per derivative passed to the weight.
* For equal high branches on a \(\vartheta\)-shell first
  split into neighboring signed sectors of width
  \(C\vartheta\). The actual high directions are within this
  range since \(|r_x|\le c_0 B\). For each such group take
  a longitudinal axis along the signed sector center. Use
  a rectangle of dimensions \(\mu,\mu\vartheta\) for the
  low input and subdivide the high sectors into rectangles
  of dimensions \(N L^{-a},B\) along and transverse to that
  axis. Both the low longitudinal and transverse widths
  fit these dimensions by (30a). In particular this step
  does **not** require \(\mu\le N\vartheta\). Only boundedly
  many partners are possible for each high rectangle,
  since the possible displacements are the low argument
  and the bounded shift. Cutoffs can be chosen on fixed
  enlargements using the common axis for each sector group.
* In these coordinates the signed directions differ from
  the axis by \(O(\vartheta)\), also after positive scaled
  derivatives. On the high segment \(\zeta+t\eta\) the
  perpendicular part of the low vector costs
  \(C\mu\vartheta\) with the same derivatives. Thus the
  angle difference of the two high directions retains its
  \(C(\mu/N)\vartheta\) bound in scaled derivatives. The
  normalized quotient of the phase by \(\mu\) has scaled
  derivatives \(O(\vartheta^2)\), by the rationalized formula
  preceding (5), with denominator bounded away from zero
  after extracting this angular power on the shell.
  These facts verify the smooth numerator and phase bounds
  in scaled coordinates. Each derivative of a weight or
  its jet at a segment point brings a factor at most
  \(C L^{-a}\) from the chart. The extra angular factor
  in the tangential component survives these derivatives.
  Thus (23a) gives (31a) with all fixed scaled derivatives
  needed for the series. In (M) the same argument uses
  the segment from \(\xi'\) to the actual \(\xi\) without
  the phase denominator.

Now expand on these **linear** frequency rectangles by the
Fourier series argument of Section 9 of the fifth note. For
each exponential use the low input or its smooth sector
projection in \(L^\infty_x\) and the high inputs in \(L^2_x\).
The low sector cutoff has uniform \(L^1\) kernel by rectangle
rescaling, hence costs \(C H\mu^{-\tau}\). Sum the high
pairs and sector groups by bounded overlap and Cauchy.
There is no integration over a varying family of low translates
outside these absolutely summable series. In particular the
first line in (31a) costs \(\mu^a\) after summing shells
and the second costs at most \(C(1+\log\mu)\).
Since the small background has \(\mu\gtrsim L\), the bound
in units of the band or variation square is at most
\[
 C H\sum_{L\lesssim\mu\le N^c}
       \mu^{-\tau}
        (L^{1-\sigma+a/2}\mu^a+
                     (1+\log\mu)L^{1-\sigma+3a/2})
    \lesssim H(1+\log L)L^{1-\sigma-\tau+3a/2}.                 \tag{33a}
\]
This verifies the switch of estimates, including the range
where the least frequency is no longer negligible compared
with a high sector's transverse width.

### Commuting each input generator

It remains to justify the replacement of the shifted
multiplier by the original one in differentiating (30).
As in (O), use the exact shift of the one input under
consideration and the smooth auxiliary band cutoffs. Let
\(u_0\) denote the generator coefficient frequency. We
separate three cases.

**Small variation, or input bands at least comparable to
the test.** Here there is no exchanged weight difference,
so one ordinary global derivative of the weights suffices.
On the small variation placement include \(N/\mu\) in
(27a) as before. At a small test with \(\lambda\gg N\)
use (42) on the closed triangle at the shifted argument.
Thus the shell derivative bound used in (O) holds with
global majorants. The translated-sector estimate for a
shift along the segment applies without any restriction
on the low-band shift. By (27a) these terms cost at most
\[
              C(1+\log N)L^{1-\sigma} N^{-\sigma+3a/2}          \tag{34a}
\]
in units of the indicated squares, after the ratio sums.
The exponent is at most \(-0.034\). This argument also
works for \(M_*\lesssim\mu<L\) in the small variation
case.

**Generator on the small background.** For a dyadic generator
coefficient frequency \(K\) its Fourier mass excluding the
order of the differentiated input is \(O(K^{-\sigma})\).
The constant part commutes. On a shell use the smaller of
the difference bound and the first-derivative bound.
\[
            C\min\left(\vartheta^{-1},
                         (K/\mu)\vartheta^{-2}\right).
\]
This means using the two endpoint multipliers separately
for \(K\ge\mu\vartheta\), and the integral of the derivative
along the shift otherwise. A smooth dyadic angular partition
of the complementary cutoff permits this choice shell by
shell. The extra cutoff derivative has the same bound as
the quotient derivative. Only a first weight derivative
enters the derivative with respect to the small argument
in (28). The area estimate at the shifted argument gives
\(\vartheta^{1/2}\) also for the endpoint bounds, using the
appropriate translated sector in each. Summing \(K\) gives
a cost \(C\mu^{-\sigma}\vartheta^{-1/2-\sigma}\) with that
gain. Multiplication by the low generator order \(\mu\)
and the block size gives after the angular sum
\[
                   C\mu^{1-2\sigma+a(1/2+\sigma)}.             \tag{35a}
\]
This decays uniformly since its exponent is at most
\(-0.028744\). Estimating the whole commutator by the
first moment alone would lose this improvement.

**Generator on a high argument with small background.**
A derivative in the large variable of the exchanged
difference in (28) can now hit the difference of first
weight derivatives. Use two **local** derivatives of
\(d\), bounded by (23a), before estimating.
For fixed small \(\eta\), the shell derivative of the
quotient at a displaced high argument costs
\[
                          C/(N\vartheta^2).                      \tag{36a}
\]
This is the local version of the bound preceding (O).
It holds with any fixed additional derivatives in the large
variables, including the generator shift, scaled by \(B\).
Indeed write the difference of the first weight derivatives
as the integral of the second derivative against \(\eta/N\).
All additional shifts divided by \(N\) are on scale
\(w\le L^{-a}\). The directions at the two high arguments
retain their \(O((\mu/N)\vartheta)\) difference, with the
first high derivative costing \(C\mu/N^2\) before scaling.
For the phase use (6) and
\(|\partial_\zeta^j\Phi|\lesssim_j\mu N^{-j}\) for \(j\ge2\)
on the equal high branches by the mean value formula.
Thus the extra derivatives scaled by \(B\le N\vartheta\)
respect the phase estimates in the quotient. In the
opposite-branch case the denominator has size \(N\)
and all frequency derivatives have their ordinary scales.
An actual test derivative only acts on its large-band cutoff.

In the shift integral place the factor \(u_0\) on its
generator coefficient. We justify the cost
\(C H L^{1-\tau}\) by estimating its physical derivative.
Discard \(|u_0|\) and the multiplier's own spatial frequencies
above \(c_0 B\) as previously justified, with smooth cutoffs.
For every fixed \(\eta\) and fixed interpolation parameter
in the shift, partition the high input \(\zeta\) into squares
of side \(B\) and the test \(\xi\) into corresponding
translated squares about \(\zeta+\eta\). Only boundedly
many partners occur by the two shift restrictions. Expand
in \(\zeta,\xi,u_0\) on these squares and the shift box,
with \(\eta\) fixed. The estimate (36a) and its scaled
derivatives give the same bound on the sum of \(L^\infty_x\)
coefficient norms. For the normalized generator one uses
the finite sum of state coefficients times order-one
constant multipliers in \(A\). After spatial Fourier
inversion in \(u_0\) the differentiated state coefficient
is a translate of its smooth low-pass, hence bounded by
\(C H L^{1-\tau}\) by the derivative bound on \(P\).
The input multiplier has size \(C N\) including its scaled
derivatives. Each term is therefore bounded by
\(C H L^{1-\tau}\vartheta^{-2}\) times the two high
\(L^2\) norms on the matched squares. This argument allows
the coefficient in (36a) itself to depend on \(x\).

To sum in \(\eta\), partition the two high inputs first
into sectors of size \(C\vartheta\) and use the preceding
square argument inside them for each fixed \(\eta\).
When the high signs agree the translated angular support
and the two restricted shifts require the low direction
to be within \(C\vartheta\) of the signed high directions.
The actual high directions have the same restriction
since \(B\le N\vartheta\). Thus after summing the squares
by Cauchy we can integrate the low Fourier input **on
that sector**, at cost \(C\epsilon_0\mu^{-\sigma}
\vartheta^{1/2}\), and sum the bounded-overlap high
sector pairs by Cauchy. This avoids summing a supremum of
a different coefficient over every high square. For
opposite high signs use the shell of size one. The resulting
cost after the angular and low-band sums is
\[
       C H L^{1-\tau}\sum_{\mu\gtrsim L}
                         \mu^{-\sigma+3a/2}
               \lesssim H L^{1-\sigma-\tau+3a/2}.              \tag{37a}
\]
Here the area gain belongs to the **low input** while
the improved spatial estimate belongs to the **separate
generator coefficient**. No time gain on a variation is
used in (37a).

After these commutations and the second closure, the rows
act on the pointwise generators at the arguments in the
triangle. The sign in (30) gives the negative of the
complementary tensor by \(\mathrm i\Phi\), as in Section 9
of the fourth note. The arguments for true Fourier inputs
in (28a)–(37a) used the actual translated relations instead.

## 8. Closing the energy estimates

We give the conclusion first with the rational choices (19a).
All the changes up to (37a) use the same energy
as (35) with (J) of the fifth note, and the analogous
variation energy. The zeroth-order difference from the
constant-frame energy is \(O(\epsilon_0)\) as an operator
on each band. The absolute sizes of the trilinear corrections
are still bounded using the instantaneous sector Bernstein
bound and the globally summable first derivatives. For
the variation one can use \(G_*^2\) even before the dyadic
sum since these corrections have strictly negative powers
of \(N\) and a factor \(\epsilon_0\). Here is a self-check
of the powers at the bottom of (18a). They have been
computed with \(a,b,\tau,c\) fixed, so increasing \(\sigma\)
only improves them.

| Term | Power | Upper bound |
|---|---|---|
| Local jet sums in (23a), exponent in \(D\) | \(5a/2-\sigma\) | \(-0.089\) |
| Low transport product, exponent in \(D\) | \(1-\sigma-\tau+3a/2\) | \(-0.089\) |
| Remaining low residual, exponent in \(D\) | \(1-2\sigma+a\) | \(-0.059\) |
| Low commutation in (35a), exponent in \(\mu\) | \(1-2\sigma+(\sigma+1/2)a\) | \(-0.028\) |
| Two remainders of (26a), exponents in \(N\) | \(b(3-\sigma+a/2)-2,\ b(3-2\sigma+7a/2)-2\) | both below \(-0.09\) |
| Input residual (28a), exponent in \(N\) | \(1-b(\sigma+\tau-a/2)\) | \(-0.00199\) |
| Large low band (32a), exponent in \(N\) | \(b(1-\sigma+3a/2)-c\sigma\) | \(-0.00161\) |
| High commutation (34a), exponent in \(N\) | \(b(1-\sigma)-\sigma+3a/2\) | \(-0.034\) |
| Shift in a low rectangle, exponent in \(N\) | \(c+ba-1\) | \(-0.00339\) |

The small gain in the time estimate is also strict. In
(7a) take \(d>0.280\) so
\(1-\sigma-a-d/2<-0.0004\) at \(\sigma=0.64\).
The term \(1+\log J\) can be absorbed in the strict inequality.
The table checks only the power count. The underlying
operator identities require the preceding arguments.

Let \(Y=E\) or \(G_*\). The bounds in the table and the
integrated near estimates give the following form of (AG).
\[
 \sup_{0\le t\le t_*}Y(t)^2
   \le C Y(0)^2+C\int_0^{t_*}H(t)Y(t)^2\,dt
       + C\epsilon_0\sup_{0\le t\le t_*}Y(t)^2 .                 \tag{38a}
\]
Indeed the errors estimated against the band squares can
be summed at fixed time by the envelope bound for \(E\)
or the square partition for the variation. Terms using a
global variation square at fixed time are summable in \(N\)
as indicated. For the integrated near contributions the order
of summation is that of (AC) and the paragraph before (AE),
now using (7a). In particular a least background band measured
by its time gain is shared over the different high energy
bands. The higher weights are spent on the remaining two
large inputs. As before one may first integrate finite sums
on a smooth solution. The \(H\) factor is common to the
frequencies and has uniformly bounded integral on every
bootstrap subinterval. Absorption and Gronwall give a
uniform bound by \(C Y(0)\), including for the slowly
increasing weights and the integer continuation weight in
Section 10 of the fourth note. This verifies both the
state and the variation estimates with the ordinary
\(66/25,41/25\) orders in the limiting case of (18a).

## 9. Extending the division of frequency ranges

Condition (30a) and the full cutoff constraint \(b+a<1\)
are sufficient for the preceding proof but both unnecessarily
restrict the choice of powers. We detail the further changes
separately so the proof of (18a) can be checked without
using them.

### Several low rectangles

In the supremum norm part of Section 7, when
\(N L^{-a}<\mu\le N^c\) subdivide the low rectangle of
dimensions \(\mu,\mu\vartheta\) into rectangles of dimensions
at most \(N L^{-a}, B\), in the same axes as the two high
factors. This takes at most
\[
                  C(1+\mu L^a/N)^2                             \tag{39a}
\]
pieces per sector. A smooth rectangular subdivision is
available with comparable widths on overlaps, including the
last piece by using a fixed grid and the original cutoff.
The extra multipliers have bounded \(L^1\) kernels. For
each fixed small rectangle the partners of a high rectangle
are now centered at a translate by the low rectangle center
rather than at the high rectangle itself. Their number
remains bounded. All the rectangle estimates still hold.
In particular a segment \(y_t=(\zeta+t\eta)/N\) may cover
many cells as \(t\) varies. At fixed \(t\) its range within
a given triple is in one enlarged cell, since **differences**
of the low arguments are at most the new rectangle widths.
Use the exact segment integral and integrate \(t\) after the
uniform bound. The angular difference
\(|n_{\zeta+\eta}-n_\zeta|\lesssim(\mu/N)\vartheta\)
is unchanged because the low center remains in the original
signed angular sector. Scaled derivatives on the subrectangles
cost no more than on the old angular chart. For (M) first
move the shift onto the spatial coefficient as before, so
only the segment from \(\xi\) to \(\xi'\) occurs there.
These facts prove (39a) by absolute summation, with no
assumption of orthogonality for the translated low factors.

The part with a bounded number of pieces still uses (33a).
Multiplying its summand by the second power in (39a)
adds at most logarithms times \(N^{P_1}+N^{P_2}\), besides
the common \(H\) and the norm squares, where
\[
 \begin{split}
  P_1&=b(1-\sigma+a/2)+c(2+a-\tau)-2(1-ba),\\
  P_2&=b(1-\sigma+3a/2)+c(2-\tau)-2(1-ba).
 \end{split}                                                      \tag{40a}
\]
Indeed the additional sums are increasing powers of \(\mu\),
so evaluate at \(N^c\). We will require both powers negative.

### The smallest angular shells at the largest low bands

Choose \(c<v<1\) and impose \(b+v a<1\) in place of
\(b+a<1\). For \(\mu\le N^v\) the proof of Section 7
with the preceding subdivision then works without change,
since \(N\vartheta\gtrsim N^{1-va}\gg L\).
For \(\mu>N^v\) the conclusion cannot be inferred by
discarding shifts larger than \(N\vartheta\).
Keep \(b(1+a)<1\). For (M) use the width \(N L^{-a}\)
and the original unangular local Schur bound. For (N)
use (23a) in the **global** Euler and undifferentiated
terms, at cost \(L^{1-\sigma+a}\) before division by
\(\vartheta\). Use the original translated-sector estimate
on these terms. The tangential term has no reciprocal
angle, and uses only the unangular local Schur estimate.
This is exactly the division in (N), with the Euler induction
of Section 6 here. The two powers needed are therefore
\[
 b(1-\sigma+a)-v(\sigma-a/2)<0,\qquad
 b(1-\sigma+3a/2)-v\sigma<0 .                                   \tag{41a}
\]
For the second one (32a) at \(c<v\) suffices.

For commutation at these large low bands use the old
translated-sector argument even in the exchanged term
with high derivative. Its global second weight derivative
now costs \(C(1+\log L)L^{(3a-\sigma)_+}\).
This factor is needed only on the part obtained by
differentiating the weight difference in (28) with respect
to the high argument. The other factor in that product
is \(Q\), which has size \(O(\vartheta)\).
Thus after dividing by phase the extra factor multiplies
\(1/\vartheta\), where the rest of (36a) costs
\(1/\vartheta^2\). All these bounds hold at the translated
arguments with the actual shell restriction. The new sum
therefore costs, up to logarithms,
\[
      C L^{1-\sigma}\mu^{-\sigma}
              \big(\mu^{3a/2}+ L^{(3a-\sigma)_+}\mu^{a/2}\big).
\]
It suffices that
\[
         b(1-\sigma)<v(\sigma-3a/2),\qquad
                         b(3a-\sigma)_+<va .                    \tag{42a}
\]
The other placements in (34a) never needed this extra
derivative. The area bound for every translated sector
is valid at large shifts. Likewise the near projection
tail uses the **ratio estimate** (AD), without a
small-shift assumption on the coefficient support.
This verifies all uses of the two new cutoffs.

## 10. Two further savings in the time correction

The count in Section 9 still stops too early. For example
(28a), the first condition of (42a) and \(b+va<1\) require
\[
  a(1-\sigma)<(\sigma+\tau-a/2-1)(\sigma-3a/2).
\]
At \(\sigma=0.632\) even using \(\tau=\tau_c\) and
\(a=1-\tau_c\) reverses this inequality, by (8a).
Taking just the minimum of the *Fourier mass* estimates
for the difference and the derivative of the high quotient
does not repair the count at the transition
\(K\sim N\vartheta\sim L\). These estimates agree there.
We make two changes. The first uses the physical size of
the generator coefficient for the larger shifts. The second
avoids paying for (39a) on all terms of (31a).

### Large shifts on one input

Consider a single shell multiplier of (30), with cutoffs as
in Section 9 of the fourth note. Split the **normalized**
generator coefficient on the differentiated input at spatial
frequency \(Q_0\ge1\) by a smooth cutoff. Its lower part has
first absolute Fourier moment \(O(Q_0^{1-\sigma})\) by (7)
and smooth composition. Its upper part has physical supremum
norm \(O(H Q_0^{-\tau})\) by the mean-zero kernel bound.
The constant part cancels in the commutator.

Here is why the second estimate is applicable to *both*
terms of the difference. In the shifted one, keep the product
of the upper coefficient and the order-one constant multiplier
on the auxiliary input as a single new input. Its \(L^2\)
norm is bounded by the old auxiliary norm times
\(C J H Q_0^{-\tau}\) at input frequency \(J\).
The cutoff on this input in (30) acts on the product.
In the unshifted term keep the order-one multiplier on the
original input and move the upper coefficient into the test
factor under the spatial integral. In fact after closure the
only dependence on the **actual** test frequency in (30)
is a fixed band cutoff. Apply this cutoff to the test before
multiplication and allow the resulting test to have arbitrary
support. When the test itself was differentiated include the
constant order-one multiplier in that test before multiplication.
This reasoning can be applied to each matrix entry with the
appropriate conjugation. No row at \(\xi'\) has been moved
through the coefficient.

For each term we can now use the global angular Cauchy estimate
of Section 5 of the fifth note. In the second term an unrestricted
test causes no loss. Even for a small test the sector has area
\(O(N^2\vartheta)\) in \(\xi'=\eta+\zeta\), and for each
fixed multiplier frequency \(r_x\) this is just translated
in the new test variable. For a small non-test input use
its sector as usual. Hence in place of the generator derivative
estimate we have the shell size estimate times
\(C J H Q_0^{-\tau}\), still gaining \(\vartheta^{1/2}\).
The spatial \(L^\infty\) bound was used on a separate factor
before the angular estimate. Applying it to the absolute
Fourier mass in the shift integral would be invalid.

Fix \(0<h<1\). Make the following replacements to (34a),
(35a) and (42a).

* For a generator on a small non-test input use \(Q_0=\mu^h\).
  The lower part uses the derivative estimate of (O) with
  its new first moment. Only one ordinary weight derivative
  is needed here. The upper part uses the preceding two
  products. With the small variation the extra \(N/\mu\)
  has already been included in (27a). The two costs together
  are at most
  \[
    C H\mu^{-\sigma}
       \big(\mu^{h(1-\sigma)+3a/2}+
                         \mu^{1-h\tau+a/2}\big) .               \tag{43a}
  \]
  For a small variation one may use \(N^{-\sigma}\) in
  front. Either bound sums when both powers including the
  prefactor are negative, since \(\mu\gtrsim M_*\).
* In (34a) on the remaining arguments use \(Q_0=N^h\).
  The bound is (43a) with \(\mu\) replaced by \(N\), up to
  a logarithm. In the small-variation case use
  \(\mu^{a/2},\mu^{3a/2}\lesssim N^{a/2},N^{3a/2}\)
  after (27a). For two large incoming bands \(J\lesssim
  \lambda\) the upper part costs at most an extra \(R_*\)
  from \(J/N\) besides the quotient size. The lower
  part has exactly the derivative ratios of (O).
  In particular the improved quotient for a small test
  variation from (42) still applies. It only uses the
  closed arguments. Thus all ratios fit (27a).
* For a generator on a high argument with small background
  keep (37a) through \(\mu\le N^v\). Above that cutoff use
  \(Q_0=N^h\). Only the lower part can require a second
  global weight derivative. As in Section 9 its extra
  contribution is absorbed when \(b(3a-\sigma)_+<va\).
  The resulting two bounds are
  \[
       C H\mu^{-\sigma}
           \big(N^{h(1-\sigma)}\mu^{3a/2}
                        +N^{1-h\tau}\mu^{a/2}\big)
  \]
  up to logarithms. In particular sufficient strict tests
  for all three placements are
  \[
       h(1-\sigma)<v(\sigma-3a/2),\qquad
              1-h\tau<v(\sigma-a/2),\qquad
                        b(3a-\sigma)_+<va .                     \tag{44a}
  \]
  The preceding estimates replace the first test of (42a)
  and the old exponents of (34a),(35a). They use the
  time-integrable factor \(H\) at most once.

### Restricting where subdivision is used

For \(L\lesssim\mu\le N^v\) with small background,
the first line of (31a) already suffices by local Schur
and the angular Cauchy gain, throughout the range. Indeed
\[
    L^{1-\sigma+a/2}\mu^{-\sigma+a/2}
                      \lesssim L^{1-2\sigma+a}.
\]
Thus there is no need for \(P_1<0\). Through \(\mu\le N^c\)
apply (39a) only to the second line and (M), requiring
\(P_2<0\) and \(1-\sigma-\tau+3a/2<0\).

For \(N^c<\mu\le N^v\) assume \(c>1-ba\). Write
\(z=N L^{-a}/\mu\lesssim1\). On shells
\(\vartheta\lesssim z\) the second line of (31a) with
local Schur gains \(\vartheta^{1/2}\), summing to at
most \(C z^{1/2}\). On \(\vartheta>z\), estimate the
two weights in (28) **separately**, before the segment
expansion. A derivative of the coefficient or one spatial
moment now costs \(C L^{1-\sigma+a/2}\) locally. The
numerator costs \(C N\vartheta\), the denominator has
size comparable to \(\mu\vartheta^2\), and the same
bounds hold under common state derivatives after the
corresponding normalization. Thus the shell cost before
the angular gain is at most
\[
      C L^{1-\sigma+a/2}\frac{N}{\mu\vartheta}
                  = C L^{1-\sigma+3a/2}\frac{z}{\vartheta}.
\]
With the gain this sums to the same \(C L^{1-\sigma+3a/2}
z^{1/2}\). If \(z\) lies below the first shell the bound
only improves. Opposite high branches use the first line
of (31a) at angle one. This change is for the differentiated
quotient and the second closure, where (28) occurs.

For (M) in this intermediate range there is no phase and
we give a separate argument. In the first term of (25)
the derivative of the symbol along the closure segment
depends in frequency only on \(\xi,\xi'\). The factor
\(dA(P,\zeta)[v]\) is a finite sum of smooth spatial
coefficients times products of a constant order-one
multiplier on the high input and a constant order-zero
one on the low input. In the order differentiated on the
low input the roles of the two orders are reversed.
Consequently take the Fourier transform in \(\xi'=\eta+\zeta\)
of this **product** of the two constant multiplier outputs,
with the state coefficients kept outside. The product has
\(L^2\) norm bounded by \(C N H\mu^{-\tau}\) times the
high input norm, by annular kernel bounds. The low and
high band cutoffs here are separate, as in (24),(25).
The two high cutoffs can be taken identically one near
the symbol support as specified there, apart from the
actual test cutoff and fixed enlargements on the inputs.

As in (M), the multiplier difference uses
\((\xi-\xi')/N\), with the numerator placed on the
whole spatial coefficient, including the smooth state
factors. The remaining pairing in \(\xi,\xi'\) has
operator norm \(O(L^{1-\sigma+3a/2}/N)\) by local
Schur on this segment, exactly as for the local operator
rule of Section 6. This proves the cost
\(C H L^{1-\sigma+3a/2}\mu^{-\tau}\) after restoring the
input order and suppressing the high norms. In the other
term of (25) it is \(dA(P,\xi)\) that is differenced.
The weight stays at \(\zeta\) with no \(y\) derivative.
The original unrestricted local Schur bound therefore
costs \(C L^{1-\sigma+a/2}\mu^{-\sigma}\), already
summable. The unexchanged small-background term in the
variation with the derivative on the low state also uses
the product estimate above. These arguments do not group
a projected contraction depending jointly on three directions
into a product. The first closure precedes all projections.

Above \(N^v\) retain (41a), including the bound on (M).
For a small variation and for \(\mu=N\) retain the second
bound of (32a) wherever the shifts are small, and the
bounds of (41a) otherwise, using \(N^{-\sigma}\) from
(27a). In particular the first test in (32a) with \(c\)
is no longer needed. The new restrictions for this part are
\[
 \begin{split}
   &1-ba<c<v,\qquad b+va<1,\qquad P_2<0,\\
   &b(1-\sigma+3a/2)-c\sigma+(1-ba-c)/2<0 .                    \tag{45a}
 \end{split}
\]
The last exponent is the estimate with \(z^{1/2}\) at
\(\mu=N^c\). It improves for all larger \(\mu\).

## 11. Reaching the low transport restriction

There are further avoidable restrictions in this count.
In particular in (26a) the loss \(7a/2\) can occur only
with **three** ordinary frequency derivatives of the weight.
The three corresponding spatial derivatives are then outside
the weight. This permits another use of the actual coefficient.
We detail the changes because at the parameters below the
second power in (26a) and the one in (28a) can both be positive.

Put
\[
 \begin{gathered}
  \sigma_0=(15-\sqrt{57})/12,\quad
  a=2\sigma_0-1,\qquad \tau=1-a,\qquad
  b=0.785,\quad v=0.884,\quad h=0.677 .                          \tag{46a}
 \end{gathered}
\]
In the rest of this section take \(\sigma_0<\sigma<16/25\).
The proposed combined range for the potential is
\[
                    \boxed{2+\sigma_0<r\le11/4}.                 \tag{47a}
\]
Here \(\sigma_0\simeq0.62084713\). Equivalently
\(2\sigma_0+\tau_c(\sigma_0)=2\), by substitution into
(8a) and the choice of its positive root. Thus
\(\tau=\tau_c(\sigma_0)<\tau_c(\sigma)\). Use (7a) for
\(H\in L^2_t\) as above. Independently take \(d\) sufficiently
close to \(\tau_c(\sigma)/(2+\tau_c(\sigma))\) that
\(d>a,\ 1-\sigma-a-d/2<0\). This is possible since
\(a>1-\tau_c(\sigma)\). It proves the strict near estimate
with the logarithm in (7a). In (AA) if \(e<0\), use zero
in place of \(e\) in the bound preceding (AD). The tail
exponent is then \(a-1+b(1-\sigma+2a)\), still negative.
The same jet and series arguments (23a)–(25a),(29a) apply.
The following are the replacements in Sections 6–10.

### Two more Taylor terms in the estimate of the operator error

Keep exactly \(S,S_1,S_2\) in the energy. In (I) expand
each product with \(S_d\), \(0\le d\le2\), through total
order four, using degree \(4-d\) against \(\mathrm i A\)
and \(3-d\) against \(M\). Estimate the terms of total
orders three and four at the unshifted argument, leaving
an integral remainder of order five. This needs no further
time differentiation of the energy. The term \((S_2)_t\)
is still of order three.

For total order \(m\) the explicit power is \(N^{1-m}\).
The counting rule after (K) applies through \(m=5\).
All new derivatives are spatial moments or frequency
derivatives. Only the original at most three time derivatives
enter. In particular (23a) for these extra spatial moments
follows by expanding the moment over the product. A spatial
moment of order \(l\) on a band at \(D\) costs \(C_l D^l\),
including for the coefficients smoothed through \(D\) by
the unrestricted moment bounds in (C),(D).

If there are fewer than \(m\) ordinary \(y\) derivatives on
the \(S\) factor, a local bound before \(N^{1-m}\), up to
logarithms, is
\[
       C\big(L^{m-\sigma+a/2}
                       +L^{m-2\sigma+(m-1/2)a}\big).             \tag{48a}
\]
Indeed if all spacetime derivatives fall on \(S\) there
is no \(y\) derivative on it. If some but not all do, the
other differentiated factor gains \(L^{-\sigma}\). If none
do, use \(1+\sum_{K\le L}K^{-\sigma+(m-1/2)a}\)
for \(S\) and at most \(L^{m-\sigma}\) outside.
At \(m=5\) allow also five ordinary derivatives of \(S\)
by replacing the second power in (48a) by
\(L^{5-2\sigma+11a/2}\). This bounds the whole integral
remainder by the shifted local Schur argument of (L).
The high moments outside the local balls use \(b(1+a)<1\)
just as there.

For \(m=3,4\) with all \(m\) frequency derivatives on
\(S\), all \(m\) spacetime derivatives are spatial and hit
other factors, by the rule after (K). No \(M\) or time
derivative can contribute to this case, since each would
use at least one unit of the total order with no frequency
derivative on \(S\). At the unshifted argument the spatial
moments are actual derivatives of the factors in a pointwise
product. A differentiated smooth factor of \(P\) of order
\(l>0\) costs \(C H L^{l-\tau}\) in the supremum norm by
the chain rule and the cutoff kernel. Use this on one such
factor and the ordinary bounds on any others. Thus the
bound for these terms is
\[
        C H N^{1-m}L^{m-\tau}
                  (1+\log L)(1+L^{(m+1/2)a-\sigma}).           \tag{49a}
\]
It also holds for the fixed number of extra \(L^{-a}\)-scaled
derivatives required by the local operator rule in Section 6.
One still has the unrestricted polynomial moment bounds before
using that rule. The passage to unshifted terms is important.
Taking the absolute Fourier moment of the original Taylor
remainder would not give the factor \(L^{-\tau}\).
With only one additional degree the unrestricted fourth
order remainder would still allow
\(N^{-3}L^{4-2\sigma+9a/2}\), a growing power near \(\sigma_0\).

### Input residual on the large arguments

In (28a) there is a loss from using the least background in
Fourier \(L^1\) for every residual. A residual on that input
itself costs \(C H\mu L^{-\tau}\) relative to its band norm
by (20a). After the angular gain its sum is bounded by
\(C H N^{1-\sigma+a/2}L^{-\tau}\). The same final bound,
up to logarithms, works for a small variation or a smallest
test by (21a),(27a), using the assigned large ratios.
For a large input residual with small background
\(\mu>N^v\), (28a) before the low-band sum gives
\(C H N L^{-\tau} N^{-v(\sigma-a/2)}\) after summation.

It remains to treat a large input residual with small
background \(L\lesssim\mu\le N^v\). Here
\(N\vartheta\gtrsim N^{1-va}\gg L\).
On a complementary shell of (30) we have a bound
\(C/\vartheta\) in the Fourier series argument of Section 9
of the fifth note, with the least input in physical supremum
norm. To verify this use that argument on the rectangles of
angular width \(\vartheta\) instead of \(\delta_\mu\).
The numerator with equal high signs costs \(C\mu\vartheta\)
in that series, using (29a) for the first derivative on the
segment in (28). The phase divided by \(\mu\vartheta^2\)
is bounded away from zero on a slightly enlarged shell and
has bounded scaled derivatives by the rationalization in
Section 7. Smooth localization of its reciprocal gives the
stated cost. Opposite high signs use ordinary annular
rectangles and the elliptic denominator. As before the
actual test can be restricted to neighboring signed sectors
in the first case. The tail has arbitrary power gain by the
shift bound above. Sum the high pairs by Cauchy. Either
large factor can be the residual, since only its band
\(L^2\) norm is used. The low projection has a uniform
\(L^1\) kernel and costs \(C H\mu^{-\tau}\). Thus the
bound for this part is
\[
      C H^2 N L^{-\tau}
                     \sum_{\mu\gtrsim L}\mu^{-\tau+a}
                    \lesssim H^2 N L^{-2\tau+a}.                \tag{50a}
\]
Here one must use the **square** integrability supplied by
(7a). A time integral of the Hölder norm alone would be
insufficient. Replace \(H\) by \(1+H^2\) in (38a).

### Small background through \(N^v\)

Retain the first line of (31a) by local Schur, and the
product proof of (M) in Section 10 throughout this range.
For the remaining line of (31a) there is a sharper count
than (39a). Put \(z=N L^{-a}/\mu\). For \(z\ge1\)
use (33a). For \(z<1\), a low rectangle of dimensions
\(\mu,\mu\vartheta\) requires at most
\[
          C z^{-1}(1+\vartheta/z)
\]
pieces at the scales \(N L^{-a},B\). Indeed when
\(\vartheta<L^{-a}\) its second side already fits
\(N\vartheta\), and otherwise the second side is divided
by \(N L^{-a}\). The translated partner argument for
(39a) works on these same rectangles.

For \(\vartheta\le z\) this loses only \(C/z\).
For \(\vartheta>z\) estimate the two weights separately
as in Section 10. This gains \(z/\vartheta\) relative
to the second line of (31a), **also on the rescaled
rectangles**. In fact neither endpoint weight needs a
\(y\) derivative before rescaling. Each further derivative
in the high or subdivided low arguments costs at most
\(C L^{-a}\) in the normalized weight argument. Use the
same signed directions and normalized denominator as
in the proof of (33a), now with just the individual
\(C N\vartheta\) numerators. This again loses at most
\(C/z\) including the number of pieces. These two bounds
give, besides (33a), at most logarithms times
\[
     C H L^{1-\sigma+3a/2}
            \sum_{N L^{-a}<\mu\le N^v}\mu^{-\tau}
                          \frac{\mu L^a}{N}
           \lesssim H N^{b(1-\sigma+5a/2)-1+v(1-\tau)}.         \tag{51a}
\]
The two-dimensional count with no angular adjustment in
(39a) would miss this power. No separate \(c\) is now
required.

### Larger low bands and the two independent shifts

For \(\mu>N^v\) use the local Schur bound on (31a) with
the weaker angular factor
\[
                       C(\vartheta+L^{-a})^{1/2}.                \tag{52a}
\]
Indeed keep \(|r_x|\lesssim N L^{-a}\), as permitted by
\(b(1+a)<1\). The row and column argument in Section 7
continues to localize the normalized weight arguments
to \(O(L^{-a})\) balls at each fixed low variable. In a row
with actual test fixed, the closed high direction may now
differ by \(C L^{-a}\) from the test direction. Thus the
low variable lies in a sector of angular size
\(C(\vartheta+L^{-a})\). In a column the fixed incoming
high variable already gives the narrower restriction.
Integrate the local majorant for each low variable and
use the larger area in both bounds. This proves (52a)
without incorrectly claiming the narrow gain for every row.

The first line of (31a) now costs at most logarithms times
\[
        C\big(L^{1-\sigma+a/2}\mu^{-\sigma+a/2}
                           +L^{1-\sigma}\mu^{-\sigma+a}\big).
\]
For the second use the split at \(z\) of Section 10 again.
Because \(z\gtrsim L^{-a}\), the sum of the gains below
\(z\) is bounded by \(C(1+\log N)z^{1/2}\), and the terms
above \(z\) use \(z/\vartheta\) as there. The resulting
power is bounded by
\[
       C(1+\log N) L^{1-\sigma+3a/2}
                        N^{-v\sigma+(1-ba-v)/2}.                \tag{53a}
\]
Use the unrestricted local estimate for (M) when it
suffices, or its product proof from Section 10 at all
small-background sizes. That proof only needs the
\(N L^{-a}\) scale of the first closure. For a small
variation or a least test the unrestricted (M) and
the second bound of (32a) are sufficient. In (31a)
one can in these latter cases also keep the original
global first line of (N) with the translated-sector gain,
at cost \(L^{1-\sigma+a}N^{-\sigma+a/2}\), and use
the local unangular bound on the second. These costs
are summable with (27a).

For commutation retain (43a) and its \(N\) version for
the first two placements of Section 10. For the third
placement keep (37a) through \(\mu\le N^v\), and above
\(N^v\) split the extra generator at \(Q_0=c_0 B\) on
each shell, with \(B=N\min(\vartheta,L^{-a})\).
The upper part uses the two products of Section 10.
Since \(B\gtrsim N\mu^{-a}\), this costs after summing
the shells at most logarithms times
\[
                      C H N^{1-\tau}
                                \mu^{-\sigma+a/2+a\tau}.         \tag{54a}
\]

For the lower part we must still justify using the physical
first derivative of the generator. The shift \(u_0\) of
this generator is now at most \(C c_0 B\), but the other
shift \(r_x\) need not fit in \(B\). Take the spatial
Fourier transform of the multiplier of (30) first and
**fix \(r_x\)**. The high derivative bound (36a) with
a global majorant costs in integrated mass at most
\[
 \frac{C}{N}\big(\vartheta^{-2}
            +(1+\log L)L^{(3a-\sigma)_+}\vartheta^{-1}\big).
\]
This follows from the second derivative count preceding
(42a), with the same scaled derivatives as in (36a).
Extra derivatives scaled by \(B/N\le L^{-a}\) preserve
the global bounds by (23a), while \(B/N\le\vartheta\)
preserves the signed-angle bounds. Thus the majorants
may be chosen before fixing the high rectangles, with the
displayed *integral* bound in \(r_x\).

At fixed \(r_x\) translate the test frequency to
\(\xi-r_x\), that is, modulate the test without changing
its \(L^2\) norm. The actual test cutoff becomes a translated
cutoff with the same derivative bounds. All the closed
directions use the two input arguments. For each \(\eta\)
the relation of the modulated test to \(\zeta+\eta\)
now has only the small generator shift. Repeat the square
expansion of (36a)–(37a) in these coordinates with \(u_0\)
as a series variable. For a generator acting on the actual
test its constant order-one multiplier uses the original
test argument on the enlarged band. It retains size \(C N\)
with the scaled derivatives there, since \(u_0\ll N\).
The two matched high squares and the high sector grouping
are for the **modulated** test and the incoming high factor.
Consequently the low sector still costs
\(C\mu^{-\sigma}\vartheta^{1/2}\). The series in \(u_0\)
places its one derivative on a translated generator
coefficient with a smooth cutoff, costing \(C H L^{1-\tau}\).
Only after this estimate integrate the global majorant in
\(r_x\). In particular no local-majorant gain is used on
the modulated test. Up to logarithms this gives
\[
        C H L^{1-\tau}\mu^{-\sigma}
           \big(\mu^{3a/2}+L^{(3a-\sigma)_+}\mu^{a/2}\big) .    \tag{55a}
\]
Equations (54a),(55a) replace the third placement of (44a).
Keeping \(r_x\) as an arbitrary translation is what permits
the small-generator estimate even when \(L>N\vartheta\).

### Self-check of (46a)

For checking the powers one may use
\(0.6208471<\sigma_0<0.6208472\) by squaring, with
\(a=2\sigma_0-1,\ \tau=1-a\). At that limiting point
\(1-2\sigma+a=0\) and the near test is an equality.
Both are strict for the stated open range. All other upper
bounds in the table below follow by rational substitution
in this enclosure. With (46a) fixed, the displayed powers
are nonincreasing in \(\sigma\).

| Estimate | Largest relevant exponent or pair of exponents | Strict upper bound |
|---|---|---|
| (23a),(24a) | \(5a/2-\sigma,\ 1-\sigma-\tau+3a/2\) | \(-0.016\) |
| (48a), \(m=3,4\) | \(1-m+b(m-\sigma+a/2),\ 1-m+b(m-2\sigma+(m-1/2)a)\) | \(-0.037\) |
| Remainder at five | \(b(5-2\sigma+11a/2)-4\) | \(-0.006\) |
| (49a) with the extra power | \(1-m+b(m-\sigma-\tau+(m+1/2)a)\) | \(-0.063\) |
| Large input residuals | \(1-b(2\tau-a),\ 1-b\tau-v(\sigma-a/2)\) | \(-0.0008\) |
| Shift and (51a) | \(b+va-1,\ b(1-\sigma+5a/2)-1+v(1-\tau)\) | \(-0.0013\) |
| (52a),(53a) | \(b(1-\sigma)-v(\sigma-a),\ b(1-\sigma+3a/2)-v\sigma+(1-ba-v)/2\) | \(-0.0034\) |
| Global line for the least test | \(b(1-\sigma+a)-\sigma+a/2\) | \(-0.012\) |
| (43a) | \(h(1-\sigma)-\sigma+3a/2,\ 1-h\tau-\sigma+a/2\) | \(-0.0016\) |
| (54a),(55a) | \(1-\tau-v(\sigma-a/2-a\tau),\ b(1-\tau)-v(\sigma-3a/2)\) | \(-0.038\) |

For the other part of (55a), \(b(3a-\sigma)_+<va\).
The coefficient minimum in (22a) has
\(\gamma+b\tau-1<-0.12\). The input power
\(1-\sigma+a/2-b\tau<-0.095\) and the cutoff
\(b(1+a)<0.975\) are also strict. This proves (38a)
with the indicated integrable replacement, giving (47a)
by the passage to the equation below.

## 12. Localizing the remaining derivative bounds

Even \(1-2\sigma+a<0\) in Section 11 arose in two different
estimates. The global estimate on (16) lost the angular
support of a band residual. The estimate on (31a) lost the
supremum norm of the low input on the first line. Here
we remove both restrictions. Put
\[
 \begin{gathered}
    a_\dagger=(11-\sqrt{86})/7,\qquad
    \sigma_\dagger=5a_\dagger/2,\qquad
    \tau_\dagger=1-a_\dagger,\qquad
    \tau_c(\sigma_\dagger)=\tau_\dagger .                        \tag{56a}
 \end{gathered}
\]
Indeed (8a) becomes \(7a_\dagger^2-22a_\dagger+5=0\).
Take \(\sigma_\dagger<\sigma\le\sigma_0\) and put
\(a=a_\dagger,\ \tau=\tau_\dagger,\ b=0.794,\ v=0.830\).
No \(c,h\) will be needed. The parameters \(a,\tau\)
satisfy the same strict near and Hölder tests as in Section 11.
In particular \(5a/2<\sigma\) and
\(1-\sigma-\tau+3a/2<0\). These two strict inequalities
will be retained.

### Low transport, operator errors and input residuals

Use the second bound of (9) with \(J=L=D\) in the
unweighted bootstrap version, with the exponent of Section 2
of the fifth note. The low residual of the band \(U_D\)
therefore costs \(C\epsilon_0^2 D^{-2\sigma}\) in \(L^2\).
In (16) a shell applied to this residual costs
\(C D\vartheta^{-1/2}\) from \(L^2\) to \(L^\infty\)
by its area, including the annular cutoff on that argument.
On each \(y\) ball of radius \(C D^{-a}\) the union of
the allowed directions still has aperture \(O(\vartheta)\).
Consequently this bound also works with the local common
majorant, by taking the absolute transform of the residual
on the enlarged sector. Summing shells gives
\(C D^{1-2\sigma+a/2}\). The shift through the band
multiplier is still treated separately by (25a).
Replacing the velocity costs \(C D^{-\sigma}\) times
the local first moment \(C D^{1-\sigma+a/2}\).
A derivative on the smooth state factors costs
\(C D^{1-\sigma}\) times the locally restricted explicit
input with its quotient, \(C D^{-\sigma+a/2}\).
These exhaust the uses of the global \(1-2\sigma+a\)
in the low transport. The undivided array replacement
still costs \(D^{1-2\sigma}\), and the jet transport,
smoothing and near terms keep their previous bounds.

In (48a),(49a) expand to total order **eleven**, with
integral remainder twelve. This just means degree
\(11-d\) against \(\mathrm i A\) and \(10-d\) against
\(M\) in (I). The energies and their time derivatives
are unchanged. The proof there applies for any fixed
\(3\le m\le11\). The two powers in (48a) after the
factor \(N^{1-m}\) are largest at \(m=3\) since
\(b(1+a)<1\), as are those in (49a). The only extra
power for order twelve is
\[
                   b(12-2\sigma+25a/2)-11<0.
\]
The choice of eleven avoids a borderline estimate with
the absolute moments. Stopping the expansion one degree
earlier would allow \(b(11-2\sigma+23a/2)-10>0\)
near the lower end. All the finite-order inductions in
(23a) use the new finite list of orders before fixing
\(\epsilon_0\). The input residual proof through (50a)
applies as stated with the new \(v\), since \(b+va<1\).

### A directional rectangle for the differentiated quotient

Use the product proof for (M) in Section 10. We need
a further argument for (31a) with a small background.
Write \(z=N L^{-a}/\mu\) as before, and first suppose
\(\vartheta\ge N^{-1/5}\), or \(\mu\le N^v\).
Then \(B=N\min(\vartheta,L^{-a})\) dominates \(L\)
by a power, by \(b<4/5,\ b+va<1,\ b(1+a)<1\).
Discard shifts above \(c_0 B\) as in Section 7.
Use the physical low estimate for **both** lines in
this range. If \(\vartheta\le z\) there is in fact
no subdivision cost in (39a) with the following choice
of rectangles.

First (23a) holds with any fixed finite number of Euler
derivatives in addition to the ordinary derivatives counted
there. To prove it, include all these Euler derivatives in
the induction through one ordinary derivative. Repeated
commutation with convolution only introduces kernels
obtained by iterating \(\varrho\mapsto\operatorname{div}
(z'\varrho)\) on the same scaled bump, with bounded
\(L^1\) cost at each fixed order. Here \(z'\) is the
convolution variable. Commutation with ordinary derivatives
uses the same scalar commutator as before. The homogeneous
multipliers in (16) do not incur angular losses under
these derivatives. The finite enlarged system of earlier
jet bounds thus obeys the same smallness induction.
Local bounds then follow with the same explicit input
sector. This proves the extension, including the bounds
on \(\partial_y d\) with Euler derivatives.

On a signed group at angle \(\vartheta\), use longitudinal
and transverse dimensions for each high rectangle
\[
        N\min(1,L^{-a}/\vartheta),\qquad
                   N\min(\vartheta,L^{-a}).                      \tag{57a}
\]
Constant factors in the widths and fixed enlargements are
understood. A low rectangle of dimensions \(\mu,\mu\vartheta\)
fits because \(\mu\lesssim N\) and
\(\mu\vartheta\le N L^{-a}\). Thus there are boundedly
many partner high rectangles per fixed high rectangle.
The assertion includes opposite orientations on the
common longitudinal axis.

For scaled derivatives of a weight at \(y=(\zeta+t\eta)/N\)
or an endpoint, use polar coordinates on an enlarged sector.
The radial coordinate and its positive scaled derivatives
are bounded, and every positive scaled derivative of the
angle is \(O(L^{-a})\). In fact the ratio of transverse
to longitudinal coordinate is \(O(\vartheta)\), the
denominator stays away from zero on the normalized
one-small segment, each longitudinal increment is
\(O(\min(1,L^{-a}/\vartheta))\), and a transverse increment
is \(O(\min(\vartheta,L^{-a}))\). Repeated differentiation
of the ratio proves the assertion at every fixed order.
Hence the extended Euler bounds and the local angular
bounds give exactly (31a) for the scaled series in (57a),
pointwise in \(x\). The high direction difference and the
phase still satisfy the scaled estimates of Section 7
since the normalized transverse increments are at most
\(C\vartheta\) and the low increments are unchanged.
This argument takes the local bound for each \(y\) in
physical space before expanding in frequency. It does
not assert a common local Fourier majorant on the full
long rectangle. As in (33a), summing by Cauchy and using
the low supremum norm gives the desired costs with no
factor from (39a).

For \(\vartheta>z\) use the **two endpoint weights**
separately as in Section 10, but keep each as an operator
on a single frequency or on a product. Here
\(\vartheta\gtrsim L^{-a}\). Before using the weights,
all other multiplier factors are smooth on the ordinary
angular rectangles of dimensions \(J,J\vartheta\) in
each argument. Apart from the cost of a differentiated
coefficient their scaled bound is \(C N/(\mu\vartheta)\).
This uses just the two individual numerators, the normalized
phase on the shell and their common state derivatives.
The test matrix in the second closure is a smooth divided
difference integrated from \(\xi'\) to \(\xi\), with
the moment already placed on the full coefficient.
Its scaled derivatives are bounded too. One can keep a
smooth restriction \(|\xi-\xi'|\ll N\) on that segment.
Opposite high branches use the same upper bound with
\(\vartheta=1\).

Expand **only these smooth factors** in the angular
rectangles. Each term is a product of translations of
the input functions and a bounded spatial coefficient,
besides one weight at \(\zeta/N\) or \(\xi'/N\).
For the former, the left-quantized weight acts on the
translated high input. For the latter it acts on the product
of the translated high and low inputs by convolution in
\(\xi'=\eta+\zeta\). The \(L^2\) operator cost is bounded
by the local Schur proof at scale \(N L^{-a}\) for the
undifferentiated weight, or by \(C L^{1-\sigma+a/2}\)
for its spatial or time derivative. When the derivative
falls elsewhere the smooth series costs at most the extra
\(C L^{1-\sigma}\). These estimates treat the smooth
coefficient outside the weight operator. To justify retaining
the neighboring sector triples, discard the other triples
on the original full symbol by its moments, then use the
series on each retained triple with the unrestricted
coefficient. The product and the weight operator need
no additional cutoff in the sum of spatial shifts.
Cauchy on the high sector pairs now gives a total shell
cost, in the usual square units, of
\[
           C H\mu^{-\tau}L^{1-\sigma+3a/2} z/\vartheta .
\]
Thus the two ranges together sum as in (33a), including
the first line there. In particular the rectangular
argument avoids the power restriction of (51a).

The remaining small-background shells have
\(\mu>N^v,\ \vartheta<N^{-1/5}<L^{-a}\) up to constants.
Use (52a) on both lines of (31a). Their costs, up to
logarithms, are bounded by
\[
       C\big(L^{1-\sigma}\mu^{-\sigma+a}
                   +L^{1-\sigma+a}\mu^{-\sigma}\big) .          \tag{58a}
\]
Here for the first line we used the inverse angle at
most \(C\mu^a\), and the broadened gain \(C L^{-a/2}\)
for both lines. This replaces (53a). For a small variation
or smallest test use (52a) on the local first line at
all angles with \(N^{-\sigma}\) in (27a). For a smallest
test, fix its actual frequency in the local majorant
argument and either one of the large inputs in the row
or column. The argument \(\xi'/N\) stays in a ball about
\(\xi/N\), and the permitted actual test frequencies
have area \(O(N^2(\vartheta+L^{-a}))\) at the fixed
large direction. For a small variation the argument is
as for small background, with the size factor already
in (27a). Thus the first line costs at most logarithms
times
\[
       C N^{-\sigma} L^{1-\sigma+a/2}
                      (N^{a/2}+L^{-a/2}N^a).
\]
The second line and (M) can use the unangular local
bound \(C N^{-\sigma} L^{1-\sigma+3a/2}\). This avoids
the global first-line restriction in the last table.

### Commutation without the first absolute moment in (43a)

The large generator with small background retains (37a)
through \(N^v\), then (54a),(55a). For the other placements
there is no need for a square expansion in all high variables.
The important distinction is whether a second unscaled
weight derivative is needed. For a generator on the small
input and for every unexchanged term, only one is needed.
These are exactly the two remaining placements in (43a)
and its \(N\) version.

Set \(D'=\mu\) for a generator on a small non-test
input and \(D'=N\) otherwise. Split the normalized
generator coefficient at
\[
             Q_0=c_0\min(D'\vartheta,N L^{-a}).
\]
We have \(Q_0\gtrsim (D')^{1-a}\), since \(\vartheta
\gtrsim\mu^{-a}\), \(\mu\lesssim N\) and \(L\lesssim N\).
Accept the constants in this lower bound for overlapping
bands. The upper part uses exactly the two products proved
in Section 10, at cost \(C H J Q_0^{-\tau}\) times
the shell size estimate, with \(J\) the actual differentiated
band.

For the lower part take the integral of the derivative
along the shift and fix \(r_x\) as in (55a). The derivative
bound with global majorants, excluding the large and
small variation ratios in (27a), is
\(C/(D'\vartheta^2)\). It holds after the additional
derivatives in \(u_0\) scaled by \(Q_0\) needed for a
two-dimensional Fourier series. Here are the checks.

* In (28) a small argument derivative of the weight
  difference differentiates just the \(\xi'\) endpoint.
  Scaled derivatives on that first derivative cost at most
  \(Q_0/N\lesssim L^{-a}\) per order times the derivative
  loss. When the initial derivative misses the difference,
  use its exact segment with one weight derivative. The
  \(\mu/N\) size of the segment survives the further scaled
  small shifts. Scaled derivatives of directions respect the
  angular bounds of Section 7. For a high derivative with
  small variation use the unexchanged expression, with
  the factor \(N/\mu\) already in (27a).
* With large incoming frequencies \(\lambda\gg N\)
  and closed test size \(N\), shifts have size at most
  \(c_0 N\vartheta\). The normalized first derivative costs
  \(1/N\) through the closed test. Higher scaled derivatives
  change an incoming direction by \(O((N/\lambda)\vartheta)\)
  and the closed test direction by \(O(\vartheta)\).
  In the opposite incoming sign case (42) bounds the original
  difference of the signed incoming directions by
  \(C(N/\lambda)\vartheta\). Thus the small-test variation
  gain is retained after scaled differentiation. Rationalizing
  the phase with the odd sign on the other side as in (5)
  gives bounded scaled derivatives after normalization by
  \(N\vartheta^2\) in this case. With like incoming signs
  the phase has size \(\lambda\) and the shell is of order
  one. Comparable bands use the same scaled estimates with
  bounded ratios. The derivative on the actual test argument
  acts only on a smooth cutoff.

For a non-test displacement, expand the derivative in
\(u_0/Q_0\) alone with a smooth extension to a slightly
larger box. Keep the generator cutoff separately.
Its series coefficients have global majorants summable
with the above cost, by the scaled derivatives. Each
coefficient is supported where the **unshifted** arguments
are in enlarged bands and, on angular shells, within
\(C\vartheta\) in signed direction. Indeed a displaced
argument of size \(J\) changes by at most \(C c_0 J\vartheta\)
and the closed test by at most \(C c_0 N\vartheta\).
The support conclusion requires only the upper angular
bound. For a displacement on the actual test, expand
just the shifted cutoff derivative. Its coefficients are
bounded test multipliers, separate from the closed factors.

The factor \(u_0\) in the shift integral now differentiates
a translated low-pass generator coefficient in \(x\) with
supremum norm at most \(C H Q_0^{1-\tau}\). Multiply it
into the test, placing the actual test cutoff or the series
coefficient of that cutoff on the test first. Modulate by
the fixed \(r_x\) as in (55a). The remaining series coefficient
is an ordinary Fourier multiplier on \(\eta,\zeta\), bounded
by its global majorant at \(r_x\). The angular Cauchy proof
of Section 5 of the fifth note applies directly, since the
closed test is the sum of those inputs and the new test
only needs its \(L^2\) bound. This gains \(\vartheta^{1/2}\).
Integrate the majorants and sum the series at the end.
For a test derivative the constant generator multiplier of
order \(J\) is also placed on the test before multiplication.
This verifies the use of a physical derivative even if
\(|r_x|\) is larger than the transverse width. The method
does not take a supremum norm after replacing the Fourier
transform of the generator by its absolute value.

For the lower part the factor \(J/D'\) is bounded or
at most \(C R_*\), already allowed in (27a). After the
ratio sum use \(Q_0\lesssim D'\vartheta\). In the upper
part use \(Q_0\gtrsim (D')^{1-a}\) and \(J\lesssim R_*D'\).
Both sums are therefore bounded by
\[
 \begin{split}
    C H (D')^{-\sigma}\sum_{\vartheta\gtrsim (D')^{-a}}
     \left((D'\vartheta)^{1-\tau}\vartheta^{-3/2}
                  +(D')^{1-(1-a)\tau}\vartheta^{-1/2}\right)
      \lesssim H (D')^{1-\sigma-\tau+a(1/2+\tau)} .             \tag{59a}
 \end{split}
\]
For a small variation, \(N^{-\sigma}\le C\mu^{-\sigma}\)
suffices in the small-input case. The strict decay in
(59a) absorbs the logarithmic number of placements and
low bands after summing from \(M_*\). This replaces both
conditions involving \(h\).

### Numerical margins and the two strict tests

All margins below are upper bounds obtained by rational
substitution, using \(0.2466259<a_\dagger<0.2466260\)
from (56a), \(\sigma\ge5a_\dagger/2\) and \(\tau=1-a_\dagger\).
They specify which versions of the preceding estimates are
being used. Increasing \(\sigma\) in this interval improves
or preserves each bound.

| Estimate | Power | Strict upper bound |
|---|---|---|
| Low band residual | \(1-2\sigma+a/2\) | \(-0.109\) |
| (AD) | \(-\sigma-a/2+b(1-\sigma+2a)\) | \(-0.043\) |
| Shift cutoffs | \(b+va-1,\ b(1+a)-1\) | \(-0.0013\) |
| (48a), first power at three | \(b(3-\sigma+a/2)-2\) | \(-0.0096\) |
| (48a), second at three | \(b(3-2\sigma+5a/2)-2\) | \(-0.107\) |
| (49a), extra power at three | \(b(3-\sigma-\tau+7a/2)-2\) | \(-0.020\) |
| Remainder at twelve | \(b(12-2\sigma+25a/2)-11\) | \(-0.0033\) |
| (50a) and the larger low range | \(1-b(2\tau-a),\ 1-b\tau-v(\sigma-a/2)\) | \(-0.00053\) |
| Other input residuals | \(1-\sigma+a/2-b\tau\) | \(-0.091\) |
| (58a) | \(b(1-\sigma)-v(\sigma-a),\ b(1-\sigma+a)-v\sigma\) | \(-0.0026\) |
| Least test or small variation | \(b(1-\sigma+3a/2)-\sigma\) | \(-0.018\) |
| (54a),(55a) | \(1-\tau-v(\sigma-a/2-a\tau),\ b(1-\tau)-v(\sigma-3a/2)\) | \(-0.0085\) |
| (59a) | \(1-\sigma-\tau+a(1/2+\tau)\) | \(-0.060\) |

For the least test and small variation the two other
powers are \(b(1-\sigma+a/2)-\sigma+a/2\) and
\(b(1-\sigma)-\sigma+a\), both below \(-0.065\).
Also \(\gamma+b\tau-1<-0.116\),
\(b(3a-\sigma)_+<va\) and \(b(\sigma+\tau)>1\).
The strict shift bound in the table uses \(0.794+
0.830(0.2466260)=0.99869958\).

The powers that can approach zero are controlled directly,
without decimals. The jet and transport tests give
\[
       5a/2-\sigma=1-\sigma-\tau+3a/2=\sigma_\dagger-\sigma<0.
\]
In (7a) the limiting near exponent \(1-\sigma-a-d/2\)
as the fine \(d\) approaches its upper bound is
\(\tau_\dagger-\tau_c(\sigma)<0\). Thus one can choose
the finite Hölder iteration and a strictly smaller \(d\)
before imposing the smallness of the solution. There is
no uniformity claimed as \(\sigma\downarrow\sigma_\dagger\).
This completes the power count for (38a) with \(1+H^2\).

## 13. Consequence for the equation and the first open implication

The conclusion of this derivation for the homogeneous reduced
equation is the ordinary full-space range
\[
       \boxed{\quad 2+\frac{5(11-\sqrt{86})}{14}<r\le 11/4,
                    \qquad (F,G)\in H^r\times H^{r-1}.\quad}    \tag{60a}
\]
The lower number is approximately \(2.616564823\).
For \(r>8/3\) use (A) of the fifth note. For
\(66/25\le r\le8/3\) use Sections 1–3 and 5–8 here.
For \(2+\sigma_0<r<66/25\) use in addition the replacements
of Sections 9–11. For the remaining interval in (60a) use
Section 12 as well. Thus the original \(11/4\) assertion
has a proof path that does not require the new lower-order
calculations. The raw bilinear estimate (11a) is separate
from all these proof paths.

Take a smooth symmetric \(q^{ab}(p)\) of Lorentz signature
\((-++)\) on a neighborhood of the closed admissible
ball, with \(q^{00}<0\). Keep the original coordinates.
For compactly supported data require
\(p(0)=(G,\nabla F)\in B_\rho(0)\) pointwise. At each
fixed order in (60a) the criterion reached here for
**every sufficiently small** such datum to admit a proper
local solution of \(q^{ab}(\partial\phi)\phi_{ab}=0\) is
\[
       dq(p)[k](k,k)=0\quad\text{for every }q(p)\text{-null }k
                 \text{ at every }p\text{ near zero}.
\]
For solvability for **all admissible data** the criterion
is this identity throughout \(B_\rho(0)\). In the sufficient direction
for an individual datum it suffices that the identity hold
on an open neighborhood of the compact initial state range.
The same universal criteria result if selection is dropped
but the continuous solution class and the solved equation
in the overview are kept. No condition on the sign of the
coordinate time vector has been introduced.

Here are the steps from the integrated estimate to that
assertion, to specify the topology and the dependence on the
earlier notes.

1. Put \(s=r-1\). The estimates (38a) with \(1+H^2\)
   where necessary have constants independent of the smooth
   higher norms. Absorb the small supremum term first and
   use Gronwall, since (7a) and the finite iteration give
   the required common integral bound. For small data the
   ordinary weight keeps the state strictly in the bootstrap
   ball. The integer weight gives smooth continuation separately
   for each exact convolution, by (36) and Section 10 of the
   fourth note. The smooth system preserves the spatial curl
   constraint. Its speeds and support bound use the original
   shifted branches. Only the state \(H^s\) norm is required
   small, and \(s>3/2\) throughout. In particular
   \(F^j(p)\partial_jp\in C_t H^{s-1}\) for a continuous
   \(H^s\) state by the product and composition bounds there.
2. The variation version gives (39), uniformly in the
   smoothing. Integrating along smooth segments of initial
   curl-free states gives convergence of the states in
   \(C_t L^2\). Use the slowly increasing weight in Section 10
   there on the uniformly small high-frequency tails of the
   converging data. Its bound gives uniform tails of the
   solutions, upgrading convergence to \(C_t H^s\).
   The extra weight can be chosen for each converging family.
   It imposes no fixed logarithmic factor on a datum.
   Integrate \(p_0\) starting at the original smoothed
   potential. The spatial identity \(\nabla\phi=p_{\rm sp}\)
   and convergence of the potentials in \(C_t L^2\) give
   convergence in \(C_t H^{s+1}\cap C_t^1 H^s\).
   Passing through the solved equation gives both the
   distributional equation and the traces. This is convergence
   of the original convolutions on a common closed interval,
   hence implies the stated selection on every shorter open
   slab. The same estimates give continuous dependence.
3. For another continuous admissible solution use (44)
   from the fourth note on its spatial smoothings. The
   residual tends to zero in \(C_t H^{s-1}\) and hence
   in \(C_t L^2\), so (39) identifies the states without
   selection. For a general compact state range use (45)
   there to localize after subtracting the affine potential
   at each center. The small patch norm gains the positive
   power \(s-1\) in the dilation. The estimates used there
   need \(1<s<2\) and the product estimates above. Smooth
   comparison on inner patches glues the exact regularizations,
   and the localized variation identity gives uniqueness
   there. Continuous dependence in this localized argument is
   for nearby data with a fixed encompassing support. The
   common time can depend on the datum and the state margins.
4. Necessity uses [the obstruction note](02-obstruction.md),
   Sections 6, 8, 9 and 13–14. The fixed compact data at
   \(11/4,7/4\) belong to every pair of spaces in (60a)
   and remain small in the small-data construction. The
   upper lifespan estimate (47) there concerns **all**
   sufficiently fine exact convolutions of that one datum.
   With the fixed profile parameters of that estimate it gives
   \(\limsup_{\epsilon\downarrow0}\lambda
     \log^\alpha(1/\epsilon)T_{\rm sm}(\epsilon)\le1\).
   It precludes even a common-time subsequence and thus
   any selected distribution. A separate sequence of short
   smooth lifespans would not imply this. Independently,
   comparison on fixed interiors forces the limiting gradient
   on a countable open union. The moving disks reach the
   smooth side of the fold, outside the original cap. The
   divergence of the spatial second derivative in (51)
   on positive slices contradicts local \(L^2\) there.
   Section 9 applies to the continuous state here since
   \(s>3/2\). No inference from concentration on a single
   shrinking section to nonexistence at a lower order is
   being used.

### Equality test and a next calculation

At \(r=2+\sigma_\dagger\), the first missing implication
in this proof of the criterion is a uniform estimate for
the null equation in the ordinary state norm. In fact,
the best limiting near estimate requires \(a\ge1-\tau_c\)
while the local jet count requires \(5a/2\le\sigma\).
The two endpoints agree at (56a). Taking a smaller \(a\)
to repair the jet sum makes \(1-\sigma-a-d/2\) strictly
positive even at the limiting \(d\). Taking a larger one
makes the local second derivative bound grow by a power.
The coefficient transport estimate (24a) also needs
\(3a/2<\sigma+\tau-1\) in the present absolute sum.

To test simply allowing equality, pretend first that
\(\tau=\tau_c\) and \(d=\tau_c/(2+\tau_c)\) were available.
At \(a=a_\dagger\), (7a) would still allow
\((1+\log D)^{1/2}\) in the integrated bound for each
near band, before summation. On the jet side the absolute
local second derivative sum in (23a) costs
\(\sum_{D\le L}1\) with the bootstrap majorant. Even
replacing the coefficients by unit square-summable band
sizes only controls the analogous absolute sum by
\(O(\sqrt{1+\log L})\), as seen by equal sizes on a
finite string after normalization. This tests the summation
rule only. It supplies no solution exhibiting this growth.
Also, the iteration proved neither of the two putative
limiting estimates. The strict result has no logarithmic
loss in the data. It gives no assertion at equality, even
for a particular logarithmic substitute.

There is a partial estimate even at equality. One may choose
\(a=a_\dagger\) and \(a<d<\tau_c/(2+\tau_c)\) strictly.
Use only the global induction through one derivative
in (23a), which needs \(2a<\sigma\). Then
\[
 \|\partial_y^2 w_D\|_{L^2_t L^\infty_{x,y}}
       \lesssim \epsilon_0 D^{3a-\sigma-d/2}
                                (1+\log D)^{1/2}.                \tag{61a}
\]
Indeed for each \(x,y\) freeze the parameters of (16) at
that point. On a shell of width \(\vartheta\gtrsim D^{-a}\),
after \(j\) of the two derivatives hit the smoothed jet
its bound is \(C D^{ja}\) by putting derivatives on the
kernel. The remaining multiplier on the explicit band
has kernel \(L^1\) cost \(C\vartheta^{-3+j}\) by the
same sector rescaling as in (24a). Its input lies in a
bounded number of enlarged sectors of that width about
the signed direction of \(y\). Take the maximum over
the sector grid at each time and bound its time norm
by the square sum in (7a). The sum in \(\vartheta\)
costs at most \(C D^{3a}\) for each \(0\le j\le2\).
This proves (61a) without taking a limiting packet estimate.
The exponent equals \((a-d)/2<0\). The strict gain persists
for a sufficiently small increase of \(a\) with \(d\) fixed.

The gap is that (61a) controls a physical norm. It gives
neither the absolute spatial Fourier majorant nor the
sum of supremum norms of the series coefficients in (29a).
The most useful next test is to put the earlier jet from
(61a) into (24a) with a slightly increased \(a\), retaining
the time norm on the explicit band as well. One must then
recover a summable bound for the smoothed jet error (E)
and replace the use of (29a) on the near and residual
terms while keeping the energy positive at individual
times. Separately (10a) still restricts the
ratios for (11a). The energy proof did not give a raw
product bound on the low time interval for arbitrarily
large \(N/D\).

The [follow-up calculation](07-physical-estimates.md) uses
physical estimates for the differentiated coefficients in
Sections 1–7. The separate product question in Section 4
above is not needed there.

These are self-checks of a proposed proof. The sharper
estimates for the reduced gradient equation make no change
to the scalar divergence equation, its \(7/4,3/4\) orders
or its conformal chart. No priority claim is made.
