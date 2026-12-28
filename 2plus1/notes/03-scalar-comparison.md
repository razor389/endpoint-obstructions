# 03. Scalar comparison without selection

**Result.** For the general smooth scalar density with spacelike
time slices, a weak solution at the ordinary \(7/4,3/4\) orders
agrees with a smooth reference inside a strict comparison disk
from matching interior Cauchy data. This removes selection from
the scalar necessity argument. No assertion of general uniqueness
among two rough solutions is needed.

The general proof starts in **Section 8**. Section 9 closes the
energy estimate, Sections 10–11 prove its local linear estimate,
and Section 12 treats the traces and the stronger bounded dyadic
class. Sections 1–7 give independent calculations for more special
matrix families and the first failure of that method.

This continues [the obstruction note, Section 15](02-obstruction.md).
The first test is the sign-changing scalar density
\(\operatorname{diag}(-1,1+u,1-u)\). The direct scalar energy
estimate there fails, and lifting by a single first derivative
leaves a mixed derivative in the flux. Here the auxiliary field is
differentiated **twice**. The corrected energy will control its whole
spacetime Hessian. No selection or approximation hypothesis on the
weak solution enters the comparison.

## 1. Statement for a family of matrices in a fixed two-dimensional span

Use two space variables and the original time slices, with signature
\((-++)\). The scalar operator is the distributional divergence of
\(A(u)\partial u\), where \(A=\sqrt{|\det g|}\,g^{-1}\).
Assume locally in the state interval that
\[
            A(u)=a(u)(M+b(u)B),\qquad a>0,
 \tag{1}
\]
where \(M,B\) are linearly independent constant symmetric matrices,
and \(a,b\) smooth. We allow any rank and sign of \(B\).
All symbols \(M+b(u)B\) in use are Lorentz with negative \(00\)
entry. This hypothesis also describes any smooth curve in a fixed
two-dimensional linear span locally, by choosing a nonzero coordinate
and fixing its sign. The one-dimensional span is the conformal case.

**Comparison claim.** Let \(u\in C_t H^{7/4}_x\cap C^1_t H^{3/4}_x\)
solve the scalar equation with admissible range, and let \(U\) solve
it smoothly near a closed moving disk
\[
         D_t=\{x:|x-x_*|< r_0-ct\},\quad
         0\le t\le T,\qquad c>0,\quad r_0-cT>0 .
\]
Here the use of \(D_t\) is local to this note. Suppose the reference
range lies compactly in the chart, the two traces agree on a
neighborhood of the base, and the reference causal velocities have
norm strictly less than \(c\) throughout this compact region.
Then \(u=U\) on the disk throughout. It suffices to work while both
states lie in the chart, and to continue from equality. The proof
uses the shift of the reference. It does not assume the coordinate
time vector is timelike.

In particular the strict interior disks of Section 3 of the
obstruction note work in the frame (22) there. A constant spatial
linear map and time-dependent translation preserve (1), including
the constant density factor. Thus at a defective scalar background
in a chart of this type, the ordinary endpoint data in that note
exclude even solutions in the indicated continuous class **without**
\(\mathrm{PA}_{7/4}\). In the sign-changing test take \(M\) flat,
\(B=\operatorname{diag}(0,1,-1)\), \(a=1,\ b(u)=u\).
The covector \((-1,1,0)\) gives a defect at zero. This gives
arbitrarily small compactly supported data for that example.

## 2. The lifted equation and the exact constraint

Set \(r'(u)=a(u)\), \(F'(r(u))=b(u)\). Write \(R=r(U)\) and
\(h=r(u)-R\). With \(Q=M+F'(R)B\), put
\[
       N=F(R+h)-F(R)-F'(R)h .
\]
All local compositions and first derivatives are justified by
(28) of the obstruction note after smooth localization. Double
divergence gives
\[
       M^{ab}\partial_{ab}h+
       B^{ab}\partial_{ab}\big(F'(R)h+N\big)=0 .
 \tag{2}
\]
Take a zero-data potential \(\psi\) solving the **smooth-coefficient**
linear equation
\[
       Q^{ab}\partial_{ab}\psi=-N,\qquad
       P_{ab}=\partial_{ab}\psi .
 \tag{3}
\]
Colons denote full contraction, including both mixed entries.
The decisive identities are
\[
                      B:P=h,\qquad Q:P=-N .
 \tag{4}
\]
Indeed applying \(B^{ab}\partial_{ab}\) to (3) and subtracting (2)
gives \(\partial_{ab}(Q^{ab}(B:P-h))=0\). Only the two constant
operators commute. The term containing \(F'(R)\) stays inside both
derivatives. For the sign-changing example this says
\[
   (\Box_{\rm flat}+U(\partial_s^2-\partial_z^2))\psi=-h^2/2,
         \qquad h=\psi_{ss}-\psi_{zz}.
\]
The first identity in (4) is the advantage over a first primitive.

For clarity about the local linear theory, work on a slightly larger
strict disk inside the reference neighborhood. Cut off the source
outside it and smoothly extend the reference coefficients with
uniform hyperbolicity. For example extend the shift, the positive
spatial Schur complement and the positive factor \(-Q^{00}\)
separately by convex interpolation with constants as in (11) of the
obstruction note. All forcing derivatives through order one are
continuous in time in \(H^{3/4}\). Linear energy gives
\(P\in C_t H^{3/4}\) locally. One can first solve with smooth sources
vanishing initially approximating in \(C H^{7/4}\cap C^1 H^{3/4}\)
and pass using the differentiated system in Section 4 below.
For example spatial smoothing followed by time smoothing of a
\(C^1\) extension and subtraction of the initial value suffices.
Initially \(P=0\), including \(P_{00}\) by \(N(0)=0\).
The first time derivative of \(P\) also has zero trace on the base
in \(H^{-1/4}\) by the differentiated equation and
\(\partial N(0)=0\). The adjoint homogeneous equation for \(B:P-h\)
therefore has zero Cauchy traces. To see uniqueness, test against
backward solutions of \(Q^{ab}\partial_{ab}v=f\) with zero final
data and \(f\) smooth compactly supported inside. Smooth linear
finite propagation keeps their past support inside the enlarged
region by the strict speed bound. Integration by parts uses the two
zero traces, equivalently cut off at time \(\delta\) and use the
Green identity there before passing to zero. This proves (4) on
an open neighborhood of each interior truncation. No equality of
an arbitrary scalar approximation with the reference has been used.

## 3. Algebra of the cubic correction

Fix \(Q\) at a point. Let \(V_Q\) be the five-dimensional space of
symmetric covariant matrices \(p\) with \(Q:p=0\). Let \(W_Q\)
consist of symmetric covariant three-tensors \(S\) with
\(Q^{bc}S_{abc}=0\). It has dimension seven, since the trace map
from dimension ten onto covectors has a right inverse by symmetrizing
\(Q^{-1}\otimes v\) and rescaling. Write \(S_a=(S_{abc})_{bc}\).

**Algebra lemma.** The linear map from cubic vector polynomials on
\(V_Q\) to quadratic polynomials on \(V_Q\) valued in \(W_Q^*\),
\[
      J\longmapsto\left((p,S)\mapsto
                     \sum_a d_p J^a(p)[S_a]\right),
 \tag{5}
\]
is invertible. The two dimensions are
\(3\binom73=105=7\binom62\). For the kernel polarize the cubic as
a symmetric trilinear vector \(C\). Test \(S=\xi^{\otimes3}\)
with \(\xi\) null and polarize the two remaining arguments to obtain
\[
            \xi_a C^a(\xi^{\otimes2},p_2,p_3)=0 .
\]
Take all three arguments to be null squares. Symmetry makes the
output annihilated by all three covectors. Three independent null
directions span the covector space. Such triples are dense among
triples of null directions, as is seen in a Lorentz basis using
\((1,\cos\vartheta,\sin\vartheta)\). Thus the output always vanishes
on triples of null squares. Those squares span \(V_Q\), since a
quadratic form zero on the cone is proportional to \(Q\) by the
circle calculation in Section 8 of the obstruction note. This proves
injectivity and the lemma. In smooth local frames the inverse is
an inverse of a nonsingular finite matrix, so it depends smoothly
on \(Q\). This algebraic choice of basis changes no time slicing.

## 4. Slice and lateral estimates for the lifted field

All constants below may depend on the fixed disk and the smooth
reference. The varying slice radii stay between two positive
constants. Use intrinsic norms on these disks and the simultaneous
\(L^2,H^s\) extensions of Section 2 of the obstruction note for
\(s=3/4,7/4\). Full-space norms are inhomogeneous Fourier norms.
In particular the bound at an interpolated order comes from the
**same** extension at its two bounding orders.

Write \(\partial\) for all time and space derivatives. For
\(0\le t\le t_1\le T\) put
\[
     X=\sup_{0\le t\le t_1}\|P(t)\|_{L^2(D_t)} .
\]
Use \(X\le1\) for the estimates. The assumed norms of \(h,\partial h\)
in \(H^{7/4},H^{3/4}\), respectively, are bounded by a fixed number.
By (4) and interpolation at order \(9/8\),
\[
    \|h\|_{H^{9/8}(D_t)}+\|h\|_\infty\lesssim X^{5/14},\qquad
    \|\partial N\|_{H^{3/4}(D_t)}\lesssim X^{5/14}.
 \tag{6}
\]
In the second bound use
\(\partial N=h\,m_1(R,h)\partial h+h^2 m_2(R,h)\partial R\),
with smooth \(m_i\). The bounded smooth-composition factors are
multipliers by the first note on the PDE, equation (28). For the
small factor use \(H^{9/8}\cdot H^{3/4}\to H^{3/4}\).
Indeed, for \(a>1,\ 0<s<1\) the supremum over \(\xi\) of
\[
 \langle\xi\rangle^{2s}\int
       \langle\eta\rangle^{-2a}\langle\xi-\eta\rangle^{-2s}d\eta
\]
is finite. On \(|\xi-\eta|\ge|\xi|/2\) use \(a>1\), and on the
remaining ball integrate the second weight at cost
\(O(\langle\xi\rangle^{2-2s})\). Fourier Cauchy-Schwarz and Fubini
give the product estimate. Applying it to bounded extensions proves
the local bound. A bound using only the \(W^{1,4}\) norm of the
small factor in (28) would lose useful powers of \(X\).

We need both estimates
\[
  \sup_{t\le t_1}\|P(t)\|_{H^{3/4}(D_t)}
       +\|P(\tau(x),x)\|_{H^{3/4}(\mathbb R^2)}
                         \lesssim X^{5/14},
 \quad
  \tau(x)=\max\left(0,\min\left(t_1,\frac{r_0-|x-x_*|}{c}\right)\right).
 \tag{7}
\]
The second trace equals zero outside the base disk. It includes the
entire lateral face up to \(t_1\) and the final disk. We prove it
from the equation. A slice bound by itself would only give a
one-dimensional trace with a loss.

For each \(b\), \(P_{\cdot b}\) is the gradient of \(\partial_b\psi\),
whose wave equation has source \(-\partial_b N-(\partial_b Q):P\).
Use the first-order symmetrizable system from Section 4 of the
obstruction note with this smooth linear coupling, including the
curl terms there. In particular its first-order unknown is \(P\),
and its source \(f\) is a bounded smooth linear combination of
\(\partial N\). Its energy at the reference coefficients has flux
as in (13) of that note, with the \(v^2\) term omitted. Indeed put
\(d^i=Q^{0i}/Q^{00}\), \(H^{ij}=d^id^j-Q^{ij}/Q^{00}\).
The frozen variables \(p_0+d^ip_i,p_i\) in each column have
quadratic energy \(((p_0+d^ip_i)^2+H^{ij}p_i p_j)/2\) and spatial
flux \(d\) times this energy minus \((p_0+d^ip_i)H p_x\).
Coefficient derivatives are lower order. This estimate holds for
the augmented first-order system even when its forcing is extended
without preserving the gradient identities.

For this linear system with zero data, extend \(f\) from each
disk by a bounded spatial extension and solve globally. The solution
on the disk is independent of the exterior by strict flux and
the ordinary \(L^2\) estimate. The following operator estimates
concern full-space forcing. They require no time derivative of it.

* Integrate the symmetric energy up to the graph \(t=\tau(x)\).
  Its conormal is \((1,-\nabla\tau)\), and the energy flux is
  uniformly positive definite by the strict speed margin on the
  lateral annulus. The horizontal parts use only positivity of time
  energy. The global slice estimate and Cauchy-Schwarz on the volume
  terms bound the \(L^2_x\) graph norm by \(C\|f\|_{L^2_tL^2_x}\).
* Apply the same estimate to one spatial derivative of the system.
  Commutators use at most one derivative of \(P\), bounded in
  \(L^\infty_tL^2_x\) by the differentiated slice estimate with
  \(f\in L^2_t H^1_x\). For the derivative along the graph also
  include \(\tau_i\partial_t P\). The equation expresses this by
  spatial derivatives, \(P\), and the source. Only the annulus
  needs a source trace. Polar integration gives
  \[
      \int_{0<\tau<t_1}|f(\tau(x),x)|^2 dx
       =c\int_0^{t_1}\int_{\partial D_t}|f(t,x)|^2dS\,dt
       \lesssim\|f\|_{L^2_tH^1_x}^2 .
  \]
  The uniform circle trace follows by the one-dimensional \(H^1\)
  estimate on fixed-thickness radial intervals, since all radii
  lie in a compact subset of \((0,\infty)\). For smooth forcing
  the graph pullback is continuous across its corners, so these
  piecewise derivatives are the weak derivatives. This proves
  the bound \(L^2_t H^1_x\to H^1_x\) for the graph operator.
* Interpolate the linear estimates at \(3/4\) and use density.
  The analogous horizontal estimates hold uniformly in the slice
  time. Constants are independent of the thickness of the annulus
  as \(t_1\downarrow0\). The interpolated trace agrees with the
  slice traces on the circles, by convergence in \(C_t H^{3/4}_x\)
  and the spatial \(H^{3/4}\) trace into \(L^2\). This last trace
  follows in a flat chart by Fourier Cauchy-Schwarz in the normal
  frequency, then by the fixed charts and scaling of the disk.
  Two solutions equal inside have the same inside trace.

Using the slice extension on the moving disks (by scaling a fixed
operator) and (6) now gives (7). This procedure estimates the actual
Hessian using only the local size of \(h\). A fixed exterior forcing
depending on uncontrolled values of \(h\) would not give (7).

Define \(Y\) to be the supremum over \(0\le t\le t_1\) of the square
root of
\[
       \int_{D_t}|P|^2 dx+\int_0^t\int_{\partial D_\sigma}
                                      |P|^2dS\,d\sigma .
\]
Then \(X\le Y\), and on each graph through time \(t\le t_1\)
the \(L^2\) norm is at most \(C Y\). Assume \(Y\le1\). In two
dimensions \(H^{3/8}\hookrightarrow L^3\),
\(H^{3/16}\hookrightarrow L^{12/5}\) and
\(H^{3/4}\hookrightarrow L^6\), all with room in the exponents,
by Hausdorff-Young and the integrability of the Fourier weights.
Interpolating the first two at fractions \(1/2,1/4\) of \(3/4\)
respectively yields
\[
 \begin{aligned}
      \int |P|^3 &\lesssim Y^{57/28}
                  &&\text{on each slice and on the entire graph},\\
      \int_{D_t}|P|^2 |h|\,|\partial h|
        &\le \|P\|_{12/5}^2\|h\|_\infty\|\partial h\|_6
                      \lesssim Y^{57/28}.
 \end{aligned} \tag{8}
\]
In the second line the exponent is
\(2(3/4+5/56)+5/14=57/28\). The strict excess over two, including
on the lateral face, is essential for absorption.

## 5. The corrected energy identity

Put \(T=(1,d)\), using the reference shift in Section 4. Sum over
the three Hessian columns in
\[
       J_2^a=\sum_j\left(
             \tfrac12 T^a Q[P_{\cdot j},P_{\cdot j}]
                   -(T^b P_{bj})Q^{ac}P_{cj}\right).
\]
Its time energy and outward lateral flux control \(|P|^2\), with
the positive factor \(-Q^{00}\) and the strict margin. Write
\(k=F''(R)\). Formally by (3)–(4) and curl symmetry,
\[
 \begin{split}
    \partial_a J_2^a
      &=\sum_j(T^b P_{bj})\partial_j N+O(|P|^2)\\
      &= k h \sum_j(T^b P_{bj})\partial_j h
           +O\big(|P|^2+|P|^3+|P|^2|h||\partial h|\big).
 \end{split} \tag{9}
\]
Here \(\partial_j N=k h\,\partial_j h+
O(h^2(1+|\partial h|))\) and \(|h|\le C|P|\).
For the cubic, choose a smooth symmetric \(E\) with \(Q:E=1\)
and \(B:E=0\). For instance project \(Q\) off \(B\) in the
Euclidean matrix inner product and normalize. This is possible
by independence. Let \(\pi P=P-E(Q:P)=p\in V_Q\). In particular
\(B:p=h\) and \(P-p=O(h^2)\).

Use (5) to choose \(J_3^a(Q,R,p)\) with target
\[
       -k(B:p)\sum_j(T^b p_{bj})\, (B:S_j)
                           \qquad(S\in W_Q).
 \tag{10}
\]
For fixed reference coefficients extend this polynomial to all
\(P\) by \(p=\pi P\). For an arbitrary symmetric three-tensor \(S\)
the sum of its derivative contractions with \(S_a\) differs from
(10) by a linear form on \(Q:S\), with coefficients
\(O(|P|^2)\). Indeed the difference vanishes on the kernel of that
trace, and the right inverse in Section 3 is smooth. With
\(S=\partial P\), its trace is
\(-\partial N-(\partial Q):P\), of size
\(O(|P|+|h||\partial h|)\). The derivatives of the reference
coefficients, including the projection, contribute \(O(|P|^3)\).
Replacing \(p\) by \(P\) in \(T^b p_{bj}\) costs at most
\(C|h|^3|\partial h|\). Thus for \(J=J_2+J_3\),
\[
       |\partial_a J^a|\lesssim
                   |P|^2+|P|^3+|P|^2 |h|\,|\partial h| .
 \tag{11}
\]

**Justification at the stated regularity.** Interpret the divergence
as the integrable expression after these cancellations. In particular
no isolated product \(P^2\partial P\) has to be defined. To verify
this, smooth \(\psi\) spatially on a slightly larger interior. Write
\(P_j\) for its smoothed Hessian. Then
\(B:P_j=h_j\) exactly with \(h_j\to h\) in \(C H^{7/4}\) and
\(\partial h_j\to\partial h\) in \(C H^{3/4}\) there.
Also \(P_j\to P\) in \(C H^{3/4}\) and
\[
         Q:\partial_a P_j\longrightarrow
               -\partial_a N-(\partial_a Q):P
                         \quad\text{in } C L^2 .
 \tag{12}
\]
For spatial derivatives this uses the commutator of multiplication
by smooth \(Q\) with spatial smoothing of a first derivative of
\(P\). Its norm on \(L^2\) is bounded uniformly by integration by
parts in the kernel, using the coefficient difference \(O(|x-y|)\).
It tends to zero by smooth density, uniformly on compact continuous
families. For the time derivative first express \(\partial_t P\)
by the first-order system of Section 4, a sum of spatial derivatives
of \(L^2\) functions and \(L^2\) terms with smooth coefficients.
This gives the same commutator convergence. Equivalently, one may
smooth in spacetime on open subintervals to verify (11) in
distributions there.

Apply the algebraic identity before imposing (3) on the smoothed
fields. The only third derivatives left occur in \(Q:\partial P_j\)
and \(B:\partial P_j\). Thus all terms pass to the limit in \(L^1\)
by (12), \(P_j\to P\) in \(C L^4\), and the reference smoothness.
The boundary integrals pass as well. The spatial trace from
\(H^{3/4}\) to \(H^{1/4}\) on a circle is uniform on the radii in
use, by the same normal-frequency proof, and \(H^{1/4}\) on a
one-dimensional circle embeds into \(L^3\). Therefore the cubic
boundary products of the smoothed fields converge, including on
the moving boundary. This justifies the integrated current identity.
The stronger trace estimate (7) was used for smallness in (8).

Integrate on the disks through \(t\le t_1\). At zero \(P=0\).
Keep the quadratic flux on the left and estimate all boundary
cubic terms by (8). With \(Y(t)\) defined by the same supremum
through \(t\), we get
\[
        Y(t_1)^2\le C\int_0^{t_1}Y(t)^2dt+C_T Y(t_1)^{57/28}.
 \tag{13}
\]
The function \(Y\) is continuous, initially zero. Absorb the last
term while \(Y\) is sufficiently small, then apply Gronwall and
continue. Thus \(P=0\) and (4) gives \(h=0\). This proves Section 1.

**Self-check on the failed estimate.** Simply treating \(P\) as
another endpoint gradient in Section 9 of the obstruction note would
require a spatial derivative of \(P\) in \(L^4\). It is only
controlled in \(H^{-1/4}\) here. The cancellation on symmetric
three-tensors and the separate bound on the full graph are both
used before taking the energy supremum.

## 6. A second comparison for curves with a strict sign on the cone

There is a different extension which does not require (1).
Suppose at the scalar state \(u_*\), for one sign \(\sigma=\pm1\),
\[
   \sigma A'(u_*)[\xi,\xi]>0
       \quad\text{for every nonzero } A(u_*)\text{-null }\xi .
 \tag{14}
\]
This is equivalent to the same strict sign for \(q'\), since
differentiating the density gives a multiple of \(q\) on the cone.
The comparison of Section 1 holds for references in a sufficiently
small neighborhood of this state. In particular the unselected
obstruction follows there, with arbitrarily small data if such states
occur arbitrarily close to zero.

### A positive definite matrix from a scalar reparametrization

There exists a real \(d_0\) such that
\(\sigma A'(u_*)+d_0 A(u_*)\) is positive definite. To see this,
maximize the smallest Euclidean eigenvalue of the pencil on the
real line. It tends to minus infinity at both ends by indefiniteness
of \(A(u_*)\). At a maximum the minimizing eigenspace contains
an \(A(u_*)\)-null unit vector. Otherwise \(A(u_*)\) is strictly
of one sign there, and a small perturbation of the pencil parameter
in the corresponding direction increases the minimum. This follows
by compactness of the unit sphere, first near the minimizing vectors,
then away from them by the strict gap. Evaluating at the null vector
shows that the maximum is positive.

Choose \(r'(u)=a(u)>0\) with \(a(u_*)=1,\ a'/a=-\sigma d_0\).
In this section let \(Q(r(u))=A(u)/a(u)\), \(R=r(U)\),
\(h=r(u)-R\), \(Q=Q(R)\) when the argument is suppressed, and
\(B=Q'(R)\), the derivative in the new variable. Then
\[
       B=\frac{A'(U)-(a'/a)(U) A(U)}{a(U)^2}.
\]
Thus \(K=\sigma B^{-1}\) is positive definite with uniform bounds
on a small closed state interval. Unlike in Sections 2–5, \(B\)
may now vary. With a matrix primitive \(\mathcal A'=Q\), put
\(N=\mathcal A(R+h)-\mathcal A(R)-Q(R)h\).
The exact difference equation is
\[
                \partial_{ab}(Q^{ab}h+N^{ab})=0 .
 \tag{15}
\]

### Vector potential with an exact divergence constraint

Solve the zero-data linear system for three potentials \(v^a\)
\[
        \partial_b\big(Q^{bc}\partial_c v^a+
                     (\partial_c Q^{ba})v^c+N^{ba}\big)=0 .
 \tag{16}
\]
Here \(Q\) is smooth, only the source involves the unknown weak
field, and \(\partial N\in C_tH^{3/4}_x\) locally as before.
Thus \(p_j^a=\partial_j v^a\in C_t H^{3/4}_x\). Taking
\(\partial_a\) of (16) and interchanging \(a,c\) in the second
term of the double divergence gives
\(\partial_{bc}(Q^{bc}\partial_a v^a+N^{bc})=0\).
The lower order correction in (16) is essential. As in (4),
the initial traces of the difference vanish, including the time
trace by \(\partial N(0)=0\). Smooth adjoint comparison gives
\[
                             \partial_a v^a=h .
 \tag{17}
\]

For \(T=(1,d)\) from \(Q\) as in Section 4, set
\[
  J_2^i=K_{ac}
   \left(\tfrac12 T^i Q^{jk}p_j^a p_k^c
                  -(T^j p_j^a)Q^{ik}p_k^c\right)
                            +\tfrac12 T^i |v|^2 .
\]
All free and summed indices in this formula run over spacetime.
The two positive matrices, \(K\) on field labels and the spatial
Schur complement on spatial derivatives, give coercivity in
\(|p|^2+|v|^2\) for both time energy and strict lateral flux.
At fixed coefficients diagonalize \(K\) to see this directly.

Writing \(T v^a=T^j\partial_j v^a\), the only bulk term outside
\(O(|p|^2+|v|^2)\) from the divergence is
\[
 K_{ac}(T v^a)\partial_b N^{bc}
   =\sigma (T v^a)h\,\partial_a h
            +O\big(|p|\,|h|^2(1+|\partial h|)\big).
\]
This uses the exact matrix product \(K_{ac}B^{bc}=\sigma\delta_a^b\).
Using (17) the leading term is the divergence of
\[
             J_c^a=\sigma\left((T v^a)h^2/2-T^a h^3/6\right)
 \tag{18}
\]
up to \(O(|p|^2)\) on a bounded state range. Indeed
\(\partial_a(T v^a)=T h+(\partial_a T^j)p_j^a\). The corrected
current \(J_2-J_c\) stays coercive on both faces for sufficiently
small \(\|h\|_\infty\), since \(|h|\le\sqrt3|p|\).
For the remainder use slice Hölder and interpolation from
\(L^2\) to \(H^{7/4}\) at \(3/4\), followed by \(L^6\) embedding,
\[
 \int |p||h|^2|\partial h|
       \le \|p\|_2\|h\|_6^2\|\partial h\|_6
       \lesssim \|p\|_2^{1+8/7}.
\]
This is bounded by a constant times \(\|p\|_2^2\) on bounded
energy intervals. All constants use only fixed disk geometry
and the assumed norms. The identity is justified by smoothing the
potentials as in (12). The divergence constraint commutes exactly
with spatial smoothing, and each principal contraction of second
derivatives converges in \(C L^2\) by (16) and the same commutator
bound. The traces converge by the circle estimates of Section 5.
Gronwall and a continuity argument starting at \(h=0\) therefore
give \(h=0\) on each strict disk.

**Check outside the fixed span.** For instance
\(A(u)=\operatorname{diag}(-1,1+u,1+2u+u^2)\) near zero has
strictly positive derivative on the flat null cone, and the three
coefficient matrices of \(1,u,u^2\) are independent. It satisfies
(14) while failing (1). The scalar metric realizing it is
\(g=|\det A| A^{-1}\). For the sign-changing example of Section 1,
adding a multiple of \(A\) to \(A'\) cannot yield a definite
matrix, by restriction to the cone. Thus positivity of this
particular vector energy cannot be assumed in that example.

## 7. Where the Hessian calculation stops

For a general curve let \(Q=Q(R)\), \(B=Q'(R)\) as in Section 6
and write \(N^{ab}=\tfrac12 B^{ab}h^2+O(h^3)\).
The tempting extension of (3) takes \(L\psi=-h^2/2\) with
\(L=Q^{ij}\partial_{ij}\) and seeks \(h=D\psi\) with
\(D=B^{ij}\partial_{ij}\), up to higher order errors. The operator
\(L^*D-D^*L\) has a third order term. At a common null covector
of \(Q,B\), its cubic coefficient, omitting Fourier factors, is
\[
  2 Q[dR,\xi]\,Q''(R)[\xi,\xi].
 \tag{19}
\]
Indeed terms from differentiation of the outer divergence coefficients
carry \(Q[\xi,\xi]\) or \(B[\xi,\xi]\), and the term from differentiating
the inner \(Q\) carries \(B[\xi,\xi]\). First-order corrections to the
two second-order operators do not affect (19) at a common zero.

For \(Q(R)=\operatorname{diag}(-1,1+R,1-R+R^2)\) at zero, take
\(\xi=(-1,1/\sqrt2,1/\sqrt2)\) and a planar reference with
\(dR\) a nonzero multiple of \((-1,1,0)\) there. Such a reference
comes from smooth simple-wave data through zero of nonzero slope.
Then \(Q''[\xi,\xi]=1\) and (19) is nonzero. Here also (14) fails.
An error involving a full derivative of \(P\) cannot simply be put
in \(L^2\) on the right of (11). The next argument uses the smooth
reference linearization and avoids the identity \(B:P=h\) entirely.

## 8. General scalar comparison by a frequency estimate

**Claim.** The comparison in Section 1 holds for every smooth
Lorentz density \(A\) with \(A^{00}<0\), without (1) or (14).
We retain the same time slices, strict reference speed margin,
bounded positive radii, and continuous ordinary endpoint class.
In particular, the two extra matrix hypotheses above were only
needed for their respective potential arguments.

We give the estimate explicitly. An unrestricted sum of critical
\(L^4_t L^\infty_x\) estimates for the first derivatives could lose a
logarithm. The argument will instead bound their **spacetime cubic
integral** in terms of the local energy. It uses only a smooth
linear wave estimate, proved below in Sections 10–11. No dispersive
estimate with rough coefficients is being assumed.

Write \(A=\sqrt{|\det g|}\,g^{-1}\). Use the scalar coordinate
\[
       r'(u)=-A^{00}(u),\qquad Q(r(u))=A(u)/r'(u),
                   \qquad Q^{00}=-1 .
\]
It is strictly increasing, and this choice preserves the divergence
equation with the transformed density. With \(R=r(U)\),
\(h=r(u)-R\), write
\(\mathcal R=\mathcal A(R+h)-\mathcal A(R)-Q(R)h\)
where \(\mathcal A'=Q\). Then \(\mathcal R^{00}=0\) identically.
The difference equation has two useful forms. Here \(i,j=1,2\)
are spatial indices.
\[
 \begin{split}
   L h:=\partial_{ab}(Q^{ab}(R)h)&=\partial_i f_i,\qquad
           f_i=-2\partial_t \mathcal R^{0i}-\partial_j\mathcal R^{ij},\\
   \partial_a(Q^{ab}(R+h)\partial_b h)
       &=-\partial_a\big((Q^{ab}(R+h)-Q^{ab}(R))\partial_b R\big).
 \end{split}
 \tag{20}
\]
The first line has a **spatial** divergence with a smooth linear
operator, and the second line has only a first-order source. All
identities hold in distributions by the first-order chain rules.
One may work for a short time with the states in a compact subchart,
by continuity, and restart from equality.

Use a subinterval \(I=[t_0,t_0+\ell]\) of length \(\ell\le1\)
with zero difference data on its initial disk. Write
\[
  e=\sup_{t\in I}\|(h,\partial_{t,x}h)(t)\|_{L^2(D_t)},\qquad
  A_I=\int_I\|h(t)\|_{L^\infty(D_t)}\,dt .
\]
Let \(M_0\ge1\) bound the \(H^{7/4}\times H^{3/4}\) slice norms of
\(h,h_t\) on the entire original disk family. Constants may depend
on this bound, the smooth reference, the charts and geometry, but
not on \(e\), \(\ell\) or a frequency. By Taylor's formula in the
first line of (20),
\[
    \|f(t)\|_{L^2(D_t)}
       \lesssim e\|h(t)\|_{L^\infty(D_t)} .
 \tag{21}
\]
The factor on the right follows term by term from \(h\,\partial h\)
and \(h^2\partial R\). There is no second time derivative to bound.

### Energy for the second line

While \(\|h\|_\infty\) is small enough, the reference multiplier
\(T=(1,d(R))\), with \(d^i=Q^{0i}/Q^{00}\), gives coercive time energy
and nonnegative lateral flux also for \(\widetilde Q=Q(R+h)\).
Use
\[
 J^a=T^a\big(\widetilde Q[\partial h,\partial h]+h^2\big)/2
                  -(T h)\widetilde Q^{ab}\partial_b h .
\]
At \(h=0\) in the coefficients this is the reference flux of Section 4,
with the extra positive transport of \(h^2/2\). The strict margin
and compactness preserve the signs under small changes.
Upon differentiating, the two Hessian terms cancel except inside
the divergence in (20). Its source has size
\(O(|h|+|\partial h|)\), and
\(|\partial\widetilde Q|\lesssim 1+|\partial h|\). Thus
\[
    e^2\lesssim \ell e^2+
           \int_I\int_{D_t}|\partial_{t,x}h|^3dx\,dt .
 \tag{22}
\]

For rigor, on open subslabs smooth \(h\) in spacetime, keeping
\(\widetilde Q\) fixed in this verification. The divergence of the
smoothed gradient times \(\widetilde Q\) converges locally in \(L^2\)
to the second line of (20). Indeed the commutator
\(\partial_a[m(\eta_\delta*v)-\eta_\delta*(mv)]\) tends to zero
in \(L^2\) for \(m\in W^{1,4}\), \(v\in L^4\) on slightly larger
patches. Its two terms use \((\partial_a m)(\eta_\delta*v)\)
and the differentiated kernel against
\((m(x)-m(x-y))v(x-y)\). The latter is bounded by
\(C\|\nabla m\|_4\|v\|_4\) using translations and
\(\int |y||\nabla\eta_\delta(y)|\,dy=O(1)\).
Smooth density gives convergence of the sum to zero. Apply this
with \(v=\partial_b h\). The other current terms converge by
Hölder. The resulting distributional divergence identity integrates
on the moving disks by approximating their indicators from inside.
Indeed \(\partial h\) is continuous in time in spatial \(H^{3/4}\)
locally, with continuous \(L^2\) traces on varying circles by the
uniform trace estimate and smooth density. The coefficients are
continuous, so the layer integrals of the quadratic flux converge to
the lateral flux. Time endpoint terms follow by continuity. These
arguments use no assumed energy inequality for weak solutions.

## 9. Closing the cubic estimate with no loss

Let \(\mathcal E_t\) denote the spatial extension of Section 10.
Apply it separately to \(h\) and the components of \(\partial h\).
No time derivative of an extension is taken. Let \(P_N\) now denote
a smooth spatial Fourier decomposition on the full plane at dyadic
frequencies \(N\ge1\), including the low ball at \(1\). Write
\(Z_0 h=h,\ Z_1 h=\partial_{t,x}h\).
The linear estimate proved below on a short interval \(J\subset I\)
with left endpoint \(s\) is
\[
 \begin{split}
 \|P_N\mathcal E_t Z_m h\|_{L^4(J;L^\infty_x)}
    \lesssim{}& N^{m-1}
      \|(h,h_t)(s)\|_{H^{7/4}(D_s)\times H^{3/4}(D_s)}\\
       &+ N^{m+3/4}\int_J\|f(t)\|_{L^2(D_t)}dt ,
                  \qquad m=0,1 .
 \end{split}
 \tag{23}
\]
The geometry conditions are exactly those in Section 1 for the
smooth reference. This is used with \(Lh=\partial_i f_i\) only.
On the **whole** interval \(I\) the initial term vanishes, so
(21) gives
\[
      \|P_N\mathcal E_t Z_m h\|_{L^4(I;L^\infty_x)}
                         \lesssim N^{m+3/4}e A_I .
 \tag{24}
\]
A different use of (23) at high frequency is essential. For each
\(N\) partition \(I\) so that
\(N^{7/4}\int_J\|f\|_2\,dt\le1\) on every piece. The number of
pieces is at most \(1+C N^{7/4}e A_I\) by absolute continuity
and (21), filling consecutive pieces to the threshold except
possibly the last. The initial term on every piece is bounded by
\(M_0 N^{m-1}\). Summing fourth powers gives
\[
      \|P_N\mathcal E_t Z_m h\|_{L^4(I;L^\infty_x)}
           \lesssim N^{m-1}(1+N^{7/4}e A_I)^{1/4}.
 \tag{25}
\]
In particular this step requires no tame high-derivative bound
for \(h h_t\) in terms of \(\|h\|_\infty\) alone.

Assume \(0<e\le1\) and choose dyadic \(K\) with
\(e^{-4/3}\le K<2 e^{-4/3}\). Thus \(K^{3/4}e\asymp1\).
Summing (24) with \(m=0\) through \(K\) and (25) above \(K\),
then using time Hölder, gives
\[
 A_I\le C\ell^{3/4}
             \big(A_I+K^{-1}(1+K A_I)^{1/4}\big).
 \tag{26}
\]
Indeed on \(N>K\) use
\(1+N^{7/4}e A_I\lesssim (N/K)^{7/4}(1+K A_I)\).
The resulting geometric series has power \(-1+7/16=-9/16\).
The extension agrees on \(D_t\), and these convergent sums bound
its full \(L^4_t L^\infty_x\) norm. Multiplying (26) by \(K\)
shows
\[
                           K A_I\le1
 \tag{27}
\]
for \(\ell\) sufficiently small, uniformly in \(e\). Indeed if
\(K A_I>1\), the right side after multiplication is at most
\(C'\ell^{3/4}K A_I\), impossible. Here the control of the low
frequencies uses the zero initial data, without summing an estimate
constant on each low dyadic scale.

For \(m=1\) the low sum in (24) now gives
\[
 \|P_{\le K}\mathcal E_t\partial h\|_{L^4_tL^\infty_x}
      \lesssim K^{7/4}e A_I\lesssim1 .
\]
Its \(L^\infty_t L^2_x\) norm is at most \(C e\) by the simultaneous
\(L^2\) extension and bounded low projection. For \(N>K\), (25)
and the \(H^{3/4}\) extension give the respective bounds
\(C(N/K)^{7/16}\) and \(C N^{-3/4}\). For any such piece \(v\),
\[
        \int_I\int |v|^3\le
         \ell^{3/4}\|v\|_{L^4_t L^\infty_x}\|v\|_{L^\infty_t L^2_x}^2.
\]
The low term costs \(C\ell^{3/4}e^2\). The high terms cost at most
\(C\ell^{3/4}e^2(N/K)^{-17/16}\) each. Sum their **cube roots**
by the triangle inequality in spacetime \(L^3\). We obtain
\[
             \int_I\int_{D_t}|\partial h|^3
                           \le C\ell^{3/4} e^2 .
 \tag{28}
\]
Together (22) and (28) contradict \(e>0\) for sufficiently small
\(\ell\). The case \(e=0\) is already equality. By continuity the
small-energy and coefficient hypotheses hold on a short interval
from any time of agreement. The estimates use the data only on
the open initial disk of each restart. At the supremum of times
of agreement the traces agree there by continuity, so the argument
continues across that time. This proves comparison subject to (23).

## 10. Localization for the linear estimate

We prove (23) using a spatial extension with two sets of matching
conditions. A positive-order extension alone need not give the
estimate for a spatial divergence source.

Use the partition and boundary charts of Section 2 in the obstruction
note. On the half-plane \(y_2>0\) keep the input, and extend to
\(y_2<0\) by \(\sum_{j=1}^7 c_j w(y_1,-jy_2)\), where
\[
                    \sum_{j=1}^7 c_j(-j)^l=1,
                         \qquad -3\le l\le3 .
 \tag{29}
\]
The system is Vandermonde after rescaling the columns. Localize the
input before reflecting and cut off in the larger chart afterwards,
using cutoffs equal to one where needed to recover the partition
on the disk. This operator has the simultaneous \(L^2,H^{3/4}\)
bounds used above, and also the \(H^{7/4}\) and \(W^{3,\infty}\)
bounds. Integer derivative matching through order two suffices
for the last one. The constants are uniform under the translations
and bounded dilations of the spatial disks.

Denote by \(\mathcal E_t^*\) the integral transpose, from full-space
test functions to the disk. In flat coordinates its uncut formula
at \(y_2>0\) on a test \(a\) is
\[
              a(y)+\sum_j (c_j/j)a(y_1,-y_2/j).
\]
The normal derivatives of orders \(l=0,1,2\) vanish at the face
because \(1+\sum_j (c_j/j)(-1/j)^l=0\).
Output cutoffs and output chart densities multiply \(a\) **before**
this transpose, and input cutoffs and inverse densities multiply
the result afterwards. Both operations preserve the asserted
vanishing of the resulting jets. In particular it has zero
extension in \(W^{3,1}\) with bound
\[
       \|\mathcal E_t^*a\|_{W^{3,1}(D_t)}
                           \lesssim\|a\|_{W^{3,1}(\mathbb R^2)} .
\]
It also maps \(H^1\) boundedly into \(H^1_0(D_t)\).
By duality, restricting a full \(H^{-1}\) distribution to the
open disk and then extending has full \(H^{-1}\) norm at most
a constant times its restriction norm (the infimum over all
extensions). To see independence of the extension, approximate
the transposed test in \(H^1_0\) by compact interior tests.
For a restriction which is an actual \(L^2\) function the two
definitions agree. This addresses a possible boundary distribution
in taking a negative-order limit.

For any smooth spatial \(v\) with bounded derivatives, two bounds
will be used. First for \(N>1\) we have
\[
       \|P_N\mathcal E_t v\|_\infty
                       \lesssim N^{-3}\|v\|_{W^{3,\infty}} .
 \tag{30}
\]
This follows from vanishing kernel moments and the extension bound.
Second, if \(v=\sum_{|\beta|\le3}\partial_x^\beta v_\beta\),
\[
       \|P_N\mathcal E_t v\|_\infty
                   \lesssim N^3\sum_\beta\|v_\beta\|_\infty .
 \tag{31}
\]
Indeed move the derivatives onto the transposed translated projection
kernel. The vanishing jets remove every boundary term and its
\(W^{3,1}\) norm is \(O(N^3)\), also for \(N=1\).

### Reduction to a smooth full-space wave

On a fixed neighborhood of the original disk family extend the
smooth reference coefficients as in Section 2, equal to constant
coefficients outside a bounded set and with \(Q^{00}=-1\).
The linear operator \(L=\partial_{ab}(Q^{ab}(R)\,\cdot\,)\)
has smooth bounded coefficients and uniformly positive spatial
Schur complement. We will show that the full-space homogeneous
evolution \(w\) on any sufficiently short \(J\) has
\[
 \|P_N\mathcal E_t(Z_m w|_{D_t})\|_{L^4(J;L^\infty_x)}
 \le C N^{m+3/4-s}
    \|(w,w_t)(s_0)\|_{H^s\times H^{s-1}},\quad
       s=0,\ 7/4,\quad m=0,1 .
 \tag{32}
\]
Here \(s_0\) is the initial time, and a later starting time in \(J\)
is allowed on the corresponding shorter interval. The norm on the
right is global. Only smooth coefficients and the fixed disk geometry
enter \(C\).

Given (32), extend the two traces at \(s_0\) separately with their
positive-order bounds, and extend \(f_i(t)\) by zero outside \(D_t\)
in \(L^2\). Solve on the full space by homogeneous evolution and
Duhamel. For each forcing time the velocity impulse
\(-\partial_i f_i\) has \(H^{-1}\) norm at most \(C\|f\|_2\).
The sign comes from \(Q^{00}=-1\). Apply (32) with \(s=7/4\)
to the initial part and \(s=0\) to the impulses, then use Minkowski.
There is no endpoint term when differentiating the Duhamel displacement
in time, since each impulse has zero displacement.

For the restriction argument the global forced solution only needs
\(C L^2\cap C^1 H^{-1}\). This follows from the smooth linear energy
estimate at order zero on displacement. For instance reduce to the
gradient system of Section 4 with the smooth lower order terms,
including the displacement as an unknown, and apply the \(H^{-1}\)
estimate to that system. The latter follows by duality with its
backward adjoint in \(H^1\), whose symmetrizer is the inverse of
the original one after normalization of the time matrix. Spatial
gradient compatibility is preserved by approximation with smooth
data, and control of the displacement and its spatial derivatives
in \(H^{-1}\) controls its \(L^2\) norm by Fourier weights.
The local solution and this global solution have the same restriction
by the smooth adjoint argument of Section 2 on the open cone.
For a test compactly inside, its backward support stays a positive
distance inside all earlier sections by the strict speed inequality.
The test therefore sees neither the exterior traces nor the boundary
terms from differentiating the zero extension. This works with
agreement on just the open base. The first time derivatives of the
two solutions agree as distributions on the interior and on slices there by
continuity. Formula (29) ensures the extended restrictions agree
even at \(H^{-1}\) order. This proves (23) from (32).

## 11. Proof of the smooth wave estimate (32)

Here are details of the short-time oscillatory integral estimate,
including the summation over input frequencies. We use the elementary
smooth linear energy theory, one-dimensional van der Corput and
fractional integration in time. No full \(L^4_t L^\infty_x\)
estimate summed at critical Sobolev regularity is used.

### One annulus of initial frequencies

Write \(\Lambda>1\) for a dyadic input frequency. The data have
Fourier support where \(|\xi|\asymp\Lambda\). Normalize their sizes by
\[
             D_\Lambda=\|w_\Lambda(s_0)\|_2+
                        \Lambda^{-1}\|\partial_t w_\Lambda(s_0)\|_2 .
\]
For each of the two roots take the real eikonal phase
\[
  \varphi(s_0,x,\xi)=x\cdot\xi,\qquad
  \varphi_t=-d\cdot\nabla_x\varphi
                       \ \pm\sqrt{H[\nabla_x\varphi,\nabla_x\varphi]}.
 \tag{33}
\]
Here \(d,H\) are smooth functions of \((t,x)\) from \(Q(R)\).
On a fixed enlarged unit annulus, for short uniform time, the
characteristic ODE starting at \((y,\xi)\) has momentum bounded
away from zero and infinity, and the map \(y\mapsto x(t,y,\xi)\)
is identity plus a perturbation with spatial Lipschitz constant
less than \(1/2\). This follows by integrating the smooth Hamilton
equations and their derivatives on that annulus. Invert this map
by contraction. Integrating the phase along the curves (it is
constant there by degree-one homogeneity) gives (33). In particular
\(\varphi-x\cdot\xi=O(|t-s_0|)\) with every fixed finite number
of \(x,\xi\) derivatives on this annulus. Time derivatives are
bounded there. The phase is continued homogeneously of degree one.
All bounds are uniform in starting time on the fixed compact slab.

For precision, the finite approximate solution is a sum over the two
phases and the two inputs of operators
\[
      Tf(t,x)=\int e^{i\varphi(t,x,\xi)} a(t,x,\xi/\Lambda)
                    \widehat f(\xi)\,d\xi ,
 \tag{34}
\]
where \(f\) is one of \(w_\Lambda(s_0)\),
\(\Lambda^{-1}\partial_t w_\Lambda(s_0)\).
Fourier normalization constants are absorbed in the notation.
The amplitudes are compactly supported on the enlarged unit annulus,
uniformly smooth there in \(x,\xi/\Lambda,t\). To see the required
accuracy, put \(\omega=\xi/\Lambda\), and use
\(a=\sum_{\nu=0}^{20}\Lambda^{-\nu}a_\nu(t,x,\omega)\).
Applying \(L\) to \(e^{i\Lambda\varphi(t,x,\omega)}a\) removes the
quadratic term by (33) and leaves
\(i\Lambda\mathcal T_\varphi a+L a\) after factoring out the phase,
where
\[
 \mathcal T_\varphi a
  =2Q^{ij}\varphi_i\partial_j a+
     (Q^{ij}\varphi_{ij}+2(\partial_i Q^{ij})\varphi_j)a .
\]
Here \(i,j\) run over all spacetime indices. The transport time
coefficient is bounded away from zero by separation of the two
roots. Solve \(\mathcal T_\varphi a_0=0\) and
\(i\mathcal T_\varphi a_{\nu+1}=-L a_\nu\) by the smooth ODEs.
At \(s_0\) prescribe the sum of the two leading amplitudes and
the sum weighted by \(i\varphi_{\pm,t}\) to be the two normalized
initial multipliers, with an annular cutoff one on the input support.
At higher orders prescribe zero sum and weighted sum equal to minus
the sum of the preceding time derivatives. The two by two system is
uniformly invertible since \(\varphi_{+,t}-\varphi_{-,t}\) is bounded
below. Initial displacement is exact. Both the initial velocity
error and the residual have amplitudes \(O(\Lambda^{-20})\)
with the corresponding symbol bounds.

For an operator (34), at a fixed time the kernel of \(TT^*\)
is bounded by
\(C_k\Lambda^2(1+\Lambda|x-y|)^{-k}\) for each fixed \(k\).
Indeed the gradient in \(\omega\) of the phase difference has
magnitude at least \(|x-y|/2\), and higher \(\omega\) derivatives
of the difference are \(O(|x-y|)\), by (33). Integrate by parts
on the annulus. Schur's bound gives \(L^2\) operator norm \(O(1)\).
Spatial differentiation through order \(k\) costs \(O(\Lambda^k)\).
Consequently the residual and velocity error have \(H^6\) norm
\(O(\Lambda^{-14}D_\Lambda)\). Ordinary differentiated smooth energy
and Sobolev embedding bound the error in \(Z_m w_\Lambda\)
in \(L^\infty_t W^{3,\infty}_x\) by \(C\Lambda^{-14}D_\Lambda\).
This finite construction suffices for both frequency tails.

### Dispersive estimate and time integration

For the same sign and any two times \(t,s\in J\), the kernel obeys
\[
   \|T(t)T(s)^*\|_{L^1_x\to L^\infty_x}
     \lesssim\Lambda^2(1+\Lambda|t-s|)^{-1/2} .
 \tag{35}
\]
For \(|x-y|>C_0|t-s|\), take \(C_0\) sufficiently large to use
the same integration by parts as at equal time, by the uniform
time bounds on \(\partial_\omega\varphi\).
For \(|x-y|\le C_0|t-s|\), let
\(v_\pm(x,\omega)=-d(s_0,x)\cdot\omega
                \pm\sqrt{H(s_0,x)[\omega,\omega]}\).
The \(\omega\)-Hessian of
\(\varphi(t,x,\omega)-\varphi(s,y,\omega)\) is
\[
      (t-s)\partial_\omega^2v_\pm(x,\omega)
                         +O((1+C_0)|J|\,|t-s|) .
\]
Split the difference first in time at fixed \(x\), then in space
at fixed \(s\). The spatial error uses that the initial phase
is linear in \(\omega\). The Hessian of the square root in a unit
direction perpendicular to \(\omega\) is bounded below in magnitude
by a positive constant. In fact its numerator in a direction \(e\)
is \(H[e,e]H[\omega,\omega]-H[e,\omega]^2\), divided by
\(H[\omega,\omega]^{3/2}\). A finite subdivision gives a fixed
Cartesian direction on each small convex patch with this bound.
Choose \(|J|\) small after \(C_0\). The second derivative test
along that direction gains \((\Lambda |t-s|)^{-1/2}\) when the
product is large. For small product use the annulus volume.
This proves (35) with general shift, since the shift term is linear
in frequency.

Bound (35) by \(C\Lambda^{3/2}|t-s|^{-1/2}\).
One-dimensional fractional integration from \(L^{4/3}\) to \(L^4\)
and \(TT^*\) give
\[
                 \|T f\|_{L^4_t L^\infty_x}
                              \lesssim\Lambda^{3/4}\|f\|_2 .
 \tag{36}
\]
Explicitly, pairing the kernel against two tests uses the time
convolution of their spatial \(L^1\) norms. This bounds \(T^*\)
from \(L^{4/3}_t L^1_x\) to \(L^2\), and these tests norm the
mixed norm in (36) by spatial approximation of point evaluations
on the continuous outputs. The time bound has no logarithmic
loss. For example split convolution with \(|t|^{-1/2}\) at radius
\(r\). The inside is controlled by \(C r^{1/2}\) times the
Hardy–Littlewood maximal function, and the outside by
\(C r^{-1/4}\|f\|_{4/3}\). Optimize and use the strong \(L^{4/3}\)
maximal inequality.

### Output projection and summation

Each \(Z_m\) applied to (34) costs \(\Lambda^m\) and leaves amplitudes
of the same class after dividing by this power. When \(N>\Lambda\),
apply (30) and (36) to three further spatial derivatives and the
lower ones. When \(N\le\Lambda\), write each oscillatory integral
as a sum of spatial derivatives of orders at most three of integrals
of the same class times \(\Lambda^{-3}\). Indeed, for
\(\varphi=\varphi(t,x,\omega)\) and
\(b=a\,\nabla_x\varphi/(i|\nabla_x\varphi|^2)\),
\[
   e^{i\Lambda\varphi}a=\Lambda^{-1}
       \big(\operatorname{div}_x(e^{i\Lambda\varphi} b)
                       - e^{i\Lambda\varphi}\operatorname{div}_x b\big).
\]
Iterate three times on the inner oscillatory factors. All symbols
remain bounded with the needed derivatives. Apply (31) and (36).
The small energy error above satisfies both bounds by (30) and
the unweighted \(L^\infty\) extension estimate. This proves
\[
 \|P_N\mathcal E_t Z_m w_\Lambda\|_{L^4_t L^\infty_x}
 \lesssim
     \min\{(N/\Lambda)^3,(\Lambda/N)^3\}
                     \Lambda^{m+3/4}D_\Lambda .
 \tag{37}
\]
At \(\Lambda=1\) use smooth energy through a fixed high order
for the low input ball, and (30) for \(N>1\).
Finally \(\Lambda^s D_\Lambda\) is bounded by the full input
norm in (32). In both cases \(s=0,7/4\) and both derivative
orders, \(|m+3/4-s|<3\). Both geometric tails in (37) sum to
the asserted power \(N^{m+3/4-s}\). Approximation in the input
norms, with the negative-order extension property in Section 10,
identifies the sum for general data. This proves (32), hence (23)
and the comparison claim of Section 8.

## 12. Self-check on the time traces and a stronger scalar class

The proof above uses the ordinary endpoint. Here we verify which
of its bounds actually need square summation. The same comparison
holds with a **uniform dyadic bound on the displacement alone**,
with the following precise hypotheses. This gives a separate
strengthening. It leaves all the initial data in the original
ordinary spaces.

Use the inhomogeneous Besov norm
\[
        \|v\|_{B^s_{2,\infty}}
                   =\sup_{\Lambda\ge1}\Lambda^s\|P_\Lambda v\|_2
\]
with the same smooth dyadic partition as above. Require
\(u\in L^\infty_t B^{7/4}_{2,\infty}\), understood as a measurable
distribution-valued field with an essentially uniform bound. It
suffices to have the bound locally after spatial cutoffs near the
closed comparison region, up to the base. Assume the scalar range
stays in a compact subinterval of the state chart there. For this
assertion use the equation
\[
                 \partial_{ab}\mathcal A^{ab}(r(u))=0,
                  \qquad \mathcal A'=Q
 \tag{38}
\]
from Section 8 in distributions. Equivalently take the original
weak divergence with first weak derivatives locally integrable,
since the chain rule on the compact interval gives (38), and
the estimates below recover first derivatives for (38). Require
the two distributional initial traces, in the representatives
constructed below. In the \(r\) coordinate these are
\(r(F)\) and \(r'(F)G\) for original data \((F,G)\).
The range condition is automatic on compact comparisons for the
original continuous admissible class. An essential range inside an
open interval without any margin need not give the coefficient
bounds used in this strengthening.

### Smooth compositions and velocity recovery

For \(0<s<2\) smooth composition on a compact range preserves
\(B^s_{2,\infty}\) for bounded inputs, locally or with the constant
part subtracted. To check this, extend the state function smoothly
with bounded derivatives, telescope it on successive spatial low
passes, and write each increment as one annular piece times an
averaged derivative. For input norm \(M\), an increment at
\(\Lambda\) has \(L^2\) norm at most \(C_M\Lambda^{-s}\) and
\(H^2\) norm at most \(C_M\Lambda^{2-s}\). Each of the first two
derivatives on the averaged factor costs at most the corresponding
power of \(\Lambda\) in supremum norm by the low-pass kernel and
the input supremum. Differentiating the annular factor in \(L^2\)
has the same cost per derivative. At output \(N\), sum the
\(L^2\) bounds for \(\Lambda>N\), and the \(H^2\) bounds times
\(N^{-2}\) for \(\Lambda\le N\). The initial low ball is handled
directly, and both sums give \(O(N^{-s})\). The same estimates
permit smooth spatial cutoffs. Local statements use nested cutoffs
and smooth extensions of the state functions.

Write \(v=r(u)\), taking the additive constants zero at the zero
state when working globally. Since \(\mathcal A^{00}=-v\) up to a
constant, set
\[
         p=v_t-2\partial_i\mathcal A^{0i}(v),\qquad
         p_t=\partial_{ij}\mathcal A^{ij}(v) .
 \tag{39}
\]
These are first distributional identities. For a fixed spatial
cutoff \(\chi\), put
\[
 V=\chi v,\qquad P=\chi p,\qquad
 B=2\chi\partial_i\mathcal A^{0i}(v),\qquad
 C=\chi\partial_{ij}\mathcal A^{ij}(v).
\]
Then \(V_t=P+B,\ P_t=C\) exactly. Moving the cutoff through spatial
derivatives by the product rule and using the composition estimate
gives the uniform dyadic bounds
\[
 \|V_\Lambda\|_2\lesssim\Lambda^{-7/4},\qquad
 \|B_\Lambda\|_2\lesssim\Lambda^{-3/4},\qquad
 \|C_\Lambda\|_2\lesssim\Lambda^{1/4}.
\]
To bound the time integration constant for \(P\), pair
\(P=V_t-B\) with a fixed smooth time average of mass one supported in the
open interval, then integrate \(P_t=C\) from that average.
Thus every \(P_\Lambda\) has a Lipschitz \(L^2\) representative
and \(V_\Lambda\) is absolutely continuous. For sufficiently
large \(\Lambda\), choose a forward or backward interval of length
\(\delta=1/\Lambda\) at the time in question. Averaging \(P\)
on that interval gives
\[
  \|P_\Lambda(t)\|_2\le
    2\delta^{-1}\sup\|V_\Lambda\|_2+\sup\|B_\Lambda\|_2
                                  +\delta\sup\|C_\Lambda\|_2
       \lesssim\Lambda^{-3/4}.
 \tag{40}
\]
The finitely many low bands use a fixed shorter length. This
includes one-sided bounds at the initial slice. Hence \(v_t\)
is uniformly in \(B^{3/4}_{2,\infty}\) by the equation.

In particular \(v\) is continuous up to the base in \(H^{7/4-\delta'}\)
for every small \(\delta'>0\), by continuity of each band and
uniform square summability after the small loss. Compositions
are then continuous there, and (39) gives the same assertion for
\(v_t\) in \(H^{3/4-\delta'}\). The inverse chart gives first
weak derivatives and the claimed traces in the original variable
by (28) of the obstruction note, or by the product proof of (6)
at the lower orders. Use this continuity only for interpreting
the equation, taking traces and restarting. In every frequency
estimate the original dyadic powers hold at **every** time by
continuity of the bands. Translations and fixed invertible spatial
linear maps preserve these dyadic bounds since only a bounded
number of annuli overlap. The time shear adds a constant combination
of first spatial derivatives to the velocity.

### Where the endpoint enters

The energy argument in (22) only needs continuity of \(\partial h\)
in \(H^\sigma\) with \(\sigma>1/2\) for the traces and \(L^4\)
embedding. The estimates (23)–(28) require the following additional
checks.

1. In (32) the proof sums the geometric tails of (37) against
   \(\sup_\Lambda \Lambda^s D_\Lambda\). Thus for the positive
   orders in (23) full-space input extensions in the respective
   Besov spaces work with no loss. Use the actual cutoff fields on
   a neighborhood of the closed cone, subtracting a smooth extension
   of the reference. On the initial interval with zero interior data
   take the zero extension of those zero traces so (24) stays exact.
   On later partition pieces the uniform full input bounds suffice.
2. For the high-frequency \(L^2\) estimate on the extended first
   derivatives, \(\mathcal E_t\) composed with restriction is
   uniformly bounded on full \(L^2\) and \(H^1\). For input annuli
   \(\Lambda\le N\) use the \(H^1\) bound times \(N^{-1}\), giving
   \(C N^{-1}\sum_{\Lambda\le N}\Lambda^{1/4}\).
   Above \(N\) use \(C\sum_{\Lambda>N}\Lambda^{-3/4}\).
   Both cost \(O(N^{-3/4})\). For the low sum use only the interior
   \(L^2\) norm, exactly as in Section 9.
3. The full-size initial difference need vanish only on the base
   disk of each restart. Interior traces there are defined by the
   weaker continuous representatives just obtained. The negative
   extension argument in Section 10 uses equality on this open disk,
   so the exterior part of a cutoff field never enters (24).

These checks establish the comparison for (38). In particular it
holds for the smaller ordinary bounded endpoint class with the
stated range and traces, with no selection. This is a local
weak–smooth comparison. It asserts no uniqueness between two
arbitrary rough solutions.

### Consequence on the larger moving family

Apply the result first on fixed strict interiors as in Section 3
of the obstruction note. For the ordinary scalar class (15) there
already contradicts a uniform \(H^{7/4}\) bound. There is also a
direct contradiction in the larger Besov class. Use the smaller
disks around (48) in Section 14 there. To reduce to the fixed
center used here translate by the constant center velocity
\(g_a-C_2e_1\) of that disk, preserving time. In that frame (49)
gives the reference speed bound by \(C_2\) in **all** directions
throughout the disk, since (49) holds for every reference state
there and every \(n\). The strict shrinking rate is \(C_2+\kappa\).
The comparison therefore gives actual equality, with no smooth
approximation limit, on each of the countably many interiors.
The open strip (50) and integral (51) force infinite local spatial
\(L^2\) norm of \(u_s\) on almost every small positive slice.
Yet \(B^{7/4}_{2,\infty}\) embeds locally into \(H^1\) by the
geometric high-frequency sum. This is impossible.

## 13. Scope and endpoint checks

* **Ordinary scalar theorem.** Under the scalar hypotheses of
  [the project overview](../README.md), the equivalences in
  Section 8 of [the obstruction note](02-obstruction.md) hold
  also if one deletes the approximation requirement from the
  continuous endpoint solution class. Indeed a nonconformal
  interval supplies a defective scalar state by that note's
  quadratic-form argument. Use its monotone datum and apply
  Sections 8–11 above on each strict interior. This forces
  agreement with the plane and contradicts the \(7/4\) lower
  bound. For the small-data quantifier the defect may be
  arbitrarily flat, since every comparison is for one fixed
  background and fixed interior before any exhaustion.
  The converse still uses the three-dimensional density change
  \(d\Psi/du=\sqrt{\theta}\) and gives proper solutions as well.
* **Additional excluded class.** Under the compact chart margin
  and trace conditions of Section 12, even local boundedness
  up to the base in \(B^{7/4}_{2,\infty}\) of the field is
  impossible for the monotone counterexample. The ordinary
  \(H^{7/4}\) data estimate has not been weakened. No conclusion
  for unrestricted logarithmically weighted solution norms is used.
* **Self-check on the exponents.** The balance
  \(K^{3/4}e\asymp1\) controls the low sum of (24).
  The high-frequency \(L^2\) tail at derivative order \(3/4\)
  then starts at \(K^{-3/4}\asymp e\). Replacing that order by
  \(3/4-\delta\) introduces \(K^\delta\) at this step. A positive
  logarithmic growth allowance in the bound for a dyadic piece
  likewise leaves an unbounded factor. The proof does not absorb
  either loss. It also does not infer smooth lifespan collapse
  from the cubic energy estimate. That conclusion for exact
  mollifications rests on the independent moving-disk argument
  of Section 13 in the obstruction note.
* **Separate gradient question.** The neighborhood cubic identity
  for a gradient symbol is necessary under the stated universal
  quantifier. The mixed-coefficient test at the end of the
  obstruction note and a derivation of the converse are pursued
  in the [gradient continuation](04-gradient-sufficiency.md).
  All comparisons in this scalar continuation are author
  calculations and self-checks.
