# Physical estimates for the differentiated weights

This is an author derivation and self-check for the gap after
(61a) in the [sixth note](06-packets-and-flux.md). Equation
numbers without letters refer to the [fourth note](04-gradient-sufficiency.md),
capital letters to the [fifth](05-directional-estimates.md),
and labels ending in \(a\) to the sixth. The issue is whether
the ordinary state estimate and its variation can cross
\(s=1+\sigma_\dagger\) from (56a).

Sections 1–7 give the energy argument leading to (24b).
Sections 8–12 improve the packet estimate and specify the
solution class. Sections 13–18 treat the large diagonal
correction and recover the original bands. Section 19 gives
the combined range (94b), the limiting inequalities and
a test of the spatial moment. Earlier stopping points are
retained to show which estimates change. The
[eighth note](08-displaced-packets.md) takes up this
spatial test and gives a further range in (48c).

## 1. Scope and parameters

Keep the homogeneous reduced scalar equation
\[
 q^{ab}(\partial\phi)\phi_{ab}=0,\qquad
 p=(\phi_t,\nabla\phi),\qquad
 dq(p)[k](k,k)=0\quad\text{when }q(p)(k,k)=0.                     \tag{1b}
\]
Here \(q\) is smooth symmetric Lorentz of signature \((-++)\)
with \(q^{00}<0\) in the original time slicing. Use the null
identity on an open neighborhood of the relevant states, and
the normalization and two shifted roots (1)–(2). No sign on
either root is imposed. First take a smooth solution in the
small bootstrap ball about zero on a subinterval of \([0,1]\),
with \(\sup_t\|p(t)\|_{H^s(\mathbb R^2)}\le\epsilon_0\).
All the Sobolev norms are ordinary full-space inhomogeneous
norms. Write \(s=r-1=1+\sigma\) and take
\[
 \frac{27}{44}<\sigma\le\sigma_\dagger,\qquad
 \frac34<\tau<\tau_c(\sigma),\qquad
 1-\tau<a<\frac14,\qquad b=\frac45 .                            \tag{2b}
\]
In fact (8a) at \(3/4\) has value \(27/8-11\sigma/2\).
The positive root is increasing. In this range
\(0.246<a<0.25,\ 0.75<\tau<0.754,\ 0.613<\sigma<0.617\).
In particular \(2a<\sigma\), but \(5a/2<\sigma\) need
not hold. For the background and variation cutoffs still
use \(L\simeq N^b,\ M_*\simeq N^{1/2}\), respectively.

The proof uses the following strict powers repeatedly.
\[
 \begin{split}
      b(1+a)&<1,\\
      1-b(2\tau-a)&<0,\\
      1-2\tau+2a&<0,\\
      b(3-\tau+a)-2&<0,\qquad
      b(3-2\tau+4a)-2<0 .                                      \tag{3b}
 \end{split}
\]
Each follows by comparison to \(a=1/4,\tau=3/4\).
Using \(b=4/5\) here is convenient because the same cutoff
works for the whole interval.

### Estimates being retained

Use \(U,Z\) from (2),(38), so \(p=\Pi(D_x)U\) and the
variation through spatial gradients is \(z=\Pi(D_x)Z\).
Retain the weights, envelope \(f_N\), \(A_N=f_N/m_N\),
\(E\) and \(G_*=\|Z\|_2\) from (35),(39). The small factor
needed for positivity is always obtained in the ordinary
bootstrap norm. The smoothness of higher derivatives is
used to justify calculations. No constant in the estimates
will depend on the smooth higher norms.

Use the packet estimate (7a) with
\(d<\tau_c/(2+\tau_c)\) sufficiently close to this upper
bound that
\[
       d>a,\qquad d/2>\tau-\sigma,\qquad
       1-\sigma-a-d/2<0 .                                      \tag{4b}
\]
This is possible by (8a) and the strict choices in (2b).
The proofs of (2a)–(8a) work also on this small extension
of the interval there. Indeed \(2d<0.55<\sigma\),
\(\tau_c<0.754\), and the reconstruction inequality
\((k+d)\sigma>d/2\) follows from \(\sigma>1/2\).
The bounds (C),(AL) used in their proof need \(2\sigma>1\)
for the background products, and use no energy estimate
being proved here. For the variation use the global
\(\sup_t G_*\) for \(B_J\).

For later use, take
\[
 \begin{split}
 {\cal A}_{J,\theta}(t)
   &=\left(\sum_\beta
       \|\pi_{\beta,\theta}\Delta_J U(t)\|_\infty^2\right)^{1/2},\\
 H(t)&=1+\|p(t)\|_{C^\tau}+
          \sum_{J\ge2}\ \sum_{\theta\gtrsim J^{-a}}
                       J^\tau{\cal A}_{J,\theta}(t) .
                                                                    \tag{5b}
 \end{split}
\]
Use dyadic widths through one with the final near cap,
a fixed number of enlarged grids, and smooth annular
versions of the low inputs in (24). Partial factors such
as \(1-\chi(\cdot/L)\) need only boundedly many versions
at each \(J\), by support. Other smooth projections within
one of the rectangles can be applied with uniform kernel
\(L^1\) cost to an enlarged input. For finitely many small
\(J\) use Bernstein. Then \(\|H\|_{L^2_t}\lesssim1\)
by (7a), since the dyadic series with terms
\[
        J^{\tau-\sigma-d/2}(1+\log J)^{3/2}
\]
converges. All terms in \(H-1\) together cost \(O(\epsilon_0)\)
in this time norm. We use (7a) directly on \(Z\) only for
the near terms. In particular \(H\) involves no variation.
The sum **inside** \({\cal A}\) will permit the actual test
to have an arbitrary translation on narrow sectors.

In the rest of the calculation retain the low and high
equation splits including (20a)–(22a), the two algebraic
operator corrections (I),(J), the first closure after (25),
the near/complementary decomposition and (30) including its
sign. The input residual proofs use
\(\gamma+b\tau<1\), which holds since
\(\gamma=(1-\tau)/(1+\sigma-\tau)<0.292\) here.
The Taylor error \(N L^{-\sigma-\tau}\) decays by a power,
as does \(M_* N^{-\sigma}\). The ratio table (27a)
still sums since \(2s>3\) and \(s>1\). We verify the
remaining replacements below. They give a proof path
independent of (11a) and of the limiting summation
hypotheses discussed after (60a).

## 2. Derivatives in physical space

We first prove a version of (61a) allowing spatial and time
derivatives and placing the same time function on every
frequency. Let \(\partial^k\) denote any combination of \(k\)
spatial and time derivatives with at most three in time.
For each needed finite order and dyadic \(D\) one has
\[
 \begin{split}
 \|\partial^k P^D\|_\infty &\lesssim H D^{k-\tau}\quad(k>0),
                 \qquad P^D=P_{\le D}p,\\
 \|\partial^k U_D\|_\infty &\lesssim H D^{k-\tau}\quad(k\ge0).
                                                                    \tag{6b}
 \end{split}
\]
At order zero on a band and for positive spatial derivatives
this follows from the mean-zero kernels and annular recovery
of \(U_D\) from \(p\). For \(l=1,2,3\) time derivatives, use
\(p_t=F^h(p)\partial_h p\) recursively. Each term in
\(\partial_t^l p\) is a smooth coefficient of \(p\) times
a product of spatial derivatives of positive orders adding
up to \(l\). Project to frequencies \(\lesssim D\). When
all input frequencies are at most \(C D\), use
\(C H D^{j-\tau}\) on one derivative factor of order \(j\)
and \(C D^{j'}\) on the others. For a largest input
\(K\gg D\), two inputs must be comparable to \(K\).
This includes the coefficient, with its constant separated.
Use \(L^2\) on these two factors, giving product norm
in \(L^1\) at most \(C K^{l-2s}\) after bounding the other
derivative factors in the supremum norm. One may group
smaller inputs by partial sums, and only finitely many
choices of the two largest slots and their relative scales
are required. The projection from \(L^1\) to \(L^\infty\)
costs \(C D^2\). Thus the upper tail is bounded by
\(C D^{l-2\sigma}\) since \(l\le3<2s\), sufficient by
\(2\sigma>\tau\). Additional spatial derivatives of the
output cost powers of \(D\). This proves (6b), without
differentiating the Hölder norm in time.

### Weight increments

Keep the global and local absolute bounds (23a) with their
Euler derivatives as in Section 12 of the sixth note.
Their induction uses \(2a<\sigma\) through **one** ordinary
derivative. For the second derivative allow the actual local
loss \(C(1+\log L)L^{(5a/2-\sigma)_+}\). Independently,
with \(E_y=y\cdot\partial_y\), we have
\[
 \|\partial^k E_y^e\partial_y^j w_D(t)\|_{L^\infty_{x,y}}
                \lesssim H(t) D^{k-\tau+(1+j)a}.               \tag{7b}
\]
Here \(e,j\) range over any fixed finite set. The bound
continues to hold with additional ordinary derivatives
scaled by \(D^{-a}\).

Indeed take (16) at the evaluation point, with the state
variables and the smoothed jet frozen there. Each differentiated
state or jet factor of spacetime order \(h\) can be charged
\(C D^h\) by (23a) and the induction on earlier increments.
For the jet, additional ordinary derivatives on the smoothing
kernel cost \(D^a\) each. Repeated commutation with \(E_y\)
uses the kernels described before (57a). A shell of width
\(\theta\gtrsim D^{-a}\) with \(j_1\) ordinary derivatives
on the explicit angular multiplier has kernel \(L^1\)
norm at most \(C\theta^{-1-j_1}\) on the annular rectangle
\(D,D\theta\). This follows from (4),(15) by the same
linear rescaling as in (24a). State derivatives preserve
the angular zero and the powers of the denominator.
Euler derivatives of the homogeneous factors do not increase
the angle loss. Put (6b) on the explicit band with all its
remaining derivatives. The dyadic angular sum and the
remaining \(j-j_1\) derivatives give (7b). In particular
there is only one \(H\) even for a differentiated increment.

For a sum of increments through \(K\), the bound without
spacetime derivatives at ordinary order \(j\) is
\(C(1+H\sum_{D\le K}D^{-\tau+(1+j)a})\).
Use the absolute bounds for \(j=0,1\) when a constant is
needed at every time. At positive spacetime order \(k\)
the sum costs \(C H K^{k-\tau+(1+j)a}\). The same statements
hold with the indicated Euler derivatives and additional
ordinary derivatives scaled by \(K^{-a}\).
All statements about the value of a symbol and its scaled
derivatives here are physical estimates. They do not bound
its absolute spatial Fourier transform by the same number.

### Low transport

Apply the local operator rule of Section 6 of the sixth note
to the following estimates. As previously the unrestricted
moments come from the absolute estimates before cancellation,
and \(b(1+a)<1\) disposes of the tails.

* At band \(D\) in (14) the discarded increments of the
  weight jet at \(K\ge D\) have bound
  \(C H D^{-\tau+2a}\) by (7b), up to the smooth cutoff at
  \(L\). In (E) the even smoothing of the earlier jet costs
  \[
       C D^{-2a}\left(1+H\sum_{K<D}K^{-\tau+4a}\right).
  \]
  These bounds also hold with the extra \(L^{-a}\)-scaled
  derivatives. For the Taylor remainder use the third
  derivative on the enlarged ball for each scaled derivative.
  Multiplication by the actual differentiated input in (14)
  at cost \(C H D^{1-\tau}\) gives the powers
  \(1-\tau-2a\) and \(1-2\tau+2a\), both negative.
* In (24a) a derivative of the earlier undifferentiated
  or radial jet costs \(C H D^{1-\tau+a}\). A derivative
  of the tangential jet costs \(C H D^{1-\tau+2a}\).
  For the radial estimate pass the Euler derivative through
  the convolution as in (23a), bounding the resulting kernels
  on the earlier weight. Equivalently the difference between
  the radial vectors on the smoothing ball costs \(D^{-a}\)
  times an ordinary derivative. By (F) the radial quotient
  costs \(C/\theta\) and the tangential one costs \(C\).
  The explicit band costs \(C H D^{-\tau}\). Hence both
  contributions together are bounded by
  \[
                    C H^2(1+\log D)D^{1-2\tau+2a}.              \tag{8b}
  \]
  The two time factors are needed even when the explicit
  input and the earlier jet come from nearby bands.
* Retain (25a) **before** its last relaxation. Its exponent
  \(1-\sigma-\tau+a(1/2+\tau)\) is less than \(-0.05\).
  Keep the local proof after (56a) for the low residual,
  velocity and differentiated smooth factors, at exponent
  \(1-2\sigma+a/2<0\). The frame time substitution and
  undivided background error use \(1-2\sigma<0\).
  The near term (19) uses (AB),(AC) with (4b). There one
  only needs the smoothed jet and its scaled derivatives
  bounded, which follows from the first ordinary derivative
  and differentiation of the smoothing kernel.

This resolves the smoothing and earlier-jet questions after
(61a). Retaining \(D^{1-\sigma+3a/2}\) in (24a) would
give \(1-\sigma-\tau+3a/2\), which can be positive in (2b).

## 3. Shifted products and the order-three operator error

Here is a physical version of the shifted estimate for (I).
It avoids needing more Taylor terms as the parameters approach
the lower end of (2b). Write \(B_0=N L^{-a}\), let \(\xi\)
be the midpoint of the two external frequencies, and
\(r_1,r_2\) the two coefficient frequencies. Consider the
pairing with symbol factors
\[
 \widehat F_1(r_1,(\xi+t r_2/2)/N)
 \ \widehat F_2(r_2,(\xi-t(r_1+r_2)/2)/N),\qquad 0\le t\le1,    \tag{9b}
\]
where hats denote transformation in \(x\) only.
The difference of external frequencies is \(r_1+r_2\).
Take smooth annular extensions. Polynomial factors in
\(r_1,r_2\) are distributed as monomials, putting each
component \(r_{jh}\) on \(F_j\) as
\(\partial_{x_h}/\mathrm i\) **before** taking bounds.
Suppose the resulting factors have \(L^\infty_{x,y}\)
bounds \(C_1,C_2\) also after any fixed needed number
of \(L^{-a}\)-scaled \(y\) derivatives. Assume the absolute
Fourier majorants from (23a) with unrestricted moments
\(C_m L^{m+C}\), after pulling out any explicit powers of
\(N\). Then the operator on the \(N\) band costs
\(O(C_1 C_2)\) plus a tail of arbitrarily negative power
of \(N\). The same assertion holds for one factor with
a shift by a fixed bounded multiple of its own frequency.

For proof, cut each \(r_j\) smoothly through \(c B_0\).
The discarded part has the stated decay by unrestricted
moments since \(L/B_0\) decays by a power. Here one uses
the unrestricted majorants with the shifted arguments and
Schur as for (L), before any expansion on rectangles.
Divide both external frequencies into squares of side
\(B_0\), leaving only boundedly many partners. On a pair,
write the normalized midpoint as \(y_0+L^{-a}w\) with
\(w\) bounded. For each factor separately expand in
\(w,r_1/B_0,r_2/B_0\) on fixed enlarged boxes. In making
this expansion regard the two shift variables in the
**argument** as independent of the Fourier transform
variables. For instance expand the physical function
\[
          F_1(x,y_0+L^{-a}(w+t z_2/2))
\]
in \(w,z_2\) and only afterwards take its spatial transform
at \(r_1\) and set \(z_2=r_2/B_0\). The absolute sum of
the supremum norms of these series coefficients is
\(O(C_1)\) by integration by parts. The same reasoning
gives \(O(C_2)\) for the other factor. For a term in
the product series the exponentials in the midpoint
translate the two external fields. Exponentials in
\(r_j/B_0\) translate the corresponding physical coefficient
after its smooth low-pass. This gives an integral of two
translated fields and two translated coefficients at a
common integration variable, bounded by Hölder. The external
pair sum uses Cauchy and bounded overlap. These operations
can first be performed on smooth fields and finite sums,
with the separated constant Fourier atoms included. The
bounds are uniform in \(t\). This proves the assertion,
including the one-factor version. Replacing a shifted
Fourier convolution directly by a pointwise product would
have missed the independent translations.

### Derivative count

Use the same \(S,S_1,S_2\) as in (12),(22),(J). Their
algebraic cancellations at orders zero, one and two are
unchanged. For the first omitted order in (I) use (9b)
on the integral Taylor remainder of each product with
\(S_d\), \(0\le d\le2\). Against \(\mathrm i A\) retain
degrees through \(2-d\), and against \(M\) through
\(1-d\), so for \(d=2\) the \(M\) product is all error.
Every omitted term at this stage, including \((S_2)_t\),
has total spacetime order three with prefactor \(N^{-2}\).
One \(S\) occurs and each ordinary \(y\) derivative on it
accounts for a spatial derivative on another factor, as
in the rule after (K). In (9b) a polynomial shift in
the first symbol is a frequency of the second. Distributing
the spatial derivatives of a whole factor by Leibniz
therefore preserves the rule.

The following physical bounds, also with extra scaled
derivatives, follow from (6b),(7b). Smooth functions of
\(P=P_{\le L}p\) at positive spacetime order \(h\)
cost \(C H L^{h-\tau}\), or \(C L^h\) if the time gain
is not needed. A frame times a weight, including \(S\),
has bounds
\[
\begin{array}{c|c}
 \text{orders on the factor} & \text{bound}\\ \hline
 h=0,\ j\le1 & C\\
 h=0,\ j=2 & C H\\
 h=0,\ j=3 & C H L^{4a-\tau}\\
 h>0 & C H L^{h-\tau+(1+j)a}.
\end{array}                                                       \tag{10b}
\]
Here \(j\) counts ordinary \(y\) derivatives and
\(3a<\tau<4a\). In the last line when the weight has
positive order, charge \(L^{h'}\) on the frame derivatives.
When only the frame is differentiated, use its improved
bound. The undifferentiated-in-spacetime weight has the absolute
local bound \(C(1+\sum_{K\le L}K^{(1/2+j)a-\sigma})\)
by (23a). Multiplying that bound by \(C H L^{h-\tau}\)
suffices for every \(j\). Thus no second time factor is
required in a single entry of (10b).

If all spacetime order is on \(S\), take \(j=0\).
If none is, put the time gain on one differentiated
smooth factor outside \(S\) and use (10b) with \(j\le3\).
For a split of positive orders, \(j\le2\), and one can
use a time gain both on \(S\) and on one other factor
with positive order. The worst resulting operator bound
is
\[
      C H^2 N^{-2}
                  (L^{3-\tau+a}+L^{3-2\tau+4a}) .               \tag{11b}
\]
Both exponents are strictly favorable by (3b). At most
three time derivatives have entered, all covered by (6b).
In particular we do not need \(5a/2<\sigma\) for this
calculation.

### Positivity and conversion

At a single time use the absolute estimates (23a) in the
original local Schur argument. For \(d=1,2\) the bound
on \(S_d\) remains
\(C\epsilon_0 N^{-d}L^{d-\sigma+a/2}\).
Indeed if all \(d\) derivatives are on \(S\) this is
(23a) with \(j=0\). For split positive orders the extra
gain \(L^{-\sigma}\) covers the one possible \(y\)
derivative. With none on \(S\), the additional cost
for two derivatives in \(y\) is at most
\(C(1+\sum_{K\le L}K^{5a/2-\sigma})\lesssim L^{a/2}\)
since \(2a<\sigma\). The leading weight and frame perturbation
is still small by absolute summation. The trilinear
correction (30) uses its original size estimate (32)
with the ratios of (27a), using at most one ordinary
global weight derivative. Thus the energy is positive
in the same summed sense as before, with no \(H(t)\)
needed. Dropping \(S_d\) against the source costs at most
\(C H N^{1-d}L^{d-\sigma-\tau+a/2}\) in the square units
of (27a), summably small by (2b).

In converting \(S^w\) to the left symbol, the integral
of the first frequency derivative with one spatial shift
is the one-factor case of (9b). Use (10b) at \(h=j=1\).
The cost times the source in (20a),(21a) is
\[
      C N^{-1} H L^{1-\tau+2a}
                        H N L^{-\tau}= C H^2 L^{1-2\tau+2a}.
\]
This proves the required replacement in (23). Applying
the old absolute bound to this mixed derivative would
again have left \(1-\sigma-\tau+3a/2\).

## 4. Sector sums with an unrestricted test

Use the trilinear variables \(\eta,\zeta,\xi\) of (24),
\(\xi'=\eta+\zeta\) and \(r_x=\xi-\xi'\). The small
background case has \(|\eta|\simeq\mu\gtrsim L\),
\(\mu\ll N,\ |\zeta|\simeq N\), with test at \(N\).
The other cases of (27a) will be indicated separately.
A **closed** restriction always refers to multiplier
arguments. We do not impose \(\xi=\xi'\) on the fields.

### Near terms without (29a) for the differentiated weight

The old proof of (29a) for the first derivative of the
weight gives the series cost \(K^{(5/2+\gamma)a-\sigma}\).
It does not sum at the orders in (2b). We replace that
part of the proof by using the Euler derivatives in (23a)
at the actual width of the near term. These cost the same
global bounds as the original weight through one ordinary
derivative. Indeed the jet induction including all the
finitely many Euler derivatives in the proof of (57a)
uses just \(2a<\sigma\).

Retain the neighboring triples in Section 9 of the fifth
note. The missing triples cost (AD) by the first global
mixed moment and the translated-sector argument. Here
\(e=1-\sigma-3a/2>0\), and the resulting exponent is
\[
               -\sigma-a/2+b(1-\sigma+2a)<-0.029 .
\]
For the last bound use \(b=4/5,\ \sigma>27/44,\ a<1/4\).
By (4b) we can take \(e<\nu<(d-a)/2\) in (Z).

On a retained near triple with small background,
\(\delta=\mu^{-a}\lesssim L^{-a}\). Use the signed
rectangles of dimensions \(J,J\delta\) for each actual
argument at length \(J\). In (28) write the weight
difference as the integral of its first derivative
against \(\eta/N\). At every segment point
\(y=(\zeta+t\eta)/N\) the radial coordinate has bounded
scaled derivatives and the angle has positive scaled
derivatives \(O(\delta)\). This follows by differentiating
the ratio of transverse to longitudinal components along
the fixed signed axis, since the normalized longitudinal
component stays away from zero. In the chain rule radial
derivatives at nonzero radius cost bounded combinations
of Euler derivatives. Each angular derivative costs at
most \(C L^a\) on the first derivative of the weight,
paid for by \(\delta\). More explicitly (23a) and
\(2a<\sigma\) give
\[
  \|\partial_y^{1+j}E_y^l d\|_\infty
       \lesssim 1+\sum_{K\le L} K^{-\sigma+(2+j)a}
       \lesssim L^{ja},\qquad j\ge0.                            \tag{12b}
\]
Hence that segment multiplier has bounded scaled derivatives
in physical space uniformly in \(t\). The contraction and
its difference keep the angular zero, as in the proof of
(29), giving the cost \(C\mu\delta\) with scaled derivatives.
The Fourier series on the **input rectangles** now separates
the factors directly. No series on the whole weight annulus
for \(\partial_y d\) is needed.

For a small variation there is no exchange. If \(\mu<L\)
then \(\delta\) can exceed \(L^{-a}\). Use the old unscaled
series only for \(d\) itself, at cost
\(C K^{(3/2+\gamma)a-\sigma}\) on an increment, summable
for sufficiently small \(\gamma>0\). This follows from
(29a) at ordinary orders one and two with the same
\(H^{1+\gamma}\) interpolation and spatial Fourier inversion.
The numerator in this case is \(O(N\delta)\). For a smallest
test one may assign independent angular rectangles to
\(\eta,\zeta,\xi'\) before evaluating at \(\xi'=\eta+\zeta\);
the zeroth derivative series suffices there too. Equivalently
use (12b) at \(\delta=N^{-a}\). This keeps the bound
\(C\lambda\delta\) with no differentiation of the smaller
sum through a frequency of size \(\lambda\gg N\).
Thus all three cases have exactly the near estimates used
after (AD), with (7a) on the least input and the same
summation order. In particular the supremum of the whole
energy squared is used only after summing the large band
squares at fixed time for a common least background.

### A different pairing on complementary shells

Now take a shell \(\theta\gtrsim\mu^{-a}\) in (30),
with one shell of order one in the elliptic case.
The low and large incoming directions have only boundedly
many signed sector partners at width \(C\theta\).
When the actual test cannot be restricted to a matching
sector, suppose the pairing per incoming sector pair
is bounded by a common multiplier cost times
\[
      \|U_{\mu,\alpha}\|_\infty
                 \|V_{N,\beta}\|_2\|W\|_2 .
\]
Here \(V\) can be a large input with its prescribed
auxiliary cutoff or an input residual, \(W\) a test,
possibly with an arbitrary Fourier shift. Summing over
the pairs by Cauchy costs at most the common multiplier
bound times
\[
                    C H\mu^{-\tau}\|V\|_2\|W\|_2                \tag{13b}
\]
by (5b) and Plancherel. All projections of a given \(V\)
in this use are from a bounded overlap grid. The test is
paid for in full **once**. Using just the maximum of the
low sector norms would instead leave the sum of the large
incoming norms. Nor can one use (13b) on different unrelated
functions \(V\) chosen after fixing each low direction.

We give the precise rectangle versions of (13b) for the
small background case. Put
\[
                 B_0=N L^{-a},\quad
                 B=\min(B_0,N\theta),\quad z=B_0/\mu .
\]
Here \(z\gtrsim L^{-a}\). When \(\theta\le z\), take
the rectangles (57a) at the high arguments, with lengths
\(N\min(1,L^{-a}/\theta)\) and \(B\). The low rectangle
\(\mu,\mu\theta\) fits. For \(\theta\le L^{-a}\)
these are ordinary angular rectangles with no high
subdivision. Use (13b) directly, putting a broad annular
cutoff on the actual test. Neither the angular restriction
nor the quotient involves its actual direction. In the
second closure the smooth divided difference between the
actual and closed test matrices allows this broad test
rectangle. We can restrict their difference to a small
fixed fraction of \(N\) with arbitrary tail gain by the
unrestricted moments. The ensuing cutoff and divided
difference have bounded derivatives at this broader scale
by homogeneity on the enlarged annulus.

For \(\theta>L^{-a}\) only shifts at most \(c_0 B_0\)
are needed, by \(L/B_0\ll1\) by a power. Thus the actual
high test and incoming high rectangles can be paired as
in (57a) with boundedly many translated partners. The
output rectangles used for the test and the incoming
high rectangles are on the same axes per signed sector
group. Sum their norms by Cauchy within the group, then
use (13b), or the maximum low-sector estimate with Cauchy
on the matched high sectors. As in the sixth note one
may retain all matching pairs on the full symbol and
estimate the nonmatching tail before expanding in series.
The frequency derivatives of the weight on the segment cost
(12b) by the proof of (57a). In particular the transverse
coordinate divided by the longitudinal one has positive
scaled derivatives \(O(\min(\theta,L^{-a}))\). Both the
contraction and the normalized phase have their usual
scaled bounds on these rectangles.

For \(\theta>z\) there are two options depending on the
expression. For (30) and its coefficient differentiation
estimate the endpoint weights of (28) separately. They
depend on \(\zeta/N\) or \(\xi'/N\). Expand only the
smooth amplitudes in ordinary angular rectangles. Apply
the weight at \(\zeta/N\) to the large incoming input
and the weight at \(\xi'/N\) to the product of the
translated inputs. This is the left-operator argument
after (57a), with \(\theta\gtrsim L^{-a}\), so all
sector matching is valid. The possible extra ratio in
the individual numerator is \(N/\mu\). In particular
\[
                     \frac{N}{\mu\theta}
                          =L^a z/\theta\le L^a .                 \tag{14b}
\]
For a differentiated weight use (7b) and the local
operator rule to bound its \(L^2\) operator norm by
\(C H L^{1-\tau+a}\) at one spacetime derivative,
with no ordinary \(y\) derivative. The other option
for the high commutator, which has a shifted weight
argument, is proved below.

### Application to (30) and its time derivative

On \(\theta\le z\) the undifferentiated quotient has
scaled bounds \(C/\theta\) using (12b). The replacement
of (31a) uses the following two **physical** bounds
\[
       C H L^{1-\tau+a}/\theta,\qquad
                            C H L^{1-\tau+2a}.                   \tag{15b}
\]
For the first, use the undifferentiated or Euler part
of (7b) with one spacetime derivative. For the second,
the tangential component of \(\eta/N\) on the segment in
(28) has its extra \(\theta\), including after the scaled
derivatives. The resulting first ordinary derivative of
the weight costs the second bound in (15b). Derivatives
of the smooth states or the common phase have the same
bounds since the angular zeros persist under state
differentiation. In the second closure put \(r_x\)
on the **whole** spatial coefficient, as in (M),(N).
This includes the generator divided difference. On
\(\theta>z\) use (14b) times the undifferentiated or
once differentiated operator bound as appropriate.

Consequently, by (13b) the coefficient derivative and
second closure together cost after low and angular sums
at most
\[
 C H^2\sum_{\mu\gtrsim L} (1+\log\mu)\mu^{-\tau}
        (L^{1-\tau+a}\mu^a+L^{1-\tau+2a})
       \lesssim H^2(1+\log L)L^{1-2\tau+2a}.                    \tag{16b}
\]
This includes the very narrow shells where (52a) had
to enlarge the test angle. For (M) use the product proof
of Section 10 in the sixth note. The mixed derivative
at the test argument now costs \(C H L^{1-\tau+2a}\)
by (7b) and the one-factor version of (9b), including
the smooth coefficients of the product. The low input
there costs \(C H\mu^{-\tau}\). In the other term of
(25) no ordinary \(y\) derivative of a weight is required
and the local absolute estimate \(C L^{1-\sigma+a/2}
\mu^{-\sigma}\) still suffices. This proves the same
summable bound or better for the first closure.

For a residual on either high input use the undifferentiated
quotient bound just proved with (20a),(21a). In the sum
of (13b) the large input, including when it is the
residual, is one function before all the sector projections.
The result is
\[
       C H^2 N L^{-\tau}\sum_{\mu\gtrsim L}
                        (1+\log\mu)\mu^{-\tau+a}
           \lesssim H^2(1+\log L) N L^{-2\tau+a}.               \tag{17b}
\]
This extends (50a) to every small background size. For
a residual on the small input itself retain the absolute
argument using \(H\mu L^{-\tau}\), which costs at most
\(C H N^{1-\sigma+a/2}L^{-\tau}\). Hence both the
restriction \(b+va<1\) on this proof of (50a) and the
test \(1-b\tau-v(\sigma-a/2)<0\) for its other range
are unnecessary. In particular the argument does not
assume an estimate for arbitrarily separated products
on a low time interval.

## 5. The high generator with a small background

This is the remaining commutation in (37a),(54a),(55a).
A direct use of (37a) would cost \(L^{1-\sigma-\tau+3a/2}\).
Here the low background can also supply its time norm.
It is essential to keep the generator coefficient separate
from the multiplier coefficient containing the weight.

As in (O), let \(u_0\) denote the frequency of the normalized
generator on a high argument. Split it on each shell by a
smooth cutoff through \(Q_0=c_0 B\) with small fixed \(c_0\).
The extra argument shift is on \(\zeta\) or on the actual
test. The input before application of the generator is on
its auxiliary band. We estimate the two sides of the split.

### Upper part

Use the two products proved in Section 10 of the sixth
note. In the shifted term the coefficient multiplies the
differentiated high auxiliary input before restriction by
the multiplier. In the unshifted term it multiplies the
test after its cutoff, with the order-one constant
multiplier left on the differentiated argument. For a test
displacement this also places the constant multiplier on
the test before multiplication. The closed factors do not
depend on that actual test argument. Thus for either term
the undifferentiated quotient bounds of Section 4 here
apply to the new fields, with an additional
\(C N H Q_0^{-\tau}\) in the \(L^2\) norm of one high
factor. In the shifted incoming term it is the **product**
that is projected into the incoming sectors. In the
unshifted term any test projection for a pairing is on
the new test, which is allowed arbitrary Fourier support.
In the range with matching rectangles only its frequencies
near the closed output enter, up to the small multiplier
tail. These facts justify (13b) after multiplication,
regardless of the size of \(u_0\).

If \(Q_0\gtrsim L\) this gives (17b) after summation.
Otherwise \(B_0\gg L\) implies \(B=N\theta\), and these
are ordinary angular rectangles with \(\theta\lesssim L^{-a}\).
With the \(1/\theta\) cost, the sum in that part is at most
\[
          C H^2 N^{1-\tau}
             \sum_{\mu\gtrsim L}\mu^{-\tau+a(1+\tau)}
       \lesssim H^2 N^{1-\tau-b(\tau-a(1+\tau))}.               \tag{18b}
\]
The exponent is negative. At \(\tau=3/4,\ a=1/4\) it is
zero and it strictly improves with either change in (2b).
There is no need to assume the actual high directions
were close before applying the generator.

### Lower part

Use the exact shift derivative integrated along \(t u_0\),
\(0\le t\le1\). The derivative factor \(u_0\) will be
placed on the generator coefficient. Excluding the
order-one generator, the derivative bounds on the
complementary shell are
\[
        \frac C N\left(\theta^{-2}
                         +L^{3a-\sigma}\theta^{-1}\right).       \tag{19b}
\]
Here \(3a-\sigma>0\) throughout (2b).
We give the scaled regularity details since a bound for
one derivative in absolute value alone would not suffice.

For equal high branches use the difference of the two
terms in (28) and (6). A high derivative of the difference
of the two contractions or the other smooth angular factors
costs \(C\mu/N^2\) before restoring the frequency order.
The contraction before differencing is \(O(\theta)\).
A high derivative of the weight difference can be written
using the **second** ordinary derivative of the weight
against \(\eta/N^2\). Its global bound is
\(C L^{3a-\sigma}\) by (23a). This is the only enlarged
factor and still has an undifferenced contraction
\(O(\theta)\). The differentiated numerator thus costs
\(C(\mu/N)(1+L^{3a-\sigma}\theta)\). Differentiation of
the quotient also uses the phase lower bound
\(c\mu\theta^2\), the phase derivative \(C(\mu/N)\theta\),
and the undifferentiated numerator \(C\mu\theta\).
A differentiating cutoff costs at most \(C/(N\theta)\)
relative to its ordinary scale. Together these give (19b),
including the term with the original derivative on the low
input. Opposite high branches allow the size-one shell by
ellipticity. A displacement on the actual test only
differentiates its separate cutoff.

For \(\theta\le z\) use the rectangles of (57a) as in
Section 4, enlarging the shift box by a fixed factor and
scaling it by \(Q_0\) in both coordinates. For \(\theta>z\)
use the same high rectangles, subdividing the low one to
fit them in the common axes. In this latter case the high
dimensions are \(B_0/\theta,B_0\) and the low dimensions
are \(\mu,\mu\theta\). At most
\[
                       C(1+\theta/z)^2                          \tag{20b}
\]
low pieces per sector are needed. A smooth grid followed
by the original angular cutoff works with no narrow last
piece and with uniform kernel \(L^1\) bounds.

In either case, at any fixed interpolation parameters
the normalized arguments of the weights at the shifted
endpoints and on their connecting segment have all
positive scaled angular derivatives \(O(\min(\theta,L^{-a}))\).
Indeed the low center stays in the original signed sector,
while the possible differences of low arguments fit the
high rectangle. The shift adds at most \(C c_0 B/N\)
to either normalized coordinate. The longitudinal coordinate
is bounded away from zero and the ratio argument of (57a)
applies to each such chart. Radial derivatives cost bounded
Euler combinations. Thus (12b) holds for the first weight
derivative on the chart, and for the second one it holds
with exactly the extra \(L^{3a-\sigma}\), by (23a) with
the Euler derivatives. The small relative difference of
the high directions is still \(O((\mu/N)\theta)\) in scaled
derivatives. This follows by integrating the perpendicular
component of \(\eta\) along the segment as in the proof
after (AD). The original \(\eta\) and all its scaled
increments have longitudinal size \(O(\mu)\) and
transverse size \(O(\mu\theta)\). The same computation
after one unscaled high derivative gives \(O(\mu/N^2)\)
for the differentiated direction difference. For the
phase derivative use the difference of velocities at
these same high directions. It has scaled bound
\(C(\mu/N)\theta\). These checks keep (19b) for the
additional scaled derivatives of each **joint** symbol
needed in the Fourier series, including those in the
shift box. Enlarged shells and smooth zero extension
at their edges are understood.

Expand in the two input arguments, the actual test and
the shift variable on these boxes, keeping the spatial
coefficient of the quotient at \(x\). The order-one
constant generator multiplier on the input has size
\(C N\) also in the scaled norm. In the shift variable
the series exponentials translate the derivative of
a smooth low-pass of the normalized generator coefficient.
Its supremum norm is at most \(C H L^{1-\tau}\) by
(6b) and the uniform kernel bound, even if \(Q_0<L\).
Hence per low piece we obtain the factor
\[
            C H L^{1-\tau}
                   (\theta^{-2}+L^{3a-\sigma}\theta^{-1})
\]
times the low supremum norm and the two high norms.
For \(\theta\le L^{-a}\) use (13b) with the actual test
unrestricted. A shift through \(Q_0\) in the incoming
argument changes its direction by at most \(C c_0\theta\),
so enlarged signed sectors still have bounded overlap.
For \(\theta>L^{-a}\) restrict the multiplier shift through
\(c B_0\) up to arbitrary tails. The generator shift is
already restricted. On each low piece the partner high
rectangles are centered at the translate by that low
center, with bounded multiplicity. As for (39a) the
interpolation parameters are integrated outside the
uniform bounds and the low pieces are summed absolutely.
Each such low projection is controlled by its enlarged
sector or the full low band in \(L^\infty\).

For \(\theta\le z\) the shell sum costs at most
\(C(\mu^{2a}+L^{3a-\sigma}\mu^a)\lesssim\mu^{2a}\)
since \(2a<\sigma\). This gives the summable power
\(L^{1-2\tau+2a}\) with \(H^2\). For \(\theta>z\)
multiply by (20b). The shell sum now costs at most
\(C(1+\log N)z^{-2}(1+L^{3a-\sigma})\). The remaining
sum, apart from this logarithm and \(H^2\), is bounded by
\[
   C L^{1-\tau+2a}(1+L^{3a-\sigma})
                      N^{-2}\sum_{\mu\lesssim N}\mu^{2-\tau}
          \lesssim L^{1-\tau+5a-\sigma} N^{-\tau}.              \tag{21b}
\]
The exponent \(b(1-\tau+5a-\sigma)-\tau<-0.04\).
This proves the commutation estimate without a uniformly
bounded second weight derivative. The allowance on its
cost in (19b) would not be harmless if attached to the
full \(\theta^{-2}\) part.

## 6. Remaining placements and the integrated estimate

For a generator on a small input, and for any unexchanged
term, retain (59a) with the cutoff there at
\(c_0\min(D'\theta,N L^{-a})\). Its scaled proof uses
(12b) through **one** ordinary derivative only, in the
global absolute Fourier form obtained by summing (23a).
No second derivative of the exchanged weight is needed
for a small argument derivative of (28). The same power
\(1-\sigma-\tau+a(1/2+\tau)<-0.05\) applies. The
shifted closed test can have arbitrary translation relative
to the actual test. At a large ratio \(\lambda/N\),
the contraction for a small test variation still has (42)
on the multiplier arguments, including at displaced points.
An order \(J\) generator with a derivative normalized by
\(1/N\) then uses at most the one extra large ratio in
(27a) for the variation.

For a small variation \(M_*\lesssim\mu\ll N\), retain
the \(N/\mu\) loss with the high background of size
\(O(\epsilon_0 N^{-s})\). Thus the unrestricted size
after this loss is \(O(\epsilon_0 N^{-\sigma}G_*^2)\).
For a least test use the other two ratio sums in (27a).
In these placements the local absolute bounds (M),(31a)
and (52a) suffice for the coefficient errors, with
the two powers from the first line of (31a) and the
unangular power from the other terms
\[
  b(1-\sigma+a/2)-\sigma+a/2,\qquad
  b(1-\sigma)-\sigma+a,\qquad
  b(1-\sigma+3a/2)-\sigma .                                     \tag{22b}
\]
They are negative. In particular the last is strictly
less than \(-1/220\) by substituting the limiting values
\(27/44,1/4,4/5\). These bounds use only one ordinary
derivative of \(d\) with one time or spatial derivative,
hence (23a) is enough. The first of the three is also
the power obtained from the narrow angular gain in (52a),
the second allows the larger angular uncertainty
\(L^{-a}\). Input residuals with a least test or small
variation cost at most logarithms times
\(C H N^{1-\sigma+a/2-b\tau}\) by (21a),(27a).
This exponent is less than \(-0.088\). No Hölder norm of
the variation or improved physical bound on its high
derivatives has entered.

Thus after closure the same \(\mathrm i\Phi\) factor
cancels the complementary part by (30). The state
correction and variation correction are small at each
time by Section 3 above. The estimates with a global
variation square all decay by a strictly negative power
of \(N\), apart from the integrated near pieces estimated
directly as after (AD). For the bounded quadratic errors
one still sums the two band factors at each time.
For the smooth energy the envelope and large ratio
summation are those preceding (P). The time factors
are common to all bands by (5b). Thus for \(Y=E\)
or \(G_*\) we obtain
\[
 \sup_{t\le t_*}Y(t)^2
     \le C Y(0)^2+C\int_0^{t_*}H(t)^2Y(t)^2\,dt
                      +C\epsilon_0\sup_{t\le t_*}Y(t)^2 .        \tag{23b}
\]
As in (38a) the high norms can be estimated first for
finite sums on smooth solutions. The sums are absolutely
controlled by the estimates above. Absorption and Gronwall
give the uniform estimates required for the solution and
for smooth variations.

## 7. Range using the original packets and a failed endpoint count

Sections 1–6 here, the passage from (38a) in Section 13 of
the sixth note, and (60a) there give the ordinary gradient
conclusion for
\[
                       115/44<r\le11/4 .                        \tag{24b}
\]
In particular the lower boundary excluded in (60a) is
now interior. At \(r=115/44\) the best limiting value
of \(\tau_c\) from (8a) is exactly \(3/4\). The near
term requires \(a>1-\tau_c\) by (4b), while even the
formal limiting value in (8b) would require
\(a<\tau_c-1/2\). Both thresholds equal \(1/4\).
Also the residual condition in (17b) and the shift
condition \(b(1+a)<1\) require
\[
                   (2\tau-a)^{-1}<b<(1+a)^{-1}.
\]
Even the two limiting bounds on \(b\) agree. This is a
failure of the joint parameter choice, independent of
how one sums a single logarithmic loss. What follows
tests the packet estimate itself.

## 8. A change of the unknown on a packet band

The restrictive power in (8a) came from using the full
coefficient through the packet frequency \(J\). We ask
whether a *different* cutoff can be used inside the packet
proof. Simply replacing \(P^J\) by \(P_{\le J^\beta}p\)
in (U) costs \(J^{1-\beta t_0}\) for a given Hölder
exponent \(t_0\). At the exponents below this exceeds the
allowed reciprocal interval length. Instead we remove
only the nonparallel part of the intervening coefficient
by a quadratic correction. This correction is for estimating
a smooth solution and its variation. It does not change
the initial data, the equation solved or the energy.

For this calculation take
\[
  \sigma_2=\frac{105}{172}<\sigma\le\frac{27}{44},\quad
  \beta=\frac{28}{43},\quad f=\frac3{43},\quad
  d_0=\frac{12}{43},\qquad
  M\simeq J^\beta,\quad \delta_0=J^{-f}.                        \tag{25b}
\]
The frequency \(M\) in this section is unrelated to
the matrix \(M(x,D_x)\) in (10) or the variation cutoff
\(M_*\). Put \(P=P_{\le M}p\) with dyadic \(M\).
Assume for a step of the iteration that
\[
  0.74\le t_0\le0.75,\qquad
  H_0(t)=1+\|p(t)\|_{C^{t_0}},\qquad
                            \int H_0^2\,dt\lesssim1.             \tag{26b}
\]
We will prove (7a) with any \(d\) sufficiently close from
below to
\[
                      d_0+\beta(t_0-3/4).                       \tag{27b}
\]
This uses only (26b) and the ordinary smooth bootstrap,
and works equally for the variation. Use \(W=\Delta_J U\)
or \(\Delta_J Z\), and \(B_J\) as in Section 1 of the
sixth note. In particular \(W\) is the original band,
including its cutoff. The band constants are
\(\epsilon_0 J^{-s}\) and \(\sup_t G_*\), respectively.

### The missing coefficient

Write \({\cal L}=\partial_t-\mathrm i A(P,D_x)\).
The whole-band estimate before the sector projection in
(U) gives
\[
 {\cal L} W
     =\sum_{M\lesssim K\le c J} T_K(U_K,W)+E_J,\qquad
               \|E_J\|_2\lesssim J^{1-\sigma}B_J .             \tag{28b}
\]
Here \(c>0\) is a fixed small constant relative to the
annular margins and \(T_K\) has the plane
\(e^{\mathrm i x(\eta+\zeta)}\) and multiplier
\[
       \mathrm i\,dA(P(x),\zeta)
                            [\Pi(n_\eta)\widehat U_K(\eta)]
                                             \widehat W(\zeta).
\]
Use the dyadic difference of the smooth cutoffs in the
sum. To verify (28b), first subtract the generator with
\(P^J\), then expand \(A(P^J)-A(P)\) to first order.
The second-order term in the coefficient costs
\(C M^{-2\sigma}\) in the supremum norm and the omitted
frequencies above \(cJ\) cost \(C J^{-\sigma}\). This is
sufficient since \(2\beta>1\). The generator is a finite
sum of spatial coefficients times constant order-one
multipliers. No commutation through the original band
cutoff occurs in this subtraction. For the variation,
the part with a differentiated background already belongs
to the original whole-band error \(O(J^{1-\sigma}B_J)\),
as proved for (U). Thus the small input in every retained
term of (28b) is the **background**, even for a variation.
We also have
\[
 \|{\cal L} W\|_2\lesssim H_0 J M^{-t_0}B_J,\qquad
 \|{\cal L} U_K\|_2
       \lesssim \epsilon_0 K^{-s} K M^{-\sigma}.                \tag{29b}
\]
For the first estimate use the coefficient difference
directly, \( \beta t_0<\sigma\). For the second use (9)
at cutoff \(M\) with the ordinary band norm. Smooth
auxiliary cutoffs equal to one on the input bands can
be used as in Section 9 of the fourth note.

### Definition and size of the correction

At \(x\) insert the pointwise projections
\(e_i\ell_i,e_j\ell_j,e_l\ell_l\) at \(P(x)\) and
\(\xi'=\eta+\zeta,\eta,\zeta\) into the output and two
inputs in \(T_K\). Denote the resulting bilinear tensor,
including the factor \(\mathrm i\), by \(T_{K,ijl}\).
The output is of size \(J\) in frequency in these
arguments. This is an algebraic decomposition of the
multiplier. The actual output frequency includes its
coefficient shift. On equal high branches \(i=l\) use a
smooth cutoff \(\chi_{\rm near}\) supported on signed
angles \(\lesssim\delta_0\), equal to one on a smaller
cap. On the opposite branches put this cutoff zero.
Define \(C_K\) by the sum of the multipliers
\[
       -\frac{(1-\chi_{\rm near}) T_{K,ijl}}{\mathrm i\Phi},
       \qquad \Phi=\omega_j(P,\eta)+\omega_l(P,\zeta)
                                  -\omega_i(P,\xi').             \tag{30b}
\]
Take the usual smooth input cutoffs and an enlarged
annular output cutoff \(\widetilde\Delta_J\) on the **actual**
output, equal to one with a fixed margin about the
closed outputs and the original band. Set
\[
          V=W+\widetilde\Delta_J\sum_K C_K(U_K,W).                \tag{31b}
\]
In particular \(V\) remains a band function. The low factor
is never changed to a band of \(V\).

On the near cap the numerator of (30b) before cutoff has
size \(C J\delta_0\) by (3), and on a complementary shell
of signed width \(\theta\gtrsim\delta_0\) the quotient
has size \(C J/(K\theta)\) by (5). Use the shell of size
one for the opposite high branches, where the quotient
actually costs \(C\). These bounds include common state
derivatives and scaled derivatives on rectangles of size
\(K,K\theta\) and \(J,J\theta\), as in the unexchanged
part of Section 7 of the sixth note. In particular the
phase divided by \(K\theta^2\) for equal high branches
has bounded scaled derivatives on the shell by (5),(6).
One input derivative has the further cost
\(C/(D'\theta)\) for input length \(D'=K,J\). These
bounds also hold with spatial Fourier majorants by
the smooth state series of Section 4 of the fourth
note. Only smooth state functions enter here. A time
derivative or first spatial moment on these functions
costs at most \(C M^{1-\sigma}\), preserving the angular
bounds by common state differentiation.

We use two estimates on these tensors. The absolute
estimate for the quotient on a shell is
\[
           C (J/K)\theta^{-1/2}
                     \epsilon_0 K^{-\sigma}\|W\|_2 .            \tag{32b}
\]
Indeed test against an arbitrary \(L^2\) function.
At fixed spatial coefficient frequency and large input
frequency the eligible low argument has area
\(O(K^2\theta)\). Use translated-sector Cauchy as in
Section 5 of the fifth note and integrate the majorant.
It follows that \(V\) has the required uniform \(L^2\)
bound since
\[
       1-\beta(1+\sigma)+f/2<0.                                 \tag{33b}
\]
For the physical estimate, the low input can be charged
\(C H_0 K^{-t_0}\), with no angular area gain. In fact
the coefficient shift above \(c_0 J\theta\) has arbitrary
tail decay since \(\beta<1-f\). Restrict the original
pairing to neighboring large input and actual test sectors
as well as the indicated low sector. Expand on the two
input rectangles in the physical coefficient as in (13b).
Each low sector projection is bounded by the annular
\(L^\infty\) estimate from \(C^{t_0}\), and the two large
norms sum by Cauchy with bounded overlap. Here only the
maximum of the low sector norms is needed. This gives
bounds \(C J\delta_0 H_0 K^{-t_0}\) for the near tensor,
and \(C (J/K)\theta^{-1} H_0 K^{-t_0}\) for the quotient,
times the high \(L^2\) norm. Either estimate allows a
high residual on the auxiliary band before the sector
decomposition.

### Equation of the new band

The following bound suffices for the packet argument.
For clarity we display the individual errors before
choosing the interval length. Up to a fixed power of
\(1+\log J\), the \(L^2\) norm of \({\cal L} V\) in
units of \(C H_0^2 B_J\) is bounded by
\[
 \begin{split}
  &J^{1-\sigma}
      +J^{1-\beta t_0-f}
      +J^{2-\beta(1+2t_0)+f}
      +J^{1-2\beta\sigma+2f}.                                   \tag{34b}
 \end{split}
\]
Here are the error checks.

1. In (28b) retain the near tensor by the physical estimate
   above. Its sum gives the second term. The third term
   is the high input residual of \(C_K\), by the physical
   quotient estimate and the first bound in (29b).
   For a low residual use (32b) with the second bound in
   (29b) in place of its original low band norm. Its
   cost is at most \(C J M^{-2\sigma}\delta_0^{-1/2}\).
   These estimates are on the true inputs. No sector
   equation for the corrected band has yet been used.
2. A derivative of the coefficient of \(C_K\) or a first
   moment costs at most \(C M^{1-\sigma}\) times its
   unrestricted Fourier estimate \(C (J/K)\theta^{-1}
   K^{-\sigma}\). For the output generator acting on
   \(C_K\), replace its frequency argument by \(\xi'\).
   The error is bounded by one such moment because the
   difference of the normalized directional generator at
   two frequencies is bounded by the length of their
   difference, uniformly in the state derivatives of the
   degree-one symbol. Equivalently expand the generator
   in its finite sum of state coefficients and constant
   homogeneous Lipschitz symbols, and take the moment of
   the correction coefficient. The broad output cutoff
   can be removed in this calculation and restored on
   the final sum at arbitrary power gain. Any discrepancy
   needs a coefficient shift comparable to \(J\), whose
   unrestricted moments cost \(C_m M^{m+C}\). This
   applies also with one generator order or a differentiated
   state. Thus no derivative of an output cutoff at the
   angular scale is being discarded.
3. When a principal generator acts on an input of \(C_K\),
   take its extra coefficient shift \(u_0\) and commute
   as in (O). The derivative of the quotient along that
   shift costs \(C (J/K)/(D'\theta^2)\) at the translated
   arguments, including the cutoffs. The input generator
   has order \(D'\) and its normalized coefficient has
   first absolute moment \(C M^{1-\sigma}\). Even discarding
   all angular gain, the dyadic sum therefore costs
   \[
             C J M^{-1-\sigma} M^{1-\sigma}\delta_0^{-2}.
   \]
   This is the fourth term of (34b) and covers step 2.
   The low frequency shift may be as large as the low
   band itself. The derivative estimate is on the smooth
   cutoff tensor with zero extension, with the auxiliary
   input kept on its original enlarged annulus.
4. After these replacements the pointwise multipliers
   see the same state and their own closed frequency
   arguments. The input signs give
   \(\mathrm i(\omega_j+\omega_l)\), the subtracted
   output generator gives \(-\mathrm i\omega_i\).
   Multiplication of (30b) by \(\mathrm i\Phi\)
   cancels the complementary tensor in (28b).
   This checks the sign even in a slicing in which the
   two speeds in a direction have the same sign.

This proves (34b). No new time derivative of the variation
has to be bounded independently of its equation.

## 9. The packet estimate for the original band

Choose \(d\) as in (27b), \(d>0.27\).
Use \(\rho=J^{-d},\ T=J^{-k},\ R=T\rho\).
Take \(k<1-2d\) sufficiently close to this upper bound
that \(k\) strictly exceeds all four exponents of (34b)
and
\[
    d+\beta(1-t_0),\qquad
                 \frac{1-d+\beta(1-t_0)}2 .                    \tag{35b}
\]
To verify the choice, at \(d=d_0,\ t_0=3/4\) the
second and third exponents in (34b) are both \(19/43\),
equal to \(1-2d_0\), and \(3d_0+\beta/4=1\).
For \(t_0\le3/4\) the third is the larger of the two,
and the requirement that it be less than \(1-2d\)
is precisely strict inequality in (27b). Both tests in
(35b) reduce at the upper limit of \(k\) to
\(3d+\beta(1-t_0)<1\), which follows as well. The
first and last exponents of (34b) are strictly below
\(19/43\) throughout. All logarithms attached to
(34b) can therefore be absorbed.

### Synthesis for \(V\)

Partition the interval by mass \(T\) of \(H_0^2\),
giving at most \(C/T\) pieces, each of length at most
\(T\). Apply Sections 2–3 of the sixth note to \(V\)
with background \(P\) instead of \(P^J\). We detail
the modified source count. The whole-band error (34b)
has bounded integral on each piece in units of \(B_J\).
It enters the sector square sum by bounded overlap.
The center velocities and row derivatives can still
use \(C M^{1-\sigma}\lesssim J^{1-\sigma}\), and
\(\int_I\|\nabla P\|_\infty\) tends to zero uniformly.
For the refined terms use
\[
                       \|\nabla P\|_\infty
                              \lesssim H_0 M^{1-t_0}.
\]
The sector commutator in square sum costs
\(C H_0 M^{1-t_0}\rho^{-1}\). Indeed coefficient
frequencies below \(cJ\rho\) localize the input to
an enlarged sector, and the first kernel moment costs
\(C/(J\rho)\) against an order \(J\) input, as in (AL).
Higher coefficient frequencies have arbitrary moment
gain because \(M\ll J\rho\) by a power. This last
assertion can also be obtained by the high-frequency
tail of the smooth functions of \(P\) in the kernel
proof of (AL). Spatial freezing costs
\(C J R H_0 M^{1-t_0}\) by the mean value bound in the
moving ball, including the annular row kernel with
first moment \(O(1/J)\). These two costs have bounded
integral by (35b). The moving cutoff terms
\(\rho/R+1/(JR^2)\) are unchanged. We have used the
physical Lipschitz bound of the **truncated** state in
both terms.

This proves (3a) for \(V\). The direction count (4a)–(6a)
uses only strict convexity at a common state and the small
integrated Lipschitz norm. The reconstruction uses the same
\(R^\sigma\) bound on variation across a ball, and
\(JR\rho\) grows by a power. Thus, for any sector grid
of width \(w\ge\rho\), including the whole annulus,
\[
  X_w(V):=
    \left(\sum_\alpha\|\pi_{\alpha,w} V\|_{L^2_tL^\infty_x}^2
         \right)^{1/2}
     \lesssim J^{1-d/2}(1+\log J)^{1/2} B_J .                   \tag{36b}
\]
The annular margins can be fixed once to accommodate
(31b).

### Why an \(L^2\) error estimate alone is insufficient

In (32b) at the limiting exponents the correction is
small relative to \(B_J\) by the power in (33b).
That power is about \(-0.014\), much less saving than
\(d_0/2=6/43\). A direct Bernstein bound on the error
would fail. Even in the \(L^2_t\) physical estimate the
power \(1-\beta(1+3/4)+f=-3/43\) would be insufficient.
The recovery of (36b) for \(W\) needs another estimate.

Take the maximum \(X\) of \(X_w\) over a fixed family
of standard dyadic grids through \(\rho\), including
the final cap and the full annulus. Fixed enlargements,
rotations or widths between these can be bounded by
a constant times \(X\), using the uniform kernel bounds
and bounded overlap with a comparable grid. We show
\[
     X(V-W)\le o(1) X(W)+
                      C J^{1-d/2}B_J .                         \tag{37b}
\]
The \(o(1)\) here is uniform in the smooth higher norms.
The proof is on a smooth solution, where \(X(W)\) is finite.

For \(K>J^{0.71}\) use the physical estimate following
(33b) and Bernstein on the output. At every grid width
the sum of squared projected \(L^2\) norms has bounded
overlap. Thus after summation the cost relative to
\(J B_J\) is at most logarithms times
\[
                J^{1+f-0.71(1+t_0)}\|H_0\|_{L^2_t}.
\]
The exponent is below \(-d/2\) even at \(t_0=0.74\)
and \(d=d_0\).

For \(K\le J^{0.71}\) we have \(K\ll J\rho\) by a power
since \(1-d_0=31/43>0.71\). Discard the correction
coefficient shifts larger than \(c_0 J\rho\) by the
unrestricted moments, with arbitrary decay even after
output Bernstein. This leaves an output sector at
width \(w\) that can only see a bounded set of neighboring
incoming high sectors of that width. We prove, per shell,
a bound on \(X_w\) by
\[
         C\epsilon_0 (J/K)\theta^{-1/2}
                             K^{-\sigma} X(W).                  \tag{38b}
\]
In this step only, subscripts for high sectors refer
to the original band \(W\).

If \(w\le\theta\), decompose \(W\) at width \(w\).
For each input piece the allowed low frequencies are in
a signed sector of width \(C\theta\). At each time their
Fourier \(L^1\) norm is at most
\(C\epsilon_0 K^{-\sigma}\theta^{1/2}\) by Cauchy.
For each fixed low frequency the high multiplier in
(30b) on that piece has kernel \(L^1\) bound \(C J/(K\theta)\)
by the scaled derivatives. More precisely one freezes
its spatial parameter at the evaluation point in this
kernel estimate, still with the same uniform bound after
the smooth spatial low-pass of the multiplier coefficient.
The outer output projector has bounded kernel \(L^1\)
norm too. Thus each output piece is bounded in supremum
norm by the cost in (38b) times the sum of the neighboring
input supremum norms, with \(X(W)\) removed from the
cost. Take time norms and the square sum to obtain (38b).

If \(w>\theta\), first split the large input at width
\(\theta\), finer than \(w\) but still coarser than
\(\rho\). For a large piece \(\gamma\) let \(a_\gamma(t)\)
be the Fourier mass of the allowed low sector of width
\(C\theta\). By bounded overlap of these low sectors,
\[
        \sum_\gamma a_\gamma(t)^2
                  \lesssim \epsilon_0^2 K^{-2\sigma}\theta .
\]
For each output piece the bound now involves a sum
of \(a_\gamma(t)\|\pi_{\gamma,\theta}W(t)\|_\infty\)
over the fine high sectors meeting a fixed enlargement
of the output. Apply Cauchy to that sum, then sum the
squares over output pieces and integrate in time. A
fine piece occurs only boundedly often. This gives (38b)
without a factor \((w/\theta)^{1/2}\). Opposite high
branches just use the shell of size one.

Summing (38b) costs at most logarithms times
\(C\epsilon_0 J^{1-\beta(1+\sigma)+f/2} X(W)\), which is
\(o(1)X(W)\) by (33b). This proves (37b). Absorb in
\(X(W)\le X(V)+X(V-W)\) for large \(J\) and use Bernstein
for the finitely many remaining bands. Consequently (36b)
holds for the **original** \(W\), with the square sum of
the sectors and with the same \(B_J\) for either unknown.

### Finite improvement of the time exponent

The original iteration (8a) starts (26b) at \(t_0=0.74\).
Indeed for \(\sigma\ge105/172\) its positive root is
greater than \(0.74\). Again \(2d<\sigma\) for the
original iteration since \(2(0.75)/(2+0.75)<105/172\),
and the estimates in its proof still apply.
Using (36b) for \(W=\Delta_J U\) on the whole annulus,
the next available exponent \(t_1\) can be any
\[
                 t_1<\sigma+\tfrac12
                              \big(d_0+\beta(t_0-3/4)\big).      \tag{39b}
\]
This uses the fixed angular reconstruction of \(p\) on
each band and a strictly summable series. The affine
map on the right has slope \(\beta/2<1\) and at \(3/4\)
takes the value \(\sigma+6/43>3/4\). Thus finitely
many strict steps reach \(t_0=3/4\). To see this directly,
on \([0.74,0.75]\) its gain over \(t_0\) is at least
\(\sigma-\sigma_2\), so increase by half this amount
or stop at \(3/4\) if closer. Now apply (36b) once more
to both original bands with \(t_0=3/4\). We obtain
(7a) for \(d\) arbitrarily close to \(d_0\) from
below. In particular one can take
\[
          3/4<\tau<\sigma+6/43,\qquad
          \max(1-\tau,0.246)<a<1/4,\qquad b=4/5 .              \tag{40b}
\]
The bounds (4b),(5b) hold by choosing \(d\) sufficiently
close to \(d_0\). Only previously established Hölder
norms are used to partition time in each step. There
is no assumption of a bound on the full solution
constructed later.

## 10. Repair of the least-test estimate and the next boundary

For \(\sigma_2<\sigma\le27/44\) keep (40b). It is
not sufficient to replace just the packet estimate.
The last power of (22b) can now be **positive**. At
\(\sigma=\sigma_2,\ a=1/4\) it is \(1/860\).
We check its two origins separately.

In (31a) the extra tangential derivative occurred only
in the exchange difference of (28) when a background
was the small input. In that case (16b) already applies.
With a small variation, or with both inputs at least
comparable to the test, the term is unexchanged, so only
the first line of (31a) is needed. The same applies to
the second closure after division. The first two powers
in (22b) remain below \(-0.048\), by (52a).
This argument uses the local bound on an undifferentiated
weight with a time derivative or first spatial moment.
An *ordinary frequency derivative* in the first closure
(M) must still be estimated.

Here is the physical bound for (M) on the unexchanged
terms, before introducing any frame projections. In (24)
the dependence on the actual test is just \(S(x,\xi)\),
besides the exterior cutoff. Its difference with
\(S(x,\xi')\) uses \((\xi-\xi')/N\) against
\(\partial_y S\) on the segment. After expressing \(dA\)
as a finite sum of smooth state factors, an order-zero
multiplier on one input and an order-one multiplier on
the other, move the shift onto the whole spatial coefficient.
The single-factor version of (9b) gives a pairing operator
from the frequency \(\xi'\) of the product to the actual
test, of norm at most
\[
                       C N^{-1} H L^{1-\tau+2a}.
\]
For a small variation the product has \(L^2\) norm at
most \(C N\mu\) times the two band \(L^2\) norms, using
Bernstein on the small one. For a smallest test first
project the product to \(\lesssim N\). Its \(L^2\) norm
is then at most \(C N\lambda\) times the two \(L^2\)
norms by the \(L^1\) product estimate. We can insert
this projection since larger \(\xi'\) need a shift
\(\gtrsim N\) against the test, covered by the absolute
tails of (M). The incoming band cutoffs at size \(\lambda\)
are separate and the output restriction is on the product.
Thus the usual size and ratio bounds (27a) apply with
the new power
\[
                    b(1-\tau+2a)-\sigma<-0.010 .                \tag{41b}
\]
In particular the small test variation still has only
one factor \(\lambda/N\) here. A physical norm of the
test derivative has not been assumed.

For clarity the other numerical margins from Sections 1–6
change slightly. The (AD) power is below \(-0.023\),
\(1-\sigma-\tau+a(1/2+\tau)<-0.047\),
the exponent of (21b) is below \(-0.038\), and
\(1-\sigma+a/2-b\tau<-0.085\). These follow by
substituting \(\sigma_2,3/4,1/4\) on the unfavorable
sides. The exponent \(\gamma\) from (22a) obeys
\(\gamma+b\tau<1\) since \(\tau<0.754\) and
\(\gamma<0.292\). All of (3b) and (18b) are strict
as before. Consequently (23b) also holds throughout
this additional interval. The combined range at this
stage is
\[
                      449/172<r\le11/4 .                        \tag{42b}
\]

To see the limitation of the single correction, allow
\(\beta,f,d\) to vary in (34b),(35b) at a given \(t_0\).
For \(k<1-2d\) we need
\[
  2d-\beta t_0<f<\beta(1+2t_0)-1-2d,\qquad
                          3d+\beta(1-t_0)<1.
\]
Eliminating \(f,\beta\) gives
\[
                            d<\frac{4t_0}{7+5t_0}.              \tag{43b}
\]
At \(t_0=3/4\) the upper bound is \(d_0\).
At \(\sigma=\sigma_2\) the limiting update
\(t_0\mapsto \sigma+2t_0/(7+5t_0)\) is increasing and
fixes \(3/4\). No strict iteration of this count starting
below \(3/4\) gets past it. This failure is caused in
part by letting the correction hit the whole high
residual in (29b).

## 11. Removing the large high input residual

There is a cancellation behind the third power of (34b).
To use it one must separate the off-diagonal terms before
iterating the diagonal correction. In particular the
individual matrix coefficients at arbitrary shifted
arguments need not commute.

Let
\[
 \begin{split}
  \sigma_3&=(\sqrt{281}-7)/16,\qquad \sigma_3<\sigma\le\sigma_2,\\
  d_*&=2(3/4-\sigma_3),\qquad
  \beta=4(1-3d_*),\qquad f=2d_*-3\beta/4,\qquad
  \delta_0=J^{-f},\quad M\simeq J^\beta.                         \tag{44b}
 \end{split}
\]
These **replace** the constants in (25b) for this section.
In particular \(32\sigma_3^2+28\sigma_3-29=0\), so
\[
      g:=1-\beta(1+\sigma)+f/2
                           =-\beta(\sigma-\sigma_3)<0.           \tag{45b}
\]
We will use the strict estimates
\[
 \begin{split}
     1-(1-f)\sigma &<1-2d_*,\\
     1-2\beta\sigma+2f&<1-2d_*,\qquad
     \beta<0.71<1-d_* .                                         \tag{46b}
 \end{split}
\]
For example \(0.6101909<\sigma_3<0.6101910\) follows
by squaring. This gives \(0.2796180\le d_*<0.2796182\),
\(0.6445816<\beta<0.6445841\) and \(0.075797<f<0.075801\).
The first two left sides in (46b) are respectively below
\(0.437\) and \(0.366\), while \(1-2d_*>0.4407\).

Use \(P=P_{\le M}p\) and \({\cal L}\) from Section 8.
In (28b) retain only \(M\lesssim K\lesssim D_1\) where
\(D_1=J\delta_0\), with smooth dyadic margins. The omitted
frequencies now cost \(C J D_1^{-\sigma}B_J\) pointwise,
by the ordinary Fourier mass of the state. This fits (46b).
Use \(T\) for the **full retained** linear operator on the
large input obtained from the sum of \(T_K(U_K,\cdot)\)
before the angular cutoff. Time and packet band are
temporarily suppressed. Write
\[
                       T=T_{\rm o}+D+T_{\rm n}
\]
for opposite high branches, equal high branches off the
near cap, and the remaining near term, respectively.
The decomposition uses the actual output projections
in the tensor at the closed argument \(\xi'\) as in (30b).
Let \(O\) and \(C\) be the corresponding corrections
(30b) for \(T_{\rm o}\) and \(D\), respectively. Thus
\(C\) denotes only the diagonal correction in the formulas
with operator products below.

Use one smooth broad high input cutoff and a wider fixed
smooth output cutoff for these operators. The input cutoff
is one on \(W\), and the output cutoff is one with margin
on all sums of the input support and the retained low
frequencies. The operators are bounded on \(L^2\), with
range in the fixed enlarged annulus. On \(W\) the cutoffs
alter (28b) only by arbitrary tails. In estimating operator
products the common input cutoff is retained at every
occurrence, including the inner ones. An outer output
cutoff may be dropped up to arbitrary tails before
multiplication since this requires a coefficient shift
\(\gtrsim J\). The absolute moments of the smooth state
factors allow this even in a fixed finite product.
In a commutator with the generator an output projection
can also be kept. Its own commutator costs
\(O(M^{1-\sigma})\) on the enlarged band by its first
kernel moment, or an arbitrary tail when restricted to
the inner output with annular margin. These conventions
avoid extending the order-one generator as a bounded
operator on all frequencies.

Use \(\lesssim_{\log}\) for an upper bound with additional
fixed powers of \(1+\log J\). In operator norm, uniformly
in the time slice, the bounds needed from Section 8 are
\[
 \begin{split}
   \|T\|+\|T_{\rm o}\|+\|D\| &\lesssim_{\log} J M^{-\sigma},
       &\quad\|T_{\rm n}\|&\lesssim_{\log} H_0 J M^{-t_0}\delta_0,\\
   \|O\|&\lesssim M^{-\sigma},
       &\|C\|&\lesssim_{\log} J^g .                             \tag{47b}
 \end{split}
\]
For \(O\) the opposite-branch denominator is elliptic
of size \(J\). For \(C\) use (32b), which applies to any
large \(L^2\) input. These bounds use no time norm for
the corrections themselves.

### Operator identities

Write \([{\cal L},C]Y={\cal L}(CY)-C{\cal L}Y\) and
similarly for \(O\). On any input in the enlarged annulus
we have
\[
 \begin{split}
   [{\cal L},C]&=-D+R_C,\qquad
   [{\cal L},O]=-T_{\rm o}+R_O,\\
       \|R_C\|+\|R_O\| &\lesssim_{\log}
                               J M^{-2\sigma}\delta_0^{-2}.      \tag{48b}
 \end{split}
\]
Indeed in steps 1–4 of the argument for (34b) all
terms with the high input residual cancel *identically*
in the commutator. Differentiation of the low band
uses (29b), and the derivatives of the smooth spatial
coefficients and all the shift errors have the fourth
power of (34b). The estimates used for these errors are
linear in an arbitrary high \(L^2\) input. In particular
the derivative of the broad input cutoff in the shift
argument has size \(C/J\) and is included. The remaining
terms have factor \(\mathrm i\Phi\), proving (48b) with
the stated sign. Only (26b) is assumed for the near
estimate in (47b).

The additional estimate is
\[
    \|[C,D]\|\lesssim_{\log}
             J^{g} J D_1^{-\sigma}
                         +J M^{-2\sigma}\delta_0^{-2}.           \tag{49b}
\]
We give the details, as the product of the two bounds in
(47b) would be too large near \(\sigma_3\).

Keep the near exclusion cutoff in \(D\) throughout.
Bounding that omitted near tensor in ordinary Fourier
mass would give only \(J M^{-\sigma}\delta_0^{3/2}\),
which can exceed the allowed reciprocal time scale.

Take low bands \(K\) in \(C\) and \(P_1\) in \(D\),
with \(M\lesssim K,P_1\lesssim D_1\). Use a shell
\(\theta\gtrsim\delta_0\) in \(C\) and the full
complementary cutoff in \(D\). Suppress tensor indices
on the low fields, retaining their Fourier norms.
For \(D\) the tensor has size \(C J\) and its first
derivative in the large argument costs \(C\). In fact
differentiating the near exclusion cutoff at
\(\delta_0\) costs \(C/(J\delta_0)\), but its multiplier
has size \(C J\delta_0\) there by (3). The other factors
are smooth on the enlarged annulus. This holds with
the common state majorants. The derivative of the
correction tensor on its shell costs \(C/(K\theta^2)\)
by (30b).

In \(C D\) replace the high argument of the outer
correction by the original high input frequency \(\zeta\).
Its shift was the low frequency of the inner \(D\)
plus the coefficient frequency of that tensor. The
latter costs \(C M^{1-\sigma}\) in first absolute moment
relative to the size bound and is covered by \(C P_1\).
Use the integral of the high derivative at each translated
argument. For fixed inner low frequency and spatial
coefficient shifts, the outer low variable still lies
in a sector of area \(C K^2\theta\) about the shifted
high direction. Testing against an arbitrary \(L^2\)
output, apply the translated-sector Cauchy bound before
integrating the inner low Fourier mass. Thus the error
costs
\[
  C\frac{J}{K}\theta^{-1/2}K^{-\sigma}
                 J P_1^{-\sigma}\frac{P_1}{J\theta}.            \tag{50b}
\]
The factor \(\theta^{-1/2}\) here is the original quotient
cost after the area gain. Interpolation over the entire
shift is permitted by the smooth zero extensions.
Summing \(P_1^{1-\sigma}\) through \(D_1=J\delta_0\)
and using \(D_1/(J\theta)\le1\) gives the first term
of (49b).

In \(D C\) the displaced high argument is in \(D\).
Its derivative costs \(C\), and the shift costs \(C K\)
including the first moment of the correction coefficient.
The bound is as in (50b) with \(K/J\) in place of
\(P_1/(J\theta)\), or one may omit the area gain.
The sum is bounded by the second term of (49b).
In these replacements it is the *multiplier argument*
that is changed. The actual translations in the plane
are retained throughout.

For the two resulting tensors at high argument \(\zeta\)
replace the output projector at \(\zeta+\eta\) by its
value at \(\zeta\) in the numerator of **each** tensor,
where \(\eta\) is its own low argument. Only this matrix
is replaced. The exact denominators, angular cutoffs
and low projections are retained. By smoothness the
error relative to the unrestricted size bound is
\(C K/J\) in \(C\) and \(C P_1/J\) in \(D\).
Indeed the angle zero in (3) belongs to the vector
before the output projection, so it is retained in this
difference. The estimates with these factors are covered
by the two preceding sums, including the area gain in
the \(P_1/J\) term.

After these operations spatial Fourier inversion evaluates
both leading coefficients at the same \(x\). Each is a
sum of scalar multiples of the same rank-one projectors
\(e_l(P(x),n_\zeta)\ell_l(P(x),n_\zeta)\), since the
high signs in each tensor agree. Scalars here can depend
on the two different low inputs, the phase in (30b)
and the high cutoff. The projectors multiply to zero
across the two signs and to themselves on the same sign.
The leading matrices therefore commute. Reordering the
low integrations gives exact cancellation in the commutator.
This final step is after convolution of the spatial
coefficient frequencies. There is no assertion that two
individual Fourier coefficients commute. This proves (49b).

### Iteration on the high argument

Put \(Y=(I+O)W\). From (28b) with its shortened sum,
(47b) and (48b),
\[
  {\cal L}Y=D Y+F,\qquad
  \|F\|_2\lesssim_{\log}
       \big(J D_1^{-\sigma}+H_0 J M^{-t_0}\delta_0+
                           J M^{-2\sigma}\delta_0^{-2}\big) B_J. \tag{51b}
\]
Indeed the terms besides the original remainder multiplied
by \(I+O\) are \(T_{\rm n}W+O T W-D O W+R_O W\).
The last two products involving \(O\) use the elliptic
size \(M^{-\sigma}\). This is why the off-diagonal
correction acts first.

Choose a fixed integer \(m\ge1\) large enough that
\[
                       1-\beta\sigma+m g<1-2d_* .               \tag{52b}
\]
Use the band
\[
                 V_m=\mathcal P_m(C)Y,\qquad
                 \mathcal P_m(C)=\sum_{j=0}^m C^j/j! .
\]
All powers are operator compositions, with coefficients
depending on time. They act on the large argument only.
By (45b),(47b) these operators have uniformly bounded
norm as \(J\) grows. For smooth inputs the exact product
rule gives
\[
 \begin{split}
 {\cal L}V_m={}&\mathcal P_m(C)F+
              \mathcal P_m(C)D Y\\
   &+\sum_{j=1}^m\frac1{j!}\sum_{h=0}^{j-1}
                          C^h(-D+R_C)C^{j-1-h}Y .
 \end{split}
\]
Move each displayed \(D\) in the sum to the right. Each
error contains exactly one \([C,D]\), with bounded powers
of \(C\) on either side, by telescoping. The uncancelled
term without such a commutator is \(C^m D Y/m!\).
Its norm is \(O_{\log}(J^{1-\beta\sigma+m g}B_J)\).
All uses of (48b) are on the original or the enlarged band.
Thus by (46b),(49b)–(52b) we have
\[
 \begin{split}
      \|V_m\|_2&\lesssim B_J,\\
      \|{\cal L}V_m\|_2&\lesssim_{\log}
       \left(
        J^{1-(1-f)\sigma}+H_0 J^{1-\beta t_0-f}
          +J^{1-2\beta\sigma+2f}+J^{1-\beta\sigma+m g}
       \right)B_J .                                              \tag{53b}
 \end{split}
\]
There is no need to differentiate an ordered product of
the smooth fields more than once in this argument.
The integer \(m\) can become large as the lower boundary
is approached, but is chosen before the frequencies or
the smooth approximation parameter.

### Synthesis and inverse estimate

For \(0.74\le t_0\le0.75\) take \(d\) just below
\[
                         d_*+\tfrac12\beta(t_0-3/4).             \tag{54b}
\]
This upper bound exceeds \(0.27\). At \(t_0=3/4\)
the identities \(3d_*+\beta/4=1\) and
\(2d_*=3\beta/4+f\) hold. For \(t_0\le3/4\)
strictness in (54b) gives both
\(3d+\beta(1-t_0)<1\) and \(2d<\beta t_0+f\).
Consequently one can choose \(k<1-2d\) strictly above
the powers in (35b) and (53b). The other packet
restrictions hold since \(2d_*<\sigma\). Applying the
proof of (36b) to \(V_m\) gives its sector square estimate.

For recovery, \(X(O W)\lesssim J M^{-\sigma}B_J\)
by Bernstein and the \(L^2\) bound, which suffices since
\(\beta\sigma>d_*/2\). For every enlarged band input
\(Z'\) with \(\sup_t\|Z'(t)\|_2\le C B_J\), (37b),(38b)
give
\[
               X(C Z')\le o(1) X(Z')+
                              C' J^{1-d/2} B_J .
\]
Indeed (45b) permits absorption in the lower \(K\) range,
and
\(1+f-0.71(1+0.74)+d_*/2<-0.019\)
in the higher range. The projection grids may use the
same enlarged annular support on every input. The proof
uses no equation for \(Z'\). Apply this inequality
successively to \(Y,CY,\ldots,C^{m-1}Y\), using (47b)
for their \(L^2\) norms. Since \(m\) is fixed,
\(X(V_m-W)\le o(1)X(W)+C_m J^{1-d/2} B_J\).
This proves (36b) for \(W\) after absorption, both for
the smooth state and its variation.

Start the iteration as in Section 9, since (8a) still
gives an exponent above \(0.74\). The new update is
\[
                t_1<\sigma+d_*/2+
                              \tfrac14\beta(t_0-3/4) .           \tag{55b}
\]
At \(t_0=3/4\) the right side exceeds \(3/4\) by
\(\sigma-\sigma_3\). Below \(3/4\) its gain over \(t_0\)
is at least as large. Hence finitely many strict steps
again give (26b) through \(3/4\), followed by (36b)
on the original bands for any \(d\) sufficiently close
to \(d_*\) from below. Choose
\(3/4<\tau<\sigma+d_*/2\) and
\(1-\tau<a<1/4,\ b=4/5\). This gives (4b),(5b).
Since \(\sigma>0.61019\) and \(\tau<0.754\), the
estimates of Section 10 including (41b) apply. For the
rounded margins used there one can relax the (AD) bound
to \(-0.023\), the (25a) and (59a) bound to \(-0.047\),
the second power of (22b) to \(-0.048\), the exponent
of (21b) to \(-0.038\), and the input residual power
to \(-0.085\). All are strict by substitution of
\(0.61019,3/4,1/4,4/5\) on the unfavorable sides.
This proves (23b) also in this last interval.

## 12. Combined statement and a test at the new boundary

The proposed result for the homogeneous reduced equation
in this calculation is
\[
              \boxed{\quad 2+\frac{\sqrt{281}-7}{16}
                                       <r\le 11/4 .\quad}       \tag{56b}
\]
The lower number is approximately \(2.6101909134\).
Use (60a) of the sixth note above \(2+\sigma_\dagger\),
(24b) down to \(115/44\) strictly, (42b) through
\(115/44\) and down to \(449/172\) strictly, and
(44b)–(55b) with (41b) on the remaining interval.
All inclusions at the internal boundaries here use
strict inequalities in the proof applied at that order.

### What is meant by the conclusion

Take \(q\) smooth symmetric of signature \((-++)\),
\(q^{00}<0\) near the closed admissible gradient ball.
Use compactly supported \(H^r\times H^{r-1}\) traces
\((F,G)\) with \((G,\nabla F)\in B_\rho\) pointwise.
At any fixed order in (56b), the proposed criterion for
proper local solvability for every sufficiently small such
datum is the identity in (1b) on a neighborhood of zero.
For solvability for all admissible data the criterion is
the identity throughout \(B_\rho\). For an individual
datum the sufficient hypothesis is nullity on an open
neighborhood of its initial state range. The time for a
general datum can depend on the range and the datum.

To specify exactly how the estimates enter the PDE
implication, use (23b) at the ordinary weight, at order
four and for the slowly increasing weights of Section 10
of the fourth note. The power gains above are independent
of those choices. These bounds close the small state
bootstrap, give smooth continuation for each exact
regularization on a common interval, and give uniform
tails for a converging family of initial states. The
variation estimate is (23b) with \(Y=G_*\). Integrating
it on smooth segments gives convergence in \(C_t L^2\)
for the exact original spatial convolutions from the
[overview](../README.md). The tail estimate upgrades
this to \(C_tH^{r-1}\) for the state. Recover the potential
by integrating its time component from the convolved
first trace. Curl compatibility preserved by (36) gives
its spatial gradient and hence \(C_t H^r\cap C_t^1 H^{r-1}\)
convergence, with both traces, on a common **closed**
interval. In particular the required convergence in
distributions on each shorter open slab follows without
selecting a special smoothing sequence. All products in
the solved equation pass by \(s=r-1>3/2\) and multiplication
of \(H^{s-1}\) by \(H^s\). The weighted tails impose no
extra fixed logarithmic assumption on the initial data.

The estimate on variations also applies in (44) to the
residual of the spatial smoothing of any continuous
solution, tending to zero in \(C_t H^{s-1}\). Thus the
same result holds without selection in this continuous
class, with uniqueness on the common interval. Use (45)
and the inner patch comparison of Section 13 of the fourth
note for a general state range. That construction uses
\(1<s<2\), subtracts an affine potential, keeps the time
slicing and glues the smooth solutions for the original
mollified data. It gives continuous dependence there for
nearby data in a common encompassing support, and the
small-state argument gives continuous dependence without
that support restriction. The packet changes (31b) and
\(V_m\) were applied to smooth bands only. They affect
none of the traces or the notion of solution.

For necessity the [obstruction note](02-obstruction.md),
Sections 6, 8, 9 and 13–14, applies without any of the
positive estimates here. The same fixed defective datum
in the ordinary \(11/4,7/4\) spaces belongs to each lower
pair. The shrinking lifespans in (47) there apply to
all sufficiently fine exact convolutions of this one
datum, excluding even the common-slab subsequence.
The conditional conclusion about the spatial derivatives
of a selected limit on fixed interiors uses a different
comparison. For continuous solutions without selection,
the countable union of moving interiors reaching the
smooth side of the fold forces (51) on positive slices,
incompatible with local square integrability. The
hypothesis \(s>3/2\) suffices here. Nothing about the
scalar density equation or its \(7/4,3/4\) data is changed.

### What breaks at equality

For the argument with finitely many corrections the
conditions on the near term, freezing and instantaneous
correction size require at least
\[
    2d-\beta t_0<f,\qquad
    \beta<\frac{1-3d}{1-t_0},\qquad
    1-\beta(1+\sigma)+f/2\le0 .                                \tag{57b}
\]
We have even allowed equality in the last condition
although (52b) uses a strict gain. Hence
\[
        \frac{1+d}{1+\sigma+t_0/2}<\beta,\qquad
                 d<\frac{\sigma+3t_0/2}{4+3\sigma+t_0/2}.       \tag{58b}
\]
At \(\sigma=\sigma_3,\ t_0=3/4\) the last upper bound
is \(d_*\) by (44b),(45b). It increases in \(t_0\).
The limiting time update with this \(d\) fixes \(3/4\),
so again strict iteration from below cannot cross it.
Taking the cutoff angles smaller to improve the near error
makes the last test of (57b) worse.

Here is a test that the power in the last condition is
real for this particular operator. It is an instantaneous
calculation on compatible traces. Use the mixed example
of the fourth note with
\[
      q^{00}=-1,\quad (q^{01},q^{02})=(p_2,-p_1),\qquad
                       q^{ij}=\delta^{ij}.
\]
Its Schur complement is positive and its cubic vanishes
identically. At zero,
\(e_\pm=(\pm1,1)^t,\ \ell_+=(1,1)/2\).
For high branch \(+\) and an incoming state vector \(v\),
\[
   \ell_+ dA(0,\zeta)[v]e_+
       =|\zeta|\,(v_2 n_{\zeta,1}-v_1 n_{\zeta,2}).              \tag{59b}
\]
In particular the first angular zero can be nontrivial.

Let \(J\) tend to infinity with \(0<f,\ \beta+f<1\)
near (44b). Take \(K\) a fixed large dyadic multiple of
\(M\), so the low background support is outside the cutoff
of \(P\) but well inside the retained sum through \(D_1\).
Use a smooth nonnegative bump \(b_K\) at length comparable
to \(K\), angle \(A\delta_0\) from the first axis and
angular width \(c\delta_0\), with radial width \(cK\).
Here \(A\) is a fixed constant large enough to be outside
the near cutoff, and \(c\) is small. Normalize the bump
so that
\[
        \|b_K\|_2=\varepsilon K^{-s},\qquad
        \|b_K\|_1\simeq\varepsilon K^{-\sigma}\delta_0^{1/2}.
\]
Such a bump is obtained by linear rescaling from a fixed
rectangle. On this patch put \(\widehat U=\mathrm i b_K e_+\)
and on the reflected patch put
\(\widehat U(-\eta)=\mathrm i b_K(\eta)e_-\). These are the
two conjugacy rules for a real time trace and a purely
imaginary second physical component of \(U\). The initial
state is real, small in \(H^s\), and \(P=0\) identically.
For the compatible high variation take
\(\widehat W=e_+ w_J\) on a patch about the first axis
of width \(c\delta_0\) and radial size \(cJ\), with
\(\widehat W(-\zeta)=-e_- w_J(\zeta)\) on its reflection.
Here \(w_J\) is smooth nonnegative, has \(L^2\) norm
comparable to one, and is constant of size comparable to
\((J^2\delta_0)^{-1/2}\) on a smaller rectangle.
Use an interior region of the high cutoff, or divide by
the original band multiplier on its nonzero interior.
The corresponding potentials in both constructions are
given by dividing the second component by
\(\mathrm i|\xi|\).

On a still smaller positive high rectangle of comparable
area, every translation of the output by either low patch
leaves the input in that constant region. Indeed the radial
shift is \(O(K)\) and the transverse shift \(O(K\delta_0)\).
The state projections are constant in the two-component
coordinates at \(P=0\). On the positive low patch the
sine in (59b) is positive of size comparable to \(\delta_0\)
after removing \(\mathrm i b_K\), and the phase
\(|\eta|+|\zeta|-|\eta+\zeta|\) is positive of size
\(K\delta_0^2\). On its reflection the spatial direction
and the branch change sign. The corresponding sine is
negative and the phase \(-|\eta|+|\zeta|-|\eta+\zeta|\)
is negative with the same size. The factor multiplying
\(e_-\) on the reflected low input still has the same
imaginary sign. Thus the two contributions to the
second output component of \(C W\) have a common sign
after removing a fixed imaginary unit. The cutoff in
(30b) is identically complementary on both. There is
no contribution of the reflected high input there.
Summing the low dyadic partition of unity, this gives
\[
       \|C W\|_2
          \gtrsim \frac{J}{K\delta_0}\|b_K\|_1
          \gtrsim \varepsilon
                     J^{1-\beta(1+\sigma)+f/2}.                 \tag{60b}
\]
At each fixed \(J\) the smooth Schwartz traces can also
be approximated by compact smooth traces in arbitrarily
high integer norms, cutting off the potentials before
taking their gradients. The finite-band operator and
the smooth state projections are continuous under that
approximation, by the same bounded multiplier estimates
at fixed scales. Taking the cutoff radius separately for
each \(J\) preserves the lower bound up to a fixed factor.
If desired rescale the variation by a small scalar and
compare to its own \(L^2\) norm. Thus the example tests
the uniform bound even with the compatibility constraint
and compact initial traces.

### First unresolved implication

At the lower boundary of (56b) the first open step here
is a uniform estimate for the smooth null equation and
its variations strong enough for the ordinary data
limit. The obstruction (60b) concerns the separate
operator \(C\) in (31b),(47b). At \(g=0\) its size may
remain of order \(\varepsilon\), and when \(g>0\) the
separate correction need not be uniformly bounded.
This proves no ill-posedness or lifespan bound for the
null equation. The criterion in (56b) is a proposed proof
with self-checks, pending independent review.

A useful next calculation is the symmetric part of the
diagonal correction in an energy on the packet band.
The large frozen ratio in (60b) changes sign under
reversal of the low frequency and interchange of the
two high arguments, up to their changes of length and
frame. If the symmetric part and the commutator with
coarse sector projections remain small in a suitable
norm, one could test an evolution in the correction
parameter instead of estimating a fixed finite polynomial
by powers of \(\|C\|\). Estimates for the sector norm
of the inverse would still be required. The moving-ball
argument by itself does not supply those bounds.

## 13. The energy of the diagonal exponential

We now carry out the last test. The following is a separate
proof path for the interval below (56b). It uses the
operator identities of Sections 8 and 11 with a different
cutoff and a different treatment of the inverse. In
particular we keep the lower bound (60b).

Take
\[
 \begin{gathered}
     \sigma_4=129/212<\sigma\le\sigma_3,\qquad
          d_4=15/53,\qquad \beta=32/53,\qquad f=6/53,\\
     M\simeq J^\beta,\quad \delta_0=J^{-f},\quad
     D_1\simeq J^\lambda,\qquad \lambda=0.78 .                  \tag{61b}
 \end{gathered}
\]
The exponent \(\lambda\) in Sections 13–15 concerns only
this packet construction. In particular \(D_1\) has
changed from \(J\delta_0\). The number \(g=1-\beta(1+\sigma)
+f/2\) now satisfies \(0<g<0.086\), and
\(1-2d_4=23/53\). Assume (26b) for a step of the iteration.

In (28b) retain \(M\lesssim K\lesssim D_1\).
The discarded sum there has \(L^2\) cost at most
\(C H_0 J D_1^{-t_0} B_J\) by the physical coefficient
difference and the finite sum form of \(dA\).
Here \(1-\lambda t_0\le0.4228<23/53\).
As in Section 11 retain the elliptic correction \(O\)
and the diagonal correction \(C\) away from the near cap.
Choose the near cutoff as a smooth real function of
\(|j n_\eta-l n_\zeta|^2/\delta_0^2\) equal to one
near zero. For the one-small portion this is equivalent
in size to using all three signed directions. This
choice will keep a symmetry in the leading symbol.
Use real radial input cutoffs and the same outer band
margins as before. In this part write \(D_{\rm a}=D+T_{\rm n}\)
for the **entire** equal-branch tensor, so the leading
equation involves \(D_{\rm a}\). The near error will
be estimated after conjugation. The distinction from
(49b) matters when the separate operator \(C\) is large.
None of this changes the energy used to prove (23b).

### Frozen leading symbol

Fix time. Consider \(C\), or a partial sum \(C_{\rm s}\)
of the same operator using only the lower dyadic \(K\)'s.
In this subsection write \(C'\) for either one.
We show
\[
                \sup_{|u|\le1}\|\exp(u C')\|_{2\to2}\le C_0      \tag{62b}
\]
with \(C_0\) independent of \(J\) and the truncation.
This is an exponential of a bounded operator at each
fixed \(J\). No uniform bound on the norm of its exponent
is assumed.

In (30b), on the equal high signs \(i=l\), replace the
output projector by the one at \(\zeta\), and replace
the denominator phase by
\[
      \Omega=\omega_j(P,\eta)-v_l(P,n_\zeta)\cdot\eta .
\]
By (4)–(6) the relative phase error is \(O(K/J)\),
including after smooth state derivatives. In fact the
second difference in \(\omega_l\) costs \(C K^2\theta^2/J\)
on a shell of width \(\theta\), since the Hessian of
a degree-one homogeneous symbol annihilates its radial
vector and the perpendicular component of \(\eta\)
along \(\zeta+t\eta\) costs \(C K\theta\).
The same assertion for common state derivatives follows
by differentiating the homogeneous symbol. For the
projector replacement retain the angular zero as in
(49b). The total unrestricted norm error is at most
\[
           C\sum_{K,\theta} K^{-\sigma}\theta^{-1}
                      \lesssim M^{-\sigma}\delta_0^{-1}.
\]
The actual outer cutoff can be dropped here up to an
arbitrary tail by the annular margin. The input cutoff
is part of the symbol.

The result is a left symbol \(c(x,\zeta)\) of the form
\[
          c=\sum_l c_l(x,\zeta)e_l(P,n_\zeta)\ell_l(P,n_\zeta),
                   \qquad \overline{c_l}=-c_l .                 \tag{63b}
\]
To check the last identity, reverse \(\eta\) and the
signed branch \(j\) together. The null vector \(k_j\)
changes sign and the coefficient
\(\ell_j(P,n_\eta)\widehat U_K(\eta)\) becomes its negative
conjugate, by reality of the two Cauchy traces. Thus the
vector inserted into \(dA\) is conjugated. The plane is
conjugated, the real near exclusion cutoff is unchanged,
and \(\Omega\) changes sign. The two explicit imaginary
units in (30b) have cancelled. This proves (63b)
pointwise for the real smooth background, also for the
partial sum. It does not require the variation to be real.

### Passing to the operator adjoint

Take the real symmetric symbol
\[
                  S_{\rm f}=\sum_l \ell_l(P,n_\zeta)^t
                                            \ell_l(P,n_\zeta)
\]
on the annulus, extended smoothly to the identity outside
a larger annulus by convex interpolation. The interpolation
is identically one on the support of the leading high
symbol in (63b) in the sense that \(S_{\rm f}\) retains
its displayed value there. Put
\(B_{\rm f}=(S_{\rm f}(x,D_x)+S_{\rm f}(x,D_x)^*)/2\).
The constant-state multiplier has uniform positive lower
and upper bounds. The perturbation is \(O(\epsilon_0)\)
in operator norm by the common state Fourier majorant.
Hence \(B_{\rm f}\) defines a uniformly equivalent squared
\(L^2\) norm. We have \(S_{\rm f}c+c^*S_{\rm f}=0\)
pointwise, with the star on symbols denoting matrix adjoint.

For clarity, the error in using this identity in the
operator product is bounded by
\[
 \big\|B_{\rm f} C'+(C')^*B_{\rm f}\big\|_{2\to2}
       \lesssim_{\log}
                 M^{-\sigma}\delta_0^{-2}
                          +M^{-2\sigma}\delta_0^{-2} .           \tag{64b}
\]
Here are the moment counts. The unrestricted mass of a
shell of \(c\) is at most \(C(J/K)\theta^{-1}K^{-\sigma}\).
Its first high-argument derivative costs a further
\(C/(J\theta)\), and a first spatial moment costs
\(C(K+M^{1-\sigma})\). These are simultaneous absolute
majorant bounds. The derivative follows from (4) with
a differentiated angle and the first-order zero in (3).
For the product \(S_{\rm f}(x,D_x)c(x,D_x)\) the change
of the left argument costs \(1/J\) times the latter
moment on \(c\). Passing to the adjoint of the product
symbol costs one high derivative with one moment on
the entire symbol, by integrating the derivative along
the frequency shift. This gives at most
\[
     C \sum_{K,\theta} (J/K)\theta^{-1}K^{-\sigma}
                   (K+M^{1-\sigma})/(J\theta).
\]
The error from the symmetrization of \(S_{\rm f}\)
alone costs \(C M^{1-\sigma}/J\) times the unrestricted
mass of \(c\). All of these estimates use the left
Fourier kernel \(\widehat c(\xi-\zeta,\zeta)\), Schur
in the external frequencies, and smooth zero extension
at the band edges. The errors of the frozen replacements
were estimated above. This proves (64b).

Since \(2f-\beta\sigma<-0.14\), (64b) is bounded
uniformly. Differentiate the \(B_{\rm f}\) energy of
\(\exp(u C')F\) in the **auxiliary parameter** \(u\),
with physical time fixed. The derivative is controlled
by (64b) times the squared \(L^2\) norm. Gronwall in
both directions proves (62b). In particular (60b) is
consistent with (62b).

## 14. Equation for the exponential correction

Two old absolute errors no longer suffice at (61b).
The exponent \(1-2\beta\sigma+2f\) can exceed \(23/53\),
and shifts in \([C,D_{\rm a}]\) could cost too much if
the full first moment of the low field were used.
We give their replacements. All operators act on
arbitrary enlarged band inputs as in (48b).

### Commutators with the generator

We claim
\[
 \begin{split}
 [{\cal L},C]&=-D_{\rm a}+T_{\rm n}+R_C,\qquad
 [{\cal L},O]=-T_{\rm o}+R_O,\\
 \|R_C\|+\|R_O\|&\lesssim_{\log} H_0
     \left(J M^{-2\sigma}\delta_0^{-1}
                    +J M^{-\sigma-t_0}\delta_0^{-2}\right).
                                                                    \tag{65b}
 \end{split}
\]
The first power covers the low residual, actual output
closure and time derivatives on the state from the proof
of (34b). To check the two input shifts of a shell of
(30b), let \(D'=J\) or \(K\) be the displaced input length.
Use the integral of the derivative for generator shifts
through \(c_0 D'\theta\). Expand only in the shift variable
on this box as in (59a). The derivative bound is
\(C (J/K)/(D'\theta^2)\) with all the needed scaled shift
derivatives, since the two directions change by at most
\(C\theta\) and the closed output has length comparable
to \(J\). At fixed multiplier coefficient frequency the
series coefficients have summable global majorants by
the state expansion. The shift itself differentiates
the normalized generator coefficient in physical space,
at cost \(C H_0 M^{1-t_0}\). The generator order is \(D'\).
For the remaining low input use \(C K^{-\sigma}\)
in Fourier \(L^1\), with no angular improvement. Explicitly,
after the shift series invert the generator coefficient
against the shift plane, then multiply it into the arbitrary
output test. For fixed coefficient frequency the remaining
pairing is the ordinary translated product of the two inputs
and this new \(L^2\) test. Summing costs at most the second
term of (65b).

For a large input displacement the remaining generator
shifts have arbitrary decay since \(M\ll J\delta_0\).
For a small input they can be substantial. Use the two
endpoint terms separately as in (43a). The upper generator
coefficient costs \(C H_0(K\theta)^{-t_0}\) in the
supremum norm. In the shifted term project its product
with the differentiated low field back to the auxiliary
\(K\) band, costing \(C K\) from \(L^2\) to Fourier
\(L^1\) on that band. In the unshifted term put the
coefficient on the output test. Either way the differentiated
input costs the extra \(K\) and the low Fourier mass before
that derivative is \(O(K^{-\sigma})\). Thus the total
upper-shift cost is at most
\(C H_0 J M^{-\sigma-t_0}\delta_0^{-1-t_0}\),
within (65b). These proofs allow the broad outer cutoff
to act directly on the paired test. The terms from
commuting its own generator are smaller as before.
The two exponents in (65b) are below \(0.379\) and
\(0.413\) respectively, including \(t_0=0.74\).

### Commuting the two diagonal operators

We need the following bound, with \(D_{\rm a}\) including
the near tensor.
\[
  \|[C,D_{\rm a}]\|\lesssim_{\log}
    H_0\left(
       J^g\delta_0^{-1} D_1^{1-t_0}
       +J^g D_1^{1-\sigma}
       +J M^{-2\sigma}\delta_0^{-1}\right).                    \tag{66b}
\]
The powers are below \(0.402,0.391,0.379\), respectively.
Repeat the two high-argument replacements of (49b).
The high derivative of the uncut \(D_{\rm a}\) costs
\(C\), giving \(C J M^{-2\sigma}\delta_0^{-1}\) when
its argument is shifted by the \(C\) input. The projector
replacement in \(C\) has the same cost. The projector
replacement in \(D_{\rm a}\) gives \(C J^g D_1^{1-\sigma}\)
using (32b), because the relative change is \(C P_1/J\)
in the notation of (50b), without \(1/\theta\).
The shift of \(C\) by the coefficient frequency of
\(D_{\rm a}\) can still use the first moment
\(M^{1-\sigma}\). Even without the angular gain the
direct cost, including the \(1/J\) high derivative, is
\[
     C (J M^{-1-\sigma}\delta_0^{-1})
                  J M^{-\sigma} M^{1-\sigma}/(J\delta_0)
           = C J M^{-3\sigma}\delta_0^{-2},
\]
and \(M^{-\sigma}\delta_0^{-1}\lesssim1\).

The decisive change is for the shift by the **explicit**
low argument of \(D_{\rm a}\), denoted by \(\kappa\) at
length \(P_1\). We need its physical gradient at cost
\(C H_0 P_1^{1-t_0}\). First fix the two spatial
coefficient frequencies \(r_C,r_D\). Use the integral
of the high derivative of \(C\) along the shift by
\(\kappa\), with \(r_D\) already included in the
base high argument. Expand the multiplier in
\(\kappa/P_1\) on a fixed annulus **after removing**
the explicit \(\kappa\) factor in the shift. The scaled
derivatives on the \(C\) tensor have uniform cost because
\(P_1/(J\theta)\lesssim D_1/(J\delta_0)\ll1\).
On the \(D_{\rm a}\) tensor there is no near exclusion
cutoff. The dependence on \(\kappa\) is smooth on the
annulus with the ordinary scale \(P_1\). The coefficient
functions at \(r_C,r_D\) have the same estimates with
integrable global majorants by the common state series.
Moreover the eligible \(C\) low variable of size \(K\)
is confined to a sector of width \(C\theta\) about the
high direction translated by \(r_D\), independently of
\(\kappa\). This uses \(D_1\ll J\delta_0\).

In each term the exponential in \(\kappa\) translates
the spatial derivative of the background band \(P_1\).
Put this function on the output test with the indicated
supremum cost. Apply translated-sector Cauchy to the
remaining \(K\) input and the large one at fixed
\(r_C,r_D\). This gives (50b) with \(P_1^{1-\sigma}\)
replaced by \(H_0 P_1^{1-t_0}\). Its sum proves the
first term of (66b). The leading aligned matrices still
cancel after spatial Fourier inversion as in (49b).
Treating \(D\) with the angular exclusion here could
have lost scaled derivatives in the \(\kappa\) series.
The near error is instead retained in (65b).

### Differentiation of the exponential

Use \(Y=(I+O)W\) as in (51b). With the new cutoffs
\[
        {\cal L}Y=D_{\rm a}Y+F,\qquad
        \|F\|_2\lesssim_{\log} H_0
              (J D_1^{-t_0}+J M^{-2\sigma}\delta_0^{-1}
                     +J M^{-\sigma-t_0}\delta_0^{-2}) B_J .
\]
Now let \(V_{\rm e}=\exp(C)Y\). For fixed \(J\) the
identity
\[
   [{\cal L},\exp(C)]=\int_0^1
        \exp((1-u)C)[{\cal L},C]\exp(uC)\,du                    \tag{67b}
\]
follows by differentiating in \(u\), or by the absolutely
convergent operator series on smooth band inputs.
The generator commutator is applied only to enlarged band
inputs. The output cutoff keeps all iterates in that band.
The term with \(-D_{\rm a}\) cancels \(\exp(C)D_{\rm a}\)
up to an integral of \([C,D_{\rm a}]\) between exponentials,
by another use of the same identity with a bounded operator.
The remaining \(T_{\rm n}\) costs
\(C H_0 J M^{-t_0}\delta_0\) by (47b) and (62b).
In particular its bound has no \(J^g\) factor.
Consequently
\[
    \|V_{\rm e}\|_2\lesssim B_J,\qquad
    \|{\cal L}V_{\rm e}\|_2\lesssim_{\log} H_0 B_J
                 (J^{0.423}+J^{1-\beta t_0-f}).                 \tag{68b}
\]
Here \(0.423\) is a convenient strict upper bound on
the remaining powers. The differential identity uses
the original \(C\), with the full closed phase, while
(63b) was only used to bound exponentials.

## 15. Recovering the packet sum after the exponential

This is the step for which the \(L^2\) bound (62b)
alone would be insufficient. The inverse can be placed
**inside** the synthesis operator of (6a). Its relevant
part keeps the spatial locality and frequency area used
in that argument. We give the localization estimates
before the time summation.

At \(t_0\) in (26b) take \(d>0.279\) sufficiently close
from below to
\[
                       d_4+(t_0-3/4)/3 .                        \tag{69b}
\]
The lower end of this upper bound is \(15/53-1/300>0.279\).
As at (54b), \(3d+\beta(1-t_0)<1\) and
\(2d<\beta t_0+f\). In addition
\[
              d<\frac{t_0-f}{3/2+t_0}.
\]
Indeed the right side agrees with \(d_4\) at \(3/4\)
and has derivative \((3/2+f)/(3/2+t_0)^2<1/3\)
on this interval. Thus one may take
\[
      \frac{1+f+d/2}{1+t_0}<\gamma_1<1-d,\qquad
                     0.70<\gamma_1<0.73 .                      \tag{70b}
\]
Choose \(k<1-2d\) strictly above the powers of (35b)
and (68b). Use \(\rho,T,R\) as before. Then
\(JR\rho\) grows by a power. The same source and row
bounds as for (36b) give (3a) for \(V_{\rm e}\)
with \(P=P_{\le M}p\). In particular \(2d<\sigma\).
Only the inverse and reconstruction estimates will change.

### Cutting off the inverse

Let \(C_{\rm s}\) keep \(K\lesssim J^{\gamma_1}\)
in \(C\), and \(S_{\rm inv}=\exp(-C_{\rm s})\).
At each time the physical estimate after (33b) gives
\[
        \|C-C_{\rm s}\|_{2\to2}
            \lesssim_{\log} H_0 J^{1+f-\gamma_1(1+t_0)} .
\]
Integrate the derivative of
\(\exp(-(1-u) C)\exp(-u C_{\rm s})\) in \(u\) and use
(62b) for both factors. This gives the same bound for
\(\exp(-C)-S_{\rm inv}\) without assuming commutation.
By (70b) its time \(L^2\) norm is \(O(J^{-d/2})\).
Since \(W=\exp(-C)V_{\rm e}-O W\), the two discarded
terms have \(L^2_tL^2_x\) norm \(O(J^{-d/2}B_J)\),
using \(\beta\sigma>d/2\) for \(O\).
The square sum at any output grid width after annular
projection and Bernstein is therefore \(O(J^{1-d/2}B_J)\).
No commutation of \(S_{\rm inv}\) through those projectors
has been used.

### Spatial and frequency moments

Use \(\operatorname{ad}_Q A=[Q,A]\), with \(Q\) a
coordinate \(x_j\) or \(D_j=\partial_j/\mathrm i\).
For a multi-index, iterate the two commuting coordinate
derivations within the indicated family. For all fixed
orders \(m\ge1\) we claim the bounds
\[
 \begin{split}
   \|\operatorname{ad}_x^m S_{\rm inv}\|_{2\to2}
       &\lesssim_{\log,m} J^{m(g+f-1)},\\
   \|\operatorname{ad}_{D}^m S_{\rm inv}\|_{2\to2}
       &\lesssim_{\log,m} J^{m\gamma_1}.                        \tag{71b}
 \end{split}
\]
The notation allows any distribution of the \(m\) derivatives
over the coordinates. The constants and logarithmic powers
may depend on \(m\). No growth in the operator exponential
is included in these bounds.

For \(C_{\rm s}\), a commutator with \(x\) differentiates
its high input symbol at fixed shift. The scaled estimates
of (30b) give \(C_m(J\theta)^{-m}\) for \(m\) derivatives
relative to its shell size, including the outer cutoff.
Use (32b) with the same enlarged sector support. Summing
gives \(C_m J^{g-m(1-f)}\) up to logarithms.
A commutator with \(D\) brings the **whole** output
shift, comprising the explicit low plane and the
coefficient frequency. Its \(m\)-th moment costs
\(C_m K^m\) on that band, since \(M\lesssim K\).
Consequently the second bound for \(C_{\rm s}\) is at
most logarithms times
\[
              C_m J^{1+f/2}
                  \sum_{M\lesssim K\lesssim J^{\gamma_1}}
                            K^{m-1-\sigma}.                     \tag{72b}
\]
At \(m=1\) the exponent is \(g+\beta<0.690<\gamma_1\).
For \(m\ge2\) use
\(1+f/2<(1+\sigma)\gamma_1\) to bound (72b)
by \(C_m J^{m\gamma_1}\) up to logarithms. Merely
using the largest \(K\) times \(J^g\) for the first
moment would lose the strict bound we need.

To pass to \(S_{\rm inv}\) use (67b) for the coordinate
commutators, with sign reversed, and iterate by the
product rule. Each term has at most \(m\) factors of
positive commutator orders on \(C_{\rm s}\), total order
\(m\), separated by exponentials at parameters of size
at most one. Use (62b). For the first family the exponent
is at most \(m g-m(1-f)\) since \(g>0\). The second
family adds the exponents \(j\gamma_1\).
These identities may be justified first by conjugation
by the unitary modulations or translations and
differentiation of bounded operators at fixed \(J\).
The symbols have all the indicated finite moments and
frequency derivatives. This proves (71b).

We record two consequences. Let the output projector
\(\pi_{\beta',w}\) have width \(w\ge\rho\), with fixed
annular margins, including a single whole annulus.
Write \(S_{\beta'}=\pi_{\beta',w}S_{\rm inv}\).
The letter \(\beta'\) is a sector label.
For each fixed \(A_0>0\) this operator has an approximation
\(S_{\beta'}^{\rm loc}\) whose kernel is supported in
\(|x-y|\le R\), with
\[
         \|S_{\beta'}-S_{\beta'}^{\rm loc}\|_{2\to\infty}
                              \lesssim_{A_0}J^{-A_0}.            \tag{73b}
\]
In fact the commutator of order \(j\) of the output
projection with \(x\) costs \(C_j J(J\rho)^{-j}\)
from \(L^2\) to \(L^\infty\) by Fourier area. Combine
with (71b) and the product rule. For the row kernel
at \(x\) this bounds its \(L^2_y\) norm with weight
\(|x-y|^m\) by
\[
      C_m J\big((J\rho)^{-1}+J^{g+f-1}\big)^m
\]
up to logarithms. One may obtain the rows by applying
the adjoint of \(S_{\rm inv}\) to translated projection
kernels. The moment identity follows from the commutator
on Schwartz tests. Both lengths in parentheses divided
by \(R\) tend to zero by a power, since \(JR\rho\)
grows and \(g+f<d\), \(k<1-2d\). Truncation of the
row outside \(R\) proves (73b).

Second, if an input is supported in an enlarged fine
sector \(\alpha\) of width \(C\rho\), then the part
of \(S_{\rm inv}\) applied to that input outside a
further enlargement is \(O_{A_0}(J^{-A_0})\) in
\(L^2\) operator norm. Here is one proof using only
(71b). Partition input and output into squares of side
\(c J\rho\) with \(c\) small. For squares separated
by a gap \(a_1\gtrsim J\rho\) along coordinate \(j\),
a block of the operator is bounded by the corresponding
block norm of \(\operatorname{ad}_{D_j}^m S_{\rm inv}\)
times \(a_1^{-m}\). Indeed for ordered disjoint frequency
intervals the inverse of the first commutator on the
block is the integral, for \(u\ge0\), of left and
right multiplication by
\(e^{-u(D_j-c_*)}\) and \(e^{u(D_j-c_*)}\)
on the respective intervals, with any intervening
\(c_*\), reversing signs for the opposite ordering.
The product of norms decays as \(e^{-u a_1}\).
Differentiate the integrand to verify the inverse, then
iterate. The full input and output can be restricted
to fixed enlarged annuli since \(S_{\rm inv}-I\)
has these band cutoffs. Even the polynomial number of
square pairs is absorbed since \(J^{\gamma_1}/(J\rho)\)
decays by a power. This proves the frequency assertion
for every prescribed \(A_0\).

In particular if \(h_{\alpha c}\) is a smooth inner
partition from Section 2 of the sixth note and \(U_\alpha\)
is a fine-sector multiplier followed by a unitary frozen
propagator, then
\[
 \|S_{\beta'}^{\rm loc} h_{\alpha c} U_\alpha\|_{2\to\infty}
    \lesssim J\sqrt{\rho}                                      \tag{74b}
\]
and the norm is \(O_{A_0}(J^{-A_0})\) unless the output
sector and enlarged fine sector meet. Indeed multiplication
by \(h_{\alpha c}\) costs only an arbitrary \(L^2\) tail
outside a slightly enlarged fine sector. Choose the
partition by dividing rescaled compact bumps by their
sum, with derivative bounds \(C_m R^{-m}\) and support
in the inner balls, using coverage and bounded overlap.
The spatial Fourier mass above \(cJ\rho\) is then
\(O_m((JR\rho)^{-m})\). Apply the frequency assertion
to the remaining sector, and use Bernstein on area
\(C J^2\rho\) there and on the full output annulus
for its small tail. Finally use (73b). The same estimates
hold for bounded constant columns multiplying each packet.

### Reconstructing and summing

For each interval in the packet partition use a **single**
fine grid on the full annulus of \(V_{\rm e}\), without
an initial coarse projection. Form the row outputs,
translated cutoffs, projected packets \(u_{\alpha i c}\)
and their sources just as for (3a), with the bound there
from (68b). Let \(B_{\rm rec}\) be their reconstruction
using \(h_{\alpha c}\) and the center columns. For the
inverse we need the following \(L^2\) error bound.
\[
  \|V_{\rm e}(t)-B_{\rm rec}(t)\|_2
   \lesssim_m \rho^{-1/2}
          \big(\rho+R^\sigma+(JR\rho)^{-m}\big) B_J .           \tag{75b}
\]
For each fine input the row at the center differs from
its constant-direction value by a multiplier with
absolute kernel majorant of mass \(C\rho\), uniformly
in the centers, by rescaling the angular rectangle.
The pointwise replacement of the matrix at the center
by that at the evaluation point costs \(C R^\sigma\)
on each inner ball. There are boundedly many relevant
centers at each point per direction and branch.

For the error of the final fine projection, split the
moving spatial cutoff \(\chi_{\alpha c}\) into frequencies
below a small \(c_1 J\rho\) and its upper tail by
smooth cutoffs. The lower part times the row output is
reproduced exactly on the enlarged sector. For the upper
part the square sum over centers of the absolute cutoff
values is bounded by \(C_m(JR\rho)^{-2m}\) pointwise.
To check this, rescale the fixed smooth compact bump
at radius \(R\). Its smooth high-pass has Schwartz
bounds of every fixed order with arbitrary power gain
in \(JR\rho\) by integration by parts in frequency.
The transported centers have bounded density on this
scale. Multiply by the common absolute annular kernel
majorant of the row acting on the fine input, and use
the uniform \(L^2\) bound of the final projection in
the square sum. This proves the stated tail after
reassembly on the inner cover. Summing the fine directions
by Cauchy gives (75b). Here \(R^\sigma\le C\rho\)
by \((k+d)\sigma>d\) for \(k\) chosen near \(1-2d\)
in this range. Taking \(m\) large, (75b) is
\(O(J^{-d/2}B_J)\). Thus (62b) and annular Bernstein
suffice for the reconstruction error in every output
square sum.

We can now apply the direction count. For a fixed output
sector replace the synthesis map of (6a) by
\(S_{\beta'}^{\rm loc}(t)\) applied to the **sum** of its
packet outputs. In each label this map has the row
\(L^2\) bound (74b). Its value at \(x\) requires the
center to be within \(C R\) of \(x\) by (73b) and the
support of \(h_{\alpha c}\). In the composition with
the adjoint, Cauchy on the two row kernels for the same
label therefore costs \(C J^2\rho\). By (4a)–(5a) the
number of labels per branch present at both times is
at most \(C\min(\rho^{-1},1+T/|t-t'|)\), including with
this fixed enlargement. This yields the norm in (6a)
on the direct sum of the input labels meeting the
output sector. For all other labels use (74b) with
arbitrary decay and the same count. There is no time
derivative of \(S_{\beta'}^{\rm loc}\) in this argument.

Each fine sector is assigned to only boundedly many
output sectors of width \(w\ge\rho\). Hence the square
sum of the relevant input label norms over \(\beta'\)
is bounded by a constant times the original square sum.
There are only \(O(\rho^{-1})\) outputs for summing
the negligible errors. For undoing the physical truncation
in (73b), apply the error operator to the whole reconstructed
function, bounded in \(L^2\) by (75b). In particular
there is no sum of a uniform pointwise truncation error
over infinitely many spatial centers. Duhamel and Minkowski
now use (3a) for any common starting time of the propagators
as in (6a). Summing squares over the time intervals and
adding the inverse and reconstruction errors gives
\[
       X_w(W)\lesssim J^{1-d/2}(1+\log J)^{1/2}B_J
                         \qquad (\rho\le w\le1).                \tag{76b}
\]
This argument never assumes the exponential is close
to the identity in the supremum norm. It also explains
why a bound on a single frozen output sector without
the count of directions would be insufficient.

### Consequence of (76b)

The first iteration (8a) starts the argument at \(0.74\),
since its polynomial there is negative for
\(\sigma>129/212\) and \(2d<\sigma\) for the fine
parameters used to reach \(0.74\). With (69b),(76b)
the new strict update has upper bound
\[
          \sigma+d_4/2+(t_0-3/4)/6.
\]
Its gain is at least \(\sigma-\sigma_4\) up to \(3/4\).
Apply the finite iteration once more, then choose \(d\)
just below \(d_4\), \(3/4<\tau<\sigma+d_4/2\) and
\(1-\tau<a<1/4\). Use the energy proof above with
(41b). The checks at these orders are included at the
end of the next section. This gives the range
\[
                       2+129/212<r\le11/4.                     \tag{77b}
\]
The threshold in the particular recovery estimate
(70b) is visible already at \(t_0=3/4\). A larger
\(d\) needs \(f>2d-\beta t_0\) while
\(\beta<(1-3d)/(1-t_0)\), thus \(f>11d-3\).
For (70b) this requires \(d<15/53\). Estimating the
entire upper part of the inverse by Bernstein has
exhausted its margin.

## 16. Keeping the larger shifts in the inverse

There is a more useful way to use (71b). Each added
low band need only preserve the Fourier area up to a
loss paid for by the norm of its own contribution. This
allows wider angular images for the higher bands.
The resulting parameters also require two changes in
the equation for the exponential.

Use
\[
 \begin{split}
 \sigma_5&=(1+\sqrt{793})/48,\qquad
       \sigma_5<\sigma\le\sigma_4,\qquad d_5=2(3/4-\sigma_5),\\
 \beta&=4(1-3d_5),\qquad f=2d_5-3\beta/4,\qquad
     g=1-\beta(1+\sigma)+f/2 .                                  \tag{78b}
 \end{split}
\]
Again \(M\simeq J^\beta,\ \delta_0=J^{-f},\
D_1\simeq J^{0.78}\), and take a second division
\(D_2\simeq J^{0.61}\) between \(M\) and \(D_1\).
These choices are for this section only. The identities
\[
    96\sigma_5^2-4\sigma_5-33=0,\quad
    \beta\sigma_5=d_5+f/2,\quad
           g+\beta<1-d_5,\quad
           1-2\beta\sigma+f<1-2d_5                             \tag{79b}
\]
follow directly, the last two by \(\sigma>\sigma_5\).
For reproducible bounds one has
\(0.6075053<\sigma_5<0.6075054\), by squaring.
Thus \(0.2849892<d_5<0.2849894\),
\(0.5801272<\beta<0.5801296\),
\(0.134881<f<0.134884\), \(g<0.134884\)
and \(1-2d_5>0.43002\). For the bound on \(g\) use
\(g(\sigma_5)=1-\beta-d_5=11d_5-3=f\) by (79b)
before taking the decimal bounds. In particular
\(g+f<0.270\) and \(2f-\beta\sigma<-0.08\).
So (62b) holds uniformly also for each consecutive
block of \(K\)'s under consideration. The proof of
(64b) summed the absolute errors and uses a real dyadic
partition, so dropping either end of the sum is allowed.

### A gain in (65b)

Retain the sector area in the commutations through the
input generators. For the lower part of the generator
in (65b), the series is taken through \(c_0D'\theta\).
The unshifted low variable is therefore still in an
enlarged signed sector of width \(C\theta\) at each fixed
large input, both when the large argument is displaced
and when the low argument is displaced. The output
restriction is a broad band cutoff on the test and can
be applied before multiplication. Inverting the generator
shift series against the differentiated coefficient, put
that translated coefficient on the output test. At fixed
remaining spatial coefficient frequency the two inputs
and new test have a translated triangle relation. Apply
the sector Cauchy bound of (32b) to gain \(\theta^{1/2}\)
on the low slot. The Fourier series proof in (65b)
keeps this enlarged sector support independently of
the shift variable.

For the upper part at a low displacement, if the product
is in the low slot use Cauchy on that **new** low input
restricted by the quotient, with its full \(L^2\) bound.
If the coefficient is in the test use Cauchy on the
original low slot. Either saves \(\theta^{1/2}\),
even for shifts much larger than \(K\theta\). At a high
displacement the upper part still has arbitrary decay
since \(\beta<1-f\). We have therefore proved the
replacement
\[
 \|R_C\|+\|R_O\|\lesssim_{\log}
     H_0\left(J M^{-2\sigma}\delta_0^{-1}
                       +J M^{-\sigma-t_0}\delta_0^{-3/2}\right). \tag{80b}
\]
This also holds for the respective restricted sums,
with the corresponding portions of \(D_{\rm a}\)
and \(T_{\rm n}\) in the identity. The second exponent
is less than \(0.421\) already at \(t_0=0.74\).
Without retaining the area it could exceed \(0.48\).
The first power is handled by (79b).

### Ordering two exponential corrections

Split \(C=C_{\rm lo}+C_{\rm hi}\) at \(D_2\), using
the corresponding diagonal terms \(D_{\rm lo},D_{\rm hi}\)
of \(D_{\rm a}\), each including its own near cap.
The norm bound analogous to (47b) on \(C_{\rm hi}\)
has exponent \(g_{\rm hi}=1-0.61(1+\sigma)+f/2\).
The two groups require the following commutators.
\[
       [C_{\rm hi},D_{\rm a}],\qquad
                              [C_{\rm lo},D_{\rm lo}] .
\]
Indeed start with \(Y=(I+O)W\) and apply
\(\exp(C_{\rm hi})\) first. Its generator derivative
in (67b) cancels \(D_{\rm hi}\) up to the corresponding
near term and (80b). Moving \(D_{\rm lo}\) through that
exponential to write the remaining principal term as
\(D_{\rm lo}\exp(C_{\rm hi})Y\) also uses a commutator.
More precisely one needs (66b) for the pairs of
\(C_{\rm hi}\) with **each** of \(D_{\rm hi},D_{\rm lo}\).
Their proofs use identical estimates on restricted
sums. There is no reliance on cancellation between
these two commutators. Now apply \(\exp(C_{\rm lo})\)
to remove the remaining \(D_{\rm lo}\). The high
\(D_{\rm hi}\) no longer occurs in the principal part.

For (66b) its first two terms for the high correction
can use \(g_{\rm hi}\) and the upper argument scale
\(D_1\). For the low correction use \(g\) and \(D_2\).
To see the latter change directly, the factor
\(P_1^{1-t_0}\) in the shift estimate and
\(P_1^{1-\sigma}\) in the projection estimate involve
the **inner diagonal generator** band. The absolute
sum on the correction band is \(J K^{-1-\sigma}
\delta_0^{-1/2}\) and starts at its own lower cutoff.
All the other terms of (66b) can still use \(M\)
at both lower cutoffs. Thus, in addition to the
last power in (79b), the four tests are
\[
 \begin{array}{ll}
  g_{\rm hi}+f+0.78(1-t_0)<0.425,&
                      g_{\rm hi}+0.78(1-\sigma)<0.394,\\
  g+f+0.61(1-t_0)<0.429,&
                      g+0.61(1-\sigma)<0.375 .
 \end{array}                                                     \tag{81b}
\]
These bounds use the rational enclosures following (79b).
With just one exponential the first term of (66b)
would have given \(g+f+0.78(1-t_0)\), which can exceed
\(0.47\).

Set \(V_2=\exp(C_{\rm lo})\exp(C_{\rm hi})Y\).
The preceding computation, (62b) and (67b) give
\[
 \|V_2\|_2\lesssim B_J,\qquad
 \|{\cal L}V_2\|_2\lesssim_{\log} H_0 B_J
   (J^{0.429}+J^{1-2\beta\sigma+f}+J^{1-\beta t_0-f}).          \tag{82b}
\]
In particular the upper coefficient tail \(J D_1^{-t_0}\)
is still allowed. Mixed commutations of the two inverse
exponentials are never needed.

### Dyadic recovery

Take \(d>0.281\) sufficiently close from below to
\[
                         d_5+\tfrac13(t_0-3/4).                 \tag{83b}
\]
This upper bound is greater than \(0.281\) throughout.
Since \(\beta/2<1/3\), we have \(2d<\beta t_0+f\)
and \(3d+\beta(1-t_0)<1\). By (79b),(81b)
we can choose \(k\) strictly between the required
lower bounds from (35b),(82b) and \(1-2d\). Then
\(g+f<d\), \(2d<\sigma\) and \((k+d)\sigma>d\)
for \(k\) sufficiently close to its upper limit.
The source and reconstruction estimates (3a),(75b)
apply to \(V_2\).

The inverse at each time is
\[
               S_{\rm full}=\exp(-C_{\rm hi})\exp(-C_{\rm lo}).
\]
It maps \(V_2\) to \(W+O W\), and the \(O W\) term still
obeys \(\beta\sigma>d/2\). Choose constants
\[
          g+\beta<\gamma_0<1-d,\qquad
                 0<\epsilon<1-d-\gamma_0                        \tag{84b}
\]
using (79b). In these choices \(g+\beta>0.71\), so
\(J^{\gamma_0}>D_2\) for large \(J\). Keep the low
exponential fixed, and truncate the high exponential
by including only its terms through a variable dyadic
\(P_2\) in the **exponent**, starting at \(P_2\simeq
J^{\gamma_0}\). Write \(S(P_2)\) for this ordered
inverse. Telescope from that first term up to \(D_1\).
For a difference \(A(P_2)=S(P_2)-S(P_2/2)\) one has
\[
                 \|A(P_2)\|_{2\to2}
                   \lesssim_{\log} J^{1+f/2}P_2^{-1-\sigma}
                   =m(P_2).                                    \tag{85b}
\]
Here \(m(P_2)=J^{1+f/2}P_2^{-1-\sigma}\), with logarithms
allowed only in the inequality. Integrate the difference
of exponentials as in the proof after (70b), using the
shell norm (32b) on their difference of exponents.
This is a time-slice bound. The first inverse in the
telescope has norm bounded by a constant.

The spatial commutator bound in (71b) is uniform for
these products and differences by the product rule
and (62b). Thus (73b) is unchanged. For the frequency
moment bound use (72b) through \(P_2\) and the new
first moment exponent \(g+\beta<\gamma_0\).
For \(l\ge2\), \(J^{1+f/2}P_2^{l-1-\sigma}\lesssim
P_2^l\), since
\[
             1+f/2-(1+\sigma)\gamma_0
                =g+\beta-\gamma_0-\sigma(\gamma_0-\beta)<0 .
\]
Thus for order \(l\) the commutator bound for \(S(P_2)\)
or its difference is \(C_l P_2^l\) up to logarithms.
There is no small factor \(m(P_2)\) required on these
higher moments.

For the first term in the telescope the frequency proof
of (74b) goes through unchanged, since \(J^{\gamma_0}\ll
J\rho\) by a power. In a difference at \(P_2\) enlarge
the fine sector to width
\[
                    W_2=C\big(\rho+J^\epsilon P_2/J\big).
\]
The gap in frequency is then at least \(c J^\epsilon P_2\).
The square-block argument for (71b) gives an arbitrary
\(L^2\) tail outside that enlargement, since we can take
the commutator order sufficiently high depending on
\(\epsilon\). This uses the \(P_2^l\) bounds just proved.
On the retained region use (85b) and Fourier area.
Consequently, for \(A(P_2)\) in place of \(S_{\rm inv}\)
the row norm in (74b) costs, up to logarithms,
\(C J\sqrt{W_2}\,m(P_2)\), and is smaller than any
fixed negative power away from the enlarged sector.
The spatial truncation can be made separately as in
(73b), with arbitrary tail accuracy.

In the time synthesis proof keep **the original fine
labels** and their moving balls. Their two-time count
has not changed. Each fine sector may now meet at most
\(C(1+W_2/w)\) output sectors of width \(w\ge\rho\).
Hence after taking the square sum over those outputs
the extra cost relative to (76b) is at most logarithms
times
\[
            C m(P_2)\sqrt{W_2/\rho}\sqrt{1+W_2/w}
          \lesssim m(P_2)\left(1+
                       \frac{J^\epsilon P_2}{J\rho}\right).     \tag{86b}
\]
The first square root is from the row norm, the second
from the number of output grids meeting a packet in the
sense of the input-label sum. The number of moving
centers is unchanged. This argument uses the operator
norm of the **difference** in (85b).

Both dyadic sums in (86b) decay by powers. Indeed the
largest terms occur at \(P_2\simeq J^{\gamma_0}\),
and their exponents are
\[
          1+f/2-(1+\sigma)\gamma_0,\qquad
          1+f/2-(1+\sigma)\gamma_0+
                                      \epsilon+\gamma_0-1+d .
\]
Both are strictly negative by (84b) and the inequality
preceding the choice of \(W_2\). Thus these terms absorb
the extra logarithms. The reconstruction error (75b)
can be paired directly with the full \(L^2\)-bounded
inverse. This proves (76b) for the original state and
variation with (83b). It avoids (70b), which would
fail here even at \(t_0=3/4\).

### Update and last power checks

The starting exponent \(0.74\) still follows from (8a)
by substitution at \(\sigma=\sigma_5\).
Using (83b), the update from \(t_0\) now has strict
upper bound \(\sigma+d_5/2+(t_0-3/4)/6\).
Since this exceeds \(t_0\) by at least
\(\sigma-\sigma_5>0\) up to \(3/4\), finitely many
strict steps give (26b) at \(3/4\). Use the last
step on both unknowns with \(d\) just below \(d_5\).

For (77b) or this extension put \(\bar d=d_4\) or
\(d_5\) respectively. Take
\[
             3/4<\tau<\min(0.754,\sigma+\bar d/2),
              \qquad 1-\tau<a<1/4,\qquad b=4/5 .
\]
This gives (4b),(5b). For the lower end one can use
\(\sigma>0.6075\) in all remaining tests. The powers
in (3b) and (18b) are strict as before. In particular
the following are strict upper bounds at the less
favorable end, with the mixed test derivative estimated
by (41b).

| Term | Power | Upper bound |
|---|---|---|
| Near projection tail | \(-\sigma-a/2+b(1-\sigma+2a)\) | \(-0.0185\) |
| Low commutation and (59a) | \(1-\sigma-\tau+a(1/2+\tau)\) | \(-0.045\) |
| Large angular subdivision in (21b) | \(b(1-\tau+5a-\sigma)-\tau\) | \(-0.036\) |
| First line in (22b) | \(b(1-\sigma+a/2)-\sigma+a/2,\ b(1-\sigma)-\sigma+a\) | \(-0.0435\) |
| First closure in (41b) | \(b(1-\tau+2a)-\sigma\) | \(-0.0075\) |
| Remaining input residuals | \(1-\sigma+a/2-b\tau\) | \(-0.0825\) |

Also \(\gamma<0.292\) in (22a) for these choices,
and \(b(\sigma+\tau)>1\).
Thus (23b) applies on both extensions, with no
assumption on a logarithmically strengthened datum.

## 17. Direction versus total displacement

With the full first moment (72b), the inverse estimate
in Section 16 requires \(g+\beta<1-d\), or
\(\beta\sigma>d+f/2\). In fact the example (60b)
detects the size of that first moment. Replace the
imaginary low amplitude there by \(b_K\) on the
positive patch and \(-b_K e_-\) on the reflection in
two-component coordinates, that is, use \(b_K e_+\)
and \(-b_K e_-\). The two contributions to the leading
scalar ratio have opposite signs. In the commutator with
\(D_{x_1}\) they are multiplied by the first component
of the respective low argument, hence add with size
comparable to \(K\) times the old size. The resulting
lower bound is
\[
          \|[D_{x_1},C]W\|_2
                  \gtrsim \varepsilon J^{1+f/2-\beta\sigma}.
\]
The sign on the reflected *spatial* state is dictated
by \(\Pi(-n)\). The two Cauchy traces remain real.
Thus (72b) for a first derivative is sharp in this
example. But this is essentially a longitudinal shift.
The frequency localization of (74b) only needs control
of the **directions** on a fixed broad annulus.

### Angular moment estimate

Write \(n(D_x)\) for the two bounded multipliers
\(\xi_j/|\xi|\), with arbitrary value at zero.
For a partial sum \(C'\) as in (62b) through \(P_2\)
we have for any fixed number \(l\ge1\) of iterated
commutators
\[
 \|\operatorname{ad}_{n(D_x)}^l C'\|_{2\to2}
     \lesssim_{\log,l} J^{1-l}
               \sum_{M\lesssim K\lesssim P_2}K^{l-1-\sigma}.    \tag{87b}
\]
In fact in the kernel the vector difference obeys
\[
   |n_{\zeta+\eta+r_x}-n_\zeta|
                    \lesssim (K\theta+|r_x|)/J .
\]
Use the perpendicular projection of \(\eta\) on the
closed triangle, including signed alignment with \(-n_\zeta\).
For the extra shift \(r_x\) use the Lipschitz bound on
the annulus or the trivial bound at shifts of size \(J\).
The explicit input thus pays \(K^l\theta^l\), and
\(\sum_\theta\theta^{l-1/2}\lesssim1\) in (32b).
The multiplier coefficient term costs \(C_l M^{l-\sigma}\)
with shell sum \(O(\delta_0^{-1/2})\), still at most
\(C K^l\) since \(M^{-\sigma}\delta_0^{-1/2}\lesssim1\).
This proves (87b) with the same shifted area argument.

We can take \(\gamma_0=0.70\) in the recovery proof as
soon as
\[
 \beta\sigma>0.30,\qquad 1+f/2<0.70(1+\sigma),
                       \qquad d<0.30 .                          \tag{88b}
\]
Indeed, for \(P_2\ge J^{0.70}\) the first moment costs
at most \(C M^{-\sigma}\lesssim P_2/J\), and all
higher orders in (87b) cost at most \(C_l(P_2/J)^l\).
The exponential commutator proof uses these same
bounds for the inverse, up to logarithms.
Use multiplication by the coordinates of \(n_\xi\)
in the separated-block proof of (74b), partitioning
the **circle** into arcs. If two arcs are separated
by more than a sufficiently large fixed multiple of
their width, one of the two coordinate images has a gap
comparable to at least that width. This follows by
comparing their centers and using the Lipschitz bound
on each arc. Use the ordered-interval argument in
that coordinate. No radial enlargement estimate is
required, since \(S_{\rm full}-I\) stays in a fixed
annulus. With \(\epsilon<1-d-0.70\) this proves the
same frequency assertions as before at width \(\rho\)
for the first inverse, and \(C(\rho+J^\epsilon P_2/J)\)
for the remaining differences. In (86b) the two
exponents are again negative by (88b).
This proof continues to hold for any fixed finite
ordered product of the partial exponentials. To form
the differences truncate all their exponents at the
same \(P_2\). The operator bound (85b) follows by
telescoping the product, and only the factors with a
new band enter its difference. In particular (84b)
can be replaced by (88b) and the separate spatial
locality test \(g+f<d\) used after (73b).

### The matching improvement in the equation

In (80b) the power \(J M^{-2\sigma}\delta_0^{-1}\)
has the same restriction as the old frequency moment.
Under the present scale assumptions we obtain
\[
 \|R_C\|+\|R_O\|\lesssim_{\log} H_0
     \left(J M^{-2\sigma}\delta_0^{-1/2}
                       +J M^{-\sigma-t_0}\delta_0^{-3/2}\right). \tag{89b}
\]
Indeed the low residual already used (32b). For a
derivative on a smooth state coefficient the multiplier
still restricts the low variable to a sector of area
\(C K^2\theta\) at each large input and fixed coefficient
frequency. Thus (32b) still applies with the moment
\(M^{1-\sigma}\). The output argument replacement
costs a moment of the **coefficient**, since the
output argument before that shift was \(\eta+\zeta\).
There is again the same sector restriction. This gives
\(J K^{-1-\sigma} M^{1-\sigma}\theta^{-1/2}\) per shell
in both cases, proving the first term after summation.
If an auxiliary output commutator is used, its norm
\(C M^{1-\sigma}\) multiplies (32b) as well. The
input-generator commutations keep exactly the second
term of (80b).

In (66b), the errors charged \(J M^{-2\sigma}\delta_0^{-1}\)
from shifting \(D_{\rm a}\) by the \(C\) plane or
replacing the \(C\) projector can also use
\(\delta_0^{-1/2}\) there. The correction is evaluated
at the original high argument in the first case and
at the common high argument in the second. Its sector
of width \(C\theta\) remains intact, including when
the shift of the smooth symbol is estimated by integrating
its first derivative. At each fixed other low variable
use (32b) with the additional \(K/J\) relative factor
as in (50b). For the shift of \(C\) by the coefficient
of \(D_{\rm a}\) we can retain the explicit bound
\(C J M^{-3\sigma}\delta_0^{-2}\) proved after (66b).
Thus it suffices to use, besides the first two powers
in (66b), the costs
\[
              J M^{-2\sigma}\delta_0^{-1/2}
                       +J M^{-3\sigma}\delta_0^{-2}.            \tag{90b}
\]
This use of the spatial frequency of the smooth factor
separately from the explicit low plane is important
in both estimates.

## 18. Spatial locality and the last strict range

Put
\[
 \begin{split}
    \sigma_6&=(\sqrt{4921}-41)/48,\qquad
               \sigma_6<\sigma\le\sigma_5,\\
    d_6&=2(3/4-\sigma_6),\qquad
      \beta=4(1-3d_6),\qquad f_6=2d_6-3\beta/4 .
 \end{split}                                                     \tag{91b}
\]
The limiting equation
\(96\sigma_6^2+164\sigma_6-135=0\) is equivalent to
\[
                 1-\beta(1+\sigma_6)+3f_6/2=d_6 .
\]
This time adjust the angle with the input time exponent.
For \(0.74\le t_0\le3/4\) write
\[
     e_0=3/4-t_0,\qquad
     f=f_6-e_0/2,\qquad d_{\rm lim}=d_6-3e_0/5,\qquad
     g=1-\beta(1+\sigma)+f/2 .                                  \tag{92b}
\]
Take \(d<d_{\rm lim}\) sufficiently close to it.
These choices give the simultaneous inequalities
\[
 \begin{gathered}
    3d+\beta(1-t_0)<1,\qquad 2d<\beta t_0+f,\qquad
      g+f<d,\\
                   g+f+\beta(1-t_0)<1-2d .                      \tag{93b}
 \end{gathered}
\]
For the first two compare \(9/5>\beta\) and
\(6/5>\beta+1/2\) times \(e_0\), with strictness
from \(d<d_{\rm lim}\). For the third use
\[
       g+f=d_6-\beta(\sigma-\sigma_6)-3e_0/4<d_{\rm lim}.
\]
The last inequality follows by adding the first
and third in the appropriate form. It is exactly the
test on the second power of (89b), since
\(1-\beta(\sigma+t_0)+3f/2=g+f+\beta(1-t_0)\).

For numerical checks one can enclose
\(0.6072883<\sigma_6<0.6072884\) by squaring. Thus
\(0.2854232<d_6<0.2854234\),
\(0.5749192<\beta<0.5749216\),
\(0.139655<f_6<0.139658\), and \(g<0.146\).
Throughout we may choose \(d>0.279\).
In particular \(1-2d_6>0.4291\),
\(\beta\sigma>0.349\), \(2f-\beta\sigma<-0.069\),
\(1+f/2<0.70(1+\sigma)\), and \(D_1=J^{0.78}\ll
J\delta_0\) by a power. This verifies (62b),(88b)
and permits the cutoff tails as before. The exponents
in (90b) are below \(0.373\) and \(0.233\).
The errors from \(O\) acting on the retained generator
or the reverse order cost at most \(J M^{-2\sigma}\).
The omitted background still costs
\(C H_0 J^{1-0.78t_0}\), with exponent at most \(0.4228\).

### More than two groups

A fixed split at \(0.61\) as in (81b) need no longer
work. Choose a partition
\[
           \beta=b_0<b_1<\cdots<b_m=0.78
\]
of sufficiently small mesh \(\Delta\), to be fixed
independently of \(J\) and the approximation parameter.
Associate the \(K\)'s in each interval of powers
\([J^{b_i},J^{b_{i+1}}]\) to one group, with the
usual dyadic endpoint conventions. Remove the elliptic
part as before. Apply the exponential corrections in
decreasing order of the groups, beginning at \(m-1\)
and ending at zero. At the \(i\)-th group, only equal-branch
principal terms through \(J^{b_{i+1}}\) remain.

Here is the induction in the operator estimate. Write the
current equation as \({\cal L}Y=D_{\le i}Y+F\), with
\(D_{\le i}\) containing all angles for the surviving
groups. By (67b) for \(C_i\) the generator derivative
subtracts group \(D_i\) up to \(R_{C_i}\), the near
error and the commutator with \(D_i\) itself. Moving
the surviving \(D_{<i}\) to the left of the exponential
costs the same commutator estimate with just that
restricted sum. The previous source is multiplied by
a uniformly bounded operator by (62b). By the argument
of (81b), the first two powers of (66b) are now
\[
 \begin{split}
   1-b_i(1+\sigma)+f/2+f+b_{i+1}(1-t_0),\\
   1-b_i(1+\sigma)+f/2+b_{i+1}(1-\sigma).
 \end{split}
\]
The first is bounded by \(g+f+\beta(1-t_0)+
\Delta(1-t_0)\). The second is bounded by
\(g+\beta(1-\sigma)+\Delta(1-\sigma)\).
Indeed increasing the common lower endpoint of the
pair decreases the two powers. By (93b) the first
bound is strictly below \(1-2d\) for small enough
\(\Delta\). The second bound at zero mesh is below
\(0.373\). The remaining commutations use (90b).
The near term at every step costs at most
\(C H_0 J M^{-t_0}\delta_0\). This proves the induction.
In particular there is no need to estimate a commutator
of a low correction with the already removed highest
principal terms. The number of groups is finite for
each strict parameter choice. Constants may depend
on it.

We can thus choose \(k<1-2d\) strictly larger than
the powers in (35b) and all the residual powers.
All the estimates of Sections 13–15 apply to the
transformed band with this ordered product. For the
inverse use Section 16 with the angular moments of
Section 17. The spatial row truncation still uses
\(g+f<d\), since \(1-k-d>d\), and \(JR\rho\)
grows by a power. The reconstruction uses
\((k+d)\sigma>d\) by taking \(k\) sufficiently close
to \(1-2d\). This proves (76b) for the original bands
for \(d\) arbitrarily close to \(d_{\rm lim}\) from
below. The argument is on smooth states and smooth
variations. The exponential estimates need no higher
norm on which the smallness threshold would depend.

### Time iteration and energy

The polynomial (8a) at \(0.74\) is
\(3.3152-5.48\sigma<0\) already at \(\sigma_6\).
Thus (26b) is available at \(0.74\). The upper bound
for a strict update by (76b) is now
\[
                     \sigma+d_6/2+3(t_0-3/4)/10 .
\]
Its gain over \(t_0\) is at least \(\sigma-\sigma_6\)
up to \(3/4\). As before, finitely many strict steps
reach \(3/4\), then we can take
\(3/4<\tau<\min(0.754,\sigma+d_6/2)\),
\(1-\tau<a<1/4\) and \(b=4/5\) in the energy proof.
The frequency cutoffs for the packets have no role
in that proof after (76b). The last table of Section 16
still applies with upper bounds relaxed to
\(-0.018,-0.044,-0.035,-0.043,-0.007,-0.082\)
respectively, by substitution at \(0.6072883\).
For (22a) one has \(\gamma<0.292\) at \(\tau>3/4\)
and \(\gamma+b\tau<1\). All other strict conditions
of (3b),(18b) persist. Thus we have (23b) throughout
this interval as well.

## 19. Combined conclusion and the spatial boundary

For the homogeneous reduced gradient equation, the combined
range of this proposed proof is
\[
     \boxed{\displaystyle
           2+\frac{\sqrt{4921}-41}{48}<r\le \frac{11}{4}.}       \tag{94b}
\]
The left endpoint is approximately \(2.6072883256\).
Use (56b), the extension to (77b), Section 16 down to
\(2+\sigma_5\) strictly, and Sections 17–18 through that
order down to \(2+\sigma_6\) strictly. The common energy
conclusion is (23b). This is a self-check of an author
argument, pending independent review.

The precise hypotheses and passage to solutions in Section 12
apply at **each** order in (94b). In brief, for compact ordinary
\(H^r\times H^{r-1}\) data with gradient state in \(B_\rho\),
smooth Lorentz \(q\) on a neighborhood of the closed ball and
\(q^{00}<0\), the proposed criterion for universal small-data
proper solvability is
\[
     dq(p)[\xi](\xi,\xi)=0
       \quad\text{for all }q(p)\text{-null }\xi
          \text{ and all }p\text{ near zero}.
\]
For all admissible data impose this condition throughout
the open ball. Sufficiency for a fixed datum uses the
identity on a neighborhood of its initial range. One
gets convergence of smooth solutions for the exact convolutions
in \(C_tH^r\cap C_t^1H^{r-1}\) on a common interval, with
uniqueness also among continuous solutions in these spaces
without selection and dependence as specified in Section 12.
The strict margins absorb the packet logarithms before the
ordinary data limit.

On the defective side, (47) of the [obstruction note](02-obstruction.md)
bounds the smooth lifespans of the prescribed regularizations of
**one fixed datum**. Hence no subsequence for that datum can
supply even the common shorter slab in \(\mathrm{PA}_r\).
The comparison conditional on a common slab first takes the
limit on fixed interiors. Its fractional lower bounds at the
original endpoints use interior pairs at a common time.
The further moving disks approaching the fold give a separate
obstruction already on positive slices, also for the unselected
continuous gradient problem. A short lifespan sequence with
unrelated data would give none of these implications. The
scalar result for the densitized divergence equation uses
its own comparison and \(7/4,3/4\) orders.

### Joint limiting test

In the estimates used here, (35b), the near term, and the
second term of (89b) require
\[
 \begin{gathered}
      3d+\beta(1-t_0)<1,\qquad f>2d-\beta t_0,\\
      1-\beta(\sigma+t_0)+3f/2<1-2d .
 \end{gathered}                                                   \tag{95b}
\]
The last exponent on the left also occurs at zero mesh
in the first commutator power of Section 18. Substitution
gives \(5d<\beta(\sigma+5t_0/2)\), and hence
\[
                  d<\frac{\sigma+5t_0/2}
                              {5+3\sigma+5t_0/2}.               \tag{96b}
\]
At \(t_0=3/4\) subtract \(2(3/4-\sigma)\) from the
fraction in (96b) and multiply by its positive denominator.
The result is \((96\sigma^2+164\sigma-135)/16\).
Thus at \(\sigma=\sigma_6,\ t_0=3/4\) the right hand
side is \(d_6\), and \(\sigma_6+d_6/2=3/4\). The fraction
increases in \(t_0\). Thus one cannot reach a time
exponent above \(3/4\) by these strict updates from below.
At the limiting powers all three constraints in (95b)
are equalities. Also \(k=1-2d_6\) is then forced by (35b)
and the upper bound on \(k\), if equality is allowed.
The spatial tail argument in (73b) needs
\(g+f<1-k-d\), and at those powers both sides are \(d_6\).
This calculation only tests this set of estimates.

### A spatial moment on real data

Return to the mixed symbol (59b) and the **imaginary**
amplitudes of (60b). Test \(C\) of Section 13 at the
initial time on exactly those compatible traces. Take
\(K\) a fixed large dyadic multiple of \(M\) and write
\(h=|\eta|\simeq K\) on the positive low patch.
For a high positive input \(\zeta\) write \(z=|\zeta|\)
and \(\alpha=\arg\eta-\arg\zeta\simeq\delta_0>0\).
For the low frequencies \(\eta,-\eta\), respectively,
rationalizing the phases gives
\[
     \Phi_\pm=\frac{\pm2hz(1-\cos\alpha)}
                           {z\pm h+|\zeta\pm\eta|}.
\]
The high projection at \(P=0\) is constant in the two
component coordinates. Removing the common low amplitude
\(\mathrm i b_K\), the scalar multipliers of (30b)
on the positive high branch are therefore
\[
        -\frac{z\pm h+|\zeta\pm\eta|}{2h}\cot(\alpha/2).
\]
This uses the opposite signs of the two sines in (59b).
All angular and annular cutoffs are constant in the
interior used in (60b).

The commutator \([x_2,C]\) differentiates just these
symbols by \(\mathrm i\partial_{\zeta_2}\) at fixed
low shift. Differentiation of the high trace cancels.
Since \(\partial_{\zeta_2}\alpha=-\zeta_1/z^2\),
the derivatives on the cotangent have a common sign
after multiplication by the prefactors, and magnitude
comparable to \(1/(K\delta_0^2)\). The derivatives on
the prefactors cost only \(C/(K\delta_0)\).
Both contributions from the low patches therefore add
in the second output component on the smaller rectangle,
for sufficiently large \(J\). Integrating there as in
(60b) gives
\[
       \|[x_2,C]W\|_2
            \gtrsim \frac{\|b_K\|_1}{K\delta_0^2}
            \simeq\varepsilon K^{-1-\sigma}\delta_0^{-3/2}
            \simeq\varepsilon J^{g+f-1}.                       \tag{97b}
\]
The variation has norm comparable to one. Spatial truncation
of the Schwartz potentials for each fixed \(J\) preserves
this test by convergence in Schwartz norms before the gradient
and the frequency projections. This realizes the power of
the first spatial moment of the generator in Section 15.
At the limiting parameters it has the size of \(R\) up
to the amplitude. It gives no lower bound for the tail
of the exponential beyond a fixed multiple of \(R\), or
for an integral over time.

### First unresolved implication

At \(r=2+\sigma_6\) the first open positive step here
is a uniform smooth estimate for the null equation and
its variations that suffices for the ordinary data limit.
Neither (95b) nor (97b) establishes failure of solvability,
a lifespan bound or a logarithmically modified criterion
at that order. The proposed range (94b) makes no assertion
of optimality.

A useful next calculation is to track the signed transverse
displacement in the inverse exponential on one angular sector.
In the two-time direction count (5a), one would need control
of the **difference** of those displacements along a moving
center at the two times. An estimate only on their absolute
sizes gives the loss in (73b). The corresponding transport
derivative must be computed with the varying \(P\) in (30b)
and compared with the input-generator commutator in (89b)
and the near term. A gain in spatial locality alone would
still leave (95b) in force.

The [displacement calculation](08-displaced-packets.md)
checks this transport derivative in (14c),(43c) and uses
a two-time count of the moved centers. Its Sections 9–13
also address the commutators, using a version of the
transverse current from Section 4 of the sixth note.
