# Displacement of the packet centers

This is a derivation and self-check following (95b)–(97b)
of the [seventh note](07-physical-estimates.md). Labels ending
in \(b\) refer to that note, those ending in \(a\) to the
[sixth](06-packets-and-flux.md), and plain numbers to the
[fourth](04-gradient-sufficiency.md) unless otherwise indicated.
The new estimates concern the homogeneous reduced potential
equation only. Keep the hypotheses and solution conventions
of Section 12 of the seventh note.

Sections 1–8 treat the spatial moment (97b), including
the short-time failure of a comparison using angular
derivatives alone. Sections 9–13 apply a transverse
flux estimate to two background factors. Section 14
tests the limiting count on real data. Section 15 gives
the combined range (48c) and the first remaining estimate.

## 1. What the two-time estimate needs

The example (97b) attains a first spatial moment. For a packet
of one direction the large part of that moment might translate
the center. To check what would suffice, let \(J\) denote
the band frequency, \(\rho=J^{-d}\) the fine angular width,
\(T=J^{-k}\) the upper time length and \(R=T\rho\) the spatial
radius as for (35b). Here \(\rho\) is unrelated to the
admissible state ball. Keep the original centers \(X(t)\)
at direction \(n\) and branch \(i\) from the proof of (5a).
The coefficient is \(P=P_{\le M}p\), \(p=\partial\phi\), with
\(\int_I\|\nabla P\|_\infty=o(1)\) on a packet interval \(I\).

Suppose at the output the center is moved to
\[
       X(t)+B_t(X(t),n),\qquad
       \|\partial_x B_t\|_\infty=o(1),\qquad
       \|\partial_n B_t\|_\infty=o(T),                          \tag{1c}
\]
where the last derivative is tangential on the unit circle.
One may fix a separate output sign and a separate term of
a telescope for this assertion. All bounds are uniform
in physical time. No bound on \(\partial_t B_t\) is used.

Indeed, suppose two such moved centers, at directions
\(n,m\) for a fixed branch and the same map, meet within
\(C R\) of the output point at each of \(s_0,t\).
Write \(h=|t-s_0|>0\), \(\eta_0=|n-m|\). At **each** end
the original centers satisfy
\[
       |X-Y|\lesssim R+o(T)\eta_0
\]
by subtracting the two displacements there. The arc distance
is at most \(\pi/2\) times the chord distance. Throughout the
interval, Gronwall gives \(C(R+(h+o(T))\eta_0)\). Integrating
the velocity difference as in (4a)–(5a) gives
\[
 c h\eta_0
   \le C R+o(T)\eta_0+
      C\big(R+(h+o(T))\eta_0\big)\int_I\|\nabla P\|_\infty .
\]
This argument **fails** to give (5a) at small \(h\)
if one only knows (1c). In particular a uniform \(o(T)\)
error multiplying \(\eta_0\) at the two ends need not be
absorbable when \(h=o(T)\). Bounding the count by all
\(C/\rho\) directions over that time range could lose a
power. We will need a finer argument at short separations.

There is a repair. Suppose also that along each **original**
center of the same sign \(i\) as the displacement,
\[
 \big|B_t(X(t),n)-B_{s_0}(X(s_0),n)\big|\lesssim R
                      \quad(s_0,t\in I).                       \tag{2c}
\]
In the projected integral of the velocity difference the
endpoint term is the difference of \(X-Y\) between the
two times. It now costs \(C R\), by undoing (2c) on each
ray. The remaining error is
\[
            C\big(R+(h+o(T))\eta_0\big)\int_I\|\nabla P\|_\infty .
\]
Thus (1c),(2c) suffice if
\(\|\partial_n B\|_\infty\int_I\|\nabla P\|_\infty\lesssim R\).
This latter extra test is worth checking. Even with (2c),
the original rays might be farther apart between the times
than in the proof of (5a). Under the extra test, absorb
the error proportional to \(h\eta_0\) to get
\(\eta_0\lesssim R/h\). At a single direction the moved
positions still have bounded density on scale \(R\) by
the first derivative bound in (1c). This restores the
full count \(C\min(\rho^{-1},1+T/h)\).

## 2. Parameters and the two changes required

Use (1b), \(s=r-1=1+\sigma\), the ordinary bootstrap
\(\sup_t\|p(t)\|_{H^s(\mathbb R^2)}\le\epsilon_0\) on
smooth solutions, and (26b) with \(0.74\le t_0\le 3/4\).
The same packet analysis applies to the smooth variation
with \(W=\Delta_J Z\), since every low input in (28b)
is the real background. Use \(B_J\) of (28b) for the
corresponding \(L^2\) size. Keep the actual shifted
\(\omega_i\) of (2), with no condition on the sign of
the time vector. Define
\[
 \begin{gathered}
   \sigma_7=17/28<\sigma\le\sigma_6,\qquad
   \beta=4/7,\quad f=1/7,\quad M\simeq J^\beta,\quad
   \delta_0=J^{-f},\quad D_1\simeq J^{0.78},\\
   g=1-\beta(1+\sigma)+f/2\le 15/98,\qquad
   d_{\rm lim}=2/7-(3/5)(3/4-t_0).
 \end{gathered}                                                   \tag{3c}
\]
Here \(\sigma_6\) is from (91b). Take \(0.279<d<d_{\rm lim}\)
sufficiently close to the upper limit, and \(k<1-2d\)
close to that upper limit. In particular
\[
   3d+\beta(1-t_0)<1,\qquad
   2d<\beta t_0+f,\qquad d<\beta t_0-f .                         \tag{4c}
\]
All three follow by equality at \(d=2/7,\ t_0=3/4\)
and the slope \(3/5>\beta\). We use \(\lesssim_{\log}\)
as in the seventh note. Any fixed logarithms in bounds
with strict gains can be absorbed. Write \(H_0=1+\|p\|_{C^{t_0}}\),
with \(\int H_0^2\lesssim1\).

Two previous bounds fail. For \(t_0=3/4\) and \(\sigma\)
near \(17/28\), the second exponent of (89b) approaches
\(1-\beta(17/28+3/4)+3f/2=43/98\), exceeding \(3/7\).
Also \(g+f\) approaches \(29/98>2/7\). The displacement in
(97b) can exceed \(R\) by a power for \(k,d\) close to
their upper limits. We first reduce the equation error,
then implement (1c)–(2c) for the inverse.

## 3. Keeping both time norms in the equation

Retain \({\cal L}=\partial_t-\mathrm i A(P,D_x)\), the
corrections \(O,C\), the full equal-branch operator
\(D_{\rm a}\) and the near tensor \(T_{\rm n}\) of
Sections 13–14 of the seventh note. All restrictions to
groups below are differences of smooth radial low cutoffs,
with the broad high cutoffs of Section 11 there.
For each group or partial group (62b) holds, since
\(2f-\beta\sigma\le-3/49\) in (64b). Retain (67b)
and the first line of (65b).

### Displacements of the two inputs in (89b)

The new estimate is
\[
 \|R_C\|+\|R_O\|\lesssim_{\log} H_0^2\left(
       J M^{-2\sigma}\delta_0^{-1/2}
       +J M^{-\sigma-t_0}\delta_0^{-1/2-t_0}
       +J M^{-2t_0}\delta_0^{-2}\right).                         \tag{5c}
\]
The first term is unchanged from (89b), using \(H_0\ge1\).
Here and below the norms on the corrections and their
commutators are \(L^2\to L^2\) on enlarged band inputs.
For a shell with signed angle \(\theta\gtrsim\delta_0\)
in (30b), the correction has size \(C J/(K\theta)\)
and a derivative in the argument of size \(D'\) costs
an extra \(C/(D'\theta)\). Opposite high signs can
use the bounds at \(\theta=1\).

For the low argument \(D'=K\), take the proof of (80b)
through \(c_0 K\theta\) with one change. The derivative
of the normalized generator coefficient below this
frequency costs \(C H_0(K\theta)^{1-t_0}\) by its
\(C^{t_0}\) bound, even if \(K\theta<M\). The sector
area in (32b) still applies. Including the order \(K\)
input generator, this gives
\[
   C(J/K)\theta^{-1/2} K^{-\sigma}
                      \theta^{-1} H_0(K\theta)^{1-t_0}.
\]
For the upper part use the two endpoint terms with
coefficient norm \(C H_0(K\theta)^{-t_0}\) and order
\(K\). In the displaced term one uses the \(L^2\)
norm of the differentiated product projected back to
the auxiliary band, with the angular Cauchy estimate
on its output there. In the undisplaced term put the
coefficient on the arbitrary test. Both give the same
displayed bound, summing to the second term of (5c).

For the high argument \(D'=J\), the shift exceeds
\(c_0J\theta\) only in an arbitrary tail, since
\(M\ll J\delta_0\) by a power. Write the difference as
the integral of its high derivative against the shift.
Use rectangles \(K,K\theta\) and \(J,J\theta\) on the
two inputs and a box of side \(c_0J\theta\) on the
generator shift. The symbol after removing the shift has
size at most \(C/(K\theta^2)\), with the same bound for
all fixed scaled derivatives. The order \(J\) generator
is counted separately. The sector of the low input
relative to the initial large one can be enlarged by a
fixed factor uniformly in the shift interpolation.

For clarity, the following details allow physical norms
on both coefficients in this estimate.

* Keep the outer annular projection on the test. In the
  spatial coefficients of the differentiated tensor
  discard spatial frequencies above \(c_0 J\theta\) by
  the unrestricted moments of smooth functions of \(P\).
  The bounds before this truncation are polynomial in
  \(J\), with arbitrary extra moments costing powers
  of \(M\), also on the rescaled symbol derivatives.
  The tail thus costs \(O_A(J^{-A})\) for any fixed \(A\).
  The low-pass has bounded absolute kernel mass.
* The actual test now lies in an enlarged sector at
  the high input direction, since the explicit low
  plane displaces it transversely by \(O(K\theta)\)
  and both other shifts are \(O(J\theta)\).
  On each pair of signed input rectangles expand the
  smooth normalized symbol in all three rescaled frequency
  variables. Smooth extensions with margins and integration
  by parts give a summable series with bounded spatial
  coefficients. The difference derivative just used
  costs \(1/(K\theta^2)\) before normalization. The
  order-one generator in (2) is a finite sum of smooth
  state coefficients and fixed homogeneous multipliers.
* Invert the separated series. The shift differentiates
  the generator coefficient, at cost \(C H_0 M^{1-t_0}\)
  by (26b) and smooth composition. A translated sector
  projection of the explicit low input has bound
  \(C H_0 K^{-t_0}\) in supremum norm, since the sector
  kernel has bounded absolute mass after annular recovery
  from \(p\). Translations have no cost in these norms.
  Only boundedly many low sectors are allowed for each
  large one, and Cauchy sums the large input and test
  using bounded overlap.

This gives \(C H_0^2 J K^{-1-t_0}M^{1-t_0}\theta^{-2}\),
which sums to the last term of (5c). Taking absolute
Fourier mass on the explicit low argument instead would
recover the restrictive term in (89b).

### Commutation of diagonal groups

Let the bands of \(C'\) start at \(K_0\ge c M\)
and those of \(D'\) end at \(P_0\le C D_1\), where
\(D'\) now denotes a portion of \(D_{\rm a}\).
With \(J^{g_0}=J K_0^{-1-\sigma}\delta_0^{-1/2}\),
we claim
\[
 \begin{split}
 \|[C',D']\|\lesssim_{\log} H_0^2\big(
   &J K_0^{-1-t_0}\delta_0^{-2}P_0^{1-t_0}
       +J^{g_0}P_0^{1-\sigma}\\
   &+J M^{-2\sigma}\delta_0^{-1/2}
       +J M^{-3\sigma}\delta_0^{-2}\big).                       \tag{6c}
 \end{split}
\]
The last three costs are those of (66b),(90b).
The leading matrices still commute **after** spatial
Fourier inversion by (49b). The change is in shifting
the high argument of \(C'\) by the explicit \(D'\)
plane \(\kappa\) of length \(P_1\). In the outer
correction argument \(\zeta+\kappa+r_D\), first remove
the coefficient shift \(r_D\) by its absolute first
moment at cost of the last term, as after (66b).
Only the argument of that multiplier is replaced.
The plane still contains the full shift. This order
of replacement lets us use the physical estimate.

In the remaining difference integrate the high derivative
along \(\kappa\) and remove its explicit linear factor.
Use the rectangles just described and now a full annulus
of size \(P_1\) on \(\kappa\). Scaled derivatives in
\(\kappa\) on the differentiated \(C'\) cost bounded
factors since \(P_1\lesssim D_1\ll J\delta_0\) by a
power. The full \(D'\) uses no near cutoff, so its own
derivatives on that annulus cost only the original
order \(J\). The two smooth coefficient factors in
the product can again be truncated below \(c_0J\theta\)
with arbitrary tails. The extra explicit shift
\(\kappa\) also leaves the test in the required enlarged
sector. In the separated series use \(C H_0 P_1^{1-t_0}\)
for the differentiated \(D'\) background and
\(C H_0 K^{-t_0}\) for the sector of the \(C'\) background.
This gives \(C H_0^2 J K^{-1-t_0}\theta^{-2}P_1^{1-t_0}\)
as desired. In particular no Hölder bound on a high
variation was used.

### Removing the groups

Partition \([\beta,0.78]\) into finitely many intervals
\([b_i,b_{i+1}]\) of mesh at most \(\Delta\). Use the
corresponding dyadic groups of Section 18 of the seventh
note and its order of elimination, highest first.
The first two powers in (6c) for a correction at level
\(i\) and the remaining principal terms through that
level are bounded by
\[
 \begin{split}
  1-b_i(1+t_0)+2f+b_{i+1}(1-t_0)
                 &\le 1-2\beta t_0+2f+\Delta(1-t_0),\\
  1-b_i(1+\sigma)+f/2+b_{i+1}(1-\sigma)
                 &\le 1-2\beta\sigma+f/2+\Delta(1-\sigma).
 \end{split}                                                     \tag{7c}
\]
For fixed \(d,t_0\) take \(\Delta\) sufficiently small.
At zero mesh the first power is strictly below \(1-2d\)
by (4c), and the second is below \(0.378\). In (5c)
the middle exponent is at most
\[
   1-\beta(17/28+0.74)+(1/2+0.74)f<0.408 .
\]
The last of (6c) has power \(1-3\beta\sigma+2f<0.246\).
The upper background tail has exponent at most \(0.4228\)
and the elementary band error has \(1-\sigma<0.393\).
All are below \(1-2d>3/7\). The near error has exponent
\(1-\beta t_0-f<1-2d\). The elliptic correction has
norm \(O(M^{-\sigma})\), so its products with the full
retained principal term cost at most \(C J M^{-2\sigma}\).

Apply (67b) as in Section 18 there. Explicitly start with
\(Y=(I+O)W\). At a stage \({\cal L}Y=D_{\le i}Y+F\)
replace \(Y\) by \(\exp(C_i)Y\). Equation (5c) and
the near term bound the error in \([{\cal L},C_i]+D_i\).
Use (6c) for the integrated commutator with \(D_i\)
and for taking \(D_{<i}\) outside the exponential.
The old source is multiplied by a uniformly bounded
operator. At the end
\[
      V=\exp(C_0)\cdots\exp(C_{m-1})(I+O)W,\quad
      \|V\|_2\lesssim B_J,\quad
      \|{\cal L}V\|_2\lesssim H_0^2 J^{k'} B_J                   \tag{8c}
\]
for a fixed \(k'<1-2d\) absorbing logarithms.
Choose \(k\) larger than \(k'\) and (35b), possible
by (4c), and close enough to \(1-2d\) that
\((k+d)\sigma>d\). Partition time by mass \(T\) of
\(H_0^2\) exactly as for (36b). In particular
\[
 \int_I\|\nabla P\|_\infty\lesssim T M^{1-t_0},\qquad
              JR\rho=J^{1-k-2d}\longrightarrow\infty .
\]
The packet source bound (3a) and the reconstruction
error (75b) now apply to \(V\). The following sections
address recovery of the original \(W\).

## 4. Preserving the matching branch in the inverse

The spatial count will use the transport derivative on
one branch. A displacement indexed by an arbitrary sign
after the packet decomposition would not suffice.

Let \({\cal E}_i\) be the column \(e_i(P(x),n_\zeta)\)
in left quantization with a real annular cutoff equal
to one on all broad correction bands and with a fixed
extra margin. At each physical time and for each group
use the frozen **scalar** symbol \(c_i\) of (63b) on
this branch, with its broad high input cutoff. Suppress
the group label. It contains the sign from (30b) and
is purely imaginary. Write \({\cal C}_i=c_i(x,D_x)\).
For \(C'\) the original group correction,
\[
 \begin{split}
  \sup_{|u|\le1}\|\exp(u{\cal C}_i)\|_{2\to2}&\lesssim1,\\
  \|C'{\cal E}_i-{\cal E}_i{\cal C}_i\|_{2\to2}
    &\lesssim_{\log} M^{-\sigma}\delta_0^{-1}
                         +M^{-2\sigma}\delta_0^{-2}
                          \lesssim J^{-0.20}.                   \tag{9c}
 \end{split}
\]
All partial groups satisfy the same estimates.

For the first line, (64b) with scalar symmetrizer one
uses only the symbol and its adjoint. A spatial moment
on the shell of size \((J/K)\theta^{-1}K^{-\sigma}\)
costs \(C(K+M^{1-\sigma})\), and a high derivative costs
\(C/(J\theta)\). Thus the adjoint error is bounded,
even \(o(1)\), by \(2f<\beta\sigma\). For the second
line replace \(C'\) by (63b), including its common
input cutoff, at the cost before (63b). The norm of
\({\cal E}_i\) is bounded by the smooth state majorants.
In the product with \({\cal E}_i\) on the right the shift
on the leading matrix costs \(M^{1-\sigma}/(J\theta)\)
relative to shell size. In the other order the shift on
\({\cal E}_i\) costs \((K+M^{1-\sigma})/J\). These follow
by the first derivative formula for the shifted left
symbol, using the unrestricted Fourier moments as in
(64b). In the resulting common symbol the column identity
is exact. This proves (9c), since \(\beta\sigma-f\ge
10/49>0.20\).

Denote the full inverse matrix product by \(S\) and its
scalar counterpart, with the same order and minus signs,
by \(S_i\). Integrating the difference through each
exponential using (62b),(9c), and telescoping, gives
\[
                   \|S{\cal E}_i-{\cal E}_i S_i\|
                              \lesssim J^{-0.20}.               \tag{10c}
\]
This approximation is used once on the entire reconstructed
input, before estimating the individual packet outputs.

### Reconstructing scalar inputs

Choose a smooth annular multiplier \(\psi\) equal to one
with margin on the original band, supported strictly
inside the plateau of the common high input cutoff of
all the corrections. Use sufficiently wide fixed margins
in their definition. We have
\(\|(1-\psi)V\|_2=O_A(J^{-A})B_J\) for every \(A\).
Indeed (72b) for a full group bounds the order \(l\)
frequency commutator by \(C_l J^{0.78l}\) up to logarithms
since \(g+\beta<0.73\) and \(1+f/2<0.78(1+\sigma)\).
This also holds for \(O\) by its elliptic bound and the
same shift moments. Apply (67b) and the product rule,
then use the separated-block argument after (73b)
with a gap comparable to \(J\). Equivalently use
a smooth cutoff with a gap inside the plateau on the
input and expand its commutators to arbitrary order.
We use the separated-block proof also for scalar operators
below. A scalar left symbol without an outer projection
has arbitrary operator tails beyond a slightly larger
annulus by the same spatial coefficient moments. In the
exponential, apply that observation to its leftmost
generator in \(\exp(u{\cal C}_i)-I=\int_0^u
{\cal C}_i\exp(v{\cal C}_i)\,dv\). This justifies the
bounded annuli in that argument.

Take the single fine grid of (75b), and use the notation
of (3a) without the preliminary coarse sector. Define
\[
           Z_i^{\rm rec}=\sum_{\alpha,c}h_{\alpha i c}
                                                   u_{\alpha i c}.
\]
For each sign this has \(L^2\) norm \(O(B_J)\).
For a fixed \(\alpha\), bounded overlap of the inner
partitions gives the square sum of the packet norms.
After multiplication by \(h_{\alpha i c}\) the output
still lies in an enlarged fine sector up to an arbitrary
\(L^2\) tail in that square sum. Indeed take a smooth
low-pass at \(c_1J\rho\) of each partition function.
The square sum over centers of the discarded functions
is pointwise \(O_m((JR\rho)^{-2m})\), by the rescaled
kernel argument of (75b) using the uniform derivatives
and compact support in the inner balls. Cauchy at each
point controls the sum of these products. Sum the
main terms by frequency overlap and the tails by Cauchy
in the \(O(\rho^{-1})\) directions. The instantaneous
square sum of packet norms is \(O(B_J^2)\) by (8c)
and the translated cutoff construction at that time.

In (75b) the reconstruction uses constant columns at
the centers. Replacing it by \(\sum_i{\cal E}_i Z_i^{\rm rec}\)
costs at most \(C\rho^{-1/2}(\rho+R^\sigma) B_J\) plus
arbitrary tails. First replace the center value by
\(e_i(P(x),n_\alpha)\) on each inner ball, costing
\(C R^\sigma\) there. Next the column symbol difference
on the enlarged sector has size \(C\rho\) with scaled
frequency derivatives, hence an absolute kernel majorant
of that mass. The broad column cutoff is one on these
bands. Apply the preceding per-direction bounds and
Cauchy. Finally insert \(\psi\) on the reconstructed
input to each column. The commutator with a column
costs \(C M^{1-\sigma}/J\), by its first absolute moment,
and \((1-\psi)V\) was already estimated. Thus
\[
     \left\|V-\sum_i{\cal E}_i\psi Z_i^{\rm rec}\right\|_2
                                    \lesssim J^{-d/2}B_J .
\]
Since \(SV=W+OW\), (10c) gives
\[
     \left\|W-\sum_i{\cal E}_i S_i\psi Z_i^{\rm rec}\right\|_2
                                    \lesssim J^{-d/2}B_J.       \tag{11c}
\]
At any output grid on the \(J\) annulus the square sum
of projected errors in \(L^\infty_x\) costs at most
\(C J\) times this \(L^2\) error by Bernstein and overlap.
Here the scalar operator \(S_i\) acts only on the packets
propagated with the corresponding \(\omega_i\).

## 5. The signed displacement and its derivative along a ray

Fix \(i\) and one physical time. In an inverse group
write \(G=-{\cal C}_i\). Away from the broad input cutoff
its symbol is homogeneous of degree one in the high
argument. Put
\[
        a(t,x,n)=-\mathrm i\partial_\zeta c_i(t,x,\zeta),
                   \qquad n=n_\zeta                              \tag{12c}
\]
using that homogeneous part. This is real and has degree
zero. With \(D_x=-\mathrm i\nabla\), the identity
\([x,G]=(-\mathrm i\partial_\zeta c_i)(x,D_x)\)
holds on inputs in the plateau. This fixes the sign
of the spatial displacement for \(\exp(uG)\).
Let \(L=J^{g+f-1}=M^{-1-\sigma}\delta_0^{-3/2}\)
up to fixed dyadic factors. Uniformly in the groups,
\[
 \begin{split}
       |\partial_n^j a| &\lesssim_{\log,j} L\delta_0^{-j},\\
       |\nabla_x a| &\lesssim_{\log} M L .                       \tag{13c}
 \end{split}
\]
For these pointwise statements freeze \(P\) at the
evaluation point. The symbol acting on the low frequency
\(\eta\) of size \(K\) and signed angle \(\theta\) has
size \(C/(K\theta^2)\) by (3)–(4). Further direction
derivatives cost \(C_j\theta^{-j}\), and common state
derivatives preserve the bound. The explicit Fourier
mass in this sector is at most \(C K^{-\sigma}\sqrt\theta\).
Spatial derivatives act on that plane at cost \(K\)
or on \(P\) at cost \(C M^{1-\sigma}\). Summing the
first derivative requires \(\sum_{K\gtrsim M}K^{-\sigma}
\lesssim M^{-\sigma}\), proving (13c).

The derivative that governs (2c) is much smaller than
the unrestricted spatial derivative. With the original
center velocity \(-v_i\) it obeys
\[
 \left|(\partial_t-v_i(P,n)\cdot\nabla_x)a(t,x,n)\right|
      \lesssim_{\log} M^{-\sigma}
                 + M^{-2\sigma}\delta_0^{-5/2}.                 \tag{14c}
\]
To check it, write the shell of (12c) as an integral
against \(\widehat U_K(\eta)\) with phase \(x\cdot\eta\)
and row symbol \(F_j(P,n,\eta)\) including the low
projection \(\ell_j\) of (2). The symbol has the size
in the preceding paragraph and its low frequency gradient
is bounded by \(C K^{-2}\theta^{-3}\), with a smooth
auxiliary cutoff on the \(K\) annulus. Insert a cutoff
equal to one on \(U_K\) before differentiating in time.

1. A derivative on the state in this row costs
   \(C M^{1-\sigma}\), by (6b) with the ordinary
   spatial and first time derivative bounds from the
   bootstrap, or directly from \(p_t=F^h(p)\partial_h p\)
   in \(H^{s-1}\) and projection through \(M\).
   Summing gives \(C M^{-2\sigma}\delta_0^{-3/2}\).
   For the error \({\cal L}U_K\) in (29b) use sector
   Cauchy with its \(L^2\) bound in place of the
   undifferentiated low norm. This costs \(K M^{-\sigma}\)
   relative to that norm, giving the same sum.
2. In \(F_j(P,n,D_x)\,\mathrm i A(P,D_x)U_K\)
   the inner coefficient shifts the low multiplier.
   At fixed \(x\) retain its Fourier plane and replace
   \(F_j(P(x),n,\eta+u_0)\) by \(F_j(P(x),n,\eta)\).
   The error uses the integral of the low derivative
   along \(u_0\). For each fixed shift and segment
   parameter, the eligible original \(\eta\)'s occupy
   a translated sector of area at most \(C K^2\theta\).
   Hence the mass of \(\widehat U_K\) there is at most
   \(C K^{-\sigma}\sqrt\theta\). The order \(K\) of
   \(A\) and the \(C M^{1-\sigma}\) absolute first
   moment of its smooth normalized coefficients give
   \[
         C K^{-1-\sigma}\theta^{-5/2} M^{1-\sigma}.
   \]
   This argument allows shifts larger than \(K\theta\).
   Summation gives the second term in (14c).
3. In the principal part after this replacement the
   matrix is at the same \(P(x),\eta\) as the low row.
   The derivative of the Fourier plane along the ray
   and the identity \(\ell_j A=\omega_j\ell_j\)
   give precisely \(\mathrm i(\omega_j(P,\eta)
   -v_i(P,n)\cdot\eta)\). By (4) this costs \(C K\theta^2\).
   The resulting sum of \(C K^{-\sigma}\sqrt\theta\)
   gives the first term of (14c). With the opposite
   velocity the last step would fail.

For a partial inverse with any upper cutoff, sum (12c)
over its groups to obtain \(B_t(x,n)\). Use this
**linear sum** as the displacement. Its use for the
ordered product is justified in Section 6. From (13c),
\[
     \|\nabla B\|_\infty\lesssim_{\log} ML,\qquad
     \|\partial_n B\|_\infty\lesssim_{\log} L/\delta_0 .
\]
Here \(g+f-1\le-69/98\), \(g+f-1+\beta\le-13/98\),
and \(g+2f-1\le-55/98\). We may take \(k<0.442\)
by choosing \(d>0.279\). Thus (1c) holds and the extra
test after (2c) holds since
\[
       (L/\delta_0) M^{1-t_0}/\rho
                      \le C J^{-55/98+(4/7)0.26+2/7}=o(1).
\]
The exponents of the two terms in (14c) are bounded
by \(-17/49\) and \(-33/98\), both strictly below
\(-2/7\). Integration along the original ray therefore
gives (2c), even with \(o(R)\) on the right. This proves
the geometric estimate for the proposed centers without
an assumption on the time derivative of the angular
Lipschitz constant.

## 6. Localization of the scalar exponential

We verify the translation assertion in (1c)–(2c).
The proof uses \(L^2\) moments of packets propagated in
the **exponential parameter**, with physical time fixed.
It avoids estimating an exponential by absolute powers of
its generator.

Take any partial inverse \(S_i(P_2)\) formed by cutting
all groups at a common upper dyadic \(P_2\le D_1\).
For a packet at \(X,n=n_\alpha\) at the given time put
\[
           z= X+B_t(X,n) ,
\]
where \(B_t\) uses precisely these partial groups.
Let \(U_\alpha\) be an enlarged fine multiplier and
unitary frozen propagator on a label as in (74b).
Its input and output are measured in \(L^2\).
The following bound holds for \(w\ge\rho\), with
\(\pi_{\nu,w}\) an output sector projector on the
annulus, also allowing a single whole annulus. For a
sufficiently large fixed \(C_*\) and all \(A>0\),
\[
 \left\|{\bf1}_{|x-z|>C_*R}\,
       \pi_{\nu,w}{\cal E}_i S_i(P_2)\psi
                h_{\alpha i c}U_\alpha\right\|_{2\to\infty}
                           \lesssim_A J^{-A}.                   \tag{15c}
\]
All estimates are uniform in the label and in the starting
time of the frozen propagator. A later step will address
the infinite sum over centers.

### A smaller initial ball and coarse frequency control

Write \(r_0=R J^{-\epsilon_1}\), where
\(0<\epsilon_1<\min(0.005,(1-k-2d)/4)\). Split the
inner partition function into \(O((R/r_0)^2)\) pieces
supported within \(C r_0\) of centers \(X_0\) within
\(C R\) of \(X\). Use a translated smooth partition
at this scale, giving uniform bounds \(C_m r_0^{-m}\)
on derivatives. Any polynomial count here is harmless
for the arbitrary tail in (15c). Define \(Z(0)\) by
applying \(U_\alpha\), one such piece, then \(\psi\)
to a unit input. The support before \(\psi\) and the
kernel moments of \(\psi\) give
\[
       \||x-X_0|^m Z(0)\|_2\lesssim_m r_0^m .
\]
Its frequency outside a fixed enlargement of the fine
sector has arbitrary \(L^2\) decay, by the rescaled
cutoff tail since \(Jr_0\rho\) grows by a power.
Its annulus is strictly in the plateau.

During any finite product of the partial exponentials,
including a partially traversed factor, the frequency
remains in the plateau and within \(C J^{-0.20}\)
of \(n\) up to arbitrary \(L^2\) tails. For radial
localization use the commutators in Section 4. For
directions, (87b) holds for the scalar generators
with the same proof, since the denominator is now
(4) and the sector estimates are unchanged. For
\(l=1\) the bound is \(C M^{-\sigma}\) up to logarithms.
For \(l\ge2\) the bound is at most a logarithmic
factor times \(J^{1-l}D_1^{l-1-\sigma}\), hence at
most \(J^{-0.22l}\) up to logarithms. By (9c) and the
exponential product rule these bounds with \(J^{-0.22l}\)
hold for the propagating product. Apply the separated
arc proof following (88b). The order \(l\) can be
taken arbitrarily high and \(0.20<0.22\).

This localization also applies to each fixed polynomial
in \(x-X_0\) times the propagated \(Z\), with a slightly
larger frequency support. Indeed the crude spatial bounds
(71b) for each scalar generator and exponential follow
by differentiating the high symbol, as checked just below.
Together with the initial moments they give polynomial
upper bounds at all orders about \(X_0\). The part cut
off outside the preceding frequency region also has
polynomial upper bounds on these moments, by the product
rule for smooth cutoffs. Its unweighted norm decays
arbitrarily fast, so Cauchy with twice the moment order
gives arbitrary decay of each weighted norm there.
Multiplication by a polynomial preserves the support
of the retained part in frequency. These observations
also hold for a center at bounded distance from \(X_0\).

### Centered moments during a group

For \(u\in[0,1]\) traversing a group let
\(Z'=G Z\) and let \(Y\) start at the preceding group's
final center, initially \(X_0\). Set \(Y'=a(t,X_0,n)\)
for the present group, evaluating at the **same** \(X_0\)
in every factor. Thus \(|Y-X_0|\lesssim_{\log}L\)
and the final center is \(X_0+B_t(X_0,n)\).
Uniformly in this traversal we claim
\[
                  \||x-Y|^m Z\|_2\lesssim_m r_0^m
                                  \quad(m=0,1,\ldots).           \tag{16c}
\]
The case \(m=0\) follows from (9c). For the derivatives
of \(G\), the unrestricted band operator estimate is
\[
    \|\operatorname{ad}_x^j G\|_{2\to2}
                   \lesssim_{\log,j} J^{g-j(1-f)} .             \tag{17c}
\]
Here mixed coordinate commutations are allowed. Each
derivative costs \(C/(J\theta)\) on a shell, also
at the high cutoff, and (32b) bounds that shell.
The cutoff is on the high input, so a commutator with
\(x\) at fixed spatial shift has precisely this derivative.
This proves (17c) and by the bounded exponential formula
the crude moments used above. For \(j\ge2\) the right
side is \(o(r_0^j)\). Indeed \(k+d<1-d<0.721\)
and \(1-f-g/2\ge 6/7-15/196>0.78\).

For the first commutator applied to a weighted input
\(F=(x-Y)^\lambda Z\), use the coarse frequency
localization. In the plateau \([x,G]\) has symbol (12c).
The difference of this symbol from multiplication by
\(a(t,x,n)\), restricted to the coarse angular sector,
has operator norm
\[
              \lesssim_{\log} L J^{-0.20}/\delta_0 .
\]
To see this, on the rectangle \(J,J^{1-0.20}\) the
zeroth bound follows by the mean value formula in the
angle. Every positive derivative of direction in
rescaled coordinates has size \(O_j(J^{-0.20})\)
on that rectangle. Apply (13c) and the chain rule,
using \(J^{-0.20}/\delta_0\ll1\), and the ordinary
scaled annular cutoffs. Inverting the symbol gives a
common integrable kernel majorant of the indicated mass.
No spatial derivative of \(F\) is needed. Off this
frequency support the arbitrary weighted tails suffice.
It follows that
\[
 \begin{split}
     \|([x,G]-Y')F\|_2
       \lesssim_{\log}{}&
       (L J^{-0.20}/\delta_0+ML^2)\|F\|_2\\
       &+ ML\,\||x-Y|F\|_2+O_A(J^{-A}) .                        \tag{18c}
 \end{split}
\]
The spatial comparison is just (13c) and
\(|x-X_0|\le|x-Y|+O_{\log}(L)\).
The two lengths in parentheses are \(o(r_0)\), since
their powers are at most \(-69/98-0.20+1/7<-0.76\)
and \(-138/98+4/7<-0.83\), while \(k+d+\epsilon_1<0.726\).
The coefficient \(ML\) decays by a power.

For each monomial of degree \(m\), differentiate
\((x-Y)^\lambda Z\) and move \(G\) to its left.
Commuting all remaining powers of \(x-Y\) to the right
gives first-order terms
\[
   \sum_j\lambda_j([x_j,G]-Y'_j)(x-Y)^{\lambda-e_j}Z
\]
and constant multiples of commutators of order \(j\ge2\)
on weights of degree \(m-j\). The latter cost
\(O(r_0^m)\) by (17c) and induction. In (18c) the
only term at order \(m\) is multiplied by the bounded
coefficient \(O_{\log}(ML)\). Duhamel with (9c) followed
by Gronwall for the sum at that order proves (16c),
first in one group, then across the fixed finite product.
These calculations can be performed on smooth frequency
localized inputs by the commutator identities, and the
operator bounds pass by density. In particular there is
no factor \(\exp(CJ^g)\).

### Rows and the infinite set of centers

The final center used in (16c) differs from \(z\) by
\(O(R)\), uniformly in the subdivision, by (13c).
The outer \({\cal E}_i\) has \(L^2\) spatial commutator
bounds \(C_m J^{-m}\), by its smooth scaled frequency
derivatives. Those of the final projection from \(L^2\)
to \(L^\infty\) cost \(C_m J(Jw)^{-m}\) by Fourier
area. The product rule and (16c) now bound the output
with the \(m\)-th power of distance to the final
subcenter by \(C_m J r_0^m\), since \((J\rho)^{-1}
\ll r_0\). Outside \(C_*R\) we can divide by distance
\(\gtrsim R\). Taking \(m\) large absorbs the number of
subdivisions and proves (15c).

In fact the tail at evaluation point \(x\) is bounded by
\[
                C_A J^{-A}(1+|x-X|)^{-3}
\]
in row norm there. Use three additional moments at
\(|x-X|\ge1\), where \(L=o(1)\) gives comparable
distances for large \(J\). Thus deleting the output
of each label outside its moved ball has a summable
cost even on a direct sum of infinitely many labels.
The sum in \(c\) of \((1+|x-X|)^{-6}\) is \(O(R^{-2})\)
by the bounded density of the original centers.
The number of directions, output sectors, groups and
time intervals is at most polynomial in \(J\). Cauchy
on the direct sum or (3a) therefore absorbs all these
tails, with any desired power left over.

## 7. The time estimate after inversion

Telescope \(S_i(P_2)\) from \(P_2\simeq J^{0.70}\)
to the full inverse, doubling through the dyadic bands.
The first term has bounded norm. For each difference
\[
        A_i(P_2)=S_i(P_2)-S_i(P_2/2),\qquad
        \|A_i(P_2)\|\lesssim_{\log}
                       m(P_2)=J^{1+f/2}P_2^{-1-\sigma},         \tag{19c}
\]
use (32b),(9c) in the difference formula of (85b).
The spatial cutoff now depends on \(P_2\). For a
difference take the union of both output balls before
deleting the tails. They may in fact be replaced by one
enlarged ball using the center for \(P_2\). By (13c)
restricted to the added bands, the discrepancy of the
two translations is at most
\[
        C_{\log} P_2^{-1-\sigma}\delta_0^{-3/2}=o(R).
\]
The power is bounded by \(-0.70(1+17/28)+3/14<-0.91\).
Apply (15c) separately to the two tails. On the retained
ball the original difference is unchanged, so (19c)
is still available. Separating the two main outputs
at this step and estimating each on its own could
lose the small factor \(m(P_2)\).

For the first term use effective width \(W_2=C\rho\),
and for a difference use
\[
             W_2=C(\rho+J^\epsilon P_2/J),\qquad
                       0<\epsilon<1-d-0.70 .
\]
Here \(\epsilon\) can be chosen below \(0.005\).
Before spatial restriction the row of the first term
has size \(C J\sqrt{\rho}\), and the row of a
difference costs at most logarithms times
\(C J\sqrt{W_2}\,m(P_2)\). Both have arbitrary decay
if the enlarged input sector of width \(W_2\) misses
the output sector. To verify this, the angular moments
in Section 6 obey the stronger \(C_l(P_2/J)^l\)
bounds up to logarithms for factors through \(P_2\),
since \(\beta\sigma>0.30\) and
\(1+f/2<0.70(1+\sigma)\). Apply the separated arc
argument of (87b)–(88b). The column \({\cal E}_i\)
preserves this conclusion by its state frequency
moments at \(M\ll J^{0.70}\). Its low shifts stay
within a small extra enlargement and its higher
shifts have arbitrary decay. The input multiplier
\(\psi\) is radial and the initial product with the
inner partition has the fine sector tails of (74b).
On the enlarged sector use Fourier area and (19c)
or the first term bound. On the remainder use the
full output projection and arbitrary \(L^2\) decay.
Multiplying rows by the spatial indicator preserves
these pointwise estimates without requiring frequency
localization *after* that multiplication.

Fix the sign, inverse term and output sector in the
synthesis proof of (6a). The inputs form a direct sum
of label spaces. For \(x,t,y,s_0\) only the labels
present at both moved balls contribute to the kernel
of the composition with its adjoint. Sections 1 and 5
give the bound \(C\min(\rho^{-1},1+T/|t-s_0|)\) on
their number. Cauchy on each label uses the square
of the row bound. Consequently the first term has
the operator bound in (6a) on the labels meeting
the output sector. A difference has the extra cost
\(\lesssim_{\log}m(P_2)\sqrt{W_2/\rho}\).
For nonmeeting labels use arbitrary row decay and
the same count. The time kernel bound is integrable
with mass \(O(T(1+|\log\rho|))\) after removal of the
row factors. It applies also to any common starting
time on a shorter interval. As in (6a), one may test
against \(L^2_t L^1_x\). All cutoffs can be taken
measurable and the rows before deletion are smooth.

Summing squares in the output sectors of width \(w\)
adds a factor at most \(C\sqrt{1+W_2/w}\) in norm, by
overlap on the **input label** side. The total extra
cost for each difference is thus bounded as in (86b)
by
\[
      C_{\log} m(P_2)\left(1+\frac{J^\epsilon P_2}{J\rho}\right).
\]
Both powers decay already at the lower cutoff, since
\(1+f/2-0.70(1+\sigma)<0\) and
\(\epsilon+0.70-1+d<0\). Both decrease with \(P_2\).
Duhamel with (3a) on the sources of \(V\), then the
square sum over the \(O(T^{-1})\) intervals and the
error in (11c), prove for the original state or variation
\[
 \left(\sum_\nu\|\pi_{\nu,w}W\|_{L^2_t L^\infty_x}^2\right)^{1/2}
       \lesssim J^{1-d/2}(1+\log J)^{1/2} B_J ,
                   \qquad \rho\le w\le 1 .                      \tag{20c}
\]
Only the estimate of a smooth dyadic band has been
changed. The time norm is in the original time coordinate.

## 8. Energy consequence and the next equality

At \(0.74\) the polynomial (8a) has value
\(3.3152-5.48\sigma<0\) for \(\sigma\ge17/28\).
The original iteration reaches this input as after (39b)
using \(2d<0.55<\sigma\) in that iteration. By (20c)
on the whole state annulus, the next input may be any
\[
          t_1<\sigma+1/7+(3/10)(t_0-3/4).
\]
Indeed \(\sum_J J^{t_1-\sigma-d/2}(1+\log J)^{1/2}\)
converges for \(d\) sufficiently near \(d_{\rm lim}\).
The increase in the strict upper bound over \(t_0\)
is at least \(\sigma-17/28>0\) up to \(3/4\).
Finitely many steps reach \(3/4\). At this value use
(20c) on the original state and variation with \(d\)
arbitrarily close to \(2/7\) from below.

For the energy calculation return to the notation of
Sections 1–6 and 10 of the seventh note. Choose
\[
        3/4<\tau<\min(0.754,\sigma+1/7),\qquad
            1-\tau<a<1/4,\qquad b=4/5.
\]
Here \(a\) is the angular exponent of the energy weights.
Take the final \(d\) with \(d/2>\tau-\sigma\).
Then \(1-\sigma-a-d/2<0\), so (4b),(5b) hold.
For the exponents in the last table of Section 16
there, substitution of \(17/28,3/4,1/4\) gives
the following strict bounds by monotonicity.

| Term | Upper bound |
|---|---|
| Near projection tail | \(-0.017\) |
| Low commutation | \(-0.044\) |
| Large angular subdivision | \(-0.035\) |
| Both powers on the first line of (22b) | \(-0.042\) |
| First closure using (41b) | \(-0.007\) |
| Remaining input residuals | \(-0.082\) |

The inequalities in (3b),(18b) follow from the strict
choices of \(a,\tau\). Also \(\gamma<0.292\) in (22a)
and \(\gamma+b\tau<1\). Thus (23b) holds for the ordinary,
higher and slowly increasing weights and for the variation.
Together with (94b) this gives the proposed range
\[
                            73/28<r\le 11/4 .                    \tag{21c}
\]
The solution implication is stated below. No uniformity
as \(r\) approaches the lower boundary has been used.

The three constraints in (4c) imply, even allowing
\(\beta,f\) to vary,
\[
       3d<2\beta t_0,\qquad
               d<\frac{2t_0}{3(1+t_0)} .                       \tag{22c}
\]
The second bound is increasing and equals \(2/7\)
at \(t_0=3/4\). At \(\sigma=17/28\) this strict update
again cannot cross \(3/4\). The two terms which impose
\(d<\beta t_0-f\) are the high displacement in (5c)
and the shift by the explicit \(D'\) plane in (6c).
They both differentiate the high argument of the
diagonal quotient.

## 9. Separating the two background waves

There is additional information in the two high-argument
shifts of Section 8. A shift nearly parallel or antiparallel
to the large argument differentiates mainly in the radial
direction. A shift at a substantial angle comes from two
background waves with different spatial directions, allowing
a transverse flux estimate. This part uses Section 4 of the
sixth note, which was independent of its energy argument.
We will need a modification of (11a). We first describe
the scales and prove the modification.

For the first application take
\[
 \begin{gathered}
       \sigma_8=381/628<\sigma\le17/28,\qquad
       \beta=88/157,\quad f=24/157,\quad d_8=45/157,\\
       d_{\rm lim}=d_8-(3/5)(3/4-t_0),\quad
       0.74\le t_0\le3/4,\qquad
       g=1-\beta(1+\sigma)+f/2 .
 \end{gathered}                                                   \tag{23c}
\]
Use the same definitions of \(M,\delta_0,D_1,d,k\)
as in Section 2 with these exponents and choose \(d>0.280\).
Here and below dyadic endpoints can be changed by fixed
factors independent of \(J\). The scales for the two
background waves are as follows. The proof of (25c)
will allow all \(0.557<\beta<0.561\),
\(0.152<f<0.156\), \(0.6065<\sigma<0.608\).
\[
   M\lesssim K\lesssim D_1,\qquad
    J^{0.34}\lesssim P_1\lesssim K J^\Delta,\qquad
        P_1\lesssim D_1,\quad 0<\Delta<0.001 .
\]
Put \(N_0=\max(K,P_1)\), \(D_0=\min(K,P_1)\) and take
\[
   \delta_0\lesssim\theta\lesssim J^{-0.09},\qquad
        J^{-0.06}\lesssim S_0\lesssim1 .                         \tag{24c}
\]
Here \(S_0\) is an angular separation. The first input
uses sectors of width \(C\theta\). A second sector of
width \(c S_0\) is separated from that first sector
**and its reflection** by distance comparable to \(S_0\)
to the nearer of the two. Take \(c\) sufficiently small.
One can split into the two orientations with the same
estimates. The upper bound on \(\theta\) ensures
\(\theta\ll S_0\). Both frequencies refer to the same
smooth state.

### The product needed in the operator estimate

Let \(L_{K,\theta,\alpha}\) denote a smooth projection to
such a first sector, with uniformly bounded normalized
derivatives in its rectangle, also allowing a translation
by at most \(B/(K\theta)\). Similarly let \(L_{P_1,S_0,\lambda}\)
be a second projection with translation up to \(B/(P_1 S_0)\).
Here \(B\ge1\) may include Fourier series indices. We allow
order-zero matrix factors with the same scaled bounds.
For each choice of these lengths and widths we claim
\[
 \begin{split}
 &\left\|\sup_{\alpha,\lambda}
       \|(L_{K,\theta,\alpha}U_K)
               (L_{P_1,S_0,\lambda}U_{P_1})\|_\infty
                                                 \right\|_{L^2_t}\\
 &\quad\lesssim C_B\,
       K^{-\sigma}P_1^{-\sigma}
       N_0^{(1-t_0)/2} S_0^{-(1+t_0)/2}
                 \big(K^{-1/2}+\theta^{1/2}P_1^{-1/2}\big) .
                                                                    \tag{25c}
 \end{split}
\]
Use the supremum on the indicated separated pairs,
and componentwise products or the product of vector
lengths. Constants \(C_B\) grow at most polynomially
in \(1+B\) for a fixed finite number of symbol bounds.
The same statement holds for any of the smooth annular
pieces of \(p\), by the fixed \(\Pi\) multiplier.
An annular derivative costs its frequency.

A direct use of (11a) on every fine sector followed by
a sum of individual bounds loses a multiplicity.
The fine commutator can also cost \(K^{1-t_0}\theta^{-t_0}\)
instead of \(K^{1-t_0} S_0^{-t_0}\). We estimate a
coarse density before inserting these fine projections.

### Coarse equations with the state time norm

For \(D=K,P_1\) put \(P^D=P_{\le D}p\) and
\(b_D=\epsilon_0 D^{-1-\sigma}\). On an original
smooth annular background band,
\[
   \|(\partial_t-\mathrm i A(P^D,D_x))U_D\|_2
                         \lesssim H_0 D^{1-t_0} b_D .            \tag{26c}
\]
The background restriction matters. In the commutator
with a band projection, the terms with coefficient
frequencies \(\ll D\) and input comparable to \(D\)
cost \(D^{-1} H_0 D^{1-t_0}\) times \(D b_D\)
by the first kernel moment. For the commutator term with
coefficient frequencies \(\gtrsim D\) after projecting
the input, the coefficient tail costs \(C H_0 D^{-t_0}\)
in the supremum norm. For the projection of the product
with such a high coefficient, sum over its bands \(F\gtrsim D\).
Use \(\epsilon_0 F^{-1-\sigma}\) in \(L^2\) on the
coefficient by smooth composition, and \(C H_0 F^{1-t_0}\)
in the supremum norm on the differentiated input through
\(C F\). A larger input cannot reach the projection.
The sum is bounded by the right hand side of (26c).
Replacing the state in the remaining generator by \(P^D\)
costs \(C H_0 D^{-t_0}\) before its order. This proves
(26c) for the actual finite sum form in (2).

Divide each band into coarse sectors \(\gamma\) of width
\(c_1 S_0\) with \(c_1\) a sufficiently small constant.
Write \(V_{D,\gamma}\) for the projected vector.
As in (12a) let \(u_{D,\gamma,i}\) be its actual row
\(\ell_i(P^D(x),D_x)V_{D,\gamma}\) with a final slightly
enlarged sector projection. Use the broad annular extension
of \(Q_{D,i}=\omega_i(P^D(x),D_x)\) there. With
\(E_{D,\gamma,i}=(\partial_t-\mathrm i Q_{D,i})u_{D,\gamma,i}\),
\[
 \begin{split}
   \|Q_{D,i}-Q_{D,i}^*\|_{2\to2}
                         &\lesssim H_0 D^{1-t_0},\\
   \left(\sum_{\gamma,i}\|E_{D,\gamma,i}\|_2^2\right)^{1/2}
                         &\lesssim H_0 D^{1-t_0} S_0^{-t_0} b_D .
                                                                    \tag{27c}
 \end{split}
\]
Indeed \(\|\partial P^D\|_\infty\lesssim H_0 D^{1-t_0}\)
by (6b) with \(t_0\) in place of \(\tau\).
The adjoint, row derivative and two generator product
errors of (12a) follow with this cost by the first
annular kernel moment. For the sector commutator before
the row, split the coefficient below \(c_2 D S_0\)
with \(c_2\) small. The lower part allows an enlarged
input sector by support. Its derivative costs
\(C H_0(D S_0)^{1-t_0}\), with kernel moment
\(C/(D S_0)\) on the projection. For the upper part
use \(C H_0(D S_0)^{-t_0}\) in supremum norm, square
summing the output projections of the common product
in one order and the differentiated sector inputs in
the other. The last sector projection after the row has
the same individual commutator bound by the absolute
kernel moment of order \(t_0\), now acting on the family
of rows which already square sums. This proves (27c)
with (26c). We did not use an \(H^s\) norm on a variation.

Put
\[
                 T_0=N_0^{-(1-t_0)} S_0^{t_0}.
\]
Partition the time interval by mass \(T_0\) of \(H_0\).
On each piece \(I_0\), of length at most \(T_0\),
there are numbers \(b_{D,\gamma,i}\) with
\[
   \|u_{D,\gamma,i}\|_{L^\infty(I_0;L^2)}
      +\int_{I_0}\|E_{D,\gamma,i}\|_2\,dt\le b_{D,\gamma,i},
         \qquad \sum_{\gamma,i} b_{D,\gamma,i}^2
                                               \lesssim b_D^2 . \tag{28c}
\]
Use the initial row norms at the left endpoint, Minkowski
on (27c), and the scalar \(L^2\) differential inequality
with its integrable adjoint error. This step gives the
square sum of the individual suprema.

### A strip estimate for the coarse densities

For a permitted pair of coarse sectors take any two
signs \(i,j\), and write \(u,v\) for the corresponding
two rows in (28c). Let \(e\) be the normalized difference
of signed directions, second minus first. Its denominator
is bounded below by \(c S_0\). Put
\[
       R_0=T_0,\qquad h_0=A_0((K\theta)^{-1}+(P_1 S_0)^{-1}),
\]
with \(A_0\) a sufficiently large fixed constant.
Here \(R_0^\sigma+D_0^{-\sigma}\ll S_0\) and
\(h_0\ll R_0\) by powers. Indeed \(R_0\lesssim J^{-0.139}\),
\(R_0\gtrsim J^{-0.248}\), \(D_0\gtrsim J^{0.34}\) and
\(h_0\lesssim J^{-0.28}\). We also have
\(D_0 h_0\ge c A_0/S_0\), since \(\theta\lesssim S_0\).
By (4a) the central velocities obey
\[
   (v_{P_1,j}(y)-v_{K,i}(x))\cdot e\ge c S_0
                              \quad\text{for } |x-y|\le 2R_0 .
\]
Use the positive definite Schur complement at a common
state and then the \(C^\sigma\) state difference error.
There is **no** uniform upper bound \(C S_0\) for the
relative speed for all sign choices. This is why we
use \(R_0=T_0\), allowing a cutoff derivative at the
full bounded velocity.

Use the current preceding (15a) with this \(R_0,h_0\),
a nonnegative smooth cutoff \(\chi\) equal to one
inside the unit ball and supported in the double ball,
and \(K_{h_0}(s)=h_0^{-1}(1+(s/h_0)^2)^{-1}\).
The conclusion is
\[
  \int_{I_0}\iint \chi((x-y)/R_0)K_{h_0}(e\cdot(x-y))
        |u(t,x)|^2 |v(t,y)|^2\,dx\,dy\,dt
           \lesssim S_0^{-1} b_{K,\gamma,i}^2 b_{P_1,\gamma',j}^2 .
                                                                    \tag{29c}
\]
For the changed parameters the proof of (17a) goes as
follows. Differentiate the form with multiplier
\(\chi((x-y)/R_0)\arctan(e\cdot(x-y)/h_0)\).
The adjoints and sources are integrable with the indicated
product of squared bounds by (27c)–(28c). The term with
the derivative of \(\chi\) costs \(C/R_0\) times this
product before integration. In the term with the positive
weight in (29c), replacing the velocity operator by the
central velocity uses the enlarged rectangle of width
\(c_1 S_0\). Its difference kernel has mass \(C c_1 S_0\)
with \(m\)-th moments costing \(C_m(c_1 D S_0)^{-m}\)
relative to that mass. Thus the weighted estimate (16a)
costs \(C c_1 S_0\) times the density and
\(C/(D R_0 h_0)\) times the norm product, since
\(c_1D h_0 S_0\gtrsim1\) after choosing \(A_0\).
The Taylor error in the broad generator commutator
costs \(C/(D h_0)\) times the density plus
\[
        C\big(1/(D^2R_0h_0^2)+1/(D R_0h_0)+1/(D R_0^2)\big)
\]
times the norm product as in (16a)–(17a). The latter
is \(O(1/R_0)\). None of these estimates needs an
upper bound \(C S_0\) on the central velocity difference.
Take \(c_1\) small and then \(A_0\) large for absorption
by the lower bound \(c S_0\). Since \(|I_0|\le R_0\)
the remaining terms are integrable as required.

### From densities to the supremum over narrow projections

For each coarse input recover the original vector by
\(\sum_i e_i(P^D(x),D_x)u_{D,\gamma,i}\) up to an
\(L^2\) error at most
\[
                C (D S_0)^{-\sigma}\|V_{D,\gamma}\|_2 .        \tag{30c}
\]
Use broad annular column cutoffs equal to one on the
row support. The removed part of the row satisfies
(13a) by the gap of size \(c D S_0\) in the projection
and the absolute coefficient tails. For a row and
column at the same spatial point the sum is the
identity. In their operator product the displacement
of the row coefficient costs \(C D^{1-\sigma}|z|\)
at displacement \(z\), by the ordinary state bound,
and the column kernel gains \(D^{-1}\). This gives
(30c). Each fine projection uses only boundedly many
coarse inputs with the stated separation after a
fixed subdivision. We can use (30c) before this
fine projection.

Consider the product at a common spatial point \(x_*\).
For the two main inputs apply Cauchy to their reproducing
kernels after the columns. The column kernels have a
common majorant of mass \(C\) and length \(C/D\)
with arbitrary polynomial decay. Thus the squared product
is bounded by the integral of \(|u(x)|^2|v(y)|^2\)
against a nonnegative kernel bounded for each fixed \(m\) by
\[
 C_{B,m} K^2\theta\, P_1^2
    (1+K\theta|x-x_*|)^{-m}
    (1+P_1 S_0|y-x_*|)^{-m}.
\]
For Cauchy itself use the bounded absolute masses of the
original rectangular kernels. The displayed radial majorants
are only taken **after** Cauchy. The translations are
allowed by increasing the constants by powers of \(1+B\).
Since \(h_0\) dominates both lengths, on \(|x-y|\le R_0\)
the bound is at most
\[
 C_{B,m} K^2\theta P_1^2 h_0 K_{h_0}(e\cdot(x-y)).
\]
Outside that ball the kernel supremum has arbitrary
decay by \(h_0/R_0\ll1\). The bound is independent of
\(x_*\) and of the fine projection within the coarse
sectors, even when their maximizing choices change
with time. Sum over the coarse pairs and signs using
(28c),(29c). Over all \(O(T_0^{-1})\) pieces this gives
the squared bound
\[
  C_{B} K^2\theta P_1^2 h_0\, S_0^{-1}T_0^{-1}
                               b_K^2 b_{P_1}^2 .
\]
In this formula the two terms of \(\theta h_0\)
are \(C/K\) and \(C\theta/(P_1 S_0)\). To obtain
(25c) without the extra \(1/S_0\) on the latter,
keep the area \(C P_1^2 S_0\) of the second sector
in the kernel supremum above. The same mass and
length statements hold by rescaling its rectangle.
This gives \(\theta S_0 h_0\lesssim 1/K+\theta/P_1\).

Finally (30c) in either input, by Bernstein on the
first sector and the second annulus after projection,
costs at most
\(C K^{-\sigma}P_1^{-\sigma}\sqrt\theta(D_0 S_0)^{-\sigma}\).
The instantaneous \(L^2\) bounds for the two vectors
suffice, including for the terms with both errors.
Using whole-annulus Bernstein on both inputs could
lose the \(\sqrt\theta\) needed at large \(K/P_1\).
For \(D_0=P_1\) use
\((P_1 S_0)^{-\sigma}\lesssim
P_1^{-1/2} S_0^{-(1+t_0)/2}\)
and the term \(\theta^{1/2} P_1^{-1/2}\).
For \(D_0=K\) use the first term directly.
These estimates use \(\sigma>1/2\) and
\(\sigma<(1+t_0)/2\). This proves (25c).

## 10. Applying the flux bound to the two high shifts

In (5c) and (6c) one may bound the high displacement
terms in \(L^1_t\) of operator norm. In the proof of (8c)
one must then change the partition. We specify this
after the estimates. In this section we allow both (23c)
and the parameters of Section 12 below.

### Linearizing the high displacement

Use first-order Taylor expansion at the **undisplaced**
high argument. For the input-generator displacement of
(5c) the shift is a coefficient frequency of \(A(P,D_x)\).
For (6c) use the explicit \(D'\) plane after removing
its coefficient shift as in Section 3. The second derivative
bound on the shell is \(C/(J K\theta^3)\), including
the high cutoffs. Unrestricted moments suffice for the
quadratic error. Sum, respectively,
\[
      C K^{-1-\sigma}\theta^{-3}
                       (M^{2-\sigma}+P_1^{2-\sigma}).
\]
The second summand is for (6c), where
\(P_1\lesssim K J^\Delta\) by the order of the groups.
The exponent after summation is at most
\((1-2\sigma)\beta+3f+(2-\sigma)\Delta<0.352\).
This Taylor bound also holds through the smooth band edges.

In the first-order term of (5c) the differentiated
coefficient is exactly \(d A(P,\zeta)[\partial_x P]\).
This uses the full spatial shift in the Taylor term,
so no projection of the nonlinear coefficient must
be factored through that derivative. In (6c) the
derivative lands on the explicit \(P_1\) background
of \(D'\). Thus in both cases there are two explicit
bands of sizes \(K\) and \(P_1\). For \(\partial_x P\)
the latter runs through \(M\), including the bottom
ball. The high argument of the other tensor is still
\(\zeta\). Coefficients are smooth functions of the
common state \(P\).

Use (5c)'s physical estimate on \(\theta\gtrsim J^{-0.09}\).
Its power is at most \(1-2\beta t_0+0.18+\Delta(1-t_0)\),
below \(0.357\). For \(P_1\lesssim J^{0.34}\) on any shell
the physical estimate costs exponent
\[
         1-\beta(1+t_0)+2f+0.34(1-t_0).                         \tag{31c}
\]
At \(3/4\) this is below \(0.423\) by \(\beta>0.557\)
and \(f<0.156\). As \(t_0\) decreases the power increases
with slope \(\beta+0.34<1.2\) in \(3/4-t_0\). Thus it is
strictly below \(1-2d\) for both parameter choices.

### Radial and transverse differentiation

On the remaining shells write \(n\) for the high direction
and \(\kappa\) for the second explicit frequency. Separate
\(\kappa\) into the cap about the two axes \(\pm n\) of
width \(C J^{-0.06}\) and the dyadic complementary shells
of width \(S_0\) in (24c). Use a smooth partition, splitting
each shell into a bounded number of sectors of width
\(c S_0\) relative to the high sector. For the inner
cap set \(S_0=J^{-0.06}\). Use fine large sectors
of width \(c'\theta\) and corresponding signed \(K\)
sectors of width \(C\theta\). There are boundedly many
choices of each low label per large one at fixed angles.
The total derivative cost, including the other order
\(J\) generator, is
\[
                          C J K^{-1}\theta^{-2}P_1 S_0 .        \tag{32c}
\]
Indeed in the component along the high axis, a derivative
costs \(C/J\) relative to the quotient size, by the scaled
rectangle bounds on (30b). The transverse component
of \(\kappa\) is at most \(C P_1 S_0\), and the transverse
derivative costs \(C/(J\theta)\). Since \(\theta\ll S_0\)
these bounds give (32c), also with scaled derivatives
in the three rectangles. For the transverse factor on
the second rectangle use coordinates resolved about its
own central direction. The component transverse to the
high axis and its positive scaled derivatives are all
\(O(P_1 S_0)\). The matrix of \(D'\) is smooth in its
second direction, since its angles were left uncut.

For the inner cap use the physical argument of Section 3.
The exponent is at most
\[
           1-2\beta t_0+2f+\Delta(1-t_0)-0.06.
\]
It is below \(0.417\) at \(3/4\), with slope
\(2\beta+\Delta<1.2\) in \(3/4-t_0\).
For every other shell the signed \(K\) sector and the
second sector are separated even after reflection as
required in (25c). Use (25c) on the **product** in the
Fourier series on the input rectangles. At each time
bound the product in supremum norm uniformly over
sector labels before Cauchy on the remaining high
input and high test. Spatial coefficient frequencies
above \(c_0 J\theta\) cost arbitrary tails as in Section 3.
The explicit planes are also \(\ll J\theta\), so bounded
overlap of those large sectors is available. Each separated
factor carries a translation controlled by its Fourier
index in the units of (25c). The polynomial constants
there are absorbed by taking sufficiently many scaled
derivatives of the smooth multiplier. This justifies
taking the time norm after the sector sum. It avoids
interchanging a time integral with a maximum in the
wrong direction.

By (25c),(32c) and the bounded time length, the \(L^1_t\)
operator cost on these shells is at most
\[
 C J K^{-1-\sigma}P_1^{1-\sigma}
           N_0^{(1-t_0)/2}\theta^{-2} S_0^{(1-t_0)/2}
                  (K^{-1/2}+\theta^{1/2}P_1^{-1/2}).            \tag{33c}
\]
In the first term use \(P_1\lesssim K J^\Delta\). In the
second use \(P_1\gtrsim J^{0.34}\), since \(1/2-\sigma<0\).
Summing absolutely up to logarithms gives the two powers
\[
 \begin{split}
     &1-\beta(2\sigma+t_0/2)+2f+ \Delta,\\
     &1-\beta(1+\sigma-(1-t_0)/2)
                +0.34(1/2-\sigma)+3f/2+\Delta .                  \tag{34c}
 \end{split}
\]
The second is below \(0.38\). This calculation bounds the
high shift whenever
\[
                       d+f<\beta(\sigma+t_0/4) .                \tag{35c}
\]
Choose the mesh sufficiently small **after** choosing
the strict exponents, so as to absorb the \(\Delta\)
in the first line.

### Partition for the operator errors

For clarity let \(J^\ell\) be a common strict bound
for the powers in (34c) and the other source estimates
at this stage, with \(\ell<1-2d\) and slack for logarithms.
For each of the finitely many collected operator errors
\(R_j(t)\) controlled only in time, add
\(J^{-\ell}\|R_j(t)\|_{2\to2}\) to \(H_0^2\) in the
partition used in (8c). The resulting nonnegative density
\(H_J\) has bounded integral independent of \(J\).
One may equivalently use the measurable product majorants
in the Fourier series. The exponential bounds in (67b)
are uniform at each physical time. Thus the proof now
gives a pointwise source \(C H_J J^\ell B_J\), after
including any errors of the remaining types with the
same property. Partition by mass \(T\) of \(H_J\).
The new partition can depend on \(J\). It still has
\(O(T^{-1})\) pieces, \(|I|\le T\), \(\int_I H_0^2\le T\)
and all the center bounds of Section 1. No common
partition with the proof of (25c) is required.

## 11. A physical estimate on the low displacement

We first replace the middle term of (5c) using only
the two physical time norms. In the lower shift range
through \(c_0K\theta\), the differentiated quotient costs
\(C J/(K^2\theta^2)\). Use the series proof of Section 3
at shift scale \(K\theta\), with high input at \(J\),
low input at \(K\) and differentiated coefficient through
\(c_0 K\theta\). The original low sector can be enlarged
by a fixed factor, and the translated low input with its
generator order costs \(C H_0 K^{1-t_0}\). Thus the bound is
\[
       C H_0^2\frac{J}{K^2\theta^2}
                  K^{1-t_0}(K\theta)^{1-t_0}
          = C H_0^2 J K^{-2t_0}\theta^{-1-t_0}.                 \tag{36c}
\]
On larger shifts the upper coefficient has supremum cost
\(C H_0 (K\theta)^{-t_0}\). For the displaced endpoint
apply the quotient to the **new** low input, the product
of that coefficient and the differentiated \(U_K\).
Its projection to a \(K,K\theta\) rectangle has a bounded
kernel mass, so it costs at most \(C H_0^2 K^{1-t_0}
(K\theta)^{-t_0}\). For the undisplaced endpoint project
the differentiated input first and multiply by the same
coefficient. The smooth normalized generator is a finite
sum of products as in (2). In both orders the quotient
costs \(C J/(K\theta)\) by the rectangle series of Section 3.
In the undisplaced order the coefficient frequencies
above \(c_0J\theta\) can be discarded with arbitrary decay,
so the original large sectors still pair with neighboring
test sectors. In the displaced order the output of the
low product has been returned to size \(K\). This proves
(36c) on the upper range too, including when the original
low input could point outside the eligible sector.

For (23c) the new condition on the sum is
\[
       2d<2\beta t_0-(1+t_0)f .                                 \tag{37c}
\]
The other conditions are the first two of (4c) and (35c).
At \(t_0=3/4,\ d=d_8\), the first two of (4c) and (37c)
are equalities. For (35c) there is slack since
\(\beta(381/628+3/16)-d_8-f>0.005\).
As \(t_0\) decreases, the choice \(d<d_{\rm lim}\) in
(23c) gives all four inequalities strictly, since
\(3/5>\beta-f/2\), \(3/5>\beta/2\) and \(3/5>\beta/4\).

The remaining powers in (5c)–(7c), with the high shifts
now estimated by Section 10, and all the inverse bounds
are checked together with those of the next extension
in Section 13. This choice gives \(r>2+381/628\) down
from (21c). Its limiting test is instructive. Substitution
of \(f>2d-\beta t_0\) into (37c) gives
\[
      (4+2t_0)d<\beta(3t_0+t_0^2).
\]
Combined with \(3d+\beta(1-t_0)<1\) this requires
\[
          d<\frac{3t_0+t_0^2}
           {(4+2t_0)(1-t_0)+3(3t_0+t_0^2)} .
\]
The right side increases up to \(45/157\) at \(3/4\).
The outstanding loss in this count comes from shifts
of size approximately \(K\theta\) in the **low** argument,
especially when \(K\) is just above \(M\). A high shift
estimate by itself leaves this loss in force.

## 12. Transverse control of the low displacement

For this extension choose
\[
 \begin{gathered}
       \sigma_9=(\sqrt{7609}-29)/96<\sigma\le381/628,\qquad
       d_9=2(3/4-\sigma_9),\\
       \beta=4(1-3d_9),\quad f=2d_9-3\beta/4,\quad
       d_{\rm lim}=d_9-(3/5)(3/4-t_0),\qquad
       g=1-\beta(1+\sigma)+f/2 .                                \tag{38c}
 \end{gathered}
\]
The limiting equation is \(192\sigma_9^2+116\sigma_9-141=0\),
equivalently \(d_9+f=\beta(\sigma_9+3/16)\).
By squaring,
\[
 0.60655814<\sigma_9<0.60655815,\quad
 0.2868837<d_9<0.2868838,\quad
 0.5573953<\beta<0.5573957,\quad
 0.1557206<f<0.1557211 .
\]
In particular (25c) applies. Take \(0.280<d<d_{\rm lim}\)
sufficiently close to its upper bound. The first two
conditions of (4c) and (35c) are strict, by the identities
at the limiting point and the slopes used after (37c).
In contrast (37c) can fail. We now improve its source,
the commutation through the low input of (30b).

### Which coefficient bands require a new estimate

Write \(B(P)\) for one smooth order-zero generator
coefficient in (2), separating the fixed homogeneous
multiplier on \(U_K\). Decompose the coefficient into
dyadic spatial frequencies \(P_1\), including a bottom ball.
On each shell of (30b), for \(P_1\ll K\theta\) one has
the bound in (36c) times \((P_1/(K\theta))^{1-t_0}\),
by placing the differentiated coefficient at \(P_1\).
For \(P_1\gg K\theta\) the two endpoints in (36c)
give the same bound times \((P_1/(K\theta))^{-t_0}\).
Since \(K\theta\) grows, the bottom ball uses only
the former estimate. The constant part gives zero
shift. Arbitrarily high coefficient frequencies beyond
the \(c_0J\theta\) cutoff have the arbitrary tails
used there.

At \(t_0=3/4\) the excess of the exponent in (36c)
over \(1-2d_9\) is
\[
                2d_9-3\beta/2+7f/4<0.0103 .
\]
It decreases as \(3/4-t_0\) increases using \(d_{\rm lim}\)
in place of \(d_9\), since \(2\beta-f<1.2\).
It therefore suffices to improve (36c) for
\[
   \theta\lesssim J^{-0.12},\qquad
           J^{-0.06}K\theta\lesssim P_1
                               \lesssim J^{0.02}K\theta .        \tag{39c}
\]
Indeed beyond the two frequency limits the savings
are at least \(0.06(1-t_0)\ge0.015\) or
\(0.02t_0\ge0.0148\) in the powers. For the wider
angles the saving is at least \((1+t_0)(f-0.12)>0.06\).
In (39c), \(P_1\gtrsim J^{0.34}\) since
\(\beta-f-0.06>0.341\), and \(P_1/K\lesssim J^{-0.10}\).
All replacements below are in this range.

### Replacing the coefficient by one explicit wave

Let \(\Delta_{P_1}\) denote the coefficient band,
\(P_{\rm slow}=P_{\le J^{0.20}}P\) and
\(B_{\rm slow}=P_{\le J^{0.25}}(dB(P_{\rm slow}))\).
In physical space,
\[
 \|\Delta_{P_1} B(P)-B_{\rm slow}\Delta_{P_1}P\|_\infty
                 \lesssim H_0 P_1^{-t_0} J^{-0.20\sigma}.        \tag{40c}
\]
In fact subtract \(B(P(x))\) inside the mean-zero kernel.
Taylor expansion with linear term at \(P(x)\) leaves
\(C\int|\check\Delta_{P_1}(z)|\,|P(x-z)-P(x)|^2\,dz\).
Here \(\check\Delta_{P_1}\) denotes the convolution kernel.
Bound one difference by \(C |z|^\sigma\) and the other
by \(C H_0 |z|^{t_0}\), giving \(C H_0 P_1^{-\sigma-t_0}\).
The ordinary \(C^\sigma\) bound and approximation of the
smooth derivative give
\(\|dB(P)-B_{\rm slow}\|_\infty\lesssim J^{-0.20\sigma}\).
This proves (40c), also when the explicit band vanishes
above the cutoff of \(P\).

Both terms on the left of (40c) are supported in
frequencies \(\lesssim P_1\). On each endpoint use the
error coefficient in the physical upper-shift estimate
of Section 11, **even below** \(K\theta\). Relative to
(36c) this costs at most
\(C J^{0.06t_0-0.20\sigma}\), a strict saving
exceeding \(0.07\). In the displaced endpoint move
\(B_{\rm slow}\) outside the low projection in the
quotient. More explicitly expand the latter at the
new low variable and the high variable in their
rectangles, leaving the spatial parameters at the
evaluation point. Each translated low projection
commutes with \(B_{\rm slow}\) at cost \(C J^{0.25}/(K\theta)\)
from its first kernel moment, times a polynomial in
the translation index absorbed in the series. Here
\(\|\nabla B_{\rm slow}\|_\infty\lesssim J^{0.25}\).
High input and test sectors still have bounded overlap
since all explicit shifts are \(\ll J\theta\) and
the tensor coefficient has the usual arbitrary tails.
This error costs (36c) times at most
\(C J^{0.06t_0+0.25-\beta+f}\), also sufficient.
There is no such commutation in the undisplaced term.
We are left with the *same* outside \(B_{\rm slow}\)
on the difference. The remaining shift \(\kappa\)
comes from \(\Delta_{P_1}P\), so (25c) applies to it
as an actual wave. In particular no time evolution
has been postulated for a frequency band of a nonlinear
composition.

### Low shifts with small transverse component

At fixed high direction \(n\) use the inner cap and
the separated complementary sectors for \(\kappa\)
from Section 10. Fix a narrow high-input sector of
width \(c'\theta\) and take its central axis for the
angular partition. If
\[
                           P_1 S_0\le C K\theta ,                \tag{41c}
\]
the old and new low arguments of the quotient both
lie within \(C'\theta\) of the signed high axis whenever
one is eligible. The longitudinal shift is \(o(K)\)
by (39c). Along the interpolation the derivative
in the longitudinal direction costs \(C/K\) and the
transverse derivative costs \(C/(K\theta)\) relative
to the quotient size. This uses the smooth shell
multiplier extended by zero and includes the auxiliary
band cutoffs. Since \(S_0\gg\theta\), the shift
difference costs a relative \(C P_1 S_0/(K\theta)\).
The same bound holds for derivatives scaled to the
three input rectangles. For example a longitudinal
derivative on the \(\kappa\) rectangle varies the
displaced argument by \(O(P_1)\) longitudinally
and \(O(P_1 S_0)\) transversely. The transverse
derivative varies it by at most \(O(P_1 S_0)\)
in each coordinate. These scales are allowed by
(39c),(41c). The differentiated low generator has
order \(K\). The resulting full bound on the symbol
is therefore exactly (32c).

For the inner cap, (41c) holds since
\(P_1 J^{-0.06}\lesssim K\theta J^{-0.04}\).
Use the physical norms on both inputs. The cost relative
to (36c) is at most
\[
             C S_0(P_1/(K\theta))^{1-t_0}
                          \lesssim J^{-0.06+0.02(1-t_0)} .
\]
For the separated sectors satisfying (41c) use (25c)
and the input series at width \(C'\theta\). Both
arguments are in a bounded union of such rectangles,
and the other wave is separated also from the reflected
axis. This gives (33c) and hence (34c).

### Low shifts with large transverse component

For \(P_1 S_0\gtrsim K\theta\), (41c)'s derivative
argument with uniform scaled bounds can fail. Use the
two endpoint terms separately. Each has size \(C J/\theta\)
including the low generator order. A direct substitution
of the narrow original low sector in the **displaced**
term is invalid. Its eligible condition is on
\(\eta+\kappa\). Before that projection it suffices
to restrict the old \(\eta\) to an enlarged sector
of width
\[
            \Theta=C(\theta+P_1/K)\lesssim J^{-0.10},
\]
since the total shift is \(O(P_1)=o(K)\). Insert
a smooth projection equal to one there. This sector
remains separated from the \(\kappa\) sector and
its reflection. In the quotient series the new
low projection, with its translation, is applied
to the **product** of the old differentiated input
and the explicit wave of frequency \(P_1\).
Its kernel has bounded mass. Apply (25c) to the
product before this convolution, using \(\Theta\)
on the original low input. The fixed normalized
order-one multiplier on that input has the same
scaled bounds. For the undisplaced endpoint apply
(25c) at the original width \(\theta\) after
the input projection. In both terms the second
sector choice is from a bounded list for each
high sector and each separation. As before take
the supremum over these choices before the sum
on high inputs and tests.

Here \(J/\theta\lesssim J K^{-1}\theta^{-2}P_1 S_0\),
so the first term of (33c) still applies. For the
second term allow the extra factor
\((\Theta/\theta)^{1/2}\lesssim J^{0.01}\) by (39c).
The second power of (34c) remains below \(0.39\)
and the first power is unchanged. Thus the low
shifts also obey the time-integrated estimate needed
in Section 10 under (35c). This removes (37c).

## 13. Simultaneous checks for the two extensions

### Equation and inverse

For (23c) and (38c), use the corresponding \(d_{\rm lim}\),
taking \(d\) just below it and above \(0.280\). In both
cases the first two tests in (4c) hold, (35c) is strict,
and
\[
      1-2d>0.426,\qquad 2d<\sigma,\qquad
              (1-d)\sigma>d .
\]
Use (37c) only for (23c). By Sections 10–12 the high
and low displacement powers are admissible for sufficiently
small mesh. The surviving first term in (5c) and the
last three terms in (6c) cost at most the powers
\(1-2\beta\sigma+f/2+\Delta(1-\sigma)<0.404\)
and \(1-3\beta\sigma+2f<0.299\). The upper background
tail costs at most \(0.4228\), and the elementary
band error has power \(1-\sigma<0.394\). The near term
uses \(2d<\beta t_0+f\). Thus (8c) with the partition
after (35c) is valid. The choice of \(k\) is possible
because of \(3d+\beta(1-t_0)<1\) and the strict margins
above. In particular \(k+d<0.720\).

For the inverse we record the checks explicitly.
They follow from the rational values in (23c)
or the enclosures after (38c), always taking the
smaller \(\sigma\) for negative powers of \(M^\sigma\).
The constants may depend on the fixed strict exponents.
\[
 \begin{gathered}
     2f-\beta\sigma<-0.026,\qquad
     \beta\sigma-f>0.182,\qquad g+\beta<0.741,\quad
     g<0.183,\quad g+f-1<-0.661,\quad g+2f-1<-0.506,\\
     1+f/2<0.70(1+\sigma),\qquad
     \beta\sigma>0.337,\qquad d<0.287 .                         \tag{42c}
 \end{gathered}
\]
Thus (62b) holds and (9c),(10c) can use \(J^{-0.18}\)
in place of \(J^{-0.20}\), still better than \(J^{-d/2}\).
The radial moments through \(D_1\) retain the exponent
\(0.78l\) and the angular moments still have exponent
\(-0.22l\). The reconstruction in (11c) is unchanged.

### A sharper transport check

In (14c), the old second exponent for (38c) approaches
\(-2\beta\sigma_9+5f/2=-d_9\) by the defining
identities. For each strict choice the test already
passes. But equality in this one estimate is avoidable.
In step 2 of (14c) separate the shifts at \(K\theta\).
The normalized coefficient of \(A(P,D_x)\), with its
constant part removed, has absolute Fourier mass
\(O(F^{-\sigma})\) at spatial band \(F\ge1\), uniformly
by \(H^{1+\sigma}\) composition and Cauchy. On smaller
shifts use its first absolute moment through \(K\theta\),
at most \(C(K\theta)^{1-\sigma}\). The derivative
estimate there now costs
\[
       C K^{-1-\sigma}\theta^{-5/2}(K\theta)^{1-\sigma}
                       = C K^{-2\sigma}\theta^{-3/2-\sigma}.
\]
On larger shifts use the two row symbols separately,
each of size \(C/(K\theta^2)\) on its own sector.
For fixed shift, Cauchy on the original or translated
sector gives the mass \(C K^{-\sigma}\sqrt\theta\).
The generator order \(K\) and the upper coefficient
mass \(C(K\theta)^{-\sigma}\) yield the same bound.
This proves
\[
 \left|(\partial_t-v_i(P,n)\cdot\nabla_x)a\right|
        \lesssim_{\log} M^{-\sigma}
                     + M^{-2\sigma}\delta_0^{-3/2-\sigma} .     \tag{43c}
\]
Step 1 of (14c) is within this estimate. Both powers
are below \(-0.337\) for (23c),(38c), even at equality
in their limiting orders. Thus (2c) holds. The other
test in Section 1 uses
\[
       g+2f-1+\beta(1-t_0)+d
                        <-0.506+0.561(0.26)+0.287<0.
\]
In particular the time comparison is not the limiting
constraint after (43c).

### The spatial rows and time update

For Section 6 take coarse localization within
\(C J^{-0.218}\) of the direction, and
\(0<\epsilon_1<\min(0.001,(1-k-2d)/4)\).
The previous coarse width \(J^{-0.20}\) need no longer
suffice. The frequency separation proof still works
since \(0.218<0.22\). In (17c) the higher commutators
fit since \(1-f-g/2>0.75\). The lengths in (18c) now
obey
\[
    g+2f-1-0.218<-0.724,\qquad
    \beta+2(g+f-1)<-0.761,\qquad k+d+\epsilon_1<0.721 .
\]
Also \(ML\) tends to zero by a power. This verifies
(15c). In the telescope the center discrepancy exponent
is now at most \(-0.70(1+\sigma)+3f/2<-0.89\).
The two inverse powers after (19c) are negative by
(42c) and \(\epsilon<1-d-0.70\). Thus (20c) holds
also in the two new intervals.

For \(\bar d=d_8,d_9\) respectively, the initial input
at \(0.74\) is still available, since
\(3.3152-5.48(0.6065)<0\). The update by (20c) has
strict upper bound
\[
                      \sigma+\bar d/2+(3/10)(t_0-3/4).
\]
Its gain over \(t_0\) through \(3/4\) is at least
\(\sigma-\sigma_j>0\) with \(j=8,9\) respectively.
Use finitely many strict steps as in Section 8.
Take \(3/4<\tau<\min(0.754,\sigma+\bar d/2)\),
\(1-\tau<a<1/4,\ b=4/5\) in the energy proof, with
the final \(d\) sufficiently near \(\bar d\).
All conditions in Section 8 persist with the six
strict upper bounds in its table replaced respectively by
\[
        -0.016,\quad -0.044,\quad -0.035,\quad
        -0.041,\quad -0.006,\quad -0.081 .
\]
This uses substitution at \(\sigma=0.6065\) and
strict monotonicity for the bounds, with \(\gamma<0.292\)
still true in (22a). In particular we have (23b)
for the same state weights and the \(L^2\) variation.

## 14. What fails at the next order

Combining (35c) and the first two inequalities of (4c)
gives
\[
        3d<\beta(\sigma+5t_0/4),\qquad
                d<\frac{\sigma+5t_0/4}{3+3\sigma+3t_0/4}.       \tag{44c}
\]
The fraction increases in \(t_0\). At \(t_0=3/4\)
and \(\sigma=\sigma_9\) it equals \(d_9\) by (38c).
Again \(\sigma_9+d_9/2=3/4\). Thus the strict iteration
using these estimates does not cross \(3/4\).
The upper bound in (34c) becomes limiting in the first
term when both explicit background lengths are comparable
to \(M\), the first wave makes angle of order \(\delta_0\)
with the high direction and the second has separation of
order one. The actual operator norm in time could be smaller.

### Testing a further division by the phase

In this configuration the phase of the two low inputs
and the high input against the high output is of order
\(M\) if the far wave is transverse. Try removing the
differentiated high multiplier in the commutator by
dividing by that phase. At a single time the size count
for the extra correction in \(L^2\) is
\[
                  J M^{-1-2\sigma}\delta_0^{-3/2}.              \tag{45c}
\]
It includes an angular area gain on the first low input
and none on the transverse second input. The exponent
\(1-\beta(1+2\sigma)+3f/2\) is **zero** at (38c)
with \(\sigma=\sigma_9\). For an algebraic check, set
\(d=3/2-2\sigma,\ \beta=4(1-3d),\ f=2d-3\beta/4\).
The numerator of the fraction in (44c) at \(3/4\)
minus \(d\) times its denominator is
\((192\sigma^2+116\sigma-141)/32\). The exponent
in (45c) is minus eight times this expression.
Even requiring just a nonpositive
exponent in this count while keeping the near and freezing
conditions gives
\[
     1+3d<\beta(1+2\sigma+3t_0/2),\qquad
                   \beta<(1-3d)/(1-t_0).
\]
Eliminating \(\beta\) gives exactly (44c).

Here is a lower bound for this **isolated divided term**
on compatible traces. It also tests whether the reflections
in a real trace could restore a strict gain. Use the mixed
symbol (59b), explicitly \(q^{00}=-1,\ q^{01}=p_2,
q^{02}=-p_1,\ q^{ij}=\delta^{ij}\), at the zero state in
the multipliers. The near wave is at \(K\), a fixed
large dyadic multiple of \(M\) outside the cutoff of \(P\).
The far wave is at \(P_1\), a fixed small dyadic multiple
of \(M\) inside its plateau. Thus the latter appears in
the linearization of the high generator coefficient
and the former in the diagonal quotient. This is a
multilinear test of a coefficient at zero. The combined
trace need not have vanishing low-pass.

Use the positive high variation of (60b) with its
reflection. For the first low wave use exactly the bumps
of (60b) at signed angles \(A\delta_0+O(c\delta_0)\)
from the positive first axis with \(A\) fixed sufficiently
large. For \(\eta\) in the positive patch, put
\(\widehat U(\eta)=\mathrm i b_K(\eta)e_+\) and
\(\widehat U(-\eta)=\mathrm i b_K(\eta)e_-\).
For the second wave use a real nonnegative bump
\(b_{P_1}\) in a fixed sufficiently small cone about
the second axis, of radial thickness \(cP_1\), with
\(\|b_{P_1}\|_2=\varepsilon P_1^{-s}\) and
\(\|b_{P_1}\|_1\simeq\varepsilon P_1^{-\sigma}\).
Use \(b_{P_1}(\kappa)e_+\) and \(-b_{P_1}(\kappa)e_-\)
at \(\kappa,-\kappa\) respectively. As in (60b) the
time component is real in physical space and the
second component is purely imaginary. Divide the latter
by \(\mathrm i|\xi|\) in frequency to obtain the first
Cauchy trace. Both low waves have bounded small ordinary
state norm. The variation has \(L^2\) norm comparable
to one.

Fix positive patch representatives \(\eta,\kappa,\zeta\)
and let \(\nu,\mu\in\{+1,-1\}\) indicate the two
reflections of the low arguments. Write \(z_1=|\zeta|\),
\(h_1=|\eta|\), \(\alpha=\arg\eta-\arg\zeta\).
The two factors of the proposed multiplier can be
written explicitly. Suppressing the common factor
\(\mathrm i b_K\), the diagonal scalar quotient
computed before (97b) is
\[
       c_\nu(\eta,\zeta)
          =-\frac{z_1+\nu h_1+|\zeta+\nu\eta|}{2h_1}
                                                \cot(\alpha/2).
\]
The high diagonal entry of \(dA(0,\zeta)\) for the
second input, suppressing \(b_{P_1}\), is
\(z_1\sin(\arg\kappa-\arg\zeta)\) for **both** signs
by (59b). Indeed the sign of its spatial direction
and the real sign of its amplitude both reverse.
The divided displacement term on the positive high
branch is the product
\[
     \frac{\mu\kappa\cdot\partial_\zeta c_\nu(\eta,\zeta)}
          {\Psi_{\nu\mu}}\,
          z_1\sin(\arg\kappa-\arg\zeta),\qquad
     \Psi_{\nu\mu}=\nu h_1+\mu|\kappa|+z_1
                             -|\zeta+\nu\eta+\mu\kappa| .        \tag{46c}
\]
This is the first high-argument Taylor term against
the diagonal high input of the generator, divided by
the closed phase, up to a fixed overall sign and the
suppressed amplitudes. The projectors at zero are
constant in the two-component variables. No derivative
of the high trace is present.

Since \(K/P_1\) is fixed,
\[
      \Psi_{\nu\mu}=\mu|\kappa|(1-\cos(\arg\kappa-\arg\zeta))
                          +O(K\delta_0^2+K^2/J).
\]
Thus it has sign \(\mu\) and size comparable to \(P_1\).
The derivative on the cotangent in the direction
\(\kappa\) has a common sign after multiplication by
the prefactor, for both \(\nu\). Its magnitude is
comparable to \(P_1/(K\delta_0^2)\) by the same
calculation as for (97b). The differentiated prefactor
costs only \(C P_1/(K\delta_0)\). Therefore all four
values in (46c) have the same sign and size comparable
to \(J/(K\delta_0^2)\) for sufficiently large \(J\).
The two explicit imaginary factors from the generator
and the phase division cancel. The low imaginary
amplitude has the same sign on the two patches.

On a positive output rectangle of area comparable to
\(J^2\delta_0\), all these translates of the high input
lie in the constant part of its bump. In particular
\(P_1\ll J\delta_0\) even for the transverse shift.
The reflected high input misses that output. Integrating
the two low variables and taking the \(L^2\) norm gives
\[
    \|\text{isolated divided term}\|_2
        \gtrsim \frac{J}{K\delta_0^2}\|b_K\|_1\|b_{P_1}\|_1
        \gtrsim \varepsilon^2
                         J^{1-\beta(1+2\sigma)+3f/2}.           \tag{47c}
\]
One may localize (46c) smoothly to these patches with
fixed scaled margins so that its denominator never
vanishes on the support. The lower bound persists
on smooth compact traces by cutting off the Schwartz
potentials and velocities for each fixed band before
reprojecting, as in (60b). At the limiting exponents
it rules out a power saving for this separate correction.
It leaves open cancellation with other terms, a bounded
transformation without a power gain, and spacetime
estimates on solutions. In particular it does not give
a lower bound of order one for a solution error.

## 15. Combined conclusion and first remaining implication

For the homogeneous reduced scalar equation
\[
 q^{ab}(\partial\phi)\partial_{ab}\phi=0
\]
the combined interval in this proposed proof is
\[
       \boxed{\displaystyle
            2+\frac{\sqrt{7609}-29}{96}<r\le\frac{11}{4}.}       \tag{48c}
\]
The lower number is approximately \(2.6065581473\).
Use (94b), then (21c) including the lower boundary of
(94b), then Sections 9–11 and 13 through \(73/28\)
down to \(2+381/628\) strictly, and Sections 9–10,
12–13 through the latter order down to \(2+\sigma_9\)
strictly. The estimates are an author derivation with
self-checks and await independent review.

Take a smooth symmetric Lorentz symbol \(q\) of signature
\((-++)\) with \(q^{00}<0\) on a neighborhood of the
closed admissible ball. Use the original time slicing
and compact full-space \(H^r(\mathbb R^2)\times
H^{r-1}(\mathbb R^2)\) data with \((G,\nabla F)\)
pointwise in the open ball. The proposed criterion
for proper local solvability for every sufficiently
small datum is
\[
          dq(p)[\xi](\xi,\xi)=0
             \quad\text{if }q(p)(\xi,\xi)=0
                     \quad\text{for all }p\text{ near zero}.
\]
For solvability for all admissible data the criterion
uses the identity throughout the open ball. For a
given datum, nullity on an open neighborhood of its
initial range suffices. None of the powers in the
data norms carries a logarithmic modification.

The positive implication uses (23b) exactly as specified
in Section 12 of the seventh note and Sections 10–13
of the fourth. In particular the bound on variations
is uniform in the smooth high norms. It gives convergence
of the state in \(C_t L^2\) by integrating on smooth
segments. Weighted tails for a convergent family upgrade
it to \(C_t H^{r-1}\). The potential is reconstructed
from the first trace and the time component with the
spatial compatibility preserved. The exact original
spatial convolutions have smooth solutions on a common
closed interval converging in \(C_t H^r\cap C_t^1 H^{r-1}\).
Here \(r-1>3/2\) and \(H^{r-1}\) multiplies \(H^{r-2}\),
so the solved equation passes in distributions. This
implies the prescribed selection on each shorter open
slab. The continuous solution class also has uniqueness
without selection and the dependence statement of
Section 12 there, including the common support
qualification for large data. The interval may depend
on the datum and its state range.

For necessity the ordinary endpoint datum of the
[obstruction note](02-obstruction.md) belongs to each
lower pair in (48c). The comparison on fixed moving
interiors, including the fractional pairs on common
slices, is conditional on common-time approximants.
Separately, (47) in that note bounds the smooth lifespans
of **the exact convolutions of one fixed datum**. This
excludes even a common-slab subsequence for that datum,
hence any selected limit. Shrinking lifespans of unrelated
smooth data would not imply this conclusion. The further
moving disks approaching the fold on positive slices
give the separate continuous unselected obstruction.
The scalar divergence equation retains its own conformal
criterion, densitized weak form and ordinary \(7/4,3/4\)
orders.

### First unresolved estimate

For the positive implication at \(r=2+\sigma_9\),
the first missing bound in this proof is a strict
improvement of the joint packet update (44c), or
an energy estimate which can use its limiting value.
In particular a gain on the first power of (34c) at
comparable background frequencies would address a
specific remaining term. The sharpened displacement
estimate (43c) has room. The strict choice of \(k\),
the number of groups and the energy restrictions in
(3b) still have to be checked for any replacement.
There is no endpoint assertion at \(2+\sigma_9\)
even for a specified logarithmic variant.

A useful next calculation is the commutator of the
**full** first-order high displacement with the projected
generator after summing the two orders of the low
inputs. At large angular separation the isolated
division has (47c). One can test whether the leading
part in (46c) cancels with a change of the direction
in the phase or whether it survives in the symmetric
part of the transformed energy. A separate possibility
is to improve the time scale \(T_0\) in (28c) for the
coarse densities. At \(K\simeq P_1\simeq M\) and fixed
separation the factor \(T_0^{-1/2}\) in (25c) enters
(34c) without a spare power. Neither cancellation
nor an improved density estimate has been assumed.
