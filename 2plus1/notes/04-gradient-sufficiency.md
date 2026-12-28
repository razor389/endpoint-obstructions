# The null condition and the ordinary gradient endpoint

This is a further derivation and self-check for the last question in
[Section 15](02-obstruction.md). The issue is existence for general
small data. The comparison with a smooth reference in that note is
a different estimate.

## 1. Statement and scope

The result of this derivation is a converse to the gradient
obstruction, subject to the checks below. The central estimates
are (35) for smooth solutions and (39) for smooth variations.
Sections 10–13 use them for existence, stability, uniqueness and
localization. Section 14 recounts the strict exponents. This is
an author proof attempt with self-checks, awaiting independent
scrutiny. No priority assertion is intended.

**Later calculation.** The [directional estimates](05-directional-estimates.md)
check both bounds and go past the limitation in Sections 14–15
of this note. The new argument changes the cutoff powers and
retains a second operator correction. At the lower orders it
uses a time-integrated estimate, (AG) there. The individual
fixed-time failure below is preserved.

Use \(x\in\mathbb R^2\), \(p=(\phi_t,\nabla\phi)\), and a smooth
symmetric Lorentz contravariant matrix \(q(p)\) of signature
\((-++)\) with \(q^{00}<0\) on a neighborhood of the closed
admissible ball. Suppose on some smaller open ball about zero
\[
       dq(p)[k](k,k)=0\quad\text{if }q(p)(k,k)=0.                 \tag{1}
\]
All coefficient estimates below are on a compact ball inside this
open ball. Divide by \(-q^{00}\) and continue to write \(q\).
This preserves (1) and the homogeneous reduced equation. Put
\(s=7/4\). The desired conclusion is existence of a proper solution
for every sufficiently small compactly supported pair in the ordinary
full-space \(H^{s+1}\times H^s\), with the exact convolution rule
of the [overview](../README.md). We need a bound and a compactness
argument. No estimate for differences is implicit in this goal.

**Claim reached below.** Under (1) the small-data solutions
exist, are unique among admissible solutions in
\(C_t H^{11/4}\cap C_t^1 H^{7/4}\), and depend continuously
on the data. In fact the exact smoothings converge on a common
closed interval in this topology. The same local assertion
holds for a compactly supported datum whose state range has a
neighborhood of nullity, with continuous dependence here for
data in a fixed encompassing support. The conclusion about
uniqueness uses a separate argument after the existence proof.
Section 14 gives the range \(30/11<r\le11/4\) with corresponding
orders \(r,r-1\), and Section 15 tests the failure of the
instantaneous estimate at the lower boundary.

Here is the difficulty even for the example \(q=m+e\otimes Jp+
Jp\otimes e\). The differentiated equation contains the determinant
of two spatial gradients. On plane inputs its multiplier contains
\(\eta_1\zeta_2-\eta_2\zeta_1\), up to sign and factors from time
differentiation. There is only one angular zero. The usual
coefficient estimate at dyadic frequency \(D\) would cost
\(D^{2-s}=D^{1/4}\) times the state norm. Even at one time this
power is sharp for \(\|\partial_x p_D\|_\infty\), by dilating a
smooth velocity or potential. A formal division by the wave phase
over the whole circle also fails as a bounded multiplier estimate.
The quotient can grow like the reciprocal of the angle. We will
use the numerator close to parallelism and divide only away from it.

## 2. Two modes in the original slicing

Use \(D_x=-\mathrm i\nabla\), the Fourier transform with plane waves
\(e^{\mathrm i x\cdot\xi}\), and
\[
 U=(\phi_t,\mathrm i|D_x|\phi)^t,\qquad
 \Pi(n)(u,v)=(u,nv)^t,\quad n=\xi/|\xi|,\qquad
 \widehat p(\xi)=\Pi(n)\widehat U(\xi).
\]
A superscript \(t\) on a matrix denotes transpose. The zero frequency
in these multipliers is immaterial. The second physical component
of \(U\) is imaginary. We use Hermitian pairings and the reality of
\(p\). Write \(p_t=F^h(p)\partial_h p\), summing over space.
The zeroth row of \(F^h\) is \((2q^{0h},q^{h1},q^{h2})\), and
row \(j=1,2\) sends \(p\) to \(\delta_{jh}p_0\). Equivalently,
\(U_t=\mathrm i A(p,D_x)U\) in **left** quantization, where
\[
 A(p,\xi)=|\xi|\begin{pmatrix}2 b\cdot n&q(n,n)\\1&0\end{pmatrix},
 \quad b^h=q^{0h},\quad H^{hj}=q^{hj}+b^h b^j>0 .
\]
Here \(q(n,n)\) uses the spatial block alone. Indeed the second
equation is kinematic and the first uses \(\partial_h p\).
For a branch index \(i=+,-\), also used as its real sign
\(1,-1\), set
\[
 \omega_\pm=b\cdot\xi\pm|H^{1/2}\xi|,\quad
 \gamma_i=\omega_i/|\xi|,\quad
 e_i=(\gamma_i,1)^t,\quad k_i=(\gamma_i,n)^t,\quad
 \ell_i e_j=\delta_{ij}.                                       \tag{2}
\]
The upright \(\mathrm i=\sqrt{-1}\) in Fourier formulas is the
imaginary unit. The rows \(\ell_i\)
are dual to the columns \(e_i\). We have \(Ae_i=\omega_i e_i\),
\(F^h n_h k_i=\gamma_i k_i\), and, by normalization,
\[
 dA(p,\xi)[v] e_i
       =|\xi|\,(dq(p)[v](k_i,k_i),0)^t,\qquad
 dA[k_i]e_i=0,\qquad d\gamma_i[k_i]=0.                           \tag{3}
\]
For the last assertion apply \(\ell_i\) to the eigenvalue
derivative. In particular \(de_i[k_i]=0\).
The separation of the two roots is comparable to \(|\xi|\).
There is no sign condition on either individual speed.

For a branch \(j\) at \(\eta\) call \(j\eta/|\eta|\) its signed
direction. Reversing frequency and branch reverses \(k\), preserving
the signed direction. For two inputs, (3) gives a bound by a
constant times their signed angular distance on the dimensionless
contraction \(dq[k_j](k_i,k_i)\). Throughout, angular distance can
be measured by chord length. All these vanishing estimates persist
under any fixed finite number of derivatives in the **common**
state \(p\), since they hold on an open ball.

### Phase checks

Write \(v_i=\nabla_\xi\omega_i\). The transport phase satisfies
\[
 |\omega_j(p,\eta)-v_i(p,\xi)\cdot\eta|
   \simeq |\eta|\,|j n_\eta-i n_\xi|^2 .                        \tag{4}
\]
In fact, after the linear map \(H^{1/2}\) and normalization to the
unit circle the angular factor is half the squared distance.
This map and its inverse are uniformly smooth. In particular
state derivatives cost no inverse angle.

For a closed triangle \(\xi'=\eta+\zeta\) put
\[
 \Phi=\omega_j(\eta)+\omega_l(\zeta)-\omega_i(\xi'),\qquad
 \vartheta=\max\{|j n_\eta-l n_\zeta|,|j n_\eta-i n_{\xi'}|,
                             |l n_\zeta-i n_{\xi'}|\}.
\]
Let \(\mu,\lambda\) denote the least and greatest lengths up to
fixed factors. If the two large lengths are much greater than the
third and their signed directions are nearly opposite, then
\(|\Phi|\simeq\lambda\). More precisely, use all incoming vectors
\((\eta,\zeta,-\xi')\) with signs \((j,l,-i)\). This case means
the two large vectors have the same incoming sign. Otherwise
\[
                       |\Phi|\simeq\mu\vartheta^2 .              \tag{5}
\]
For comparable lengths and three equal incoming signs all terms
after shift cancellation add and \(\vartheta\gtrsim1\). For the
remaining cases place the odd sign on the right. In transformed
coordinates the absolute phase is \(a+b-|a u+b v|\), with \(u,v\)
unit and \(a,b>0\) the lengths on the left. Rationalizing gives
\(ab|u-v|^2/(a+b+|a u+b v|)\). Outside the exceptional case
\(a+b\simeq |a u+b v|\), and the third signed direction is within
\(C|u-v|\) of both. This proves (5), also with state derivative
upper bounds. For first frequency derivatives use differences
of group velocities. In particular, if \(|\eta|\simeq\mu\ll
|\zeta|\simeq\lambda\) and \(i=l\), then
\[
 |\partial_\zeta\Phi|\lesssim (\mu/\lambda)\vartheta,\qquad
 |\partial_\eta\Phi|\lesssim\vartheta .                          \tag{6}
\]
Indeed \( |n_{\xi'}-n_\zeta|\lesssim(\mu/\lambda)\vartheta\)
by projection perpendicular to \(\zeta\). The same estimates hold
after state derivatives. These facts use the actual Schur
complement and keep the entire shift.

## 3. Norms and cutoffs for the energy calculation

Work first with smooth solutions and
\(\|U\|_{H^s}\le\epsilon_0\ll1\) at each time considered. Constants
are allowed to depend on a fixed coefficient neighborhood. Write
\(P_{\le D}=\chi(D_x/D)\) with smooth real even radial cutoff
equal to one on the unit ball and zero outside radius two.
Use its dyadic differences \(P_D\) starting at 1, with the bottom
piece a ball. Use a tilde for a fixed enlarged band. We will also
use a smooth real radial square partition \(\sum_N\psi_N^2=1\).
For \(m(D_x)\) take a positive smooth radial weight normalized
at low frequency, with symbol bounds on dyadic annuli through
any fixed number needed below and
\[
 (K/D)^s\lesssim m_K/m_D\lesssim (K/D)^4\quad(K\ge D\ge1),
 \qquad m_K=m(K).
\]
Use uniform constants in this class. We need \(m=\langle\xi\rangle^s\),
\(m=\langle\xi\rangle^4\), and one slowly increasing multiple of
the first weight. Set
\[
 E=\|m(D_x)U\|_2,\qquad
 f_D=\sum_K 2^{-|\log_2(K/D)|/4}m_K\|P_K U\|_2 .
\]
Then \(\sum f_D^2\lesssim E^2\) and \(f_K/f_D\) grows at most
as the fourth root of the larger frequency ratio for nonzero data.

Use \(W\) for the total variation of the spatial Fourier transform
(with convolution constants absorbed). For a coefficient depending
on parameters, a **common majorant** means one positive measure
dominating the Fourier transforms for all the indicated parameters,
with the stated mass. In particular the supremum over parameters
is taken inside the integral when there are densities. Spatial
moments refer to inserting \(|r|^k\) at coefficient frequency \(r\).
The unit mass at zero is allowed. Basic bounds are
\[
 \|U_D\|_W+\|p_D\|_W\lesssim\epsilon_0 D^{-3/4},\qquad
 \|\widehat U_D\|_{L^1(\text{sector of width }\delta)}
            \lesssim \epsilon_0 D^{-3/4}\delta^{1/2}             \tag{7}
\]
on annuli. Indeed the square root of the area is \(O(D\sqrt\delta)\).
The same estimate holds with \(D\|U_D\|_2\) replacing
\(\epsilon_0D^{-3/4}\). A crucial point later is that the sector
may depend on the other high direction.

At each sufficiently large dyadic energy level \(N\) use
\[
 a=17/100,\quad b_*=72/100,\quad
 L=2^{\lfloor b_*\log_2 N\rfloor},\quad
 P=P_{\le L}p,\quad h=p-P,\quad \delta_D=D^{-a}.
\]
The four strict inequalities that will matter are
\[
  1/4-3a/2<0,\qquad -1/2+5a/2<0,\qquad
  b_*(5/4+a/2)<1,\qquad b_*(3/2-a/2)>1.                        \tag{8}
\]
All sums over capital frequency variables, and over \(\mu,\lambda\),
are dyadic. Thus the first inequality gives summability even with
its small margin.

## 4. Coefficient estimates and the split equation

Here and below (7) applies with bounded Fourier multipliers on
each input. The following details specify the estimates used
when the coefficients depend on the solution.

* For smooth \(B\) of \(p,P,h\), the nonconstant part has band
  \(L^2\) norm \(O(f_D/m_D)\), also \(O(\epsilon_0 D^{-s})\).
  To see this, telescope the inputs at dyadic \(K\). Each
  increment is a band input times a smooth coefficient of
  cutoffs at most \(C K\), by integration along the segment.
  The increment and its \(d\)th derivatives have \(L^2\) bounds
  \(C_d K^d\|P_K U\|_2\) with fixed enlargements, by (7) and the
  product rule. The bottom piece uses subtraction of \(B(0)\).
  Sum with \(\min(1,(K/D)^d)\), \(d>5\). This also proves
  summable \(W\) bounds by multiplying the band bounds by \(C D\).
* For \(P_{\le D}p\) the \(k\)th positive spatial Fourier moment
  is \(O(\epsilon_0 D^{k-3/4})\). The same bound holds on smooth
  compositions, by the product rule and the preceding \(W\)
  bound on the coefficient derivatives. With one or two time
  derivatives and \(k\) spatial moments the bound becomes
  \(C\epsilon_0 D^{k+t-3/4}\), \(t=1,2\). In fact
  \(\|p_t\|_{H^{s-1}}+\|p_{tt}\|_{H^{s-2}}\lesssim\epsilon_0\)
  from \(F^h\partial_h p\) and its time derivative, using
  \(H^s\) multiplication on \(H^{3/4},H^{-1/4}\) and
  \(H^{3/4}\subset L^4\). The same holds for \(U\), by recovering
  it from \(p\) with bounded order zero Fourier multipliers.
  Apply Cauchy on each band and sum. For products, allocating a
  positive number of derivatives to several factors only improves
  these positive-order bounds.
* These composition estimates give common majorants also when
  \(B=B(y,z)\) depends on a parameter \(z\) with no spatial
  derivatives. Extend smoothly with a cutoff in state \(y\)
  and expand in a Fourier series in \(y\) on a larger box. A
  bound \(M(z)\) for sufficiently many state derivatives gives
  Fourier coefficients bounded by \(C_d M(z)\langle k\rangle^{-d}\).
  The preceding bounds for the exponentials of the cutoffs grow
  polynomially in \(k\) at each fixed order. Summation gives
  the asserted majorants, retaining \(M(z)\) as a factor.
  Likewise one can retain an angular support condition independent
  of the state. For the zeroth moment of \(B-B(0,z)\) one gains
  \(\epsilon_0\) by subtracting the constant in each exponential.
  Only finitely many orders are needed, and cutoffs in state can
  be taken inside the region of (1).

For \(D\ge 2\), \(P^D=P_{\le D}p\), the following two bounds
hold for band cutoffs \(\Delta_D\), including smooth enlargements.
\[
\begin{split}
 \|(\Delta_D U)_t-\mathrm i A(P^D,D_x)\Delta_D U\|_W
       &\lesssim \epsilon_0^2 D^{-1/2},\\
 \|(\Delta_J U)_t-\mathrm i A(P,D_x)\Delta_J U\|_2
       &\lesssim \epsilon_0 J L^{-3/4} f_J/m_J,\quad J\gtrsim L .
                                                                    \tag{9}
\end{split}
\]
In the first bound one can instead use \(p,F^h\partial_h\),
and for that version also \(\Delta_D=P_{\le D}\). For the
second component of \(U\) the errors vanish. For the others
write the difference as the projected coefficient difference
times \(\partial p\), plus the commutator of the cutoff with
the frozen coefficient applied to \(\partial p\).
Here are the sums. The coefficient difference has \(W\) norm
\(O(\epsilon_0 L^{-3/4})\) in the second line, by factoring out
\(h\), and analogously with \(D\) in the first. For the second
line, inputs \(K\gtrsim J\) cost at most
\(C\epsilon_0 L^{-3/4}\sum_{K\gtrsim J} K f_K/m_K\).
For \(K\ll J\) use the coefficient at \(J\) in \(L^2\) and
sum the differentiated inputs in \(W\) at cost
\(C\epsilon_0 J^{1/4}\). In the commutator the comparable band
uses the cutoff difference \(\lesssim |r|/J\) and first moment
\(O(\epsilon_0 L^{1/4})\), where \(r\) is coefficient frequency.
For \(K\gg J\) the coefficient must be at \(K\), with \(W\)
mass \(O(\epsilon_0 K^{-3/4})\). The lower inputs use the same
\(L^2\) coefficient estimate as before. For the first line use
\(W\) throughout. Inputs \(K\lesssim D\) cost \(D^{1/4}\) times
\(D^{-3/4}\) for the difference and at most \(D^{1/4}/D\)
times \(D^{1/4}\) for the commutator, apart from small factors.
For \(K\gg D\) sum \(K^{1/4}K^{-3/4}\). This proves (9).
In particular, the first estimate allows \(P_t\) to be replaced
by \(F^h(P)\partial_h P\) at a bounded cost.

At output comparable to \(N\) split the equation as
\[
 U_t=\mathrm i A(P,D_x)U+M(x,D_x)U+T+\mathcal E,\qquad
 \begin{cases}
 M(x,\xi)V=(dF^\ell_0(P)[\Pi(n)V]\partial_\ell P,0)^t,\\
 T=(dF^\ell_0(P)[h]\partial_\ell h,0)^t .
 \end{cases}                                                     \tag{10}
\]
Here \(F_0^\ell\) denotes the first row and \(\ell\) is summed.
All operators in (10) are left quantized. On any fixed enlargement
of the \(N\) band,
\[
 \|\widetilde P_N T\|_2\lesssim \epsilon_0 N L^{-3/4} f_N/m_N,
 \qquad
 \|\widetilde P_N\mathcal E\|_2
     \lesssim (1+N L^{-3/2}) f_N/m_N .                          \tag{11}
\]
In fact Taylor expansion leaves \(B(P,h)h h\,\partial p\) and
the subtraction of \(dF_0(P)[P]\partial P\) because \(M\)
was applied to all of \(U\). The latter, involving only cutoffs
through \(L\), has arbitrarily small tail at \(N\). To see this
even relative to \(f_N/m_N\), use \(d\) spatial derivatives
with one factor in \(L^2\), at cost \(C_d L^{d+1}\|U\|_2\),
and project, gaining \(N^{-d}\). We have
\(\|U\|_2\lesssim N^{1/4} f_N\), \(m_N\lesssim N^4\), so
\(d\) can be chosen once. In each of the other products place
a largest frequency \(K\gtrsim N\) in \(L^2\) and sum all
others up to \(K\) in \(W\). If it is an \(h\) or the
differentiated input, each spare \(h\) gives \(L^{-3/4}\),
and a spare differentiated input gives at most \(K^{1/4}
\lesssim K L^{-3/4}\). If the largest is in the smooth
coefficient use the first estimate of this section. Summing
\(K f_K/m_K\) proves (11). These arguments also give
\(\|\widetilde P_N U_t\|_2\lesssim N f_N/m_N\).
No bound on the endpoint norm of a second spatial derivative of
the state has been used.

## 5. Diagonal energy transport

For now use Weyl symbols with frequency in a fixed annulus about
\(N\). Section 7 gives the error bounds for the symbolic operations.
Write \(y=\xi/N\). For real weights \(d=(d_+,d_-)\) put
\[
 S(x,\xi)=\sum_i d_i(x,y)\ell_i(P,n)^t\ell_i(P,n),\qquad
 d_i^0(y)=\psi_N(Ny)^2m(Ny)^2/m_N^2 .                            \tag{12}
\]
Then \(SA=A^t S\) pointwise. For the first two terms of (10)
the next symbol of the energy derivative is
\[
 R=M-\tfrac12\partial_{x_h}\partial_{\xi_h}A,\qquad
 B(S)=S_t+S R+R^t S+
       \tfrac12(\{S,A\}-\{A^t,S\}),                               \tag{13}
\]
where \(\{S,A\}=S_\xi A_x-S_x A_\xi\), summed over space.
For example the conversion from left to Weyl in \(a\partial_h\)
contributes \(-a_{x_h}/2\). The bracket sign gives
\(-v_i\cdot\partial_x d_i\) for a constant-coefficient generator.
The symbol \(B\) is real symmetric.

For its diagonal, temporarily replace \(P_t\) in the frame by
\(F^h(P)\partial_hP\), leaving the actual derivatives of \(d\).
Then
\[
 e_i^t B(S)e_i=(\partial_t-v_i(P,n)\cdot\partial_x)d_i
              +\mathcal B_i(P,y,\partial_x P;d,\partial_y d).
                                                                    \tag{14}
\]
This identity defines \(\mathcal B_i\) explicitly by (12)–(13)
with derivatives of \(d\) in \(x,t\) set to zero. It is bilinear
in \(\partial_x P\) and the weight jet \((d,\partial_y d)\).
The coefficient of \(\partial_y d_i\) is
\(\partial_x\omega_i(P,Ny)/N\). For example in the bracket,
\(e_i^t(\partial_{x_h} S) A_{\xi_h}e_i\) contributes
\(\partial_{x_h}d_i\,\ell_i A_{\xi_h}e_i\), giving the indicated
transport, and the transposed term contributes equally.
This proves (14) without a diagonalization of the operator.

For \(u\) a unit spatial vector define
\[
 B_{ij}(p,y,u;D)=
    \mathcal B_i(p,y,(u_h k_j(p,u))_h;D),
\]
where \(D\) denotes the weight jet. The algebra we need is
\[
 |B_{ij}|\lesssim |j u-i n_y|\,|D|.                             \tag{15}
\]
At coincidence the derivative array is \(n_h k_i\) and the
substituted time derivative is \(\gamma_i k_i\). Derivatives
of \(e_i\) in this state direction vanish by (3). Differentiating
\(e_i^t S e_i=d_i\) with jet held fixed now kills the frame
derivative in the time term. Also \(M e_i=0\) by (3).
The contraction of \(\partial_x\partial_\xi A\) against \(e_i\)
vanishes by homogeneity, since \(n\cdot\partial_\xi A=A/|\xi|\).
In the bracket \(A_{x_h}e_i=0\), while in the other product
\(n_h A_{\xi_h}e_i=\gamma_i e_i\), leaving a zero frame
derivative as above. This verifies the zero for **every** jet.
Smoothness gives (15), also after common state derivatives. A
single \(y\) derivative of the coefficient may remove the zero.

## 6. Correcting the weights from low to high

An unsuccessful choice was to divide (15) by the transport phase
with the same background \(P\) in every band. Hitting that
background with a time derivative can cost \(L^{1/4}\) even in
a fixed band. Also using just \(d^0\) on the right leaves
interactions of the new lower weights with higher coefficient
frequencies in (14). We use a smaller cutoff at each step and
include the preceding weights.

Choose a large fixed dyadic \(D_0\). Start with \(d^0\).
Successively for \(D_0\le D\le L\), let \(d^{<D}\) be the
weight so far. Let \(J_D\) be its convolution in \(y\) with
an even smooth unit integral bump of radius \(\delta_D\),
and set \(Z_D=(J_D,\partial_y J_D)\). Take \(D_0\) large so
that \(\sum_{D\ge D_0}\delta_D\) is less than a small fixed
part of the original annulus inner radius. Thus all supports
stay in a fixed annulus. With \(P^D=P_{\le D}p\) as before,
define \(d=d^0+\sum_D w_D\) by adding the increments
\[
\begin{split}
 \Omega_{ij}(p,y,\eta)&=\omega_j(p,\eta)-v_i(p,n_y)\cdot\eta,\\
 w_{D,i}(x,y)&=-\operatorname{Re}\sum_j\int e^{\mathrm i x\eta}
     \frac{|\eta|\,[1-\chi((j n_\eta-i n_y)/\delta_D)]}
          {\Omega_{ij}(P^D,y,\eta)}
     B_{ij}(P^D,y,n_\eta;Z_D)
     \ell_j(P^D,n_\eta)\widehat U_D(\eta)\,d\eta .               \tag{16}
\end{split}
\]
Here and below Fourier measures include inversion constants.
The fraction with cutoff is defined to vanish near the zero.
All the functions of the state and the jet in this integral
are evaluated at \(x\). In particular the cutoff is independent
of the state. Real parts suffice since (14) is real.

### Bounds for (16)

Write \(k\) for the number of spatial moments plus time derivatives
(at most two time derivatives), and \(j'\) for the number of \(y\)
derivatives. For any fixed finite number of orders needed in the
proof the common-majorant bound is
\[
             C\epsilon_0 D^{\,k-3/4+(1+j')a}.                   \tag{17}
\]
If \(y\) is restricted to a ball of radius \(c\delta_D\) about
any fixed center in the annulus, it improves to
\[
             C\epsilon_0 D^{\,k-3/4+(1/2+j')a}.                 \tag{18}
\]
For clarity, to prove these statements first allow derivatives
of the jet to fall on the earlier weights. For \(j'\le3\)
the undifferentiated-in-\(x,t\) bounds (17) sum uniformly,
since \(-3/4+4a<0\). With \(k>0\) they sum through \(D\)
at cost at most \(C D^k\). Thus in the induction, for \(0\le r\le3\)
the \(r\)th \(y\) derivatives of \(d^{<D}\) cost at most
\(C D^k\). For derivative orders greater than three on \(J_D\)
use convolution on the excess derivatives at cost \(\delta_D^{-1}\)
each. In particular the \(r\)th derivative of \(Z_D\) costs
at most \(C D^k\delta_D^{-r}\). This avoids a recursion needing
ever more derivatives. For the induction on \(D\), bound
the earlier sums through order three divided by \(D^k\)
by twice a fixed bound for \(d^0\) plus one. The new summed
contribution in those norms is at most a fixed multiple of
that bound times \(\epsilon_0\), by (17). Choose \(\epsilon_0\)
small for the finite set of \(k\)'s. Then the higher \(y\)
orders follow directly.

Indeed on an angular shell \(\theta\gtrsim\delta_D\), (4),(15)
give a bound \(C\theta^{-1-r}\) for \(r\) derivatives of the
multiplier in \(y\), excluding the jet, valid also for common
state derivatives. Use the Fourier series argument of Section 4
on the state, and convolution for the jet. The explicit plane in
(16) costs \(D\) per spatial moment. The input with \(t\) time
derivatives costs \(C\epsilon_0 D^{t-3/4}\) in Fourier \(L^1\),
and in a sector of width \(\theta\) one gains \(\theta^{1/2}\)
by the same proof as (7). For \(y\) in the indicated ball all
these inputs are in enlarged sectors about one fixed direction
per sign and shell. This gives (17),(18) by geometric summation
over angular shells. Equivalently, for (17) one can ignore the
angular restriction and take the global bound of the quotient.
The estimates with moments follow by distributing them over the
convolution. They hold for positive majorants, so no cancellation
in the spatial Fourier integral is being used here.

### The transport residual

We give the details because even a small positive power of \(L\)
here would invalidate the argument. The diagonal in (14), with
the true frame time derivative restored, has a Fourier majorant
of bounded mass **locally in direction** in the following sense.
It is a sum of terms bounded globally, and terms indexed by \(D\)
bounded on each ball of radius \(c\delta_D\) by a summable
sequence independent of the center. Its unrestricted higher
spatial moments of order \(k\) are bounded by \(C_k L^{k+3}\).
The loose latter bound is only used to discard distant frequencies.

First the substitution for \(P_t\) costs \(O(\epsilon_0^2 L^{-1/2})\)
by (9). Split \(\partial P\) in \(\mathcal B_i\) into
\(\partial p_D\), including the bottom bands where no division
is needed. In band \(D\ge D_0\) replace the state \(P\) in
\(\mathcal B_i\) by \(P^D\), at cost \(O(D^{1/4}D^{-3/4})\)
by (7). Replace the jet by \(Z_D\). The discarded increments
at \(K\ge D\) cost \(O(D^{-3/4+2a})\) for the jet, and smoothing
the earlier jet costs \(O(\delta_D^2)\) by evenness and the
uniform third derivatives in (17). Both are summable after
multiplication by \(D^{1/4}\). These bounds use common majorants,
by Taylor's formula also for the smoothing error.

Expand \(\Pi(n_\eta)\widehat U_D\) in the frame at \(P^D(x)\).
The part of \(\mathcal B_i\) omitted by the angular cutoff in
(16) costs
\[
             C D^{1/4}\delta_D^{3/2}.                            \tag{19}
\]
Here one power comes from (15) and one half from (7) on each
direction ball. For the rest apply \(\partial_t-v_i(P,n_y)
\cdot\partial_x\) to (16). When the derivative acts on the
plane and input, freeze the velocity at \(P^D\), and use
the first line of (9). This gives exactly the negative of the
retained part, by \(\ell_j A=\omega_j\ell_j\). In detail,
substituting the left-quantized principal term for \((U_D)_t\)
inside the multiplier requires a commutation, estimated below.
The velocity replacement costs at most
\(C D^{-3/4}D^{1/4+a}\), using (17). The input residual in
(9) costs \(C D^{-1/2+a}\), since the multiplier can be extended
off the input annulus with a smooth enlarged cutoff. Use this
cutoff equal to one on the whole support of \(\widehat U_D\).

For the commutation, insert the Fourier representation of
\(A(P^D,\eta)\) at coefficient frequency \(r\). The multiplier
in (16), including the enlarged cutoff, is evaluated at
\(\eta+r\) instead of \(\eta\). Its first input-frequency
derivative has common bound \(C D^{-1+2a}\), with the jet
bounded, by (4),(15) and differentiation of the cutoff. The
first moment of the coefficient of \(A\) costs \(C D^{1/4}\)
after removing its order \(D\). The resulting error is
\(O(D^{-1/2+2a})\). This proof is valid for large shifts too
by the global derivative bound for the extended multiplier.

Finally derivatives hitting the state in the amplitude cost
\(C D^{1/4}D^{-3/4+a}\), since state derivatives preserve the
angular bounds. A derivative hitting \(Z_D\) costs at most
\(C D^{1/4+2a}\) by summing (17) with \(k=1,j'\le1\).
For this term use the sector gain in (18) on the explicit input.
The result is
\[
                  C D^{-1/2+5a/2}.                              \tag{20}
\]
This is one place where the global supremum inside Fourier
\(L^1\) would lose too much. Equations (8),(19),(20) and the
other displayed powers prove the asserted local bounds. The
unrestricted higher moment statement follows directly from
(12)–(17) before cancellation. This completes the transport
estimate.

## 7. Operator bounds and the second mode

We spell out the quantization errors. On a fixed enlarged annulus
the Weyl kernel in spatial Fourier variables \(\alpha,\beta\) is
\[
              \widehat S(\alpha-\beta,(\alpha+\beta)/2).
\]
Only the first argument is Fourier transformed. Use a real smooth
band multiplier \(\tau_N\) equal to one on a fixed enlargement of
all the symbol supports in (12),(16), and write \(V=\tau_N U\).
Use such cutoffs also when forming the energy below.

The following observation turns the directional estimates into
operator bounds. In a row or column integral, keep the external
frequency fixed and first restrict the sum of the **absolute**
coefficient frequencies in a product to
\(c N L^{-a}\). All normalized frequency arguments in a Weyl
product, also along first and second Taylor segments, then lie
within \(C c L^{-a}\) of that fixed frequency divided by \(N\).
Use the local majorant at that center and convolve. This applies
term by term to (18)–(20), since \(D\le L\). The row and column
bounds give the \(L^2\) estimate by Schur's inequality. On the
remaining part at least one coefficient frequency is large.
Use unrestricted moments of any fixed sufficiently high order
\(k\) on that factor. The extra ratio per moment is
\[
                L/(N L^{-a})\lesssim N^{-1+b_*(1+a)} .
\]
Thus any fixed polynomial loss in these finite products can be
absorbed. The moment estimates above have growth \(C_k L^{k+C}\)
with the exponent \(C\) independent of \(k\).
For clarity, principal and lower symbols applied to \(V\) can
be cut off smoothly on a larger annulus. In (10) replacing \(U\)
by \(V\) in these two terms when paired with the energy symbol
costs a negligible tail. For frequencies outside the region of
agreement, either a symbol frequency or a coefficient frequency
must traverse a fixed gap of size comparable to \(N\). For an
input much larger than \(N\), the gap is comparable to that
input. Bound the tail by the preceding moment argument, using
\(\|U\|_2+\|U_t\|_2+\|\nabla U\|_2\lesssim N^{1/4}f_N\)
by the envelope and the equation, and \(m_N\lesssim N^4\).
The same argument permits inserting or dropping \(\tau_N\)
next to an energy symbol when it is one on a neighborhood of
the frequency support. It suffices to take a finite number of
nested enlargements. In particular no estimate on a derivative
of a sharp spectral projector is involved.

Here are specific orders used in the calculation. Use \(y\)
derivatives, and write \(k\) for spatial moments plus time
derivatives as in Section 6. For the symbol \(S\) the following
are upper bounds. The last entry uses the directional estimate.
\[
\begin{array}{c|c|c}
 k & \#\partial_y & \text{bound}\\ \hline
 0&0,1,2,3& C\\
 1&0,1,2&C L^{1/4+(1+\#\partial_y)a}\\
 2&0&C L^{5/4+a/2}\quad\text{locally in direction}.
\end{array}                                                       \tag{21}
\]
Indeed (17),(18) sum to these bounds and frame derivatives cost
at most \(C L^{k-3/4}\) for \(k>0\). The zeroth order difference
of \(S\) from (12) with \(d^0\) and frame at zero is \(O(\epsilon_0)\)
in the global common majorant norm. The symbol \(A/N\) has bounded
order zero norms and positive moments \(O(L^{k-3/4})\), uniformly
also with \(y\) derivatives. For \(M\) use \(O(L^{k+1/4})\).

Take the real energy pairing with \(S^w\), the Weyl operator.
For a product with \(S\) on the left at coefficient frequency
\(r_1\) and left-quantized \(\mathrm i A\) on the right at
\(r_2\), the arguments relative to the midpoint are
\(+r_2/2\) in \(S\) and \(-(r_1+r_2)/2\) in \(A\). Taylor
expansion to first order and addition of the adjoint gives
\(\mathrm i(SA-A^t S)=0\) and exactly the principal-generator
part of (13). For the remainder, terms with both shifts on
\(A\) cost at most
\[
 C N^{-1}(L^{5/4+a/2}+L^{1/4+a} L^{1/4}+ L^{5/4}).
\]
Both on \(S\) cost \(C N^{-1}L^{5/4}\), and one on each
costs \(C N^{-1}(L^{1/4+2a}L^{1/4}+L^{5/4})\).
These are row and column bounds by (21) and the preceding
observation. For \(M\) zeroth order suffices, with errors
\(C N^{-1}(L^{5/4}+L^{1/4+a}L^{1/4})\).
Differentiation in time gives \(S_t^w\) exactly. This proves
(13) modulo uniformly bounded operators.

It remains to remove the off-diagonal part. For \(i\ne j\) define
\[
 e_i^t S_1 e_j=\frac{\mathrm i\, e_i^t B(S)e_j}{\omega_j-\omega_i},
                 \qquad e_i^t S_1 e_i=0 .                       \tag{22}
\]
Use the actual time derivatives in (13). This Hermitian symbol
is supported on the annulus and cancels exactly the off-diagonal
part by \(\mathrm i(S_1 A-A^t S_1)\). Its global common bound
is \(C\epsilon_0 N^{-1} L^{1/4+a}\), its first \(y\) derivative
costs \(C N^{-1}L^{1/4+2a}\), and its first spatial moment or
time derivative costs at most \(C N^{-1}L^{5/4+a/2}\) locally
in direction. To check the last estimate, in (13) a second
derivative of \(S\) in \(t,x\) uses the last row of (21).
A derivative on \(S_y\) is multiplied by at most \(C L^{1/4}\).
A second derivative of the state costs \(C L^{5/4}\).
Derivatives of the gap inverse have the usual frame bounds
times \(N^{-1}\). This counts in particular two time derivatives
of the **cutoffs**, for which Section 4 used only \(p_{tt}\)
in \(H^{-1/4}\). Products with \(M\), the derivative of \(S_1\)
in time, and first Taylor remainders in its product with
\(\mathrm i A\) are now bounded by (8). The diagonal remainder
is \(\sum_i(e_i^t B e_i)\ell_i^t\ell_i\), bounded as an operator
by Section 6 and the row and column argument.

Define
\[
                  Q_N=\langle (S+S_1)^w V,V\rangle .
\]
With a fixed finite set of bottom levels treated directly, we have
\[
 \left|Q_N' - 2\operatorname{Re}
       \int \overline{(S(x,D_x)V)(x)}^{\,t} T(x)\,dx\right|
                \lesssim (f_N/m_N)^2 .                          \tag{23}
\]
Here \(S(x,D_x)\) is now **left** quantized. Indeed (11) handles
\(\mathcal E\) since \(N L^{-3/2}\lesssim1\).
For \(T\) the \(S_1\) factor costs
\(O(N^{-1}L^{1/4+a})\) and conversion of \(S^w\) to left
costs \(O(N^{-1}L^{1/4+2a})\) by the first mixed moment.
Both suffice against \(N L^{-3/4}\). When dropping the output
cutoff on \(T\), frequencies outside the enlarged band use the
tail observation above and \(\|T\|_2\lesssim N^{1/4} f_N\).
Finally \(\sum_N m_N^2 Q_N\) is comparable to \(E^2\) by
small perturbation of the constant frame and the square
partition. At the bottom levels take simply the positive
weighted square partition energies divided by \(m_N^2\),
with derivative bounded in the weighted sum by \(C E^2\)
from (10) or the original equation. The cutoff between bottom
and large levels is fixed independently of the solution.

## 8. Three frequencies above the cutoff

We now treat the integral in (23). The coefficient depends on
\(x\), so **only the multiplier arguments** will be closed to
a triangle. Imposing an exact triangle on the Fourier transforms
of the three unknowns would be an error.

Use frequencies \(\xi\) for the conjugate test, \(\eta,\zeta\)
for the other inputs, and plane \(e^{\mathrm i x(\eta+\zeta-\xi)}\).
Denote \(\xi'=\eta+\zeta\), \(r=\xi-\xi'\). A coefficient at
\(r\) is evaluated by integration in \(x\). Suppress tensor
indices, cutoffs, and Fourier measures when clear. The initial
integrand in (23) is twice the real part of
\[
 \widehat U_\xi^* S(x,\xi)\,
      \mathrm i\, dA(P,\zeta)[\Pi(n_\eta)\widehat U_\eta]
                        \widehat U_\zeta .                      \tag{24}
\]
Each non-test input carries \(1-\chi(\cdot/L)\).
A star denotes conjugate transpose, and the subscript on
\(\widehat U\) here denotes its argument. Use a smooth cutoff
supported in \(|\eta|\le c_0 N\) and equal to one through
\(c_0 N/2\), with \(c_0\) small relative to the symbol annulus,
and the analogous cutoff for \(\zeta\). The portion with both
small is negligible by the coefficient tail. The rest splits
into one small input (arranged to be \(\eta\), retaining both
orders of differentiation) and both inputs \(\gtrsim N\).
In the first portion both high variables can carry identical
smooth enlarged cutoffs equal to one near the symbol annulus,
since \(\zeta\) is within \(c_0 N+|r|\) of \(\xi\). Their
high-pass factors, if present, are one there. These insertions
or removals cost a tail as in Section 7. More explicitly,
for \(|r|\gtrsim N\) take a high moment of the common majorant
of \(S\,dA/|\zeta|\), and bound the undifferentiated input in
\(W\), the differentiated input and test in \(L^2\). This
discards any prescribed power of \(N\) against the envelope.

In the one-small portion, conjugate the term differentiated on
\(\zeta\) and exchange \(\xi,\zeta\), reversing \(\eta\).
The low state is real in physical space, so its reversed
conjugate returns \(\Pi(n_\eta)\widehat U_\eta\). In the real
part the result of combining the two copies is the multiplier
\[
 \mathrm i\big(S(x,\xi)dA(P,\zeta)[v]
               -dA(P,\xi)[v]^t S(x,\zeta)\big),
       \qquad v=\Pi(n_\eta)\widehat U_\eta .                     \tag{25}
\]
Here the real part has factor one. The order differentiated on
\(\eta\) still has factor two, with the inputs interchanged in
(24). This exchange is done before frequency closure or mode
projection.

Replace \(\xi\) by \(\xi'\) in the multipliers, **keeping**
\(\widehat U_\xi\) and the original plane. Retain a broad
test cutoff on \(\xi\) equal to one where needed. In (25)
the two high cutoffs can be taken one on the support after
closure, with a fixed annular margin. Equivalently include
them at \(\xi',\zeta\). If both non-test inputs are
\(\gtrsim N\), use the same replacement in (24).
To bound these errors, dyadically partition the small input at
\(\mu\gtrsim L\) in the first case, with \(\lambda\simeq N\).
In the second case use the two input bands, keeping comparable
lengths \(\lambda\gtrsim N\) up to fixed factors and taking
\(\mu=N\). Constants allow for the fixed overlaps at the
separation threshold. Separated lengths outside these cases
cost the tail just discussed. Write
\[
 R_*=\max(1,\lambda/N),\qquad
 \mathcal P_{\mu\lambda}=\epsilon_0 \mu^{-3/4}(f_\lambda/m_\lambda)^2 .
\]
For an unrestricted multiplier with common-majorant mass \(M\)
the integral on a block costs \(C M\mathcal P_{\mu\lambda}\).
Indeed for fixed \(r\) use the smallest band in Fourier \(L^1\)
and the other two in \(L^2\) with translation or reflection.
The same proof works when the smallest band is the test.
By (21) the replacement costs at most
\[
               C R_* L^{1/4+2a}\mathcal P_{\mu\lambda}.
                                                                    \tag{26}
\]
The derivative in the test argument costs \(1/N\) times at most
\(\lambda\), and the first moment of the differentiated
coefficient costs \(C L^{1/4+2a}\). The mean-value argument
uses the global common bounds, so it allows dependence of
the intermediate argument on \(r\). Estimate (26) sums to
\(C(f_N/m_N)^2\) since \(1/4+2a<3/4\) and
\[
       (f_\lambda/m_\lambda)^2
                 \lesssim R_*^{-3}(f_N/m_N)^2 .                  \tag{27}
\]

### Projected multipliers

Insert \(e_i\ell_i,e_j\ell_j,e_l\ell_l\) from (2) into the
test and the two inputs, at \(P(x)\) and arguments
\(\xi',\eta,\zeta\) respectively. This is a pointwise identity
on the coefficient of the trilinear integral, even for the
actual test vector at \(\xi\). Denote each tensor multiplier
including the outside rows, imaginary factors and real
numerical factors by \(C_{ijl}\). We always take the real part
after integration. The following bounds refer to common spatial
Fourier majorants after retaining the indicated frequency
factors.

* With \(\mu\ll N\) and \(i=l\) the bound is
  \(C\mu\vartheta\). In (25) the scalar difference, apart
  from the low row, has the form
  \[
    d_i(\xi'/N)c_i(\xi')|\zeta|\,Q(\zeta)
        -d_i(\zeta/N)c_i(\zeta)|\xi'|\,Q(\xi'),                  \tag{28}
  \]
  where \(c_i=\ell_i(1,0)^t\) and
  \(Q(\zeta)=dq(P)[k_j(n_\eta)](k_i(n_\zeta),k_i(n_\zeta))\)
  with state arguments suppressed. Indeed \(S e_i=d_i\ell_i^t\)
  and (3) applies. The \(Q\)'s cost \(C\vartheta\), their
  difference costs \(C(\mu/N)\vartheta\) by (6) and smoothness,
  and the weight and row differences cost \(C\mu/N\).
  This proves the bound. The term differentiated on \(\eta\)
  already has the factor \(\mu\) and has the same angular zero.
* With \(\mu\ll N\) and \(i\ne l\) we use \(C N\) and
  \(|\Phi|\gtrsim N\). Keeping this case in the energy with
  absolute values and no phase division would lose \(N/\mu\).
* When both inputs are \(\gtrsim N\) the bound is
  \(C\lambda\vartheta\) directly from (3). Here (5) or the
  stronger exceptional lower bound applies.

In these statements \(\mu\ll N\) refers to the one-small portion
above. The bounds persist under any fixed number of derivatives
on the smooth state factors, with the two weights kept as
functions independent of that differentiation. Their actual
spatial or time variation is included by the product rule.
In particular one spatial moment or time derivative costs
at most an additional \(C L^{1/4+2a}\) by (21), including the
weight difference in (28). To see the majorant assertion for
differences of the weights, integrate \(\partial_y d\)
along the segment. For the other differences use the Fourier
series in state of Section 4 after taking the difference.
This order of operations retains the small factor.

## 9. Time correction and all of its errors

Use a smooth angular cutoff to
\(\vartheta\lesssim\delta_\mu\), identically one on a smaller
such region. One can use the sum of squares of the three
distances in place of \(\vartheta^2\). Take zero near-region
cutoff for the exceptional one-small case \(i\ne l\).
Call the complementary cutoff \(\beta\).
On any angular region \(\vartheta\lesssim\theta\), the block
bound preceding (26) improves by \(\theta^{1/2}\) for
\(\theta\le1\). Here is an explicit proof for the shifted
triangle. At fixed \(r\) and fixed one of the two large
variables, the possible small variable has area
\(O(\mu^2\theta)\). For small \(\eta\) hold \(\zeta\) fixed,
and for small test hold \(\eta\) fixed and measure
\(\xi'=\xi-r\) in a sector. For comparable bands use the
same convention as in Section 8. Apply Cauchy in the two
independent variables, putting the fixed large factor and
the region indicator on one side and the other two factors
on the other. The latter are in independent coordinates of
Jacobian one. This proves the gain using only \(L^2\) of all
three factors, including a possible replacement of any one
of them by an error. The coefficient majorant can now be
integrated over \(r\).

The near-region contribution to (23) is therefore bounded by
\[
          C R_*\, \mu\,\delta_\mu^{3/2}\mathcal P_{\mu\lambda}.
                                                                    \tag{29}
\]
It sums by (8),(27). On the complement add to \(Q_N\)
the real trilinear integral with multipliers
\[
                       K=-\frac{\beta C_{ijl}}{\mathrm i\Phi}.
                                                                    \tag{30}
\]
Sum over the blocks, signs and orders of Section 8, denoting
the resulting correction by \(C_N\). The notation uses the
plane and all three **actual** Fourier inputs of (24), with
(30) supported where \(|\xi'|\simeq N\). The test cutoff
can be kept at \(\xi\) and the other cutoffs at \(\eta,\zeta\).
All three arguments have smooth band cutoffs. Use slightly
larger auxiliary band cutoffs equal to one on these supports
when differentiating the inputs.

Here are bounds for (30). On shells
\(\vartheta\simeq\theta\gtrsim\delta_\mu\) its mass is at most
\(C R_*/\theta\) by Section 8 and (5). The exceptional one-small
case costs \(C\) at angles of order one. Also
\[
\begin{array}{ll}
 \text{one spatial moment or time derivative}
      & C R_* L^{1/4+2a}/\theta,\\
 \text{one derivative in input frequency of band }J
      & C R_*^2\,\mu^{2a}/J \quad\text{globally}.
\end{array}                                                       \tag{31}
\]
For the first bound use (21),(28) and the state derivative
estimates of Section 2. For the second, differentiation of
the closed triangle is essential. For one small input and
equal high branches, the numerator differentiated in \(\eta\)
is bounded by \(C\), and in \(\zeta\) by \(C\mu/N\).
For the latter, differentiate the two differences in (28)
before estimating. The difference of first derivatives of the
weight costs \(C\mu/N^2\) by (21) and that of the smooth
angular factors has the same scale. A derivative on a single
factor away from the differences costs its ordinary \(1/N\).
For the differentiated-low order these same two bounds follow
directly. The denominator uses (6), so division with a derivative
costs at most \(C/(J\theta^2)\). For opposite high branches
the phase is elliptic of order \(N\) and the bound follows
directly. In the other portion \(J\simeq\lambda\) for the
two non-test inputs. Differentiating \(\xi'\) can cost
\(1/N\) in place of \(1/\lambda\), giving the additional
\(R_*\) in (31). More explicitly, the differentiated numerator
costs \(C\lambda/N\), and \(|\partial\Phi|\lesssim\vartheta\)
from the velocity differences. Use \(|\Phi|\gtrsim
N\vartheta^2\) there. Actual test-frequency derivatives act
only on its smooth cutoff. Derivatives of the angular cutoff
cost at most \(C/(J\delta_\mu)\) with the same possible
\(R_*\) enlargement. All estimates extend across cutoff
boundaries by smooth zero extension. This proves (31) with
common majorants, using up to two \(y\) derivatives of the
weights. The angular shells are needed for bounds only and
need not be differentiated separately.

In particular geometric summation of \(\theta^{-1/2}\)
gives the block estimate
\[
                  C R_* \mu^{a/2}\mathcal P_{\mu\lambda}        \tag{32}
\]
for the correction. Thus \(\sum m_N^2 |C_N|\lesssim
\epsilon_0 E^2\). We next differentiate it.

1. A derivative on the coefficient in (30) costs (32) times
   \(C L^{1/4+2a}\) by (31). A derivative on a band input
   is first replaced by its left-quantized principal term with
   background \(P\), using the second line of (9) on the
   auxiliary band. The residual costs (32) times
   \(C\lambda L^{-3/4}\). For a residual in the least band
   use \(f_\mu/m_\mu\) replaced in (9) by
   \(C\epsilon_0\mu^{-s}\), which follows by the identical
   proof with just the unweighted state bounds. The sector
   argument above applies to a residual restricted by the
   multiplier, regardless of its Fourier support elsewhere.
2. Move the principal coefficient to the common point \(x\).
   For a coefficient frequency \(u\) on the differentiated
   input the exact multiplier is evaluated at the input
   frequency shifted by \(u\). The plane contributes
   \(e^{\pm\mathrm i xu}\), with minus for the conjugate input.
   Replace the shifted argument of \(K\) by the unshifted
   one. By the second bound of (31), the cost, now without
   any sector gain, is at most
   \[
           C R_*^2\,\mu^{2a} L^{1/4}\mathcal P_{\mu\lambda}.     \tag{33}
   \]
   Indeed \(A(P,\cdot)\) contributes order \(J\) and the
   first moment of \(A/J\) is \(O(L^{1/4})\). The auxiliary
   input remains in the enlarged band even when \(u\) is
   large. One can integrate the common majorant along the
   whole shift by the fundamental theorem of calculus. For
   fixed coefficient frequencies the relation of the three
   inputs is still a translation, so the unrestricted block
   estimate suffices. This proves (33) also if the shift is
   as large as the smallest band. After this operation the
   principal coefficients are pointwise factors at \(x\).
3. In the conjugate factor the principal matrix still has
   argument \(\xi\), while its projection used \(\xi'\).
   Replace \(A(P,\xi)\) by \(A(P,\xi')\). The error costs
   (32) times \(C L^{1/4+2a}\). In fact the homogeneous
   symbol difference is bounded by \(C|\xi-\xi'|\), also
   after state derivatives, by Lipschitz continuity including
   at zero. This is precisely one spatial moment on the
   **whole** coefficient, including the new matrix factor.
   Divide the difference by \(|\xi-\xi'|\) before applying
   the common-majorant argument in state. Then integrate
   that moment using (31) and the first moment of the smooth
   normalized difference. The shifted sector estimate still
   applies since \(r=\xi-\xi'\) is fixed in it.
4. Now all three projections act on their own frozen
   generators. The adjoint input gives \(-\mathrm i\omega_i\)
   and the other two give \(+\mathrm i\omega_j,+\mathrm i\omega_l\).
   Their sum multiplies (30) by \(\mathrm i\Phi\), cancelling
   the entire complementary part in (23).

For reference, after (27) the largest sums for the coefficient,
input residual and commutation errors respectively are bounded
in units of \((f_N/m_N)^2\) by constants times
\[
 \begin{split}
 &\sum R_*^{-2} L^{1/4+2a}\mu^{-3/4+a/2},\\
 &\sum R_*^{-1} N L^{-3/4}\mu^{-3/4+a/2},\\
 &\sum R_*^{-1} L^{1/4}\mu^{-3/4+2a}.
 \end{split}                                                      \tag{34}
\]
Here one sums \(\mu\gtrsim L\) through \(C N\) with bounded
\(R_*\), or \(\mu=N\) and dyadic \(\lambda\gtrsim N\).
All three sums are bounded by (8), in particular the middle
one uses \(N L^{-3/2+a/2}\lesssim1\). Without keeping the
sector gain in (32) this last estimate with the chosen split
would fail. The ratio powers also check the case of two
arbitrarily large inputs producing a much smaller output.

Combining (23),(26),(29)–(34) gives the smooth estimate
\[
   \mathscr E_m=\sum_N m_N^2(Q_N+C_N)\simeq E^2,\qquad
           |\mathscr E_m'|\lesssim E^2 .                         \tag{35}
\]
At the bottom \(C_N=0\). Choose \(\epsilon_0\) sufficiently
small for positivity, once for the uniform weight constants.
The calculations are on smooth solutions. One may first take
finite sums in \(N\) and integrate in time, then pass by the
summable bounds. For each fixed \(N\), smoothness with sufficiently
many square-integrable derivatives permits differentiating the
trilinear sum before using cancellation. Equivalently truncate its
input bands and let the cutoff increase, using smooth tails in
(24) and (32)–(34). Thus (35) also holds in integrated form
without assuming summability of individual uncorrected derivatives
at the endpoint.

## 10. Smooth continuation, support and the ordinary endpoint

Here is the existence consequence of (35). We include the smooth
Cauchy reduction because the coordinate time vector may be spacelike.
Write \(p=(u,\alpha)\), with \(\alpha\) a spatial one-form. For
smooth data keep the first equation of Section 2 and complete
the other two off the gradient constraint by
\[
 (\alpha_i)_t=\partial_i u+b^j(\partial_j\alpha_i-\partial_i\alpha_j).
                                                                    \tag{36}
\]
The added term is contraction of \(d\alpha\) with \(b\). Taking
\(d\) gives \((d\alpha)_t=\mathcal L_b d\alpha\), so zero curl
is preserved. At each frozen state put \(T=\partial_t-b\cdot\nabla\).
On the left of the first equation subtract \(b^i\) times the
other equations in their \(T\) form. The frozen system is
\[
 T u-b^j T\alpha_j= H^{hj}\partial_h\alpha_j,\qquad
 T\alpha_i=\partial_i u-b^j\partial_i\alpha_j .
\]
Consequently the positive symmetrizer is the quadratic form
\((\delta u-b\cdot\delta\alpha)^2+
 H^{ij}\delta\alpha_i\delta\alpha_j\) on variations. In the frozen
variables \((\delta u-b\cdot\delta\alpha,\delta\alpha)\)
the two off-diagonal blocks are transposes after multiplication
by \(\operatorname{diag}(1,H)\). This computation uses no change
of the time slicing.

Use classical smooth local existence and continuation for a
symmetrizable first-order hyperbolic system. To specify the
regularity required here, on a compact state set the integer
\(H^k\) energy for \(k\ge4\) uses this symmetrizer on each spatial
derivative. Integration by parts costs \(\|\partial p\|_\infty\),
including the time derivative of the symmetrizer by (36).
The commutator of \(k\) derivatives with a coefficient times
\(\nabla p\) is bounded in \(L^2\) by
\(C_k\|\nabla p\|_\infty\|p\|_{H^k}\) by the product and
composition estimates. Thus bounded \(H^4\) and distance from
the state boundary suffice for smooth continuation. Equivalently
one obtains the initial interval by iteration of the linear
systems with previous coefficients, uniformly bounded in
\(H^4\) for time depending on that norm and the range, with
differences contracting in \(L^2\) on a sufficiently short
interval by bounded first derivatives. Higher norms propagate
by the commuted inequality. This smooth argument alone gives
no common interval for the rough data.

For the compact smooth traces \((F_\nu,G_\nu)=
(\eta_\nu*F,\eta_\nu*G)\), initialize \(p=(G_\nu,\nabla F_\nu)\).
Then (36) gives \(p=\partial\phi_\nu\) for
\(\phi_\nu=F_\nu+\int_0^t u(r)\,dr\). The curl term vanishes
and (35) applies. First use \(m=\langle\xi\rangle^s\).
Plancherel gives \(\|U\|_{H^s}=\|p\|_{H^s}\), and the initial
norm is bounded by that of the original state since the kernel
has Fourier multiplier of modulus at most one. The estimate and
Gronwall give
\[
     \sup_{0\le t\le T}\|p(t)\|_{H^s}
        \le C_T\|(G,\nabla F)\|_{H^s}                             \tag{37}
\]
as long as the smooth solution stays in the bootstrap region.
Fix for instance \(T=1\), then choose the data small enough
that the right side is below \(\epsilon_0/2\) and the range
by Sobolev embedding stays strictly in the chosen ball. All the
low cutoffs used in the proof stay there too by (7), taking
\(\epsilon_0\) small at the outset. Use (35) also with
\(m=\langle\xi\rangle^4\) on this region. Each initial high norm
is finite, so smooth continuation and the strict bootstrap give
the entire common interval. No bound on the initial \(H^4\)
norm uniform in \(\nu\) was assumed.

The smooth states have support in a common compact ball on
this interval for \(0<\nu\le1\). Indeed the outward normal
speeds of (36) are bounded by
\(\sup_p(|b|+\|H^{1/2}\|)\) on the compact state set. The two
wave speeds come from (2) with the sign for moving fronts
reversed, and the added mode has the shift speed. On the
exterior of the initial support ball expanded at a strictly
larger speed, the symmetrized zeroth-order energy has outflow
at the inner boundary. Interior coefficient derivatives give a
finite Gronwall constant for each smooth solution. This proves
the support assertion including the fixed enlargement for the
kernel. The recovered potentials have the same support bound.

A bounded endpoint ball alone would not supply the desired
compactness. For the **one fixed original datum** take
\(D_j\) increasing dyadics at least fourfold apart, with
\(H^s\) state norm above \(D_j\) at most \(2^{-j}\).
Take a nondecreasing smooth cutoff \(\sigma\) from zero below
1 to one above 2 and put
\[
       m(\xi)=\langle\xi\rangle^s
                   \left(1+\sum_{j\ge1}\sigma(|\xi|/D_j)\right).
\]
This weight has the uniform symbol and ratio bounds of Section 3.
Indeed the extra ratio is at most \(C(1+\log(K/D))\)
for \(K\ge D\), and the transition annuli are disjoint.
The weighted initial norm is finite by the triangle inequality
and remains uniformly bounded under convolution. Apply (35)
once more. Since the extra factor tends to infinity, the
endpoint tails of \(p_\nu\) are uniformly small in \(C_t H^s\)
as the tail threshold increases. This argument imposes **no
fixed logarithmic refinement** on the data.

Now \(p_{\nu,t}\) is bounded uniformly in \(C_t H^{s-1}\)
by Section 4. Compact support, Rellich compactness and
equicontinuity give a subsequence converging in \(C_t H^{s-1}\)
on the closed interval. Truncate to finitely many spatial bands
and use the uniform tails to get convergence in \(C_t H^s\).
Integrating the time component and using the convergence of
\(\nabla\phi_\nu\) proves convergence in
\(C_t H^{s+1}\cap C_t^1 H^s\), with both prescribed traces.
The gradient remains admissible, is curl free, and satisfies
the solved equation in \(C_t H^{s-1}\) for its time derivative.
Indeed the normalized coefficients minus their constants
converge in \(C_t H^s\), which multiplies \(H^{s-1}\) continuously.
Undoing normalization gives precisely the homogeneous reduced
equation in the question. Restricting this single subsequence
to any open shorter slab gives \(\mathrm{PA}_{11/4}\).

Thus the derivation gives small-data **existence** in the ordinary
endpoint class under (1). Together with the obstruction in
[the second note](02-obstruction.md), it gives the neighborhood
criterion for universal small-data existence, both with the
specified selection and in the continuous endpoint class without
it. The necessity without selection uses the additional comparison
in Section 9 of that note. No conclusion about convergence of
arbitrary smoothings follows just from the compactness argument.

## 11. A separate estimate for smooth variations

The preceding compactness proof is enough for the proposed
selection. We can test stability separately. In this section
\(U,p\) still denote a smooth background with \(\|p\|_{H^s}
\le\epsilon_0\). Use \(Z\) for the variation of \(U\),
\(z=\Pi(D_x)Z\) for the variation of \(p\), \(G_*=\|Z\|_2=\|z\|_2\).
Here \(\Pi(D_x)\) uses \(n_\xi\). Take variations through
curl-free states. The equation is
\[
        Z_t=\mathrm i A(p,D_x) Z+
                  (dF^h_0(p)[z]\partial_h p,0)^t.                \tag{38}
\]
We will prove
\[
                   \|z(t)\|_2\le C_T\|z(0)\|_2.                 \tag{39}
\]
In this calculation \(d_i^0=\psi_N(Ny)^2\), with no Sobolev
weight. All other symbols (12)–(22) use only the background
and these \(d_i^0\). In particular (16) has input \(U_D\),
not a variation. Sections 5–7 through (22) use no positive
order of the energy weight, only bounded annular derivatives
of \(d^0\). Their bounded operators cost \(C\|\tau_N Z\|_2^2\)
in the band energy, summable in \(N\). For tails one can
use
\[
                  \|Z_t\|_{H^{-1}}\lesssim G_* ,
\]
by \(H^s\) multiplication on \(H^{-1}\) and
\(\|z\partial p\|_{H^{-1}}\lesssim\|z\|_2\|\partial p\|_4\).
An extra frequency power in a distant tail is harmless by the
moment argument in Section 7. Below, bounds using \(G_*^2\)
in place of a band square must decay summably in \(N\).

### The low variation in the equation

Use \(z^>=(1-P_{\le L})z\). The first two operators of (10)
are unchanged, applied to \(Z\). The retained trilinear source
for the energy now comes from
\[
 T_Z=(dF^\ell_0(P)[h]\partial_\ell z^>
                    +dF^\ell_0(P)[z^>]\partial_\ell h,0)^t .
\]
For clarity write \(\sigma_*=s-1=3/4\). The bounds replacing
(9),(11) are
\[
\begin{split}
 \|(\Delta_J Z)_t-\mathrm i A(P,D_x)\Delta_J Z\|_2
       &\lesssim J L^{-\sigma_*}G_* \quad (J\gtrsim L),\\
 \|\widetilde P_N T_Z\|_2&\lesssim N L^{-\sigma_*}G_*,\\
 \|\widetilde P_N\mathcal E_Z\|_2
       &\lesssim (N L^{-2\sigma_*}+ L N^{-\sigma_*})G_* .        \tag{40}
\end{split}
\]
Here \(\mathcal E_Z\) denotes all the other terms in (38)
after the two operators and \(T_Z\). We detail the bounds
since simply substituting \(m=1\) in Section 4 would fail.

For \(k=1,2\), coefficients \(B(p,P)\) smooth with bounded
derivatives, and output \(J\gtrsim L\), the terms
\(B h^k\partial z,\ B h^{k-1} z\partial p\) each cost
\(C J L^{-k\sigma_*}G_*\) in \(L^2\) at that output. Here
powers mean products of components, \(\partial\) is spatial,
and each differentiated input may carry the high-pass cutoff.
For the first term with input \(z\) through \(C J\), use
\(W\) on the coefficients. For \(z_K\) much higher, the
coefficient \(B h^k\) must have frequency comparable to \(K\),
and has \(L^2\) cost \(C K^{-s} L^{-(k-1)\sigma_*}\) there by
putting its largest factor in \(L^2\) as in (11).
The projection of a product of two \(L^2\) functions to
\(J\) costs at most \(C J\) times their norms by Fourier
Cauchy and area. Thus the sum costs
\(C J G_* L^{-(k-1)\sigma_*}\sum_{K\gg J} K^{-\sigma_*}\).
For the second term place \(\partial p_{\le C J}\) in \(W\)
at cost \(C J^{1-\sigma_*}\). For \(\partial p_K\) above
that put \(B h^{k-1}\partial p_K\) in \(L^2\) and use the
same projected product bound. For the commutator in the
first line of (40), inputs through \(C J\) use the cutoff
difference and first coefficient moment \(O(L^{1-\sigma_*})\).
Larger inputs use the high coefficient and projected product
bound just proved. This establishes the first two lines and
the Taylor errors with \(k=2\) in the last line.

The remaining terms there are
\(dF(P)[h]\partial z_{\le L}\) and
\(dF(P)[z_{\le L}]\partial h\). The first costs
\(C N^{-s} L^2 G_*\) by the high coefficient estimate and
Fourier \(L^1\) of the low derivative. For the second, the
band at \(N\) of \(dF(P)\partial h\) costs \(C N^{-\sigma_*}\)
in \(L^2\), by the \(H^{s-1}\) product estimate. Multiply by
\(\|z_{\le L}\|_W\lesssim L G_*\). This proves (40).
Both terms on the last line decay in \(N\), using
\(b_*<\sigma_*\) as well as (8). This is why one cannot
choose the split arbitrarily high in this proof.

Thus the error in the analogue of (23), summed over \(N\),
is bounded by \(C G_*^2\). In addition to (40), the conversion
and \(S_1\) errors use \(L^{-1/2+2a}\), also summable.
The bottom levels use the \(H^{-1}\) bound. The unprojected
source \(T_Z\) is bounded in \(H^{-1}\) by the same product
estimates, sufficient for dropping distant tails. In the
Fourier integrals, when the variation frequency greatly exceeds
both \(N\) and the other input, the distant coefficient
frequency is comparable to it and can absorb the derivative
on the variation. If both inputs are much higher
than \(N\) and comparable, place the background factor in
\(L^2\) at cost \(C K^{-s}\), the variation in \(L^2\), and
the test in Fourier \(L^1\) at cost \(C N G_*\). The sum
over \(K\gg N\) then has decay \(K^{-\sigma_*}\).

### The three placements in the trilinear form

The test in (24) is now \(Z\), and the two other inputs are one
background and one variation. The two orders in \(T_Z\) have
the same contractions as before. We give the changes to the
multiplier estimates explicitly. Use the same \(a,b_*\).

* **Small background.** If the background is the small input
  at \(\mu\ll N\), both large factors are \(Z\). The exchange
  in (25) is valid and (28) is unchanged. Use
  \(\epsilon_0\mu^{-\sigma_*}G_*^2\) in place of
  \(\mathcal P_{\mu\lambda}\). In a residual on the small
  input use (9) with the ordinary background norm. For a
  residual on either large input use (40).
* **Small variation.** Now the background is at \(N\).
  The exchange in (25) would change the unknown on the
  test and is unavailable. Use the unexchanged bound
  \(C N\vartheta\) from (3) for equal high branches and
  \(C N\) otherwise. Against this loss \(N/\mu\) we have
  the block bound for a multiplier of mass one
  \[
     C\epsilon_0\,\mu N^{-s}G_*^2
       = C\epsilon_0\mu^{-\sigma_*}(\mu/N)^s G_*^2 .             \tag{41}
  \]
  Indeed the small variation costs \(C\mu G_*\) in Fourier
  \(L^1\) and the background costs \(C\epsilon_0 N^{-s}\)
  in \(L^2\). The angular gain still follows by Cauchy as
  in Section 9. For equal high branches the quotient in
  (30) costs at most \(C(N/\mu)/\theta\), and its derivative
  costs \(C(N/\mu)\mu^{2a}/J\) on input \(J\). These follow
  by differentiating the single contraction, using (6)
  and one derivative at the natural input scale. For unequal
  high branches divide directly by a phase of size \(N\).
  The first spatial moment or time derivative has the same
  additional cost \(C L^{1/4+2a}\) as before. The factor in
  (41) absorbs the entire loss \(N/\mu\), including in the
  commutation. Closing the test argument before projection
  costs at most (26) with the new block mass.
* **Both inputs at least comparable to the test.** Now the
  raw block bound is \(C\epsilon_0 N\lambda^{-s}G_*^2\).
  At \(\lambda\gg N\) using the first estimate (31) with its
  old \(R_*\) and then spending another \(R_*\) for the
  time derivative would be too expensive. Here is the extra
  cancellation. If the two large incoming signs are opposite,
  \[
          |j n_\eta-l n_\zeta|\lesssim (N/\lambda)\vartheta .
                                                                    \tag{42}
  \]
  Project \(\eta+\zeta=\xi'\) perpendicular to \(\eta\)
  and use that the two large spatial vectors point nearly
  oppositely. The contractions in (24) involve just the two
  **input** null covectors. Thus the numerator is bounded
  by \(C N\vartheta\), even with common state derivatives.
  Its first input-frequency derivatives are bounded by \(C\)
  since differentiating the angular contraction costs \(1/\lambda\)
  and a test projection derivative costs \(1/N\) on the
  improved numerator. Use (5) and the velocity difference
  to obtain a quotient bound \(C/\theta\) and derivative
  bound \(C\mu^{2a}/N\), \(\mu=N\). If the two large
  incoming signs agree, the phase has size \(\lambda\).
  Divide the entire term, with a bound \(C\) and derivative
  \(C/N\). For comparable lengths the unmodified argument
  already gives the same bounds. Thus for these blocks
  the angular-region estimate and (32) have no extra
  \(R_*\), and in the analogue of (33) only one \(R_*\)
  is spent. The same single factor suffices when inserting
  the input residuals or closing the triangle as in (26).
  Since \(N\lambda^{-s}\lesssim N^{-\sigma_*}R_*^{-s}\),
  the sum over \(\lambda\) converges.

In all three placements an input residual on the background
has its \(L^2\) bound relative to \(\epsilon_0 J^{-s}\)
by (9), and on a variation relative to \(G_*\) by (40),
with common factor \(C J L^{-\sigma_*}\). Derivatives of the
coefficients and the two commutations use exactly the operations
in Section 9. In particular (42) is used on the closed triangle
in the multiplier, including its shifted version when bounding
the derivative in (31). It is never imposed on the support
of the actual Fourier inputs.

To check summation over \(N\), after the large ratio sum
the bounds for closure, near angles, the correction itself,
coefficient derivatives, input residuals and commutation
respectively are at most \(C G_*^2\) times
\[
 L^{-1/2+2a},\quad L^{1/4-3a/2},\quad
 L^{-3/4+a/2},\quad L^{-1/2+5a/2},\quad
 N L^{-3/2+a/2},\quad L^{-1/2+2a}.
\]
All are strictly summable, and the correction itself carries
\(\epsilon_0\). The quadratic energy is comparable to \(G_*^2\)
by the constant frame and perturbation as before. This proves
(39) by integration and Gronwall, without an \(H^s\) norm of
the variation on the right.

## 12. Consequences of stability, including solutions without selection

Let \(S_t\) now denote the smooth state flow on curl-free data
in a sufficiently small \(H^s\) ball, on a common interval
\([0,T]\). This notation is independent of the energy symbol.
The proof works for arbitrary smooth square-integrable states
of this type with all higher Sobolev norms finite. Compact support
was only used for the first compactness argument. The second
component of \(U\) can always be recovered by \(n_\xi\cdot
\widehat\alpha\) from a curl-free spatial state. The identity
for its time derivative still holds.

For smooth endpoints of a segment in this ball, integrate
(39) along the segment of initial states to get
\[
          \|S_t p^1-S_t p^2\|_2\le C_T\|p^1-p^2\|_2 .           \tag{43}
\]
Only classical differentiability along smooth paths is used.
Indeed differences satisfy the completed first-order system
with a zeroth-order term bounded for smooth backgrounds.
The integer energy estimate gives \(O(|\Delta|)\) for differences
at any fixed integer order for parameter step \(\Delta\), using
one more bounded derivative of the backgrounds. Such higher
norms on a compact smooth path are bounded on the common
interval by (35) at order four and smooth propagation above
four. Subtract (38) from the divided difference equation.
The coefficients converge and the Taylor remainder tends to
zero in \(L^2\), using the preceding integer estimates.
The smooth energy estimate gives differentiability and the
linearized flow. This reasoning also works along a \(C^1\)
path in all the integer norms.

Consequently **all** smooth approximations converging in
\(H^s\) of the state converge in \(C_t L^2\) to one limit.
For a convergent sequence of data the tail thresholds in
Section 10 can be chosen uniformly by precompactness in \(H^s\).
The weighted estimate then upgrades the convergence to
\(C_t H^s\). This gives continuous dependence in the ordinary
state norm, by approximating each member of a converging
sequence by smooth data or by using the same tail bounds on
the limits. Potentials with converging original traces converge
in \(C_t H^{s+1}\cap C_t^1 H^s\) by integration and the gradient
identity. This proof requires no common support of the states.

There is also a local version of the following variation formula.
Let \(p^\nu(r)\) be a smooth-in-space path of curl-free states
in the small ball, \(C^1\) in time in all spatial Sobolev norms.
Write \(\mathcal F(p)=F^h(p)\partial_h p\). For \(0\le r\le t\),
\[
 \frac{d}{dr}S_{t-r}(p^\nu(r))
  =D S_{t-r}(p^\nu(r))
          [\,p^\nu_r-\mathcal F(p^\nu)\,].                     \tag{44}
\]
In fact the time derivative of the smooth flow is its variation
in the direction of the generator by time translation, or by
solving the linearized equation. The generator on curl-free
states has curl-free spatial part, as does the residual in (44).
The derivative on the right has \(L^2\) norm bounded by (39)
on this subspace.

For any solution in the continuous endpoint class, its state
satisfies \(p_t=\mathcal F(p)\) in \(C_t H^{s-1}\), using the
product rule at the regularity of Section 4. As long as it
stays inside the small flow ball take \(p^\nu=\eta_\nu*p\).
Then \(p^\nu_r-\mathcal F(p^\nu)\to0\) in \(C_t H^{s-1}\)
by continuity of the nonlinear map and uniform spatial
approximation on compact time intervals. Integrate (44),
use (39), and let \(\nu\to0\). This identifies the solution
with the smooth limit in \(C_t L^2\), hence everywhere as a
continuous state. Taking the original data ball smaller if
needed, (37) keeps that limit strictly inside the flow ball.
A first-exit argument by continuity gives uniqueness on the
common interval of existence. The initial potential fixes
the spatially constant ambiguity. This proves uniqueness in
the stated continuous class without selecting a sequence.

For the local version suppose the residual tends to zero
only on \([0,T]\times B(x_0,R)\). If \(R_1+v T<R\), with
\(v\) larger than the uniform speed bound of (36), the same
comparison holds in \(B(x_0,R_1)\). Here is the localization
of (39) that justifies this assertion. For a smooth variation
with initial spatial part \(\nabla f\), multiply its time
component by a cutoff supported in \(B(x_0,R)\) and equal
to one through radius \(R_1+vT\). Replace the spatial part
by \(\nabla[\chi(f-f_B)]\) with the same cutoff and the
mean on \(B=B(x_0,R)\). Poincaré bounds its full \(L^2\)
norm by a constant times the original \(L^2(B)\) norm.
The variation need not be small. The two linearized smooth
solutions coincide on the smaller evolving region by the
symmetrized energy of the linearization of (36), which has
the same speeds with bounded lower terms for each smooth
background. Thus (39) controls the variation on \(B(x_0,R_1)\)
by the original local norm. Apply this to the integrand of
(44). The constants may depend on the fixed gap between the
radii, and are independent of the smoothing parameter. The
same comparison applies if the path outside \(B\) is just
a curl-free extension with no equation imposed there.

## 13. Localization in state and the all-data quantifier

In fact suppose (1) holds on an open set containing the compact
range of the initial state of an individual datum. We retain the
admissible ball condition. Choose a compact neighborhood of that
range inside the open set and the ball. Estimates for the
small-data theorem are uniform for the translated symbols
\(q_{p_*}(w)=q(p_*+w)\) at initial states \(p_*\), since all
the bounds used above are uniform on this compact neighborhood.
The affine potential with gradient \(p_*\) solves the equation,
and subtracting it gives exactly the equation with translated
symbol. Fix one speed bound \(v\) strictly larger than the
actual speeds throughout the neighborhood.

For a center \(y\) put \(p_*=(G(y),\nabla F(y))\) and use the
dilation \(x=y+R X,\ t=R\tau\), \(R>0\). For the perturbation
potential take traces
\[
 \chi_0(X)\frac{F(y+R X)-F(y)-R\nabla F(y)\cdot X}{R},\qquad
 \chi_0(X)(G(y+R X)-G(y)),                                     \tag{45}
\]
where \(\chi_0\) is one on \(|X|\le4\) and supported on
\(|X|\le5\). Their \(H^{s+1}\times H^s\) norm is bounded by
\(C R^{s-1}\|p(0)\|_{\dot H^s}\), independently of \(y\).
For a proof set \(w(X)=p(0,y+RX)\). Its homogeneous norm
is \(R^{s-1}\|p(0)\|_{\dot H^s}\). On frequencies above one
use the inhomogeneous \(H^s\) bound and point evaluation.
For the low part subtract its value at zero and use
\[
 \int_{|\xi|\le2}|\xi||\widehat w(\xi)|\,d\xi
       \lesssim\|w\|_{\dot H^s}
\]
by Cauchy since \(s<2\). This bounds the low difference on
the fixed ball and its derivatives of every fixed positive
order. It proves the localized bound for \(w-w(0)\).
For the first trace before cutoff the same differences give
its spatial gradient, and its value at zero is zero. On
a slightly larger ball the gradient bound and integration
from the center give the localized potential bound. We first
obtain local \(H^1\) from \(L^2\) of the potential
and gradient, then local \(H^2\) by one more derivative.
The product rule with nested cutoffs now puts the cutoff
gradient in \(H^s\), since \(s<2\). This proves (45).
It is important here to subtract the whole affine trace.

Choose one \(R\) small enough for strict smallness and a common
scaled time \(T_0>0\) with \(vT_0<1/2\). Undo the dilation by
multiplying the evolved perturbation potential by \(R\) and
adding
\(F(y)+\nabla F(y)\cdot(x-y)+G(y)t\).
The gradient is \(p_*+w\) in scaled variables and the Hessian
has the common factor \(R^{-1}\). This preserves the original
equation and its time slices. For the exact original smoothings
in (45) use \(F_\nu,G_\nu\) in the two uncut data terms, keeping
the same fixed subtracted affine function. They converge in
the scaled norms for fixed \(R,y\). They give the **original**
smoothed data on the inner ball after undoing the affine
subtraction.

Use a finite cover by balls of radius \(R\) of a fixed
enlargement of the compact data support, with an exterior
zero patch where the original smoothings vanish initially
on a neighborhood of radius at least \(R\). For example
cover the closed \(3R\)-neighborhood of the support and use
the exterior of the \(2R\)-neighborhood, taking the convolution
radius below \(R/4\). At every point of overlap a backward
Euclidean cone of slope \(v\) on the interval \(0\le t\le
R T_0\) has base inside each region of original data agreement.
Smooth comparison for (36) gives equality there, by the same
energy as in Section 10 applied to differences. The potential
values agree as well by the initial values and time integration.
Thus the local smooth solutions glue to full-space smooth
solutions for the exact original mollifications. Their convergence
in the continuous endpoint norms follows by Section 12 on
each fixed patch and a smooth partition of unity, using an
interior margin for each patch. The exterior patch contributes
zero. This also gives continuous dependence for nearby data
with a fixed encompassing support. The state stays admissible.
No changes to the prescribed mollifier are required.

To check uniqueness for an unselected solution on a patch,
subtract the same spacetime affine potential, dilate, and
extend at each time by cutting off its potential and time
component as in (45). The resulting spatial state is the
gradient of the cutoff potential. This path is small in
\(C_\tau H^s\) for a short interval by its initial bound
and continuity, and \(C_\tau^1 H^{s-1}\) in the state.
After spatial smoothing its residual tends to zero on the ball
of radius 3, by the equation in the ball of radius 4.
Apply the local version of (44) with \(R_1=1\) in scaled
variables. This proves local equality. For a global comparison
one can use all centers, with smallness time uniform at a fixed
initial time since (45) is uniform and the cutoff difference
of the paths from their initial values is bounded by a constant
depending on the fixed scale times the global continuous norm
difference. This includes the exterior. Restarting at any last
time of agreement proves uniqueness as long as the constructed
solution stays in the open null region, which it does on the
chosen interval. At restart one may decrease the radius and
time. The same local argument works with data on overlapping
balls because it only uses (44) on a strictly smaller ball.

Consequently for **all** compactly supported admissible data
at the ordinary orders the criterion is (1) throughout
\(B_\rho(0)\). Sufficiency follows by the preceding construction.
Necessity uses the all-data localization in Sections 6 and 8
of [the obstruction note](02-obstruction.md), with Section 9
there for the unselected class. The all-data time is local
and can depend on the datum and the distance to the boundary.

## 14. Recount below the proposed endpoint

The powers are strict. The following is a range given by this
argument, with no sharpness assertion. Replace the state order by
\(s=1+\sigma\), \(8/11<\sigma\le3/4\). Thus the potential order
is \(2+\sigma\). Choose \(a,b_*\) anew, in that order, so that
\[
 \frac{2(1-\sigma)}3<a<
 \min\left(\frac{\sigma}4,\frac{2(2\sigma-1)}5,3\sigma-2\right),
 \qquad
 \frac1{2\sigma-a/2}< b_* <\frac1{2-\sigma+a/2}.                 \tag{46}
\]
All three comparisons with the lower bound on \(a\) reduce to
\(11\sigma>8\). The last upper bound on \(a\) is what makes
the interval for \(b_*\) nonempty. These choices give
\(b_*(1+a)<1\) and \(b_*>1/2\).

Here are the substitutions in the proof, including estimates
which are not direct consequences of smallness at \(s=7/4\).

* In (7), \(D^{-3/4}\) becomes \(D^{-\sigma}\), derivative
  cost \(D^{1-\sigma}\). Positive moments of order \(k\) cost
  \(D^{k-\sigma}\). The time derivative spaces become
  \(H^\sigma,H^{\sigma-1}\), with the same multiplication
  bounds. Keep the envelope decay \(1/4\) fixed. Summing
  \(K f_K/m_K\) at \(K\gtrsim D\) still gains geometric decay
  \((D/K)^{\sigma-1/4}\). The first residual of (9) costs
  \(D^{1-2\sigma}\), the second \(J L^{-\sigma}\) relative
  to the input bound. The Taylor error in (11) uses
  \(N L^{-2\sigma}\).
* The exponent in (17) is \(k-\sigma+(1+j')a\), and in (18)
  it is \(k-\sigma+(1/2+j')a\). The third derivatives sum by
  \(4a<\sigma\). The smoothing error after multiplying by the
  band derivative costs \(D^{1-\sigma-2a}\). The other
  diagonal errors are bounded by powers with exponents at most
  \(\max(1-\sigma-3a/2,1-2\sigma+5a/2)<0\). In (21) use
  \(L^{1-\sigma+(1+j')a}\) and \(L^{2-\sigma+a/2}\) for
  the positive orders in the table. The latter divided by
  \(N\) is bounded by (46), and
  \(N^{-1} L^{2-2\sigma+2a}\le N^{-1}L^{2-\sigma+a/2}\)
  since \(3a/2<\sigma\). The errors in (23) from
  conversion and (22) use \(L^{1-2\sigma+2a}\).
* In (27) use \(R_*^{-2s+1/2}\), sufficient even with cost
  \(R_*^2\). For (26),(29),(34) the resulting powers after
  summation in units of the band square are bounded by
  \[
     L^{1-2\sigma+2a},\quad L^{1-\sigma-3a/2},\quad
     L^{1-2\sigma+5a/2},\quad N L^{-2\sigma+a/2},\quad
     L^{1-2\sigma+2a}.
  \]
  They all decay strictly. The size of (30) uses
  \(L^{-\sigma+a/2}\). This proves (35) and Section 10
  at these orders.

There is one further issue for (39). Requiring \(b_*<\sigma\)
as in Section 11 can conflict with (46) near \(8/11\). In
fact at the limiting values \(a=2/11,\ b_*=11/15\) one has
\(11/15>8/11\). Thus a direct substitution in (40) fails.
Use instead the cutoff
\(M_*=2^{\lfloor(\log_2 N)/2\rfloor}\) **only on the variation**
in \(T_Z\), retaining \(L\) on \(h\) and the background
operators. The last line of (40) now costs
\[
                 C(N L^{-2\sigma}+M_* N^{-\sigma})G_* .
\]
Indeed the two omitted low-variation terms cost
\(C(N^{-s}M_*^2+M_* N^{-\sigma})G_*\) by the same projected
product proof. The bound for \(T_Z\) is unchanged since
that proof used only \(L^2\) of the variation. For
\(M_*\lesssim J<L\), the first line of (40) can be replaced
by \(C L^{1-\sigma} G_*\). To check it, inputs through \(C J\)
in the commutator use the first moment of the cutoff background.
For larger inputs sum \(C J K^{-\sigma}G_*\). The other
terms have bounds \(C(J L^{-\sigma}+J^{1-\sigma})G_*\)
by the two projected products with \(k=1\) and output \(J\).
All these errors are at most \(C N L^{-\sigma}G_*\).

The only additional blocks in Section 11 have a small variation
at \(M_*\lesssim\mu<L\). Keep the factor \((\mu/N)^\sigma\)
left over in (41) after paying \(N/\mu\). For instance in
the coefficient error and the principal input residual, the
sum of \(\mu^{-\sigma+a/2}(\mu/N)^\sigma\) through \(L\)
is at most \(C N^{-\sigma}L^{a/2}\le C L^{-\sigma+a/2}\).
For commutation use the same sum with \(2a\) replacing
\(a/2\), and for closure the bound
\(C(1+\log L)N^{-\sigma}\lesssim L^{-\sigma}\) since
\(b_*<1\). The near-angle sum is bounded by
\(C M_*^{1-\sigma-3a/2}\), strictly decaying. These give
summability in \(N\) and prove (39) also in this range.
Sections 12–13 use \(1<s<2\), the multiplication estimates
above and the stability bound, so they carry over.

In particular the gradient criterion, stability and uniqueness
derived here hold for
\[
                 \boxed{30/11<r\le11/4,\qquad s=r-1}
\]
with the data and solution orders changed together. On the
negative side the very same defective data at \(11/4,7/4\)
belong to all these spaces. Collapse for their exact smoothings
prevents any selection. For the continuous unselected class the
state is above \(3/2\), so the comparison at that order in
Section 9 of the obstruction note still applies. On the interiors
of Section 14 there it forces (51) of that note for \(\phi_{ss}\),
contradicting local square integrability. This last inference
uses the stronger comparison,
since a lower bound just at \(11/4\) need not contradict a
weaker spatial norm.

## 15. Self-checks and first open implication

**Mixed coefficients at a nonzero angle.** Take the symbol from
Section 15 of the obstruction note. At \(p=0\) take the high
branch \(+\) with \(n=(1,0)\), \(|y|=1\), and the low branch
\(+\) with \(u=(\cos\theta,\sin\theta)\). Then
\[
 \begin{split}
 dq[k_+(u)](k_+(n),k_+(n))&=2\,n\cdot Ju=2\sin\theta,\\
 \Omega_{++}/|\eta|&=1-\cos\theta .
 \end{split}
\]
There is a more discriminating check on (13)–(16). Use identical
radial weights on the two modes and denote their value and radial
derivative at one by \(d,d'\). Substitute the unit low derivative
array from (15). Here \(S=d I/2\) at the state zero,
\(M e_+=(-2\sin\theta,0)^t\) and
\(\partial_x\cdot\partial_\xi A=0\) because \(u\cdot Ju=0\).
The projected time derivative of the frame contributes
\(-d\sin\theta\), the two \(M\) terms contribute
\(-2d\sin\theta\), and the bracket contributes
\((d'+d)\cos\theta\sin\theta\) since
\(A_{\xi_h}e_+=n_h e_+\). Hence
\[
          B_{++}=\big((d'+d)\cos\theta-3d\big)\sin\theta .       \tag{47}
\]
Even the complete diagonal can have just one angular zero, for
example for \(d=1,d'=0\). The exceptional jet \(d'=2d\) at this
radius would mask the problem. The example also checks the
comparison of the two high arguments in (28), since for the
same sign \(Q(\zeta)=2 n_\zeta\cdot J n_\eta\) at zero, so
the angular difference really is controlled by the separation
of the two large directions.

**Checks on the narrow margins.** At the ordinary endpoint the
near-angle exponent is \(-1/200\), the jet-derivative error
(20) has exponent \(-3/40\), and the two potentially largest
powers of \(N\) from (21) and (34) are
\[
   -1+(18/25)(5/4+17/200)=-97/2500,\qquad
    1-(18/25)(3/2-17/200)=-47/2500 .
\]
These are checks on the count, independent of any time
oscillation assumed of the unknowns. At the operator step a
local majorant has to be taken on the entire range of shifted
directions in each row and column. At the trilinear step a
frequency triangle must be closed in the multiplier before
differentiating it in a large input. In particular the factor
\(\mu/N\) in (6) would have no justification for independently
varied high covectors. The estimates (18),(26),(31) and the
test-argument replacement following (33) address different
occurrences of these two issues.

**Limit of the original powers.** The first lower order left open by this proof
is \(r=30/11\). At that order the implication from (1) to
ordinary continuous solvability is unresolved here. At
\(\sigma=8/11\) the bound (19) requires \(a>2/11\) for the
absolute dyadic sum, while uniform summation of three derivatives
in (17) requires \(a<2/11\). Even allowing equality in both
would leave the two powers controlling \(b_*\) equal at
\(b_*=11/15\). Divergence of these upper sums is no counterexample.
A useful next calculation is to test the sum of the near-angle
operators in (19) on one high band with many low bands, retaining
their Fourier supports and the actual time evolution. At equality
an \(\ell^2\) bound on the low amplitudes alone does not bound
their absolute sum. Formula (47) rules out an automatic second
angular zero as a general solution to that problem.

The claims in this note concern the homogeneous reduced gradient
equation. No corresponding decrease in the order of the scalar
comparison is inferred. The [source comparison](sources.md) is
separate from the energy derivation. Neither a numerical check nor
an existing theorem on a special metric certifies the general
estimates above.

### Further test of the first failed sum

One can decide the fixed-time part of that next calculation.
At \(s=19/11,\ a=2/11,\ b_*=11/15\), the sum of the **frozen
linear-in-background near-angle diagonal terms** in (19)
has no uniform instantaneous \(L^2\) operator bound by the
\(H^s\) norm of the background. Here is a construction for
the mixed example. It is a test of a specific step, with
the frame frozen at zero and the original jet. It does not
linearize the whole solution estimate (35).

Use the \(+\) test mode, \(d=1\) on a neighborhood of
\(|y|=1\), as allowed for an unweighted square partition with
a plateau. For the radial low cutoff choose \(\chi=0\)
from \(3/2\) onward, so \(P_D\) is one on
\(0.8D\le|\eta|\le0.9D\) and the other bands vanish there.
Write \(L\) as in Section 3. In this test \(J\) counts bands.
Take \(J\) dyadics \(D\) fourfold
apart between \(N^{1/2}\) and \(L/4\), with \(J\to\infty\).
In that radial subannulus choose smooth bumps \(0\le f_D\le1\)
supported at polar angles
\(\delta_D/8\le\theta\le\delta_D/4\), one on the middle
third in each variable. On the positive packets put
\[
 \widehat U(\eta)=-\mathrm i\, A_D e_+ f_D(\eta),
       \qquad A_D=J^{-1/2}D^{-s-1}\delta_D^{-1/2}.
\]
At \(-\eta\) put \(-\mathrm i A_D e_- f_D(\eta)\), where
\(e_\pm=(\pm1,1)^t\) at zero, and set the rest to zero.
Then \(\widehat U_0\) has conjugate symmetry and the second
component has negative conjugate symmetry. These are compatible
smooth real traces, obtained by dividing the second component
by \(\mathrm i|\eta|\) for the potential. By the area
\(D^2\delta_D\) and disjointness, \(\|U\|_{H^s}\simeq1\).
The traces are Schwartz. If compact traces are desired for
this operator test, cut off the two physical traces on a
sufficiently large ball for each fixed \(N\). Convergence
of the traces in their Sobolev spaces gives convergence of
the finite-band pairings by (7) and smoothness of the cutoffs.

More precisely the operator in question has Weyl symbol the
sum of
\[
 \operatorname{Re}\sum_j\int e^{\mathrm i x\eta}
    \mathrm i|\eta|\,\chi((j n_\eta-n_y)/\delta_D)
    B_{+j}(0,y,n_\eta;d^0,\partial_y d^0)
       \ell_j(0,n_\eta)\widehat U_D(\eta)\,d\eta .               \tag{48}
\]
Take a scalar test of \(L^2\) norm one with nonnegative smooth
Fourier transform supported on the ball of radius \(4L\)
about \(N(1,0)\), bounded below by \(c/L\) through radius
\(2L\). In its Weyl pairing all midpoint directions differ
from \((1,0)\) by \(O(L/N)=o(\delta_L)\), and the radial
weight is constant. Formula (47) holds with the relative
oriented angle since the spatial skew matrix commutes with
rotations. The angular cutoff in (48) is one. On each
positive packet \(B_{++}\le-c\delta_D\), and the negative
packet gives the same sign and magnitude since its derivative
array \((-u)_h k_-(-u)=u_h k_+(u)\) is identical.
Thus the real part in (48) retains both packets. For each
shift through \(L/4\) the two translated test factors have
overlap integral bounded below by a positive constant, by
the smaller concentric ball. There is no cancellation in
the pairing, whose absolute value is at least
\[
 c\sum_D A_D D\delta_D D^2\delta_D
      = c J^{-1/2}\sum_D D^{2-s-3a/2}
      = c\sqrt J .
\]
This fails even with a single high test band. Scaling the
background by a fixed small constant leaves the divergence.
It rules out repairing (19) at these powers by an instantaneous
orthogonality bound for (48). It leaves time cancellation and
possible further corrections open. In particular it is neither
a counterexample at \(30/11\) nor a failure of the strict
\(11/4\) estimates.

### The same diagonal under frozen propagation

The time-integrated test has a different answer. Evolve the
low modes in (48) by the constant state zero equation, and
the scalar high test \(f\) by its \(+\) mode. Let \(R_D(t)\)
denote the Weyl operator for the \(D\) summand in (48).
For \(D\ll N\), high test frequencies comparable to \(N\),
and \(s=1+\sigma\), one has
\[
 \left|\int_0^T\langle R_D(t) f(t),f(t)\rangle\,dt\right|
   \lesssim T^{1/4}D^{1/4-\sigma}
        \big(D^s\|U_D(0)\|_2\big)\|f(0)\|_2^2 .                 \tag{49}
\]
Here one can take an arbitrary bounded smooth radial base jet
on the test annulus. Indeed the low frequency \(\eta\) shifts
a high \(\zeta\) to \(\xi=\zeta+\eta\). The angle \(\theta\)
between \(j n_\eta\) and \(n_{(\xi+\zeta)/2}\) is comparable
to that with \(n_\zeta\), by the perpendicular projection
used in (6). The time phase is
\(\omega_j(\eta)+\omega_+(\zeta)-\omega_+(\xi)\)
of size comparable to \(D\theta^2\). The conjugate part of
the real symbol has the same calculation with reversed low
frequency and branch. The time integral therefore costs at most
\(C\min(T,(D\theta^2)^{-1})\). By (15) and the sector
Cauchy argument of Section 9, the remaining angular sum,
apart from \(D^2\|U_D(0)\|_2\|f(0)\|_2^2\), is at most
\[
     C\sum_{\theta\lesssim1}\theta^{3/2}
              \min(T,(D\theta^2)^{-1})
        \lesssim T^{1/4} D^{-3/4}.
\]
Split the dyadic sum at \((DT)^{-1/2}\) to get the last
bound, also when that scale exceeds one. This proves (49),
which sums even at \(\sigma=8/11\). In particular the
instantaneous example does not by itself obstruct a time
estimate.

The missing transition in this first approach is to a comparable
summable estimate along **variable** characteristics together
with the errors from the transported weight. In the proof above,
differentiating that weight feeds back the lower jets in (20),
and differentiating the time correction requires the input
residual in (34). The constant state calculation sees neither
term. A next test would freeze on short intervals and estimate
the phase error and the commutator in (16) on the same angular
shell before summing in \(D\). No such replacement is needed
for the ordinary endpoint \(r=11/4\).

The [continuation](05-directional-estimates.md) obtains the
needed summable estimate at \(30/11\) by a different route in
Sections 1–7, then uses short intervals to go further. The
[packet calculation](06-packets-and-flux.md) continues its
Sections 12–13. See (60a) and the equality test there for
the updated range and first unresolved implication.
