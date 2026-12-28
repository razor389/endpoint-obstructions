# Geometry of the diagonal energy in Paper III

Research note and author self-check, 28 December 2026.
The question is whether one can prove [Paper III](../paper-III.tex)
by null geometry and vector fields at the ordinary potential order
\(11/4\). All Sobolev spaces below are full-space inhomogeneous
spaces on the plane. I use the original time and the gradient
equation throughout. No lower-regularity question is addressed.

The note gives a geometric form of the diagonal identity (4.3),
a bound on individual null rays, an exact equation for the
transverse separation of rays and an obstruction for one choice
of optical data. These do not yet give a replacement for the
two operator estimates (3.5) and (3.6).

## 1. The angular equation closes on the state along the ray

Use a smooth solution, \(p=d\phi\), \(h_{ab}=\partial_a p_b\)
the **coordinate** Hessian, \(q^{ab}h_{ab}=0\). As in Section 2 of
the paper divide \(q\) by \(-q^{00}\). Put \(g=q^{-1}\) after
this normalization. Smoothness, strict hyperbolicity and the
nonlinear null identity hold on a neighborhood of the states.
The signature is \((-++)\). For either sign use the root
\(\omega(p,\xi)\) of \(q[(\omega,\xi),(\omega,\xi)]=0\).
With \(r=|\xi|>0,\ n=\xi/r=(\cos\theta,\sin\theta)\) set
\[
 k=(\gamma,n),\quad \gamma=\omega/r,\quad K=rk,\quad
 s_0=(q^\sharp k)^0,\quad L=q^\sharp k/s_0=(1,V),
 \quad T=(0,n^\perp),\quad N=(0,n).
\]
Here \(n^\perp=\partial_\theta n\). The nonzero quantity \(s_0\)
is the signed half-gap up to sign. No division by \(\gamma\)
is used in the general argument. Implicit differentiation gives
\(V=-\partial_\xi\omega\). For the eikonal equation
\(u_t=\omega(p,\nabla u)\) the ray equations are
\[
 x'=V,\qquad \xi'=\partial_x\omega(p,\xi)
\]
with spatial derivatives at fixed frequency. They make sense
for each ray even if no single eikonal survives on the slab.

Define the vector \(A\) by \(w(A)=dq(p)[w](k,k)\) for every
covector \(w\). Nullity says \(k(A)=0\). Therefore
\(A=aL+bT\). Here \(a,b\) are expansion coefficients local to
this note. The ray equations imply
\[
 (\log r)'=-h(N,A)/(2s_0),\qquad
 \theta'=-h(T,A)/(2s_0).                                      \tag{G1}
\]
Let \(m=g(T,T)>0\) and choose the unique other null vector
\(U\) orthogonal to \(T\) with \(g(L,U)=-2\).
The inverse metric is
\(m^{-1}T\otimes T-(L\otimes U+U\otimes L)/2\).
In particular \(h(T,T)=m h(L,U)\). For the ray state
\(P(t)=p(t,x(t))\) this gives the exact equation
\[
 \boxed{\quad\theta'=C_c(P,\theta)P'_c,\qquad
 C_c=-\frac{aT^c+bmU^c}{2s_0}.\quad}                          \tag{G2}
\]
Indeed \(P'_c=L^a h_{ac}\). The one-dimensional spatial
screen and the symmetry of the Hessian are essential.
The free mixed component \(h(N,T)\) in the radial equation
has disappeared from the angular equation. This calculation
uses neither the graph metric nor a divergence form.

## 2. A Jacobi equation with no third derivatives of the potential

Vary rays by \(y\), starting with \(n\cdot x_y=0\). This relation
persists. In fact differentiating \(\xi\cdot x_y\) gives zero
by homogeneity, using \(\xi\cdot V=-\omega\).
Write \(x_y=j n^\perp\) and introduce the corrected angular
variation
\[
 B=\theta_y-C_c P_{c,y}.
\]
Put \(D_c=\partial_{p_c}+C_c\partial_\theta\),
\(F_{cd}=D_c C_d-D_d C_c\) and
\(\beta=n^\perp\cdot V_\theta\). Then
\[
 \begin{split}
 j'&=\beta B+\big(n^\perp\cdot D_c V\big)(T p_c)\,j,\\
 B'&=(\partial_\theta C_d)(L p_d)B
                      +F_{cd}(T p_c)(L p_d)\,j .             \tag{G3}
 \end{split}
\]
Here \(T p_c=T^a h_{ac}\), and similarly for \(L\).
To check this, dot the variation of \(x'=V\) with \(n^\perp\).
Differentiate (G2) in \(y\), and subtract the time derivative
of \(C_c P_{c,y}\). The mixed second derivatives of \(P\)
cancel exactly. Substitute \(\theta_y=B+C_c P_{c,y}\),
\(\theta'=C_d P'_d\), and \(P_{c,y}=j T p_c\).
Also \(\beta=1/(s_0m)\). Indeed \(k_\theta\) annihilates \(L\)
and pairs to one with \(T\), so \(q(k_\theta,k_\theta)=1/m\).
Twice differentiating the null equation gives
\(1/m+s_0(\gamma_{\theta\theta}+\gamma)=0\).
Now use \(V=-\gamma n-\gamma_\theta n^\perp\).

Equation (G3) is a scalar screen version of geodesic deviation.
Writing \(z=B/j\) before focusing gives
\[
 z'=-\beta z^2+
 \big((\partial_\theta C_d)Lp_d-(n^\perp\cdot D_c V)Tp_c\big)z
 + F_{cd}(Tp_c)(Lp_d).                                      \tag{G4}
\]
The quadratic forcing contains only derivatives in the two
tangent directions. No change of spacetime coordinates has been
made. In particular, (G3) remains valid at \(j=0\), while (G4)
requires \(j\ne0\). For the initial transverse curve one can set
\(B(0)=0\) locally by the smooth ordinary differential equations
\(x_y=n^\perp,\ \theta_y=C_c(p,\theta)T p_c\) on the initial slice.
This prescribes one curve. A uniform foliation by such curves is
an additional issue.


## 3. Parallel initial fronts can focus arbitrarily early

**Claim for the explicit symbol (1.6).** There are compact smooth
data tending to zero in \(H^{11/4}\times H^{7/4}\) with smooth
solutions through time one, uniformly small in the same topology,
for which the plus eikonal with \(u(0,x)=x^1\) has a focal point
at a time tending to zero. This is failure of this optical
coordinate, not singularity of the background solution.

Write the symbol as \(\operatorname{diag}(-1,S)\), where
\[
 S=\begin{pmatrix}1-2p_2&p_1\\p_1&1\end{pmatrix}.
\]
Its cubic vanishes even off the cone. The positive root at unit
frequency is \(\gamma=\sqrt{n^t S n}\). Write \(W=S n/\gamma\),
so \(V=-W,\ U=(1,W),\ m=\gamma^2/\det S,\ A=-2n_1 T\).
These identities follow also by expanding
\(S=WW^t+m^{-1}n^\perp(n^\perp)^t\).
In particular
\[
 C=-\frac{n_1}{\det S}(\gamma,S n),\qquad
 C(0,0)=(-1,-1,0),\qquad \beta(0,0)=-1.                     \tag{G5}
\]
The connection in (G2) really has curvature. At this point
\(\partial_{p_2} C_0=-1,\ \partial_{p_0} C_2=0,\
\partial_\theta C_2=-1,\ C_2=0\), hence \(F_{02}=2\).
In particular a universal smooth angle function of state solving
\(\partial_{p_c}\theta=C_c(p,\theta)\) through this point cannot
exist, by equality of its mixed derivatives.

### Smooth pulse on its original scale

Use coordinates \((s,X)\) here and take
\[
 \Phi(0)=0,\qquad \Phi_s(0)=\delta f,\qquad
 f\in C^\infty_c,\qquad f(0)=0,\quad \partial_2 f(0)=1.
\]
Let \(p=d\Phi\) in this calculation. For a fixed large integer
\(M\ge8\) one has
\[
 \|p(s)\|_{H^M}\lesssim_f\delta,\qquad
 |p|+|\partial p|\lesssim_f\delta(1+s)^{-1/2}                \tag{G6}
\]
through \(s=D\) whenever \(\delta\sqrt{1+D}\) is sufficiently
small. Here is a proof independent of the fractional theorem.

Commute the equation with the translations, spatial rotation,
flat boosts \(s\partial_i+X_i\partial_s\) and scaling
\(s\partial_s+X\cdot\nabla\), collectively \(Z\). Take \(E^2\)
to be the sum through length \(M\) of
\(\int (|\partial_s Z^I\Phi|^2+S[\nabla Z^I\Phi,\nabla Z^I\Phi])\).
On a small-state bootstrap this is equivalent to the sum of
the ordinary derivative squares. Initially \(E(0)\lesssim_f\delta\)
by recursion for time derivatives and compact support.
For smooth \(w\) on the slab the elementary inequality used is
\[
 \|w(s)\|_\infty\lesssim (1+s)^{-1/2}
                     \sum_{|I|\le2}\|Z^I w(s)\|_2 .
\]
For \(s\le2\) use ordinary Sobolev. Outside \(|X|<s/2\) use
one-dimensional Sobolev separately on the circle and on a radial
interval of unit length starting at the radius in question.
The area factor gives \(s^{-1/2}\), with one radial and one
rotation derivative available. Inside, apply rescaled \(H^2\)
Sobolev on balls of radius \(s/8\). There each \(s\partial_i\)
is a smooth bounded combination of boosts and scaling since
\(1-|X/s|^2\) is separated from zero. The rescaled derivatives
of the coefficients are bounded as well. This gives \(s^{-1}\).

The constant flat wave operator commutes with the generators
up to a multiple of itself and each \([Z,\partial]\) is a constant
combination of translations. The nonlinearity is a constant
bilinear form in \(\partial\Phi,\partial^2\Phi\). After keeping
the term with all commutations on the Hessian on the left,
the sources are sums of contractions
\(\partial Z^J\Phi\,\partial^2 Z^K\Phi\), with
\(|J|+|K|\le |I|\), \(|K|\le M-1\). Multiples of the wave
equation from scaling are treated by the uncommuted equation
or induction. Use the lower commutation count in supremum by
the preceding inequality and the other in \(L^2\). Derivatives
of \(S\) cost \(O(E(1+s)^{-1/2})\) in supremum. Integration
by parts gives \(E'\lesssim (1+s)^{-1/2}E^2\).
Continuity and smooth continuation using the translation norms
prove (G6). The integrations are justified on the smooth interval
by finite propagation as in Section 8 of Paper III. No uniform
smooth bounds on the subsequently rescaled data are used.

### Separation on the central ray

Take \(x(0,y)=(0,y),\ n(0,y)=(1,0)\). At \(y=0\),
\(j(0)=1,\ B(0)=\delta\) by (G5). On \(0\le s\le2/\delta\)
assume \(D\ge2/\delta\). The angle is \(O(\sqrt\delta)\) by
(G2) and (G6). Thus \(\beta=-1+O(\sqrt\delta)\).
The diagonal linear coefficients in (G3) have integrated
absolute values \(O(\sqrt\delta)\). The lower left coefficient
has integrated absolute value \(O(\delta^2\log(2/\delta))\).
In time \(\tau=\delta s\), for the pair \((j,B/\delta)\)
the coefficient matrix therefore differs from
\(\left(\begin{smallmatrix}0&-1\\0&0\end{smallmatrix}\right)\)
in \(L^1(0,2)\) by \(O(\sqrt\delta+\delta\log(2/\delta))\).
The integral equation and Gronwall give
\[
 j=1-\tau+O(\sqrt\delta),\qquad B/\delta=1+O(\sqrt\delta).
\]
Consequently \(x_y=0\) somewhere with
\(\tau=1+O(\sqrt\delta)\), where \(\theta_y=B\ne0\).
A smooth optical function on this slab with the prescribed
initial plane would generate a smooth velocity field whose flow
has injective differential, an impossibility. One can also see
the contradiction directly from differentiating the direction
of its nonvanishing spatial gradient along \(x_y=0\).

For comparison, start the same central ray on the bent initial
level \(X^1-\delta (X^2)^2/2=0\) with normal given by that phase.
Then \(\theta_y(0)=-\delta,\ j(0)=1,\ B(0)=0\).
The same estimate gives \(j=1+O(\sqrt\delta)\) along this ray
through \(2/\delta\). This check concerns the central variation
only. It does not construct a uniform foliation.

### Return to the ordinary endpoint

Let \(D\to\infty,\ \delta=D^{-7/8}\) and
\(\phi(t,x)=D^{-1}\Phi(Dt,Dx)\). Both scale conditions above
hold. The data are \(0,\delta f(Dx)\), with full-space pair
norm \(O(\delta D^{3/4})=O(D^{-1/8})\).
The same state estimate holds throughout \(0\le t\le1\) by
(G6) and scaling. Time integration of \(\phi_t\) controls the
low potential norm. The resulting solutions are smooth and
admissible for every sufficiently large \(D\). Rescale the
eikonal by the same rule, preserving its initial plane.
The focal time is \((1+O(\sqrt\delta))/(D\delta)\to0\).
In particular a proposed uniform time of regularity for
**initially planar, unregularized** optical functions cannot
follow even from smallness on the full solution slab.


## 4. What can be controlled along each actual ray

**Proposed estimate with proof.** On a smooth interval of length
at most one suppose \(\sup_t\|p(t)\|_{H^{7/4}}\le\epsilon\)
is sufficiently small in one chart of nullity. Constants are
uniform for compact families of the translated symbols of
Section 10 of Paper III. Let \(i\) be either branch.
Along every ray of the full metric, independently of any
optical coordinate, one has
\[
 [P]_{C^{3/4}}+[n]_{C^{3/4}}+[\log r]_{C^{3/4}}
       \lesssim\epsilon .                                    \tag{G7}
\]
More generally, for a smooth linear form \(G(p,n)[h]\) in the
coordinate Hessian with \(G(p,n)[k\otimes k]=0\) throughout
the chart,
\[
 \left|\int_I G(p,n)[h](t,x(t))\,dt\right|
       \lesssim_G \epsilon |I|^{3/4}                          \tag{G8}
\]
on every subinterval. These are signed integrals. In particular
(G8) does not estimate the integral of the absolute value or
a square. The frequency argument here uses only the elementary
cutoff and coefficient estimates of Paper III, prior to the
modified energies.

### State and angle

Set \(\sigma=3/4\). With dyadic spatial bands \(p_D\), including
a bottom ball, one has
\[
 \|p_D\|_\infty\lesssim\epsilon D^{-\sigma},\qquad
 \|\partial_{t,x}p_D\|_\infty\lesssim\epsilon D^{1-\sigma}.
\]
For time use \(p_t\in H^\sigma\) with bound \(C\epsilon\) by
the solved system. On any curve of bounded speed, summing the
smaller of the size and the time increment bound gives the
\(C^\sigma\) estimate for \(P\). For smooth paths the elementary
Young bound
\[
 \left|\int_a^b f\,dg-f(a)(g(b)-g(a))\right|
 \lesssim [f]_{C^\sigma}[g]_{C^\sigma}|b-a|^{2\sigma}
\]
follows by successively bisecting left-endpoint sums, with ratio
\(2^{1-2\sigma}<1\). Apply this to (G2) for a continuous lift
of the angle. Smooth dependence of \(C\) and the estimate for
\(P\) give
\(
 [\theta]_{C^\sigma}\lesssim
 \epsilon+\epsilon(\epsilon+[\theta]_{C^\sigma}).
\)
Absorb the last term. This is where eliminating the mixed
component from the angular equation is particularly useful.

### The remaining signed integral

Replace \(h_{00}\) by its solved value and use Hessian symmetry
to write \(G=\sum_l G^l(p,n)\partial_l p\), \(l=1,2\).
Then \(G^l n_l k_i(p,n)=0\). For \(h_*=|I|\), bands
\(D\le h_*^{-1}\) cost
\(C\epsilon h_* \sum D^{1/4}\lesssim\epsilon h_*^{3/4}\).
On a larger band use \(p^D=p_{\le D}\) at the ray and a
time-smoothed direction \(n^D\) at scale \(D^{-1}\), normalized
back to the unit circle. Extend the angle constantly at the ends
before smoothing. Both parameter errors are
\(O(\epsilon D^{-3/4})\), and both parameters have ordinary
time derivatives along the curve bounded by \(C\epsilon D^{1/4}\).
The integrated coefficient replacement costs at most
\(C h_*\epsilon^2 D^{-1/2}\).

Use \(U_D,\Pi,e_j,\ell_j,A(p,\eta)\) as in (2.2)–(2.4) of
Paper III. Here \(A(p,\eta)\) denotes the matrix generator,
distinct from the vector \(A\) in (G1). At the moving parameters
the row for the \(j\)-branch of the integrand is
\[
 \mathrm i|\eta|\,b_j\ell_j,\qquad
 b_j=G^l(p^D,n^D)(n_\eta)_l k_j(p^D,n_\eta),\qquad
 |b_j|\lesssim |j n_\eta-i n^D|.
\]
The last bound uses reversal of direction and branch.
The phase along the ray with the frozen velocity is
\(\Omega=\omega_j(p^D,\eta)+V_i(p^D,n^D)\cdot\eta\),
of absolute size comparable to \(D|j n_\eta-i n^D|^2\) by
(2.5). Put
\[
 \delta_D=\max(D^{-9/50},(D h_*)^{-1/2}) .
\]
On the near part of aperture \(O(\delta_D)\), use the numerator
zero and Fourier Cauchy on the sector. Its integral is bounded
by \(C\epsilon h_*D^{1/4}\delta_D^{3/2}\). For the complement
take a smooth cutoff \(\beta_D\) away from this coincidence and
use the primitive
\[
 W_D(t)=\sum_j\int e^{\mathrm i x(t)\cdot\eta}
 \underbrace{\frac{|\eta|\beta_D b_j\ell_j}{\Omega}}_{M_j(t,\eta)}
                  \widehat U_D(t,\eta)\,d\eta .
\]
Include a smooth enlarged \(D\)-band cutoff in each row.
A shell of chord size \(\lambda\gtrsim\delta_D\) gives
\(|M_j|\lesssim1/\lambda\) and Fourier input mass
\(O(\epsilon D^{-3/4}\lambda^{1/2})\). Consequently
\[
 |W_D|\lesssim\epsilon D^{-3/4}\delta_D^{-1/2}.
\]
Both parameter derivatives of the row cost at most
\(C\delta_D^{-2}\), and the input derivative costs
\(C D^{-1}\delta_D^{-2}\) by smooth zero extension. These
follow by differentiating the numerator, phase and cutoffs,
using that the first directional derivative of the phase is
\(O(D\lambda)\).

Differentiate the primitive on the smooth ray. The plane and
the left principal term in (3.12), evaluated at the frozen
parameters, give \(\mathrm i\Omega M_j\), the desired far
integrand. The following bounds on the errors are per unit time.

* Differentiating the row costs
  \(C\epsilon^2 D^{-1/2}\delta_D^{-2}\).
* The velocity error is bounded by
  \(C\epsilon^2 D^{-1/2}\delta_D^{-1}\). The residual in
  (3.12) costs the same by its Fourier \(L^1\) bound.
* To move the principal coefficient to the ray point,
  at coefficient shift \(v\) replace \(M_j(t,\eta+v)\)
  by \(M_j(t,\eta)\). The normalized matrix \(A(p^D,\eta)/D\)
  has a common Fourier first moment \(O(\epsilon D^{1/4})\)
  on the band by Lemma 3.2. The segment bound for the row
  gives \(C D^{-1}\delta_D^{-2}\) times this moment, the
  generator size \(D\) and the input mass \(C\epsilon D^{-3/4}\).
  This is \(C\epsilon^2 D^{-1/2}\delta_D^{-2}\), including
  shifts larger than the band.

Thus the errors sum since \(-1/2+18/50<0\).
The boundary terms on the high bands are at most
\(C\epsilon h_*^{1/4}D^{-1/2}\) per band. The near term is at
most
\[
 C\epsilon\big(h_*D^{-1/50}+h_*^{1/4}D^{-1/2}\big).
\]
Both sums from \(D>h_*^{-1}\) are \(O(\epsilon h_*^{3/4})\).
This proves (G8). Taking \(G=-h(N,A)/(2s_0)\), which vanishes
on \(k\otimes k\) by nullity, proves the radial part of (G7).
No ray derivatives in the initial position or momentum have
been estimated here.


## 5. Exact agreement with the diagonal of the Weyl calculation

There is also a multiplier interpretation that does not require
choosing an eikonal foliation. Define
\[
 J^c=\partial_a q^{ac},\qquad R^c=\partial_{p_c}q^{ab}\,h_{ab},
 \qquad \rho=\frac{|s_0|}{r},\qquad
 \mathcal D=\partial_t-\omega_\xi\cdot\partial_x
                              +\omega_x\cdot\partial_\xi .
\]
The linearization acting on a potential \(v\) is
\(q^{ab}v_{ab}+R^c v_c=0\). Its coordinate stress current uses
\(T^a{}_b=q^{ac}v_c v_b-\delta^a_b q^{cd}v_c v_d/2\).
For a vector field \(X\), direct differentiation gives
\[
 \partial_a(T^a{}_b X^b)=
 ((J-R)\cdot dv)Xv-\tfrac12 (X q)(dv,dv)+T^a{}_b\partial_a X^b .
                                                               \tag{G9}
\]
Here \(X q\) differentiates the coefficient entries.
In particular dropping the linearized drift or replacing the
operator by a covariant wave operator changes this identity.

Using the notation \(e=e_i,\ \ell=\ell_i,\ d=d_i,\ S,B(S)\)
of (4.1)–(4.3) in Paper III, at a compatible solution jet the
diagonal equals
\[
 \boxed{\quad
 e^t B(S)e=\rho\,\mathcal D(d/\rho)
                  +d\, (J-R)\cdot k/s_0 .\quad}               \tag{G10}
\]
The identity holds at the low state with the time substitution
of (4.3). For the actual differentiated low state the frame
residual of Lemma 4.2 still has to be included.

Here is an algebra check, keeping the left generator and Weyl
energy distinct. Let \(b^h=q^{0h}\) in this calculation,
\(E=(1,0)^t,\ c=\ell E=-1/(2s_0)\) and
\(v_*=\omega_\xi\). Use \(Se=d\ell^t\) and \(e_\alpha=\gamma_\alpha E\)
for derivatives in any variable. For a spatial index \(l\),
\[
 A_{x_l}e=(\omega_{x_l}/c)E,\qquad
 A_{\xi_l}e=\gamma n_l e+(v_{*,l}-\gamma n_l)E/c .
\]
These follow from the second row and projection by \(\ell\).
Since \(e^t S_\alpha E=(dc)_\alpha-\gamma_\alpha S_{11}\),
the two \(S_{11}\) terms in the bracket cancel by
\(r\gamma_\xi=v_*-\gamma n,\ r\gamma_x=\omega_x\).
Thus the diagonal of the bracket in (4.2) is
\[
 \omega_x d_\xi-v_*d_x
 +d\big(\omega_x\partial_\xi\log|c|
 -(v_*-\gamma n)\partial_x\log|c|
 +2c\gamma n\cdot\gamma_x\big),
\]
with vector products contracted. The \(S_t\) term is
\(d_t-2dc\gamma_t\), the \(M\) terms give \(2dc R\cdot k\),
and the mixed derivative contributes
\[
 -dc\left(2\gamma\,\partial_l b^l+
      2\partial_l q^{lj}n_j-n_l\partial_l q^{hj}n_h n_j\right).
\]
Use \(\partial_{t,x}\log|c|=-2c(\partial_{t,x}\gamma-
(\partial_{t,x} b)\cdot n)\),
\(\gamma_{x_l}=c(2\gamma b_{x_l}\cdot n+\partial_l q^{hj}n_h n_j)\)
and \(\rho=1/(2|c|r)\). Collecting the displayed terms gives
(G10). In particular no other branch weight survives. For
\(d=-s_0 X^a k_a\), (G10) gives exactly the negative of (G9)
evaluated on \(dv=k\). Indeed
\(\mathcal D K_a=-(\partial_a q)(K,K)/(2rs_0)\) also for
\(a=0\) by the characteristic equation.

The signed integral of the drift in (G10) is covered by (G8)
since \(J\cdot k=R\cdot k=0\) on \(h=k\otimes k\).
Consequently along the exact Hamilton flow the scalar transport
solving \(e^t B(S)e=0\) has weights
\[
 d(t)=d(0)\,\rho(t)/\rho(0)\,
       \exp\left(-\int_0^t (J-R)\cdot k/s_0\,ds\right).
\]
Positive weights comparable initially to
\(\langle\xi\rangle^{2\tau}\) stay comparable for each fixed
\(\tau\), by (G7)–(G8). This controls their values, without
uniform derivative bounds as symbols. In particular the formula
alone cannot be substituted for the operator calculation of
Sections 4–7.

### One transverse derivative generally survives

For a covector \(w\) with \(w(L)=0\) let
\(h=k\otimes w+w\otimes k,\ c_* =dq[w](k,k)\).
This is an allowed Hessian jet. Differentiating the cubic
along the null cone at fixed state gives
\(2dq[k](k,w)=-c_*\). Hence
\[
 J\cdot k=c_*/2,\qquad R\cdot k=-c_*,\qquad
 Lp=0,\quad \theta'=0,\quad (\log r)'=-c_*/(2s_0).
\]
In (G10) a weight depending only on \((p,\xi)\) therefore gives
\[
 e^t B(S)e=\frac{c_*}{2s_0}(2d-r\partial_r d).               \tag{G11}
\]
For a weight homogeneous of degree \(2\tau\) the coefficient is
\((1-\tau)c_* d/s_0\). The two target orders of the state and
its variation have \(\tau=7/4,0\), respectively. Where
\(c_*\ne0\), vanishing at all high frequencies would force
\(d\) proportional to \(r^2\) on that half-line, incompatible
with either required growth rate. This rules out cancellation
of the mixed jet by a positive multiplier depending just on
the local state and frequency. It does not rule out a
transported or otherwise nonlocal weight.

At zero state for the skew symbol take \(k=(1,1,0)\),
\(w=(0,0,1)\) to get \(c_*=-2\). For the graph metric
\(g=m_0+p\otimes p\), inverse differentiation gives
\(dq[w](k,k)=-2q(k,w)q(k,p)\), which vanishes on every
such transverse test. Rescaling the symbol does not affect
this vanishing. The graph identity is stronger here than
nonlinear nullity alone.


## 6. First unresolved step for this approach

For one adapted initial curve take \(j(0)=1,\ B(0)=0\).
In (G3) write \(\lambda,\mu\) for the two diagonal coefficients.
Both annihilate the double-transversal jet \(h=k\otimes k\)
since \(T,L\) annihilate \(k\). By (G8) the primitives
\(\Lambda,\mathcal M\) from zero are \(O(\epsilon)\).
Setting \(J_*=e^{-\Lambda}j,\ B_*=e^{-\mathcal M}B\) gives
\[
 J_*'=e^{\mathcal M-\Lambda}\beta B_*,\qquad
 B_*'=e^{\Lambda-\mathcal M}F_{cd}(Tp_c)(Lp_d)J_* .
\]
A sufficient next estimate on a unit slab is
\[
 \sup_{\text{rays}}\int \left|F_{cd}(Tp_c)(Lp_d)\right|\,dt
                      \lesssim \epsilon^2 .                  \tag{G12}
\]
Indeed the second equation would give
\(\|B_*\|_\infty\lesssim\epsilon^2\|J_*\|_\infty\),
and the first \(\|J_*-1\|_\infty\lesssim\|B_*\|_\infty\),
hence \(j=1+O(\epsilon)\). A weaker estimate of the integrated
system that keeps cancellation may suffice. I have not proved
(G12) for the general symbol. In particular, applying (G8)
separately to the two factors does not prove it. Even the
functions \(D^{1/4}\cos(Dt)\) have primitives uniformly bounded
in \(C^{3/4}\) while their squared integrals grow. This tests
that inference only, without constituting a PDE counterexample.

Other implications would still be needed for a full geometric
proof. Control of one transverse separation does not construct
a whole regular family of adapted phases. Pointwise control of
the action on the cotangent bundle does not give estimates
for derivatives of transported symbols when quantized.
And the diagonal computation alone does not treat the products
of comparable inputs, including those producing a much smaller
test, or the low variation acting on a high background. A
hybrid proof can use (G10) for the geometric interpretation
of (4.3)–(4.4), retaining the controlled corrections in the
paper. The purely geometric replacement for (3.5)–(3.6) is open
in this calculation.

### Literature comparison

The geometric precedent is the optical function and null
structure equation approach of
[Klainerman–Rodnianski, arXiv:math/0109174v1, Section 3, (31) and Remark 3.2](https://arxiv.org/pdf/math/0109174#page=8)
for microlocalized Einstein metrics. The comparison here is
with their use of the expansion equation. The spatial screen
in (G3) is one-dimensional and its correction is derived from
the state equation.

For a geometric argument without a vacuum Ricci identity see
[Qian Wang, arXiv:1408.3780v1, (1.1) and Theorem 1.1](https://arxiv.org/pdf/1408.3780#page=2),
[(1.17)–(1.18)](https://arxiv.org/pdf/1408.3780#page=6)
and [(4.15)–(4.16)](https://arxiv.org/pdf/1408.3780#page=18).
The theorem concerns three spatial dimensions, a field-dependent
spatial metric with unit lapse and zero shift in (1.1), a quadratic
derivative source and data in \(H^s\times H^{s-1}\) with
\(s>2\). Its solution estimates include \(L^2_tL^\infty_x\)
of the field derivative. The relevant comparison is the extraction
of a transport derivative from the Ricci term. Neither that theorem
nor its estimates on a different geometry are used above.
For the special graph computation compare
[Ai–Ifrim–Tataru, published text, (1.4)–(1.9) and Section 3.5](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf).
The local source record in [the author check](paper-III-check.md)
gives the topology and scope of that theorem.

### Author self-check

The example uses the flat vector fields only for the special
small smooth pulse on its own scale. The proof uses the spatial
slope and Hessian decay through time \(2/\delta\) and a separate
unweighted bound through time \(D\). Both follow from (G6).
The actual optical collapse is a zero of a differential of
the front, without any inference of a shock or a failure of
the endpoint Cauchy theory. The signs in (G1), (G5) and the
initial value of \(B\) can be checked by linearizing about zero.
For \(\Phi\) replaced at first order by the free wave \(\psi\)
with traces \(0,f\), the first variation \(w\) of the plus phase
satisfies \((\partial_s-\partial_1)w=-\partial_2\psi\).
As \(\psi_{22}=(\partial_s-\partial_1)(\partial_s+\partial_1)\psi\),
one gets \(w_2=-(\partial_s+\partial_1)\psi+f(X^1+s,X^2)\).
The transverse velocity variation is \(-w_2-\psi_1\).
Its initial-label derivative along the central ray thus has
a constant contribution \(-\partial_2 f(0)=-1\), agreeing with
the sign of focusing. The nonlinear proof uses (G3), not this
linearization over a diverging time.

The calculations are proposed arguments for review. The main
independent checks would be the passage from the state Hessian
to the angular equation, the scale-uniform error in the focusing
argument, and the moving-parameter commutator in (G8). No
modification of the manuscript is assumed.
