# Keeping the angular gain in the energy corrections

This is an author derivation and self-check of the energy and
variation estimates in [the fourth note](04-gradient-sufficiency.md).
Parenthesized equation numbers without a letter refer to that
note. I retain its earlier powers and failed fixed-time test.
The new estimates change both the angular window and the number
of terms kept in the operator calculation. They concern the
homogeneous reduced potential equation alone.

**Result and proof paths.** The count with no spacetime
dispersion estimate gives (A) in Sections 1–7. This already
covers the original \(11/4\) endpoint and \(30/11\). Sections
8–11 add a short-time wave estimate and reach \(8/3\) and
slightly below. Section 12 gives the range of this note in (AP),
\(2+\sigma_1<r\le11/4\) with \(\sigma_1\) defined by (AN).
For this last argument use Sections 2–7 with the replacements
(AC) and Section 9 for the two near terms, (AE) for the third
order, and (AM),(AO) for the parameters in (AG). Section 13
checks the next boundary. Its additional estimate (AQ) for a
pair of sectors plays no role in (AP). All conclusions use the
same data and selection conventions as the [overview](../README.md).

The [packet calculation](06-packets-and-flux.md) continues
Section 13. Its (7a) gives a bound uniform in the other
frequency for the energy, and (11a) treats an actual product
under additional scale restrictions. Its Section 13 gives
the combined range and the next strict boundary.

## 1. Question, assumptions and result of the count

Keep the original coordinates in \(2+1\), signature \((-++)\),
\(q^{00}<0\), a smooth symmetric Lorentz symbol near the closed
admissible ball, and the equation
\[
       q^{ab}(p)\phi_{ab}=0,\qquad p=(\phi_t,\nabla\phi).
\]
Suppose \(dq(p)[k](k,k)=0\) on the \(q(p)\) null cone on an
open state neighborhood, initially about zero. Normalize
\(q^{00}=-1\) as in (1). We use \(U=(\phi_t,\mathrm i|D_x|\phi)^t\)
and the two real branches (2). Smooth solutions and variations
through curl-free states are used in all differentiations.

The first target is to retain (35) and (39) at \(r=30/11\),
including the endpoint tails and the estimates for the exact
convolutions of both traces. The first count gives these
estimates for
\[
         8/3<r\le 11/4,\qquad s=r-1=1+\sigma,\quad
                         2/3<\sigma\le3/4 .                     \tag{A}
\]
Here \(r\) measures the potential and \(s\) the state, in full-space
inhomogeneous Sobolev norms. No uniformity as \(\sigma\downarrow
2/3\) is claimed. We use the earlier smooth-to-rough argument
after checking both estimates. This is a proof attempt, with no
claim to independent review.

Write \(b\) for the exponent called \(b_*\) in the fourth
note, independently of the shift vector there.
Take the dyadic scale \(L\simeq N^b\) and the angle
\(\delta_D=D^{-a}\). Choose first \(a\) and then \(b\) so that
\[
 \frac{2(1-\sigma)}{3}<a<
     \min\left(\frac{\sigma}{3},\frac{2(2\sigma-1)}{3}\right),
 \qquad
 \frac1{2\sigma-a/2}<b<
     \min\left(\frac1{1+a},\frac{2}{3-\sigma+a/2}\right).        \tag{B}
\]
The first interval is nonempty precisely when \(\sigma>2/3\)
in the range under consideration. The second needs
\(1+3a/2<2\sigma\) and \(3+3a/2<5\sigma\), both automatic.
In particular \(b>1/2\). For the previously unresolved
\(\sigma=8/11\), one can take \(a=1/5,\ b=3/4\).
Then the two transport powers \(1-\sigma-3a/2\) and
\(1-2\sigma+3a/2\) are \(-3/110\) and \(-17/110\).
The power \(1-b(2\sigma-a/2)\) is \(-7/440\).
The small margin in the last power matters.

The example (48) still excludes the earlier fixed-time estimate
at \(a=2/11,\ \sigma=8/11\). Widening the portion where one
divides by phase, by taking \(a>2/11\), removes that particular
divergence. Substitution of this larger \(a\) into (17),(20),
(21),(31) as previously used **fails**. In particular the
global bound for three frequency derivatives of the weight can
grow, and the second-order operator remainder divided by \(N\)
can grow. We will need neither of those uniform bounds.

## 2. Self-check of the input estimates

Use the positive Fourier majorants of Section 3 of the fourth
note. Spatial moment of order \(k\) means multiplication of the
majorant by \(|r_x|^k\) in coefficient frequency \(r_x\).
Cost refers to its mass, with supremum over the indicated
parameters inside the integral. A local bound in \(y=\xi/N\)
means one majorant for a ball of radius \(cL^{-a}\) about
each fixed center in the symbol annulus, with mass bounded
independently of the center. In an increment at \(D\le L\)
we may use the larger radius \(cD^{-a}\). Constants can depend
on the fixed \(c\). No collection of such bounds over the
whole circle is summed without a separate argument.

For the ordinary state bootstrap \(\|p\|_{H^{1+\sigma}}\le
\epsilon_0\), one band costs \(C\epsilon_0 D^{-\sigma}\)
in Fourier \(L^1\), or \(C\epsilon_0 D^{-\sigma}\theta^{1/2}\)
when confined to a sector of width \(\theta\). The same area
gain holds when the **set** is translated before restricting the
band input. We need a third time derivative on cutoffs. In
addition to the two time bounds of Section 4 there,
\[
                 \|p_{ttt}\|_{H^{\sigma-2}}\lesssim\epsilon_0 .
                                                                    \tag{C}
\]
Indeed differentiate \(p_t=F^h(p)\partial_h p\) twice. In
\(F\partial p_{tt}\), multiplication uses \(1+\sigma>2-\sigma\)
and the algebra multiplier property of \(H^{1+\sigma}\) in
two dimensions, after separating constants. Products of
\(p_t,\partial p\in H^\sigma\) with \(\partial p_t,p_{tt}
\in H^{\sigma-1}\) are bounded in \(H^{\sigma-2}\). By duality
the test in \(H^{2-\sigma}\) multiplies \(H^\sigma\) into
\(H^\sigma\subset H^{1-\sigma}\). Finally \(p_t^2\partial p\)
is in \(L^1\subset H^{\sigma-2}\) by \(H^\sigma\subset L^3\).
The same estimate holds for \(U\) by the fixed Fourier multipliers.
Thus (7) on a band with \(t\le3\) time derivatives gains the
same sector factor with an extra \(D^t\). Products of smooth
functions of \(P^D=P_{\le D}p\) have moment bounds
\(C_k D^{k-\sigma}\) for positive total order \(k\) in space
and time, with up to three time derivatives. This follows by
the product rule as in Section 4, including its parameter
Fourier series. No unrestricted bound on a third time derivative
in \(L^2\) is used.

In (9)–(11) the low residual in Fourier \(L^1\) costs \(D^{1-2\sigma}\),
the band \(J\gtrsim L\) residual relative to its band envelope
costs \(J L^{-\sigma}\), the term \(T\) costs \(N L^{-\sigma}\)
and the Taylor error costs \(1+N L^{-2\sigma}\). For the
weighted norms the geometric decay in the sum over \(K\ge J\)
of \(K f_K/m_K\) is \((J/K)^{\sigma-1/4}\). For high-to-low
interactions in the first bound the sum is
\(\sum_{K\gtrsim D}K^{1-2\sigma}\). This also checks the
commutators with input far higher than the coefficient cutoff.
The weights, envelope, Taylor expansion and full range of
higher norms are those of Sections 3–4 there.

For (39) the energy weight will instead be unity. We check the
projected estimates with a second cutoff in Section 7 below.
All bounds up to that point on the **coefficients** of the
quadratic energy depend only on the background, and apply to
either choice of initial jet \(d^0\) in (12).

## 3. Transport with a smaller angular window

Keep the weight **formula** (16) and the even smoothing in
the annular variable \(y\). Let \(k\) count moments and time
derivatives together, with at most three time derivatives.
For each increment and \(j\) derivatives in \(y\) the bounds
needed are
\[
 \begin{array}{ll}
 \text{global}&C\epsilon_0 D^{k-\sigma+(1+j)a},\\
 \text{on a ball of radius }cD^{-a}
              &C_c\epsilon_0 D^{k-\sigma+(1/2+j)a}.
 \end{array}                                                      \tag{D}
\]
These are (17),(18) with new exponents. The induction to prove
them uses **two** uniformly bounded derivatives of the earlier
weights. In fact \(3a<\sigma\) suffices to sum the global bounds
for \(j\le2\), after division by \(D^k\) for the earlier increments
at frequencies through \(D\). For \(Z_D=(J_D,\partial_y J_D)\)
and \(J_D\) the smoothed earlier weight, \(j\) additional
derivatives then cost at most \(C D^k\delta_D^{-j}\) by
differentiating the smoothing kernel. In (16) the multiplier
before inserting the jet has size \(C/\theta\) on an annulus of
angles \(\theta\gtrsim\delta_D\), losing at most \(\theta^{-1}\)
per angular derivative, also after common state derivatives.
The explicit input gives the local \(\theta^{1/2}\) by (7).
This proves (D) by the same finite-order smallness induction,
using (C). For example bound the earlier sums for \(j\le2\)
in these scaled norms by a fixed constant \(C_0\) larger than
twice the initial jet norms plus one. The increments then cost
at most \(C C_0\epsilon_0\) in the scaled sums for \(j\le2\).
Choose \(\epsilon_0\) small enough for the finitely many orders
being used. Higher \(j\)'s in (D) follow without a uniform
bound for their sums.

Two refinements will be used.

* Write \(E_y=y\cdot\partial_y\). Applying \(E_y\) once to
  \(w_D\) costs the \(j=0\) bounds of (D). The ratio and angular
  cutoff in (16) are independent of the radius of \(y\).
  By (13)–(15) the coefficient of \(d\) has degree zero
  and the coefficient of \(\partial_y d_i\) has degree one.
  Applying \(E_y\) to the smoothed jet itself needs only the
  two uniform derivatives above. More explicitly, for total
  order \(k\) these two earlier derivatives cost at most
  \(C D^k\). Thus the same shell sum gives the radial bound.
  There is no commutation of radial differentiation with a
  scale-dependent angular smoothing in this argument.
* On any ball of radius \(c\delta_D\) the first spatial moment
  or time derivative of \(Z_D\) costs \(C D^{1-\sigma+3a/2}\).
  For \(E_y J_D\) the bound is \(C D^{1-\sigma+a/2}\).
  To see the second statement, pass \(y\) through convolution
  by writing \(y=(y-z)+z\) on the smoothing integral.
  The first term uses \(E_{y-z}\) on each earlier increment,
  while the second gains \(|z|\lesssim D^{-a}\) against the
  first ordinary derivative. Earlier increments at \(K<D\)
  are controlled throughout this slightly enlarged ball by
  the local bounds at \(K\). For the summed weight \(d\)
  itself, the **global** positive-order bounds at \(k=1\)
  are \(C L^{1-\sigma+a}\) for \(d,E_y d\), and
  \(C L^{1-\sigma+2a}\) for \(\partial_y d\).
  The **local** one for \(\partial_y d\) is
  \(C L^{1-\sigma+3a/2}\).

### Replacing the jet in (14)

Work on a ball of radius \(cL^{-a}\). Dropping increments at
\(K\ge D\) in the jet now costs
\(\sum_{K\ge D} C K^{-\sigma+3a/2}\lesssim D^{-\sigma+3a/2}\),
since the ball fits the window of each \(K\le L\).
Smoothing the earlier jet costs at most
\[
   C D^{-2a}\left(1+\sum_{K<D} K^{-\sigma+7a/2}\right) .         \tag{E}
\]
Here one uses the local third derivative, on a ball enlarged
by \(C\delta_D\), and the vanishing first moment of the
smoothing kernel. After multiplication by \(D^{1-\sigma}\)
the powers to check are \(1-\sigma-2a\) and
\(1-2\sigma+3a/2\). Both are strictly negative by (B), so a
logarithm at equality **inside** the sum in (E) is harmless.
The use of a global third derivative in this step would require
an unnecessary stronger restriction.

### Differentiating the correction

The principal cancellation is as in (14)–(16). Its sign can
be checked directly. On the input plane the frozen transport
\(\partial_t-v_i\cdot\partial_x\) gives
\(\mathrm i(\omega_j-v_i\cdot\eta)\) after application of the
row \(\ell_j\). The minus sign in (16) therefore subtracts
the nonparallel part of \(\mathcal B_i\). The part left near
coincidence costs \(D^{1-\sigma-3a/2}\). Substitution for
\(P_t\) costs \(L^{1-2\sigma}\) and using \(P^D\) in the
array contraction costs \(D^{1-2\sigma}\). As before,
replacement of velocity, the low residual from (9), and a
derivative on the smooth state factors each cost at most
\(C D^{1-2\sigma+a}\) using global bounds.

For a derivative falling on \(Z_D\) the direction of the jet
matters. In (14) only \(\partial_y d_i\) occurs among frequency
derivatives of the weights. With the test array \(u_h k_j\),
its coefficient is exactly
\[
              d_p\omega_i(p,y)[k_j(p,u)]\,u .                   \tag{F}
\]
By (3) the scalar factor is \(O(\theta)\). The component of
\(u\) tangent to the circle at \(y\) is also \(O(\theta)\)
at either signed coincidence. Thus in (16) the multipliers
for the undifferentiated and radial parts of the jet cost
\(C/\theta\), and that for the tangential derivative costs
\(C\). This follows also after state differentiation. Combining
the local estimates on \(Z_D\) above with the explicit input
on the corresponding shells gives at most
\[
 C\left(
     D^{1-\sigma+a/2}D^{-\sigma+a/2}
      + D^{1-\sigma+3a/2}D^{-\sigma}
   \right).                                                       \tag{G}
\]
For the second term \(\sum_{\theta\gtrsim\delta_D}
\theta^{1/2}\) is bounded. This replaces (20). Merely using a
local estimate for the full differentiated jet would give
\(D^{1-2\sigma+2a}\), which still fails for some of (A).

For the low commutation use the full angular support **after**
the shift. With \(u_0\) the coefficient frequency of
\(A(P^D,\eta)\), express the difference of multipliers by
the integral of \(u_0\cdot\partial_\eta\) along
\(\eta+\tau u_0,\ 0\le\tau\le1\). At that shifted argument
use the enlarged annular cutoff from Section 6 of the fourth
note. Its product with the multiplier has derivative bounded
by \(C D^{-1}\theta^{-2}\) on each shell. For fixed
\(u_0,\tau\), the eligible unshifted \(\eta\)'s have area
at most \(C D^2\theta\), uniformly on the chosen ball in \(y\).
Translation preserves area even if \(|u_0|\) is comparable to
\(D\). Take Cauchy on that set first. The first moment of
the coefficient of \(A/D\) then costs \(C D^{1-\sigma}\).
The resulting bound is
\[
       C D^{1-2\sigma}
              \sum_{\theta\gtrsim\delta_D}\theta^{-3/2}
            \lesssim D^{1-2\sigma+3a/2}.                         \tag{H}
\]
For the majorant assertion, expand the coefficients in the common
state variables before the \(\eta\) integral, retaining the shell
restriction for the shifted argument. Convolve their positive
majorants with the absolute input measure restricted as above,
integrating in \(u_0,\tau\). This gives one majorant for the
whole direction ball. No sector localization of the unknown
coefficient frequency itself is required.

Together (E)–(H) and (B) give a bounded local majorant for
the diagonal of (13) after projection. Unrestricted higher
spatial moments still cost \(C_k L^{k+C}\) with fixed \(C\),
directly from the uncombined formulas. The Schur argument of
Section 7 of the fourth note therefore applies since
\(L^{1+a}/N\) tends to zero by a power. In particular (48)
does not contradict the estimate here, even at \(s=19/11\).

## 4. The second operator correction

The crude second-order bound in the fourth note would require
\(L^{2-\sigma+a/2}\lesssim N\). For the choice \(a=1/5\),
\(b=3/4\) at \(\sigma=8/11\) the power of \(N\) on dividing
by \(N\) is **positive**, \(13/440\). Keeping the first
correction alone would therefore leave a gap in this proof.

We use the real parity of the symbol before taking absolute
values. Let \(H_0\) be any Hermitian energy symbol on the
\(N\) annulus. Temporarily use \(\mathcal T_j H_0\) for the
order \(j\) terms in the Weyl symbol of
\[
 H_0^w(\mathrm i A(x,D_x)+M(x,D_x))+
                   (\mathrm i A(x,D_x)+M(x,D_x))^* H_0^w .
\]
Here \(A=A(P,\xi)\), \(M\) is from (10) and both generators
use left quantization. Precisely, at coefficient frequencies
\(r_1,r_2\) form
\[
 \widehat H_0(r_1,\xi+t r_2/2)\,
       \widehat G(r_2,\xi-t(r_1+r_2)/2) .                       \tag{I}
\]
Take the Taylor coefficient at \(t=0\) of degree \(j\) for
\(G=\mathrm i A\) and degree \(j-1\) for \(G=M\) (omit a
negative degree). Convolve the frequencies and add the Weyl
adjoint, that is, the pointwise adjoint after Fourier inversion.
The first two terms give
\[
   \mathcal T_0 H_0=\mathrm i(H_0 A-A^t H_0),\qquad
           (H_0)_t+\mathcal T_1 H_0=B(H_0).
\]
The \(t\) subscript here denotes actual time. For instance
the \(r_2\) shift in \(H_0\) gives \((H_0)_\xi A_x/2\)
and the two shifts of \(A\) give
\(-((H_0)_x A_\xi+H_0 A_{x\xi})/2\), before the adjoint.
This recovers the sign and left-to-Weyl term of (13).

Keep \(S\) from (12) and \(S_1\) from (22). Put
\[
 B_2=(S_1)_t+\mathcal T_1 S_1+\mathcal T_2 S,\qquad
 e_i^t S_2 e_j=
 \begin{cases}
   \mathrm i\, e_i^t B_2 e_j/(\omega_j-\omega_i),&i\ne j,\\
   0,&i=j .
 \end{cases}                                                     \tag{J}
\]
In (I) each power of coefficient frequency becomes
\(\partial_x/\mathrm i\) on inversion. The symbols \(S,A,M\)
are real, and \(S_1\) is purely imaginary skew-symmetric.
Hence \(\mathcal T_2 S,\mathcal T_1 S_1,(S_1)_t\) are all
purely imaginary Hermitian matrices, which are skew under
transpose. In particular \(e_i^t B_2 e_i=0\) for the real
columns (2). The symbol \(S_2\) is real symmetric, and
\[
                 \mathcal T_0 S_2=-B_2 .
\]
This uses the gap between the branches. It never divides by
one branch speed. There is no new diagonal equation at this
order.

### Bounds on every remainder

We give a counting rule for (I),(J) to control all the shifts.
Write \(A=N A_0(P,y)\), \(M\) as a smooth order-zero factor
times one spatial derivative of \(P\), and a gap inverse as
\(N^{-1}\) times a smooth function of \(P,y\).
The frames and all these smooth functions, including their
\(y\) derivatives, have bounded common majorants and positive
moments or time derivatives of total order \(h\) costing
\(C L^{h-\sigma}\). The factor from \(S\) carries the only
rapid dependence on direction. By (D) and the product rule
its local bounds are
\[
 \begin{array}{ll}
  h=0,\ j\le2 & C,\\
  h=0,\ j=3 & C(1+\sum_{D\le L}D^{7a/2-\sigma})
                                   \lesssim L^{a/2},\\
  h>0 & C L^{h-\sigma+(j+1/2)a}.
 \end{array}                                                     \tag{K}
\]
Here \(j\) counts \(y\) derivatives. For the middle bound use
\(3a<\sigma\) including at \(7a/2=\sigma\). Without \(y\)
derivatives the difference of \(S\) from its constant frame
initial symbol is \(O(\epsilon_0)\) globally.

In \(S_d\) for \(d=0,1,2\), writing \(S_0=S\), each term is
\(N^{-d}\) times a product with exactly one factor coming
from \(S\) and total spatial or time order \(d\). Moreover,
each \(y\) derivative on \(S\) requires a spatial derivative
on some **other** factor. This follows by induction directly
from (I). A shift in the left symbol brings a frequency of the
right symbol, and the right generator contains no \(S\).
A time derivative or multiplication by a frame or inverse gap
preserves the rule. Derivatives on products distribute by
Leibniz. In an integral Taylor remainder one may still count
powers of \(|r_1|,|r_2|\) as moments of the corresponding
factors, distributing the moment of a convolution by the
triangle inequality. This does not require identifying a
shifted product with a pointwise product.

Consequently, for total order \(d=1,2,3\), the product
excluding its explicit power of \(N\) has a local majorant
of mass \(O(L^{d-\sigma+a/2})\). If \(S\) has no positive
spacetime order, use its first two rows in (K) and at least
one other differentiated factor. If \(S\) carries all the
spacetime order then \(j=0\). Otherwise there is another gain
\(L^{-\sigma}\) and \(j\le2\), which pays for \(L^{ja}\).
All bounds for \(d>0\) carry a small factor \(\epsilon_0\).
These rules apply to (J) even if the actual time derivative
in (13) is retained until the end. At most three time
derivatives enter, covered by (C).

Against \(\mathrm i A\) keep Taylor degrees through \(2-d\)
for \(S_d\), and against \(M\) through \(1-d\). With
\(d=2\) the whole \(M\) product is an error. Every first
omitted term, and \((S_2)_t\), has total order three with
factor \(N^{-2}\). Thus its operator bound is
\[
                   C N^{-2}L^{3-\sigma+a/2}.                    \tag{L}
\]
In applying Schur, the restriction on the sum of absolute
coefficient frequencies to \(c N L^{-a}\) puts all the
Taylor segments on the local direction ball in (K) centered
at the fixed external frequency divided by \(N\). Outside
this restriction one gains arbitrarily many fixed powers of
\(L^{1+a}/N\) from unrestricted moments. Band cutoffs can
be inserted with nested annular margins as in the fourth note.
This proves (L) for the full remainders. By (B) it decays.

Finally, \(S_1,S_2\) have operator norms bounded by
\(C\epsilon_0 N^{-d}L^{d-\sigma+a/2}\), \(d=1,2\). The
quadratic energy with \(S+S_1+S_2\) is still positive in
the weighted sum by perturbation of the constant frame.
In the pairing with \(T\), or \(T_Z\), the cost of dropping
\(S_d\) for \(d=1,2\) relative to the band squares is at
most \(C N^{1-d} L^{d-2\sigma+a/2}\), summably small.
Conversion of \(S^w\) to left quantization uses a single
mixed moment, locally bounded by \(C L^{1-\sigma+3a/2}\),
with factor \(N^{-1}\). Its product with \(N L^{-\sigma}\)
is \(O(L^{1-2\sigma+3a/2})\). This proves the quadratic part
of (23) with the new \(Q_N\). In the variation estimate
the errors that only cost a bounded operator are summed
against \(\|\tau_N Z\|_2^2\), as in Section 11 there.

## 5. Two bounds for shifted trilinear integrals

We give details of the angular gains because the directions of
the three actual Fourier inputs generally do not form a closed
triangle. Use the notation of (24)–(31). Thus \(\xi\) is the
actual test argument, \(\xi'=\eta+\zeta\) the closed test
argument in the multiplier, and \(r_x=\xi-\xi'\). The two
large bands have size comparable to \(\lambda\), the least
band has size \(\mu\), and \(R_*=\max(1,\lambda/N)\).
As before, either \(\mu\ll N,\lambda\simeq N\) with small
\(\eta\), or both inputs have size \(\lambda\gtrsim N\) with
\(\mu=N\) and test at \(N\). Fixed overlaps are allowed.
Call the product of the three input \(L^2\) norms times
\(\mu\) the unrestricted block size. This is the bound from
one Fourier \(L^1\) norm and two \(L^2\) norms when the
multiplier has global majorant of mass one.

### Local majorant with no angular support condition

For small \(\eta\) fix \(\eta\) and apply Schur in the other
two variables using \(\xi=\eta+\zeta+r_x\). A symbol with
a local majorant of mass \(M_0\) has bound \(C M_0\) times
the unrestricted block size provided its direction arguments
are fixed up to \(O(L^{-a})\) in **each** such row and column
when \(|r_x|\le c N L^{-a}\). In particular this holds for
a weight at \(\xi,\xi',\zeta\) divided by \(N\) or any fixed
convex interpolation of them. For example, in a row at fixed
\(\xi,\eta\), the point \((\zeta+t\eta)/N\) is within
\(cL^{-a}\) of \((\xi-(1-t)\eta)/N\), and in a column at
fixed \(\zeta,\eta\) it is fixed. Integrate an interpolation
parameter **outside** this bound. Finally integrate the fixed
low input in \(L^1\). If the test is smallest fix \(\xi\)
instead. The weight in the unexchanged term is at \(\xi/N\)
or \(\xi'/N\) or along their segment. In both rows and columns
it stays within \(cL^{-a}\) of \(\xi/N\). Then use the
\(L^1\) norm of the test. In both applications unrestricted
moments dispose of larger \(|r_x|\) at arbitrary polynomial
gain in \(N\). The ratios in \(\lambda/N\) below are retained
in those moment bounds.

### Global majorant with angular support after a shift

For fixed coefficient frequencies the three input arguments
satisfy a translated triangle relation. One of the arguments
of the multiplier may additionally be translated by any fixed
vector along the commutator segment in Section 9 there.
If the multiplier has global majorant of mass \(M_0\)
and its **translated** arguments lie in the appropriate bands
with \(\vartheta\lesssim\theta\), its bound is at most
\(C M_0\theta^{1/2}\) times the unrestricted block size.

Indeed for small \(\eta\), hold the high input \(\zeta\) fixed.
The translated small argument must lie in a sector about the
translated high direction with area at most \(C\mu^2\theta\).
For small test, fix one high input. The closed test argument
of the translated multiplier is the actual test plus a fixed
vector, and lies in a sector of that same area about the fixed
translated high direction with the appropriate sign. In either
case apply Cauchy to the integral over two independent variables.
Put the fixed high factor and indicator on one side, obtaining
\(C\mu\theta^{1/2}\) times its \(L^2\) norm, and the other
two factors on the other, with independent arguments of unit
absolute Jacobian. The global majorant can be integrated at
the end. No smallness of the shift relative to \(\mu\theta\)
is used. This argument also permits one residual input with
only an \(L^2\) bound and the band cutoff in the multiplier.
It does not multiply a sector gain by a local-majorant gain.

## 6. The time correction above \(L\)

Here are the checks of the leading contractions. For small
background input the conjugation and exchange producing (25)
must be made while the low factor is the real state. Complex
conjugation of the physical second component of \(U\) alone
would give an incorrect sign. At frequency \(-\eta\) the
conjugated low factor is precisely \(\widehat p(\eta)\)
by the sign reversal in \(\Pi\). The test and differentiated
high variable exchange with equal broad cutoffs. After this
exchange replace \(\xi\) by \(\xi'\) in the multiplier as in
Section 8. In the closure error, one test-argument derivative
costs \(1/N\) against at most \(\lambda\), and one moment of
the differentiated weight costs \(C L^{1-\sigma+3a/2}\)
**locally**. The first bound in Section 5 therefore gives
\[
          C R_* L^{1-\sigma+3a/2}
               \quad\text{times the unrestricted block size}.     \tag{M}
\]
One can first divide the symbol difference by \(|r_x|\)
using its segment representation and take the Fourier moment
of the whole product. The first derivative in weight frequency
is evaluated along exactly the segments treated in Section 5.
This proves (M) also when there is no exchange.

For the closed expression the two high arguments in (28) have
direction difference at most \(C(\mu/N)\vartheta\) when the
high branches agree. Thus the two scalar contractions \(Q\)
cost \(C\vartheta\), their difference costs \(C(\mu/N)\vartheta\),
and the weight difference costs \(C\mu/N\). The resulting
\(C\mu\vartheta\) bound includes the differentiated-low term.
Opposite high branches with small \(\eta\) have phase of
order \(N\) and the numerator may cost \(N\). For the other
blocks the bound \(C\lambda\vartheta\) uses (3). All these
estimates hold with global majorants and common state derivatives.
The near contribution (29) and the size of the correction (30)
therefore still use \(\theta^{1/2}\) from Section 5.

### Differentiation of the coefficient of the quotient

The previous bound from (31) with a uniform \(L^{1-\sigma+2a}\)
would give \(L^{1-2\sigma+5a/2}\) after the angular sum.
It is too large. Except for the weight difference in (28),
the additional cost of one time derivative or one spatial
moment is at most \(C L^{1-\sigma+a}\) globally, by (D)
and the smooth state estimates. This uses differentiation
in the **same** state throughout the numerator and phase,
so the angular zeros persist.

For the weight difference put \(y_t=(\zeta+t\eta)/N\).
The exact difference of \(d_i\)'s is
\[
                 \int_0^1 (\eta/N)\cdot\partial_y d_i(y_t)\,dt.
\]
The segment stays in a fixed annulus whenever either endpoint
contributes in this one-small portion. The component of
\(\eta\) tangential to \(y_t\) has size at most
\(C\mu\vartheta\), by projection perpendicular to \(\zeta\).
In the radial part we use the global bound for \(E_y d_i\)
from Section 3 of this note. In the tangential part the extra
\(\vartheta\), together with the one in \(Q\), pays for both
inverse angles of the phase. Hence the cost of the coefficient
derivative of (30) splits into
\[
 \begin{array}{ll}
 C R_* L^{1-\sigma+a}/\theta
      &\text{globally on shells }\theta\gtrsim\delta_\mu,\\
 C L^{1-\sigma+3a/2}
      &\text{locally for the entire tangential term}.
 \end{array}                                                      \tag{N}
\]
For the second line keep the complementary cutoff undivided
into shells. Its remaining factors after cancellation have
uniform bounds for all necessary state derivatives, and the
first estimate in Section 5 applies. For the first line use
the second estimate in Section 5, summing the shells at cost
\(C\mu^{a/2}\). The same two bounds apply when replacing the
actual generator \(A(P,\xi)\) on the conjugate test by
\(A(P,\xi')\) after moving the principal coefficients to \(x\).
Indeed \((A(P,\xi)-A(P,\xi'))/|r_x|\) has bounded common
state derivatives by homogeneity and Lipschitz continuity,
and the \(|r_x|\) is one moment on the full coefficient.
This treats the second use of frequency closure separately.

### Commuting the generator through the correction

For one frequency derivative on an argument in band \(J\),
the bound on a shell for (30) is \(C R_*^2/(J\theta^2)\).
The derivative is taken **before** evaluation at a translated
argument. For small \(\eta\) and equal high branches use (6).
One \(\zeta\) derivative of the numerator costs \(C\mu/N\)
by differentiating each difference before estimating it.
One \(\eta\) derivative costs \(C\). These estimates require
two bounded global derivatives of the weights, supplied by
\(3a<\sigma\). In the other portion differentiation through
the closed test can replace \(1/\lambda\) by \(1/N\), explaining
one extra \(R_*\). Opposite high branches with small \(\eta\)
have an elliptic denominator. Derivatives of the angular and
band cutoffs obey the same bounds. These are the shell
versions of the derivative count in (31), using no improved
directional bounds on the weights.

For the commutation insert the generator coefficient at frequency
\(u_0\) and integrate the first derivative of the multiplier
along the segment of shifts by \(t u_0\). Retain the shell
indicator at that shifted point, with enlarged band cutoffs.
For each \(t,u_0\) use the second estimate of Section 5.
The factor \(J\) from the input generator cancels \(1/J\).
The first moment of its normalized coefficient costs
\(C L^{1-\sigma}\). The new bound in place of (33) is
\[
               C R_*^2 L^{1-\sigma}\mu^{3a/2}
                    \quad\text{times the unrestricted block size},
                                                                    \tag{O}
\]
because \(\sum_{\theta\gtrsim\delta_\mu}\theta^{-3/2}
\lesssim\mu^{3a/2}\). This includes a shift of the small
argument by more than the width of its angular sector.

### Sum and sign

After the commutation and the test replacement, the input
generators multiply the tensor by
\(\mathrm i(\omega_j+\omega_l-\omega_i)=\mathrm i\Phi\).
Thus the sign in (30) cancels the retained complementary term.
For the smooth energy the unrestricted block size is at most
\[
      C\epsilon_0\mu^{-\sigma}(f_\lambda/m_\lambda)^2
       \lesssim \epsilon_0\mu^{-\sigma}
                   R_*^{-2s+1/2}(f_N/m_N)^2 .
\]
The ratio sum converges even after \(R_*^2\).
For the near term, correction itself, coefficient errors,
closure, input residuals and commutation the resulting bounds
in units of the band envelope square are, respectively,
\[
 \begin{array}{c|c}
 \text{near}&L^{1-\sigma-3a/2}\\
 \text{correction}&\epsilon_0 L^{-\sigma+a/2}\\
 \text{coefficient and two closures}&L^{1-2\sigma+3a/2}\\
 \text{input residuals}&N L^{-2\sigma+a/2}\\
 \text{commutation}&L^{1-2\sigma+3a/2}.
 \end{array}                                                      \tag{P}
\]
For example the global part of (N) uses
\(L^{1-\sigma+a}\sum_{\mu\gtrsim L}\mu^{-\sigma+a/2}\),
and the local part uses
\(L^{1-\sigma+3a/2}\sum_{\mu\gtrsim L}\mu^{-\sigma}\).
The residuals come from (9) with the sector estimate on
the least input even if it is an error. For the comparable
and larger input bands take \(\mu=N\) and sum over
\(\lambda\gtrsim N\) as in (34). Every displayed power decays
by (B). Together with (L) and the low transport bound, this
proves (35) with \(S_2\) included in \(Q_N\). The trilinear
correction is unchanged except for the new powers. As before,
finite sums followed by time integration justify the estimate
on smooth solutions.

## 7. Variation estimate and the passage to actual solutions

For clarity, the variation is \(Z=(\psi_t,\mathrm i|D_x|\psi)^t\)
and \(z=\partial\psi=\Pi(D_x)Z\) for the linearization at
\(\phi\). Put \(G_*=\|Z\|_2\). The quadratic symbols are constructed
using the smooth **background** and unweighted \(d^0\).
There is no differentiation of those symbols with respect
to the data in this calculation.

### The split for (38)

Keep \(h=p-P\), \(P=P_{\le L}p\). Cut the variation at
\(M_*\simeq N^{1/2}\) as in Section 14 of the fourth note.
The high source for pairing with the variation energy is
\[
 T_Z=(dF^\ell_0(P)[h]\partial_\ell z^>
                   +dF^\ell_0(P)[z^>]\partial_\ell h,0)^t,
       \qquad z^>=(1-P_{\le M_*})z .
\]
The reason for two cutoffs is the projected cost of the
undifferentiated low variation times a high derivative of
the background. Using \(L\) for both costs \(L N^{-\sigma}\),
which need not be bounded under (B). With the two cutoffs,
on the \(N\) band one obtains
\[
 \begin{split}
   \|\widetilde P_N T_Z\|_2&\lesssim N L^{-\sigma}G_*,\\
   \|\widetilde P_N\mathcal E_Z\|_2
      &\lesssim(N L^{-2\sigma}+M_* N^{-\sigma})G_* .
 \end{split}                                                      \tag{Q}
\]
Here the other retained terms are \(\mathrm i A(P,D_x)Z\)
and \(M(x,D_x)Z\). In the expansion of \(dF(p)[z]\partial p\)
the two differentiated backgrounds add up to the whole \(p\)
in the Taylor error, which costs a factor \(h\).

One direct check of (Q) is to apply the projected products
from (40). For \(k=1,2\) both \(B h^k\partial z\) and
\(B h^{k-1}z\partial p\) with a smooth coefficient \(B\)
cost \(C N L^{-k\sigma} G_*\). For the first, the derivative
on an input through \(C N\) costs \(C N\), while for
\(K\gg N\) use \(C K^{-s}L^{-(k-1)\sigma}\) on the
coefficient in \(L^2\) and the projected product cost \(C N\).
For the second, take the derivative of the background through
\(C N\) in Fourier \(L^1\) at cost \(C N^{1-\sigma}\),
and for larger \(K\) use the projected product with
\(\partial p_K\) in \(L^2\). Both upper tails sum
\(C N L^{-(k-1)\sigma}G_*\sum_{K\gg N} K^{-\sigma}\).
This argument uses no high-pass gain on \(z\), so the
different cutoff is allowed. The omitted two low-variation
terms cost \((M_*^2 N^{-s}+M_* N^{-\sigma})G_*\) by
placing the low variation or its derivative in Fourier
\(L^1\). This proves (Q).

For the variation input residual at \(J\gtrsim L\) the
bound of (40) is \(C J L^{-\sigma}G_*\). At
\(M_*\lesssim J<L\) use \(C L^{1-\sigma}G_*\).
For the latter, the commutator on inputs through \(C J\)
uses the first moment of \(F(P)\), and on larger inputs
uses \(C J\sum_{K\gg J}K^{-\sigma}\). The two order-one
products with one background factor cost at most
\(C(J L^{-\sigma}+J^{1-\sigma})G_*\) by the same low
and high splits. Both residual bounds are at most
\(C\lambda L^{-\sigma}G_*\). These checks also show why
a weighted estimate for smooth solutions alone would not
establish (39).

### Placements in the energy

If the background is the small input then both high factors
are variations and the exchange (25) is valid. Use the
unrestricted block bound \(C\epsilon_0\mu^{-\sigma} G_*^2\)
and apply (M)–(P) unchanged. A residual on that small
background is estimated relative to \(\epsilon_0\mu^{-s}\)
using (9) with the ordinary state norm.

If the variation is the small input the exchange would change
the background into a test variation. Use the unexchanged
bound \(C N\vartheta\) for equal high branches and \(C N\)
otherwise. The resulting worst additional factor \(N/\mu\)
on the near term, the quotient and its first derivatives is
absorbed as in (41), since
\[
  \mu N^{-s}\,(N/\mu)
       =\mu^{-\sigma}(\mu/N)^\sigma=N^{-\sigma}.
\]
Here the high background supplies \(N^{-s}\) and
\(\mu\) comes from the small Fourier \(L^1\) norm. A single
contraction requires only ordinary derivatives of the weight,
so (N) holds using its global line. Estimate (M) applies
before projection. For the extra range \(M_*\lesssim\mu<L\)
the sums with \(\mu^{a/2}\) or \(\mu^{3a/2}\) cost at most
\(C N^{-\sigma} L^{a/2}\) or \(C N^{-\sigma} L^{3a/2}\)
after inserting the last display. With neither power use
\(N^{-\sigma}(1+\log L)\lesssim L^{-\sigma}\) because
\(b<1\). For the near angles discard \((\mu/N)^\sigma\)
and sum from \(M_*\), giving \(C M_*^{1-\sigma-3a/2}\).
All these errors are strictly summable over \(N\).

Finally when \(\lambda\gg N\) and the test variation is small,
the two large inputs have either opposite incoming branch signs
or the same sign. In the former case the angular distance of
their signed directions is at most \(C(N/\lambda)\vartheta\)
by (42). Since the contraction involves the two **inputs**,
the quotient costs \(C/\theta\), and the differentiated quotient
costs at most \(C/(N\theta^2)\). In the latter case divide by
a phase of size \(\lambda\) for a bound \(C\) with derivative
\(C/N\). Thus (M)–(O) for these blocks spend at most a single
\(R_*\), including the factor from differentiating a large
input. In the commutation the same projected inequality (42)
holds at every shifted multiplier argument with nonzero
derivative, since the triangle is closed in those arguments.
The translated-sector argument is valid at the same time.
Now \(N\lambda^{-s}=N^{-\sigma}R_*^{-s}\) absorbs \(R_*\)
summably. Comparable lengths use the original bounds with
bounded ratio.

So (P) and its two modifications just described apply with
\(G_*^2\) in place of the band envelope square. All terms that
use this **global** square decay by a power of \(N\), including
the errors in (Q). The trilinear correction itself carries
\(\epsilon_0\). Terms bounded merely by a constant operator
are paired with both variation factors in the \(N\) band.
For dropping distant tails one has \(\|Z_t\|_{H^{-1}}\lesssim
G_*\) by (38) and \(H^\sigma\subset L^4\). These facts give
positivity and the integrated differential inequality for
the variation energy, hence
\[
                         \|z(t)\|_2\le C_T\|z(0)\|_2 .          \tag{R}
\]
All constants are independent of the smooth higher norms.

### Consequence for the prescribed traces

For each fixed order in (A) we have thus obtained the two estimates
used in Sections 10–13 of the fourth note. To make explicit what
they give, first take sufficiently small compact traces in
\(H^r\times H^{r-1}\) and the exact prescribed smoothings. The
weighted estimate with \(m=\langle\xi\rangle^s\) keeps the state
strictly in the bootstrap region on a common interval, and the
same estimate at weight \(\langle\xi\rangle^4\) gives smooth
continuation separately for each smoothing. The completion (36)
preserves curl and has its speed bound in the original slicing,
including shift. Inequality (R) integrated on segments of smooth
data gives uniform \(C_tL^2\) convergence of the states. The
slowly increasing weight of Section 10, chosen from the tails
of the fixed state datum, gives uniform \(H^s\) tails, since
convolution has multiplier of modulus at most one. The limit
is in \(C_t H^s\) for the whole family, with no fixed extra
logarithmic assumption.

Integrating the time component from the original smoothed first
trace recovers the potential, with spatial gradient given by the
other two components. This gives \(C_t H^{s+1}\cap C_t^1 H^s\)
convergence and both prescribed traces. Coefficients minus their
constants converge in \(C_tH^s\), a multiplier on \(H^{s-1}\),
so the solved equation holds. The range is strictly admissible
by the embedding \(H^s\subset L^\infty\). Restriction to every
shorter open slab gives the required selection. For an unselected
solution in this continuous class the spatially smoothed state
has residual going to zero in \(C_tH^{s-1}\). Formula (44)
and (R) identify it with the same flow, independently of the
selection property. The same weighted tails for convergent
sequences give continuous dependence.

If the null identity holds on a neighborhood of the compact
initial state range, translation by the affine background and
(45) apply since \(1<s<2\). The perturbation norm tends to
zero at rate \(R^{s-1}\) with the spatial scale \(R\). Thus
the smooth gluing, original convolution argument and local
version of (44) give the all-data assertion of Section 13
there, with local time and continuous dependence for data in a
fixed encompassing support. No global-in-time result follows.

Conversely, the same fixed defective ordinary \(11/4,7/4\)
data of [the obstruction note](02-obstruction.md) are in all
the weaker spaces of (A). The smooth lifespan conclusion for
their exact regularizations is independent of the target
norm. For the unselected continuous class the state order
is above \(3/2\), so Section 9 and the positive-time fold
of Section 14 there apply. Thus for (A) the small-data
criterion is nullity on a neighborhood of zero, and for all
compact admissible data it is nullity throughout the ball.
No loss in the scalar comparison has been inferred or used.

## 8. What fails at \(8/3\), and a short-time replacement

At \(\sigma=2/3\) the power argument (B) as written stops.
The instantaneous estimate (19) requires \(a>2/9\), whereas
\(3a<\sigma\) requires \(a<2/9\). At the common boundary
one would also have \(b=9/11\) in all the splitting conditions.
The fixed-time example (48) applies verbatim with \(s=5/3\)
and \(a=2/9\), since \(2-s-3a/2=0\).
We now change just the treatment of the near terms (19),(29).
The purpose is to permit a slightly **smaller** \(a\) than
\(2(1-\sigma)/3\), with a time gain to compensate the larger
sector. We prove the gain for the actual variable-coefficient
solution and variation on the bootstrap interval.

Let \(J\) be a large dyadic frequency, \(\delta=J^{-a}\).
Use a smooth angular square or sum partition of bounded overlap
into sectors of width comparable to \(\delta\). We also allow
uniform fixed enlargements and a bounded number of neighboring
dyadic annuli. Denote the associated multipliers on a broad
\(J\)-band by \(\pi_\alpha\). Their symbols have bounded size
and first derivatives \(O((J\delta)^{-1})\).
Write \(V_\alpha=\pi_\alpha W_J\), where \(W_J=\Delta_J W_0\)
with \(\Delta_J\) a smooth band cutoff and \(W_0=U\) or \(Z\).
In this section \(W_0\) denotes an unknown, and the Fourier
measure norm of Section 3 of the fourth note will be written
out. On any bootstrap interval \([0,t_*]\) with \(t_*\le1\)
put
\[
 B_J=\begin{cases}
       \epsilon_0 J^{-s},& W_0=U,\\
       \sup_{[0,t_*]}\|Z(t)\|_2,& W_0=Z .
      \end{cases}
\]
The use of an unweighted band bound for \(U\) will be confined
to the least input in each product. This point is important
for persistence of the higher norms.

Choose an interval scale \(T=J^{-\kappa}\) and set
\(R=T\delta\). The parameters in the rest of the proof satisfy
\[
 \kappa\ge\max\left\{\frac{1-\sigma a}{1+\sigma},
                          1-\sigma+\sigma a\right\},\qquad
 0<\nu=\frac{1-\kappa-2a}{4}<a .                                \tag{S}
\]
We claim the square sum bound
\[
 \left(\sum_\alpha\|V_\alpha\|^2_{L^2([0,t_*];L^\infty_x)}
       \right)^{1/2}
          \lesssim J^{3/4+\kappa/4}B_J
          =J^{1-a/2-\nu} B_J.                                  \tag{T}
\]
This improves sector Bernstein by \(J^{-\nu}\) after integration
in time. Uniformity in the positions of the sectors will also
allow taking a supremum over their centers inside the time
integral. All uses below can employ one fixed sector grid and
a bounded number of neighbors.

### The sector equation

Set \(P^J=P_{\le J}p\). At each time
\[
 \|W_J\|_2\lesssim B_J,\qquad
 \|(\partial_t-\mathrm i A(P^J,D_x))W_J\|_2
                         \lesssim J^{1-\sigma}B_J .
\]
For the background this is (9) with the state norm alone,
and for the variation it follows from the first line of
(40) with coefficient cutoff \(J\), by the projected product
proof of (Q). This use of \(P^J\) is independent of the
energy cutoff \(P\) at \(N\). After applying the angular
multipliers, the residuals \(E_\alpha\) satisfy
\[
 \begin{split}
  (\partial_t-\mathrm i A(P^J,D_x))V_\alpha&=E_\alpha,\\
  \left(\sum_\alpha\|E_\alpha\|_2^2\right)^{1/2}
                      &\lesssim J^{1-\sigma}\delta^{-\sigma} B_J .
 \end{split}                                                       \tag{U}
\]
To see this, for a coefficient shift \(r_x\) take the \(\ell^2\)
norm over \(\alpha\) of
\(\pi_\alpha(\eta+r_x)-\pi_\alpha(\eta)\). It is bounded by
\(C\min(1,|r_x|/(J\delta))\) since only a bounded number
can be nonzero at either end. Apply Plancherel and Minkowski.
At dyadic coefficient scale \(K\) the Fourier mass of the
nonconstant coefficient of \(A/J\) is \(O(K^{-\sigma})\)
by Section 4 of the fourth note. Thus the commutator costs
\[
 C J B_J\sum_K K^{-\sigma}\min(1,K/(J\delta))
                  \lesssim J^{1-\sigma}\delta^{-\sigma}B_J .
\]
Using just the first moment and \(\delta^{-1}\) here would
fail with the parameters used below.

### Freezing on moving balls

Work on a subinterval \(I\) of length at most \(T\) starting
at \(t_0\). For a fixed \(\alpha\) with central direction \(n_0\)
and a branch \(i\), start centers \(X_c\) on a grid of mesh \(R\)
at \(t_0\) and evolve
\[
          X_c'=-v_i(p_c,n_0),\qquad p_c(t)=P^J(t,X_c(t)).
\]
The sign is for the convention \(\partial_t=\mathrm i A\).
The grid depends on the branch and sector. Derivatives
\(\|\nabla P^J\|_\infty+\|\partial_t P^J\|_\infty
\lesssim \epsilon_0 J^{1-\sigma}\) imply
\(|p_c'|\lesssim J^{1-\sigma}\) and a uniform bi-Lipschitz
bound for this flow on \(I\), since \(T J^{1-\sigma}\lesssim1\).
Thus balls of a fixed multiple of \(R\) cover space with
uniformly bounded overlap at every time. Let
\(\chi_c=\chi_*( (x-X_c(t))/R )\) be smooth compact cutoffs,
one on such a cover and supported in a fixed enlargement.
Also
\[
           |P^J(t,x)-p_c(t)|\lesssim\epsilon_0 |x-X_c(t)|^\sigma.
                                                                    \tag{V}
\]
This is the full \(H^{1+\sigma}\) difference estimate for
\(0<\sigma<1\), obtained by Cauchy on the Fourier difference
with weight \(|\xi|^{-1-\sigma}\) and dilation. No endpoint
Lipschitz embedding is used.

Use a broad smooth annular cutoff in
\(L_c(D_x)=\ell_i(p_c(t),D_x/|D_x|)\) equal to one on
the input annulus. Form \(w_c=L_c(D_x)V_\alpha\) **before**
spatial localization. The exact half-wave equation for \(w_c\)
has generator \(\mathrm i\omega_i(p_c(t),D_x)\) and source
\[
       L_c E_\alpha + (\partial_t L_c)V_\alpha
          + \mathrm i L_c\big(A(P^J,D_x)-A(p_c,D_x)\big)V_\alpha .
                                                                    \tag{W}
\]
The last two operators inside parentheses are left quantized.
Projecting the product \(\chi_c V_\alpha\) first would leave
an off-diagonal commutator of order \(R^{-1}\), too large
for this scale.

Let \(\Pi_J^+\) be another smooth annular multiplier equal to
one on a fixed enlargement of the input support and set
\(u_c=\Pi_J^+(\chi_c w_c)\). This superscript means enlargement,
independently of the branch. With \(F_c=(\partial_t-\mathrm i
\omega_i(p_c,D_x))u_c\), the estimate is
\[
 \left(\sum_c\|F_c\|_2^2\right)^{1/2}
 \lesssim \|E_\alpha\|_2+
 \left(J^{1-\sigma}+J R^\sigma+
              \frac{\delta}{R}+\frac1{J R^2}\right)\|V_\alpha\|_2 .
                                                                    \tag{X}
\]
There is no loss from the number of moving centers. Here are
details of the kernel bounds.

1. Every smooth annular multiplier at \(J\) with uniformly
   scaled derivatives has kernel dominated by
   \(C_m J^2(1+J|x|)^{-m}\) by integration by parts. The
   \(L_c\) have this bound and their time derivatives have
   the additional factor \(C J^{1-\sigma}\). A multiplication
   by \(\chi_c\) at the output gives the sum of squares bound
   by overlap and convolution. This applies to the first
   two terms of (W), and gives the initial square sum bound
   \(C\|V_\alpha(t_0)\|_2\) for \(u_c(t_0)\).
2. Write the last difference in (W) as a finite sum of
   coefficient differences times constant Fourier multipliers
   of order one on \(V_\alpha\). At the integration point
   \(z\) of \(L_c\) the difference is bounded by
   \(C(R^\sigma+|z-x|^\sigma)\) if \(\chi_c(x)\ne0\), by
   (V). The kernel moment \(J^{-\sigma}\) is at most
   \(R^\sigma\). Thus after summation the cost is
   \(C J R^\sigma\|V_\alpha\|_2\). Applying the final
   \(\Pi_J^+\) does not increase any of these bounds by
   more than a constant.
3. The localization error before the final projection is
   \[
       (\partial_t\chi_c)w_c-
                     [\mathrm i\omega_i(p_c,D_x),\chi_c]w_c .
   \]
   In this expression cut off the generator to an annulus
   equal to one on the input and the final projected output.
   This is exact after \(\Pi_J^+\). Taylor expansion of the
   cutoff difference in its kernel gives the first term of
   the commutator \(\nabla\chi_c\cdot v_i(p_c,D_x)w_c\).
   Since \(\partial_t\chi_c=v_i(p_c,n_0)\cdot\nabla\chi_c\),
   the net cost is \(C\delta/R\). In detail, on this sector
   \(v_i(p_c,n)-v_i(p_c,n_0)\) is a sum of \(n_j-n_{0j}\)
   times smooth uniformly bounded multipliers. Place the
   differences on \(V_\alpha\) in \(L^2\) by Plancherel and
   combine the other multipliers with \(L_c\) using the
   kernel bound in step 1. The smooth factorization follows
   by the mean value formula on a fixed neighborhood of
   \(n_0\) away from zero, with a fixed enlargement.
4. The second Taylor remainder has a kernel majorant with
   \(L^1\) mass \(C/(J R^2)\), using two powers of separation
   and the order-one generator. To sum over \(c\), for each
   separation \(z\) and interpolation parameter \(\tau\)
   the second derivatives of the cutoffs at \(x-\tau z\)
   have bounded overlap and size \(C R^{-2}\). The functions
   \(w_c(x-z)\) are all bounded by the same convolution of
   \(|V_\alpha|\). Take the \(\ell^2_c\) norm first and then
   integrate the kernel majorant. This proves the last term
   of (X), including the nonlocal tails.

By (S) all costs in (X),(U) times \(T\) are bounded. In
particular \(T J R^\sigma=J^{1-(1+\sigma)\kappa-\sigma a}\)
and \(T/(J R^2)=J^{-1+\kappa+2a}\). Thus in the square sum
over the centers, sectors and two branches the initial norms
plus the time-integrated \(L^2\) sources are \(O(B_J)\).
For the integral use Minkowski and the square sum of the
instantaneous input norms.

### Dispersion and reconstruction

For any of these frozen paths, the homogeneous propagator from
\(t'\) to \(t\) has phase
\(\int_{t'}^t\omega_i(p_c(u),\xi)\,du\). With a smooth
enlarged annular cutoff its convolution kernel satisfies
\[
                         |K(t,t',x)|
                  \lesssim J^{3/2}|t-t'|^{-1/2}.                \tag{Y}
\]
Indeed partition the annulus into a fixed number of sectors
where one Cartesian direction is uniformly transverse to the
radius. The shift is linear in \(\xi\). The second derivative
of \(|H^{1/2}\xi|\) in the transverse direction is bounded
below by \(c/J\) there, by strict positivity of the Schur
complement. For example in two dimensions it is
\(\det H\,|\xi\wedge e|^2/|H^{1/2}\xi|^3\) in direction \(e\).
The branch sign is fixed along the integral. The resulting
second derivative bound \(c|t-t'|/J\) gives the oscillatory
integral bound \(C(J/|t-t'|)^{1/2}\) in that coordinate.
One can split where the first derivative is smaller than the
square root of the second derivative lower bound, and integrate
by parts on each remaining monotone piece. The amplitude has
bounded variation on the integration lines after choosing
the fixed sector partition with boundedly many line intervals.
Integration in the other coordinate costs \(C J\).
This proves (Y) with no derivative in time of the metric
required in the oscillatory estimate.

For the homogeneous map from \(L^2_x\) to \(L^2(I;L^\infty_x)\),
compose with its adjoint on test functions in \(L^2(I;L^1_x)\).
The \(L^1\) time norm of the bound in (Y) on differences
in \(I\) is \(C J^{3/2} T^{1/2}\). Time convolution and
duality give norm \(C J^{3/4}T^{1/4}\) for the map itself.
One can use a countable dense set of spatial evaluations for
the band-limited outputs and approximate point evaluations
by \(L^1\) functions. The same bound for a source in
\(L^1(I;L^2_x)\) follows by integration over starting times,
using the homogeneous bound on each remaining subinterval.
Apply it separately to the \(u_c\)'s, whose output support
lies in a fixed annulus. Their \(L^2(I;L^\infty)\) norms
in square sum cost at most \(C J^{3/4}T^{1/4} B_J\).

To recover the vector \(V_\alpha(t,x)\), choose at the point
one covering center for each branch. On the inner balls the
cutoffs equal one. Dropping \(\Pi_J^+\) there costs pointwise
at most \(C_m J(JR)^{-m}\|V_\alpha(t)\|_2\), for any fixed
large \(m\), by the Fourier tail of \(\chi_c\) beyond the
annular gap and Cauchy on the input. Replacing \(L_c(D_x)\)
by \(\ell_i(p_c,n_0)\) at that point costs at most
\(C\delta J\delta^{1/2}\|V_\alpha(t)\|_2\) by the sector
area. The two rows may come from **different** centers.
They form a uniformly invertible matrix by smallness about
the same constant state, since the two rows at that state
are dual to (2). This remains true after the fixed translations
of Section 13 of the fourth note. The supremum over the centers
is bounded by their square sum, and the two pointwise errors
need no sum over centers. Since \(JR=J^{1-\kappa-a}\) grows
and \(a>\nu\), their \(L^2(I)\) bounds in the square sum over
sectors are at most \(C J^{3/4} T^{1/4}B_J\). For the second
error the ratio to this bound is \(J^{\nu-a}\).
This proves the same bound for \(V_\alpha\) on \(I\).
There are at most \(2/T\) such intervals for \(t_*\le1\).
Summing squares in time proves (T).

In particular write
\[
         \mathcal A_J(W_0,t)
             =\max_\alpha\|\pi_\alpha\Delta_J W_0(t)\|_\infty .
\]
A fixed finite enlargement of the sector grid, including
smooth cutoffs equal to one on the required input supports,
is allowed. In applying this to low bands shared between
different \(N\)'s, take the fixed dyadic band and sector
cutoffs on the input. Any additional high-pass factor at
\(L\) or \(M_*\) stays in the multiplier. It is either
constant or has bounded derivatives after rescaling that
band. Thus the maximum need not run over the energy levels.
We have
\[
       \int_0^{t_*}\mathcal A_J(W_0,t)\,dt
                    \lesssim J^{1-a/2-\nu} B_J .                \tag{Z}
\]
The use of the maximum inside the integral is essential.
A separate time estimate for each fixed direction followed
by absolute summation over directions would be inadequate.

## 9. Putting the time gain into the two near terms

There are two distinct operator estimates to replace. An
\(L^\infty_x\) estimate on a sector does not bound the Fourier
\(L^1\) mass used in (19) or (29). We give the replacements
explicitly. In this section assume (S), \(3a<\sigma\),
\(b(1+a)<1\) and
\[
 e=1-\sigma-3a/2,\qquad
       0\le e<\nu,\qquad e+a-1+b(1-\sigma+2a)<0.                \tag{AA}
\]
The letters \(e,a\) here are exponents. Additional conditions
for the other errors are collected below.

The elementary multiplier argument we use is the following.
On fixed bounded coordinate rectangles in frequency, a smooth
coefficient depending also on \(x\), with uniform frequency
derivative bounds through an order exceeding the rectangle
dimension, admits a Fourier series with summable \(L^\infty_x\)
coefficient norms after a smooth extension by zero on a larger
box. This follows by integrating by parts in frequency. Use
rectangles after **linear** rescaling and rotation of the
frequency coordinates. Each exponential then only translates
the physical inputs. Exponentials of a linear combination
of frequencies also just translate the corresponding inputs.
Thus in the spatial integral we can put one band in \(L^\infty\)
and two in \(L^2\), with a constant independent of the scales.
Smooth cutoffs equal to one on the expanded rectangles are
understood on the inputs. This works with Weyl midpoints
and closed multipliers without changing actual Fourier supports.

### Low transport term (19)

At band \(D\le L\) take \(\delta=\delta_D\). The near piece
of the projected diagonal, restored to the matrix using
\(\ell_i^t\ell_i\), is a finite sum of terms of the form
\[
     \operatorname{Re}\int e^{\mathrm i x\cdot\eta}
               C(x,y,\eta)\widehat U_D(\eta)\,d\eta ,
       \qquad |j n_\eta-i n_y|\lesssim\delta .
\]
The coefficient includes \(\mathrm i|\eta|\), the near cutoff,
the array contraction in (15), the jet \(Z_D\) and the
smooth frame factors. Conjugated terms obey the same bound.
We claim an \(L^2\) operator bound, modulo tails, of
\[
                       C D\delta\,\mathcal A_D(U,t).             \tag{AB}
\]
For the Weyl pairing partition both high Fourier arguments
into squares of side \(N\delta\) with bounded overlap. Only
a bounded number of neighboring squares need pair with
each square. In fact all the omitted terms have coefficient
frequency of magnitude \(\gtrsim N\delta\), including the
explicit low plane in that frequency. Their arbitrary moments
are bounded by \(C_k L^{k+C}\), using (D) before exploiting
any time gain. Since \(D\le L\) and \(L^{1+a}/N\) decays by
a power, these tails are negligible in the operator norm
by the row and column argument. One may sum the bounded
overlap partition factors before this tail estimate.

For each retained pair the midpoint \(y\) lies in a ball
of radius \(C\delta\) and the possible low frequencies lie
in a bounded number of sectors of width \(C\delta\).
Use coordinates of scale \(\delta\) in both \(y\) variables
and \(D,D\delta\) in the low radial and transverse Cartesian
directions. On these rectangles \(C/(D\delta)\) has uniform
scaled frequency derivatives to every fixed needed order.
Indeed the angular difference is \(O(\delta)\) with all
its positive scaled derivatives of that size. Formula (15)
and smooth vanishing at coincidence give the same bound
for the coefficients of the jet. The scaled derivatives of
the jet itself are bounded by the convolution in (16)
and the two uniform derivatives proved in Section 3 above.
The frame factors are smooth in the directions. Insert a
rectangular partition on the low band if needed, with a
bounded number of rectangles per cap. The multipliers in
(Z) may include these smooth enlarged cutoffs.

The elementary series argument now gives (AB) times the
two high \(L^2\) norms on this pair of squares. The midpoint
exponentials translate both high inputs. Cauchy over the
neighboring square pairs proves (AB) with no factor counting
directions. This is a bound on the actual matrix pairing,
without commuting the \(x\)-dependent frame through a sector
projection. In particular
\[
          \int_0^{t_*} D\delta_D\,\mathcal A_D(U,t)\,dt
                     \lesssim \epsilon_0 D^{e-\nu} .             \tag{AC}
\]
For the sum over energy bands, at each time the quantity in
(AB) depends on \(D\) but can be used unchanged for **all**
\(N\) with \(L\ge D\). First sum the squares of the high
norms with their weights, bounded by \(C E(t)^2\) or
\(C G_*(t)^2\). Then use (AC). Taking a separate time
supremum of every weighted high band and summing those
suprema would require an estimate we do not assume.

### Near trilinear term (29)

Put \(\delta=\delta_\mu\). In the nonexceptional near region
the three **multiplier** directions \(j n_\eta,l n_\zeta,
i n_{\xi'}\) are within \(C\delta\) of each other. First
restrict the **actual** test \(i n_\xi\) to neighboring
sectors as well, with a fixed larger margin. One can do
this by partitioning the three actual frequencies and
retaining all neighboring triples in the signed grid.
Any discarded term has \(|r_x|\gtrsim N\delta\) since
\(|\xi|,|\xi'|\simeq N\). This restriction costs an error.
It cannot be justified merely by \(L\ll N\), as \(L\)
can exceed \(N\delta_\mu\).

For that error apply the first moment estimate on the
near numerator **before division**, globally. It costs
at most an extra \(C L^{1-\sigma+2a}\), including the
weight difference of (28). The aligned factors still have
the same angular zeros under common state differentiation.
The original shifted sector Cauchy bound of Section 5
therefore gains the additional ratio
\[
                   C L^{1-\sigma+2a}/(N\delta_\mu)              \tag{AD}
\]
from the moment. As in (29), the signed angle between the
closed test and inputs suffices for that Cauchy argument.
In units of the band square or the global variation square,
the bound before (AD) is \(C\mu^e\) after the large ratio
sum. In the small-variation placement one can additionally
keep \((\mu/N)^\sigma\), but it is unnecessary here.
Thus (AA) makes the discarded terms summable even with the
\(O(1+\log N)\) possible small bands at each \(N\).
One may again sum the partition factors before estimating
the tail. In particular the sector gain has not been assumed
for an actual test with arbitrarily shifted frequency.

For the retained triples we prove that the bound in (29) holds
with the angular Bernstein bound of the least input replaced
by its actual sector maximum in (Z). We justify the frequency
regularity needed for this step.

1. The unscaled functions \(d_i(x,y)\) and their **first**
   derivatives on the fixed annulus have Fourier series in
   \(y\) with uniformly summable \(L^\infty_x\) coefficient
   norms. For a proof, let \(0<\gamma<1\) be small enough
   that \((3+\gamma)a<\sigma\). For \(\partial_y w_D\)
   the sum of those norms is bounded by a constant times
   \[
       \int \|\widehat{\partial_y w_D}(r_x,\cdot)\|
                                       _{H^{1+\gamma}_y}\,dr_x
                 \lesssim D^{-\sigma+(3+\gamma)a}.
   \]
   The \(y\) norm here can be taken on a large fixed torus.
   The first inequality is Fourier inversion in \(x\),
   followed by Cauchy with \(\langle k\rangle^{-1-\gamma}\)
   on the two-dimensional Fourier series. Interpolate the
   integral norms at one and two \(y\) derivatives by Hölder
   and use (D) globally through \(j=3\). The fixed initial
   weight is smooth. Constants at zero spatial frequency
   can be treated separately. The right side sums. The
   zeroth derivative is easier. Thus a weight evaluated at
   \(\xi'/N,\zeta/N\) or \((\zeta+t\eta)/N\) can be
   separated into translations uniformly for \(0\le t\le1\).
   Merely taking the supremum in \(x\) of a sum of Fourier
   coefficients would not give this conclusion.

2. Work on angular rectangles with coordinates scaled by
   \(J,J\delta\) at each respective length \(J\). All directions
   on the corresponding signed charts have derivatives of
   positive order \(O(\delta)\) in these coordinates. For
   \(\mu\ll N\) and equal high branches, the numerator after
   exchange has size \(C\mu\delta\), also in the series bound
   just described. To check it, use (28) and write the weight
   difference as \((\eta/N)\cdot\int_0^1\partial_y d_i(
   x,(\zeta+t\eta)/N)\,dt\) before expanding in series.
   The contraction costs \(O(\delta)\) with its scaled derivatives.
   In its difference use
   \[
      n_{\zeta+\eta}-n_\zeta
        =\int_0^1 (I-n_{\zeta+t\eta}\otimes n_{\zeta+t\eta})
                          \frac{\eta}{|\zeta+t\eta|}\,dt .
   \]
   This is \(O((\mu/N)\delta)\) also under scaled derivatives,
   since the perpendicular component vanishes at signed
   coincidence. The other homogeneous factors have differences
   of relative size \(O(\mu/N)\). The same reasoning gives
   the \(C\mu\delta\) cost for the differentiated-low order.
   With a small variation and high background use the
   unexchanged \(C N\delta\), as in (41).

3. When both inputs are at least comparable to the test, use
   the \(C\lambda\delta\) cost from (3). In applying the
   series argument one may assign **independent** rectangles
   to \(\eta,\zeta,\xi'\) of their respective sizes before
   evaluating at \(\xi'=\eta+\zeta\). The smooth factors
   are just functions of the three lengths and directions,
   including the angular cutoff. The contraction uses the
   two input directions. Thus after dividing out
   \(\lambda\delta\) all the smooth factors have uniform
   scaled derivatives. At evaluation an exponential in
   \(\xi'\) translates both inputs, with no factor
   \(\lambda/N\) from differentiating through a small output.
   The sharper (42) is unnecessary for this near bound.
   This step avoids assuming that a derivative in a large
   frequency can be passed through the direction of a
   much smaller sum at no cost.

The angular cutoff in these arguments is smooth in the squared
distances divided by \(\delta^2\). After the weight series,
the remaining rectangular expansions have summable coefficient
bounds by the elementary argument. Pointwise in time, put the
least input in its sector \(L^\infty\) norm and the two others
in \(L^2\). For each signed sector of one of these two factors
only boundedly many sectors of the others are possible. Use
the maximum over the least input sectors and Cauchy in the
other two, with bounded overlap. In particular the estimate
also applies with the variation on the test at \(\mu=N\),
including \(\lambda\gg N\). The multiplier order is
\(\lambda\delta\) there and the large background factor
supplies \(\lambda^{-s}\), giving \(R_*^{-\sigma}\)
after comparison with the equal-band bound.

Integrating by (Z) now replaces \(\mu^e\) by \(\mu^{e-\nu}\)
in every near placement. To spell out the time summation,
put \(E_*=\sup_{[0,t_*]} E(t)\) and
\(G_{\rm sup}=\sup_{[0,t_*]}G_*(t)\).
For small background \(\mu\ll N\), sum the two high squares
over \(N\) **at fixed time** as in (AC) and then use (Z) on
the background at \(\mu\). For small variation \(\mu\ll N\)
the cost after time integration is at most
\[
           C\epsilon_0 G_{\rm sup}^2
                        \mu^{e-\nu}(\mu/N)^\sigma,
\]
by \(N\delta\), the high background norm \(C\epsilon_0 N^{-s}\)
and (Z) on the low variation. This sums over \(N\ge c\mu\).
For \(\mu=N\) use \(f_\lambda(t)\lesssim E_*\) with the
weight ratio, or the global variation bound with the large
background factor just computed. The sums in \(\lambda/N\)
converge, leaving \(C\epsilon_0 N^{e-\nu}\) times the
corresponding supremum square. These sums converge by (AA).
Thus the integrated near terms are bounded by
\(C\epsilon_0 E_*^2\) or \(C\epsilon_0 G_{\rm sup}^2\),
plus the already summable projection tails. There is no
assertion of a pointwise bound for the corrected energy
derivative at these new powers.

## 10. A further check of the order-three remainder

For \(s=5/3\) the bound (L) suffices, for example with the
numbers in the next section. Going below that state order,
the condition from (L) can become more restrictive than
\(b(1+a)<1\). There is an additional gain by homogeneity.
Here we show that
\[
    C N^{-2} L^{2+2a}                                           \tag{AE}
\]
suffices when \(3a<\sigma,\ 1-\sigma-2a<0\) and
\(1-2\sigma+3a/2<0\). The argument is included to distinguish
the actual range proved from a formal optimization of the
packet exponent alone.

First, in any term of total order three from Section 4 in
which a spacetime derivative lands outside the \(S\) factor,
the cost before \(N^{-2}\) is at most
\[
       C L^{3-\sigma}\left(1+\sum_{D\le L}D^{7a/2-\sigma}\right).
\]
Indeed for \(h=0\) on \(S\) this follows from (K). For
\(h=1,2\) there is a spare gain \(L^{-\sigma}\) and at
most two \(y\) derivatives on \(S\), which cost at most
\(L^{5a/2}\) including the half power. This is at most
\(C L^{2+2a}\), since \(3-\sigma<2+2a\) and
\(3-2\sigma+7a/2<2+2a\). These strict inequalities also
cover a logarithm. The same bound applies if one of the
spacetime derivatives hits a frame derivative inside \(S\)
and none hits an outside factor.

It remains to account for the case where **all** the spacetime
derivatives fall on a weight. The counting rule following (K)
excludes any \(y\) derivative on this weight. We describe
the structures carrying such a derivative.

* In \(S_1\), the off-diagonal projection of a pure
  weight time derivative is zero because
  \(e_i^t\ell_k^t\ell_k e_j=0\) for \(i\ne j\).
  The only remaining pure term comes from
  \((\partial_{x_h} d_i)\ell_i A_{\xi_h}e_j\) and its
  transpose in (13). The vector with components
  \(\ell_i A_{\xi_h}e_j\) is perpendicular to \(n_y\)
  by homogeneity and \(i\ne j\). Thus there is a spatial
  derivative contracted with a transverse vector, even if
  the other two derivatives in the final expression are
  both time derivatives.
* In \(S_2\), terms coming from \(S_1\) retain that contraction
  if all subsequent derivatives fall on the weight. For the
  remaining term in (J) look at (I) with \(G=\mathrm i A\).
  Placing both spacetime derivatives on \(S\) leaves the
  Hessian in \(y\) of \(A_0\) contracted with the two
  spatial derivatives of the weight. The part with \(M\)
  already differentiates the background outside \(S\).
* In the order-three remainder the terms from \(S_1,S_2\)
  inherit one of the two preceding structures. The only
  new pure term is the third Taylor remainder of (I) with
  \(H_0=S\), \(G=\mathrm i A\), all three shifts from \(r_1\)
  in the right argument. Thus \(A_0\) is differentiated three
  times in \(y\) and contracted with three spatial frequencies
  from \(S\). No time derivative of a frame or denominator
  belongs to this pure case.

Here is the gain for each structure, at the level of absolute
local majorants. Write the weight as the sum (16).
If a spatial or time derivative hits \(P^D\) or \(Z_D\) in
the integrand, there is a saving of at least
\(D^{-\sigma+2a}\) relative to the raw cost \(D\) per
derivative on that factor. Indeed for \(k>0\) their global
costs are at most \(C D^{k-\sigma}\) and
\(C D^{k-\sigma+2a}\) respectively, by summing (D).
This saves more than the \(D^{a/2}\) in the local bound.
The same argument applies to spatial moments by expanding
each component of a coefficient frequency into the input
and amplitude frequencies before taking absolute values.
For the other contributions all the spatial derivatives
of the weight give the vector \(\eta\) of (16) and all
the time derivatives hit \(\widehat U_D\). For a transverse
contraction, \(|n_y^\perp\cdot\eta|\lesssim D\theta\)
on the shifted or unshifted direction shell of (16).
For the Hessian and third derivative use
\[
       (\partial_y^k A_0)(p,y)[n_y,\ldots,n_y]=0,
                                    \qquad k=2,3.
\]
This follows by restricting a degree-one homogeneous function
to its radial line. The contractions with \(n_\eta\) in each
slot therefore cost \(C\theta\), since \(n_\eta\) is within
\(C\theta\) of \(n_y\) or \(-n_y\). The same assertion holds
for state derivatives. In the integral Taylor remainder the
point of evaluation of \(A_0\) may differ from the weight
argument. On the local part of Section 4 both normalized
directions differ by at most \(C L^{-a}\le C\delta_D\),
still \(O(\theta)\). Factor the contractions before taking
majorants. For instance the transverse vector has the
fixed factor \(n_y^\perp\) times a scalar coefficient,
and the homogeneous tensors can be expanded in state after
contraction. This keeps their angular bound even if the
coefficient and weight have different Fourier frequencies.
The large shift tail uses the original unrestricted moments.

The extra \(\theta\) cancels the reciprocal angle of (16).
The sum over shells now costs at most
\(C\sum_{\theta\gtrsim\delta_D}\theta^{1/2}\lesssim1\)
by (7), also for the differentiated explicit input by (C).
Thus the pure order-three terms cost \(C L^{3-\sigma}\).
This completes (AE). The proof of (L) without this refinement
is still valid in its original parameter range.

## 11. Parameter choice, integrated bootstrap and conclusion

Define
\[
     \sigma_0=\frac{\sqrt{2641}-9}{64},\qquad r_0=2+\sigma_0 .
\]
We can include every \(\sigma_0<\sigma\le2/3\) in the
preceding argument with the changes of Sections 8–10.
Here is the full count. The replacement for (B) in this range
is
\[
\begin{gathered}
 0.216<a< a_*=\frac{4\sigma-2}{3},\qquad
 \frac{1}{2\sigma-a/2}<b<\frac{1}{1+a},\\
 \frac{1-\sigma a}{1+\sigma}<\kappa<4\sigma+4a-3 .
\end{gathered}                                                     \tag{AF}
\]
Take \(a\) sufficiently close to \(a_*\) from below before
choosing \(b,\kappa\). Indeed at \(a=a_*\), the strict
comparison between the \(\kappa\) bounds is exactly
\(32\sigma^2+9\sigma-20>0\). The first interval is nonempty
since \(\sigma_0>0.662\). The interval for \(b\) opens up
as soon as \(a<a_*\). We check the other constraints.

* Since \(\sigma\le2/3\), \(a_* \le \sigma/3\). We have
  \(1-2\sigma+3a/2<0\) and \(1-\sigma-2a<0\). These give
  the two uniform derivatives, the smoothing and commutation
  errors and (AE). In particular (AE) decays since
  \(L^{1+a}/N\) does. The other side of the \(b\) interval
  makes \(N L^{-2\sigma+a/2}\) decay. We kept the separate
  \(N^{1/2}\) variation cutoff. Its omitted term costs
  \(N^{1/2-\sigma}\) as before.
* We have \(a<\sigma/(2+\sigma)\), so the lower bound for
  \(\kappa\) also controls \(1-\sigma+\sigma a\).
  Since \(a<a_*\le2(1-\sigma)/3\), the number
  \(e=1-\sigma-3a/2\) is positive. The upper bound on
  \(\kappa\) gives \(e<\nu\), hence \(\kappa+2a<1\).
  The bound \(\nu<a\) is automatic here. This proves (S)
  and the first part of (AA).
* For (AD), use \(\sigma>0.662,\ 0.216<a<0.223,\ b<0.823\).
  The exponent is
  \(-\sigma-a/2+b(1-\sigma+2a)<-0.12\).
  This checks (AA) and allows absolute summation even after
  counting the possible low bands.

For an exact example at \(r=8/3\) take
\(a=11/50,\ b=409/500,\ \kappa=13/25\).
Then \(e=1/300,\ \nu=1/100\). The near gain is
\(e-\nu=-1/150\). The coefficient power
\(1-2\sigma+3a/2=-1/300\), the shift power
\(b(1+a)-1=-51/25000\), and the input residual power
\(1-b(2\sigma-a/2)=-103/150000\) are all negative.
Thus one must keep the small strict margins. The polynomial
choice of finitely many spatial moments in the large-shift
tails can be expensive and depends on those margins.

For these parameters the positivity estimate is unchanged.
Denote either the weighted norm of the smooth state or the
unweighted norm of the variation by \(Y(t)\).
All terms except the two near terms have the previous
integrated bounds \(C\int_0^{t_*}Y(t)^2\,dt\) by (B)'s
individual replacements in (AF) and (AE). The near terms
are controlled by Section 9 of **this** note. For every
shorter interval starting at zero, with uniform constants,
the resulting inequality is
\[
 \sup_{0\le t\le t_*}Y(t)^2
  \le C Y(0)^2+C\int_0^{t_*}Y(t)^2\,dt
                +C\epsilon_0\sup_{0\le t\le t_*}Y(t)^2 .         \tag{AG}
\]
Take the bootstrap size smaller to absorb the last term
and use Gronwall. This proves the same smooth norm and
variation bounds required in Section 7 without needing the
pointwise differential bound in (35). All calculations are
on smooth solutions with finite higher Sobolev norms. As
for (35), one can integrate finite sums before taking limits.
The supremum norms on the right are finite on the initial
smooth bootstrap interval, and all estimates are independent
of smooth norms above the indicated ones. Choosing data
small enough for strict improvement of the ordinary
bootstrap and then applying (AG) at higher weight gives
the common smooth time.

**Result of the derivation.** For
\[
                  \boxed{2+\frac{\sqrt{2641}-9}{64}
                                  < r\le 11/4}                 \tag{AH}
\]
the gradient conclusions of Section 7 apply, including
\(r=8/3\) and \(r=30/11\). In particular the sufficiency
argument gives ordinary \(C_tH^r\cap C_t^1H^{r-1}\)
solutions for the prescribed compact data, with strong
convergence of the exact regularizations and uniqueness
in the continuous class. The small-data condition uses
nullity on a neighborhood of zero and the all-data condition
uses nullity throughout the admissible ball. The dyadic weights
for uniform tails are auxiliary choices for each convergent
set of data. They impose no fixed logarithmic correction.
The proof of the opposite direction uses the separate
obstructions detailed in Section 7. This result is an
author calculation for specialist checking.

**Limit before using time information on the background.** At
\(r=r_0\), about \(2.662354\), (AF) alone does not show
that the neighborhood identity implies ordinary solvability.
At \(a=a_*\) the lower and upper bounds for \(\kappa\)
coincide and the \(b\) interval has zero length. Reducing
\(a\) improves the commutator and splitting inequalities but
makes the required packet gain strictly greater than the
one obtained. Increasing it violates \(1-2\sigma+3a/2<0\)
and the splitting requirements. In particular the equality
of powers is a limitation of estimates used together.
The fixed-time example (48) gives no counterexample to (AG).
Section 12 addresses this failure.

## 12. Retaining time information on the background

The last comparison of powers treated the spatial oscillation
of the background on a moving ball by its worst bound at **every**
time. We can improve it within the same proof. The improvement
will use only (9), the ordinary state bootstrap and the dispersive
argument of Section 8. In particular it does not assume the
energy estimate being proved.

For \(0<\tau<1\), write \(C^\tau\) for the inhomogeneous
spatial Hölder norm, and consider the estimate
\[
                  \int_0^{t_*}\|p(t)\|_{C^\tau}\,dt
                            \le C_\tau\epsilon_0 .              \tag{AI}
\]
It holds at \(\tau=\sigma\) by (V) and embedding. Suppose
it holds at a given \(\tau\ge\sigma\). Define
\(H_\tau(t)=1+\|p(t)\|_{C^\tau}\). For any \(T\le1\)
partition the time interval by the integral of \(H_\tau\),
taking accumulated mass \(T\) on each piece except possibly
the last. Then there are \(O_\tau(1/T)\) pieces, each of
length at most \(T\) and with integral at most \(T\). All
constants here are uniform in the smooth higher norms.

### A full-annulus bound without any angular summation

We claim that (AI) implies, on the bootstrap interval,
\[
       \|\Delta_J p\|_{L^2_t L^\infty_x}
          \lesssim_\tau \epsilon_0 J^{-\sigma-\tau/(4(1+\tau))}.
                                                                    \tag{AJ}
\]
The following derivation uses a different localization from
(T). Taking the whole annulus as one sector in its pointwise
row replacement would leave an error of the size of ordinary
Bernstein.

Choose \(T=J^{-1/(1+\tau)}\) and the partition above. Use
\(W_J=\Delta_J U\) as in Section 8, **fixed** centers on a
grid of mesh \(R=T\), and the fixed cutoffs \(\chi_c\) there.
Set \(p_c=P^J(t,X_c)\) and
\(u_c=\Pi_J^+(\chi_c W_J)\). In this calculation the whole
matrix evolution can be localized first. Its error under
\(\partial_t-\mathrm i A(p_c,D_x)\) is a sum of the localized
band residual, the localized coefficient difference and
the spatial commutator with \(A(p_c,D_x)\). In the \(\ell^2_c\)
sum of \(L^2\) norms their respective costs are at most
\[
    C B_J J^{1-\sigma},\qquad
    C B_J J R^\tau H_\tau(t),\qquad C B_J/R ,
              \qquad B_J=\epsilon_0 J^{-s}.
\]
For the middle term use the Hölder difference on the support
of \(\chi_c\), since \(P^J\) is bounded on \(C^\tau\) uniformly.
For the last term use the kernel argument in (X) with one
derivative of the cutoff along the segment and an annular
extension of the matrix on the input and output supports.
The factor \(1/R\) is affordable precisely because now \(R=T\).
After time integration all the displayed costs are bounded
by \(C B_J\), since \(J T^{1+\tau}=1\) and
\(T J^{1-\sigma}\lesssim1\) for \(\sigma>1/2\).

Apply the exact rows \(\ell_i(p_c(t),D_x)\) on the output
annulus to \(u_c\). The additional source from differentiating
the rows costs \(C B_J J^{1-\sigma}\) in the same square sum,
by the crude time derivative bound for \(P^J\) and overlap
on \(W_J\). Use (Y) and its time estimate on each row and
recover \(u_c\) by the columns \(e_i(p_c(t),D_x)\). These
last multipliers with a fixed enlarged annular cutoff have
uniform kernel \(L^1\) bounds, so recovery preserves the
\(L^2_t L^\infty_x\) estimate. The centers used for the
two rows are the same in this calculation. On each inner
ball the output-projection error is at most
\(C_m J(JR)^{-m}B_J\) as before. Thus \(W_J\) has
\(L^2_t L^\infty_x\) cost \(C J^{3/4}T^{1/4}B_J\)
on each interval. Summing their squares and applying
\(\Pi(n)\) on the annulus proves (AJ).

By summing \(J^{\tau'}\|\Delta_J p\|_{L^1_t L^\infty_x}\),
including the low ball separately, we obtain (AI) for all
\[
                    \tau'< \sigma+\frac{\tau}{4(1+\tau)}
                        \quad\text{with }0<\tau'<1 .
\]
The Hölder seminorm of a single band is bounded by the
indicated frequency weight times its supremum norm, by
splitting separations at \(J^{-1}\) and using Bernstein.
Starting at \(\sigma\), finite iteration proves (AI) up to
every strict exponent below the positive fixed point
\[
                 \tau_*(\sigma)
                =\frac{4\sigma-3+\sqrt{(4\sigma-3)^2+64\sigma}}{8}
                                                                    \tag{AK}
\]
when this number is below one. Indeed the map is increasing
and has derivative at most \(1/4\), and one can take a strict
increment at each step, for example half the available
increment. We use this only near \(\sigma=2/3\).
The estimate is averaged in time. There is no improvement
of the initial trace norm in this argument.

### Return to the moving sectors

Take \(\sigma<\tau<\tau_*(\sigma)\), \(\delta=J^{-a}\),
\(T=J^{-\kappa}\), \(R=T\delta\) and the new time partition.
In (X) replace \(J R^\sigma\) by \(J R^\tau H_\tau(t)\)
using (AI) and the same kernel moment. It is necessary to
improve the cost of the angular commutator as well. Using
only the pointwise \(J^{1-\sigma}\delta^{-\sigma}\)
in (U) can exceed \(T^{-1}\).

In fact on this partition the replacement for (U) is
\[
 \left(\sum_\alpha\|E_\alpha(t)\|_2^2\right)^{1/2}
       \lesssim_\tau
        \left(J^{1-\sigma}
                + J^{1-\tau}\delta^{-\tau}H_\tau(t)\right) B_J .
                                                                    \tag{AL}
\]
To prove it, separate each entry of the left symbol into a
smooth state coefficient \(g(P^J)\) and a constant order-one
multiplier. Apply the latter to \(W_J\), calling the result
\(f\). Each band of the coefficient, denoted by \(g_K\),
has \(\|g_K\|_\infty\lesssim_\tau K^{-\tau} H_\tau(t)\)
by the mean-zero kernel for \(K>1\), with the bottom estimate
following from boundedness. For \(K\gtrsim J\delta\) estimate
\(\pi_\alpha(g_K f)\) and \(g_K\pi_\alpha f\) separately in
the square sum of \(L^2\)'s by \(C\|g_K\|_\infty\|f\|_2\).
For \(K\ll J\delta\) the commutator vanishes outside a fixed
enlargement of the input sector for each \(\alpha\), by
frequency support. On that enlargement use the kernel formula
for \([\pi_\alpha,g_K]\) and the bound
\(\|\nabla g_K\|_\infty\lesssim K\|g_K\|_\infty\).
The sector kernel has first absolute moment \(O(1/(J\delta))\),
by linear rescaling of a rectangle of dimensions \(J,J\delta\)
and uniform derivatives on the rescaled rectangle. Use
bounded overlap of the enlarged sectors on \(f\). The cost
is therefore at most
\[
  C\|f\|_2\sum_K
         \min(1,K/(J\delta))\|g_K\|_\infty
            \lesssim_\tau J B_J (J\delta)^{-\tau} H_\tau(t).
\]
This argument uses physical-space coefficient bounds with an
input support restriction at low \(K\). No estimate of Fourier
\(L^1\) by a Hölder norm was used. The untouched whole-band
residual in (U) supplies the first term of (AL).

All the remaining bounds in (X) and for the center flow are
unchanged. In particular the crude \(J^{1-\sigma}\) controls
velocities differentiated in space and the row derivatives
along each center. The packet proof and Sections 9–10 now
apply with (S) replaced by
\[
 \kappa\ge\max\left\{\frac{1-\tau a}{1+\tau},
                     1-\tau+\tau a,\ 1-\sigma\right\},
       \qquad 0<\nu=(1-\kappa-2a)/4<a .                          \tag{AM}
\]
Indeed the two terms in the integrated error involving
\(H_\tau\) have bounds \(C J T R^\tau\) and
\(C T J^{1-\tau}\delta^{-\tau}\) relative to \(B_J\).
The time partition has the required interval count, and
each piece has length at most \(T\). All cutoffs use the
nominal scale \(T\) even on shorter pieces. This proves
(T) and (Z) for both unknowns with (AM).

### Revised range

Let \(\sigma_1\) be the unique root in \((0.658,0.659)\) of
\[
            28\sigma-20+(32\sigma-19)\tau_*(\sigma)=0 .         \tag{AN}
\]
Numerically it is about \(0.6580023\). For an exact bracket,
at \(\sigma=329/500\), \((20-28\sigma)/(32\sigma-19)=197/257\)
and the polynomial \(4t^2+(3-4\sigma)t-4\sigma\) is
positive there. At \(\sigma=659/1000\) the ratio is
\(387/522\) and the polynomial is negative there. The left
side of (AN) is strictly increasing on this interval since
\(\tau_*\) is increasing and \(32\sigma-19>0\).
Thus the decimal approximation is unnecessary for choosing
the range.

For \(\sigma_1<\sigma\le2/3\) choose \(\sigma<\tau<\tau_*\)
sufficiently close to \(\tau_*\) and then choose \(a\)
sufficiently close to \(a_*=(4\sigma-2)/3\) from below,
with \(a>0.210\). Take
\[
        \frac{1-\tau a}{1+\tau}<\kappa<4\sigma+4a-3,\qquad
        \frac1{2\sigma-a/2}<b<\frac1{1+a}.                      \tag{AO}
\]
In fact at \(a=a_*\) the strict comparison of the \(\kappa\)
bounds is
\(28\sigma-20+(32\sigma-19)\tau>0\). This proves feasibility
by continuity. The first lower bound in (AO) dominates
\(1-\tau+\tau a\) because \(a<\tau/(2+\tau)\). It also
dominates \(1-\sigma\) here since \(\tau<0.78,\ a<0.223\)
and \(\sigma>0.658\). As in Section 11 we have \(0<e<\nu<a\).
For the shift tail (AD) use \(b<0.827\), giving
\(-\sigma-a/2+b(1-\sigma+2a)<-0.10\).
Also \(1-\sigma-2a<0,\ 3a<\sigma\) and
\(1-2\sigma+3a/2<0\). This checks (AA),(AE) and all
the remaining terms of (AG) with the updated parameters.

Consequently (AG) and Section 7 give the gradient conclusion
in the extended range
\[
                    \boxed{2+\sigma_1<r\le 11/4}.              \tag{AP}
\]
This includes \(r_0\) from Section 11. The short-time argument
never estimates differences of arbitrary rough solutions by
a frequency projection of their difference equation. It proves
the smooth variation estimate, followed by the argument with
(44) for uniqueness in the stated continuous class.

## 13. Boundary and tests of the next estimate

At \(r=2+\sigma_1\), the first implication left open here is
sufficiency of (1) at the ordinary data orders. The comparison
of the \(\kappa\) bounds at \(a=a_*,\ \tau=\tau_*(\sigma)\)
now gives equality. Taking either \(a\) or \(\tau\) smaller
makes the comparison worse. The best putative \(a=a_*\)
also gives equality in \(1-2\sigma+3a/2\) and forces the
two \(b\) bounds together. Thus improving just the convergence
of the iteration in (AK) up to its limit would not settle
the question. This is a limitation of the argument. There
is no asserted ill-posedness for a null symbol at this order.

### Self-check on the individual wave estimate

The short-interval power \(J^{3/4}T^{1/4}\) in (T)'s proof
is sharp on an individual interval already at the constant
Minkowski state. Let \(w=(JT)^{-1/2}\ll\delta\) with
\(\kappa+2a<1\). Take a smooth nonnegative Fourier bump
in \(J\le|\xi|\le (3/2)J\) about a direction \(n_0\)
of aperture \(c w\), equal to one on a comparable rectangle,
and normalize to \(L^2\) norm one. Its Fourier integral has
size comparable to \(J\sqrt w\). Under the \(+\) propagation,
at \(x=-t n_0,\ 0\le t\le T\), its phase is
\(t(|\xi|-n_0\cdot\xi)=O(c^2)\). Hence its \(L^2_tL^\infty_x\)
norm is at least \(c'J\sqrt{wT}=c'J^{3/4}T^{1/4}\).
For real compatible traces use the bump times \(e_+\) and
at the reversed frequency the reflected bump times \(-e_-\).
The time components then add on that ray and the spatial
components have the required parity. The potential is obtained
by division of the second component by \(\mathrm i|\xi|\).
These are smooth Schwartz traces. For a fixed interval and
band they can also be approximated by compact traces before
band restriction, by cutting off both traces in physical space
and using continuity of the constant wave flow and Bernstein.
This test does not give a single datum saturating all the
successive intervals or the nonlinear energy form.

### A gain for a pair on the same frequency scale

An energy test travels in its own direction, whereas the last
example takes the supremum on the low wave's ray. The difference
gives another estimate. Below, the two signed sector centers
are separated by a distance comparable to \(\delta=J^{-a}\),
the individual apertures are sufficiently small fixed multiples
of \(\delta\), and both band lengths are comparable to \(J\).
Both inputs may be drawn from (U) or (AL), each from the
same background or one of its variations, with respective
band bounds \(B_J^{(1)},B_J^{(2)}\). For the corresponding branches
\(i,l\), denote their sector inputs by \(V_1,V_2\).
Set
\[
      f_1=\ell_i(P^J(t,x),D_x)V_1,\qquad
      f_2=\ell_l(P^J(t,x),D_x)V_2
\]
in left quantization on these annuli. On an interval \(I\)
of the partition of Section 12 one has
\[
     \|f_1 f_2\|_{L^2(I\times\mathbb R^2)}
            \lesssim (J/\delta)^{1/2} B_J^{(1)} B_J^{(2)} .     \tag{AQ}
\]
The parameters here can be chosen as in (AO) near the lower
boundary. At limiting powers the same isolated calculation
would require the two packet error estimates as hypotheses.
Indeed the estimate uses (AM) and the strict inequality
\(2\nu<(\kappa+a)\sigma\), which holds throughout (AO) in
the indicated range. It gains \(J^{-2\nu}\) over the individual
sector Bernstein bound times \(T^{1/2}\), and \(J^{-\nu}\)
over using (T)'s short-interval estimate on just one input.

Here are the details, including the time-dependent frozen
coefficients. First let both waves propagate freely with the
same spatially constant state path \(\bar p(t)\) in the compact
bootstrap neighborhood. For fixed total spatial frequency
\(\xi\), use \(\eta\) for the first frequency and
\(\zeta=\xi-\eta\) for the second. Choose Cartesian coordinates
longitudinal and transverse to the first signed sector center.
The transverse derivative of
\[
             \Psi(t,\eta)=\omega_i(\bar p(t),\eta)+
                               \omega_l(\bar p(t),\xi-\eta)
\]
is the transverse component of a difference of group velocities.
It has constant sign and magnitude at least \(c\delta\) on
the two slightly enlarged sectors, uniformly in time.
In fact the signed direction parametrizes the group velocity
by \(b+H n/|H^{1/2}n|\) on the unit circle. Its derivative
along the unit tangent is a positive scalar multiple of that
tangent, bounded above and below, by the same Hessian calculation
as in (Y). On the short arc the tangent has positive projection
on the fixed transverse axis after orientation. The two
angular intervals are disjoint with a fixed fraction of the
separation as margin. This also treats opposite frequency
vectors with reversed branch signs.

At fixed \(\xi\) and fixed longitudinal \(\eta\) integrate
in the transverse coordinate \(z\) with the smooth cutoffs.
They have support of length \(O(J\delta)\) and derivative
bounds at this scale. For the map from \(L^2_z\) to \(L^2_t(I)\)
with phase \(\int_{t_0}^t\Psi(u,\eta)\,du\), the kernel of
the composition with its adjoint is bounded by
\[
             C J\delta\,(1+J\delta^2|t-t'|)^{-2}.
\]
To see this, rescale \(z\) by \(J\delta\). The derivative
of the integrated phase difference is bounded below by
\(c J\delta^2 |t-t'|\), with derivatives of orders one
through three bounded above by the same scale times a
constant. For order one use the velocity difference, and for
higher orders homogeneity gives \(J^{1-k}(J\delta)^k\)
before time integration. Two integrations by parts for large
phase and the trivial length bound give the displayed kernel.
It has time integral \(O(1/\delta)\). Thus the transverse
map has norm \(O(\delta^{-1/2})\). Cauchy on the longitudinal
interval of length \(O(J)\) and Plancherel in \(x\) now give
\((J/\delta)^{1/2}\) times the two input \(L^2\) norms. The
change \((\xi,\eta)\mapsto(\zeta,\eta)\) has Jacobian one.
The same estimate holds for inhomogeneous inputs by Duhamel
in both variables. Integrate the two source times, applying
the homogeneous bound on their common remaining interval.
Smooth enlarged sector multipliers can be one on the supports
without closing the angular gap.

To pass to the actual inputs, use one grid of moving balls
from Section 8 for **both** branches, following the first
central velocity. The other central velocity differs by
\(O(\delta)\), so the additional cutoff derivative in (X)
costs \(C\delta/R\), already allowed. At each center take
both rows at \(p_c(t)\) and localize their outputs as in
(W),(X). After the final projection also retain a slightly
enlarged angular sector for each, still with separated
signed directions. This costs only a bounded multiplier in
the \(L^2\) source bounds. In the square sum over centers,
the initial data and \(L^1_t L^2_x\) sources are bounded by
\(C B_J^{(j)}\) for input \(j\) by (X),(AL). Apply the
preceding common-path bilinear estimate per center and sum
the squared product estimates. For nonnegative quantities
\(\sum_c a_c^2 b_c^2\le(\sum_c a_c^2)(\sum_c b_c^2)\)
suffices.

For the reconstruction split spacetime measurably into
regions assigned to a covering center, where its cutoff equals
one. Removing the output frequency restrictions there has
pointwise error at most
\(C_m J\sqrt\delta\,(JR\delta)^{-m}B_J^{(j)}\).
Indeed a shift out of the enlarged sector traverses at least
\(c J\delta\) and one can use the Fourier tail of the translated
spatial cutoff. Here \(JR\delta=J^{4\nu}\).
Replacing the frozen row by the actual row has pointwise
cost \(C R^\sigma J\sqrt\delta\,B_J^{(j)}\) by (V) on that
ball and Fourier Cauchy. Both the true row output and
the assembled projected functions have \(L^\infty_t L^2_x\)
norm at most \(C B_J^{(j)}\). For the former use the
uniform annular kernel majorant at each \(x\), and for the
latter the initial and source square sums and unitarity.
Each reconstruction error can therefore be put in the
pointwise norm and the other factor in \(L^\infty_t L^2_x\).
Its ratio to the bound in (AQ) is at most
\(C J^{2\nu}((JR\delta)^{-m}+R^\sigma)\), which is bounded.
This proves (AQ) for the two actual rows.

The first missing step for applying this improvement throughout
(AB) is a bound for a low band \(D\) and a high test at
**arbitrarily large** \(N/D\) on the low interval
\(T_D=D^{-\kappa}\). Even freezing both in the same moving
balls at radius \(R_D=T_D D^{-a}\), the high equation pays
\(N T_D R_D^\tau\) in the coefficient difference estimate.
At the limiting balance \(D T_D R_D^\tau=1\) this is \(N/D\).
The corresponding high input residual also need not be small
on a low interval. A gain for a pair at comparable frequencies
cannot be inserted in the full energy sum on this basis. The
most useful next test is a local flux estimate for the high
energy crossing a moving low sector, retaining the variable
high generator instead of freezing it at the low scale.
