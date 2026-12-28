# Author self-check of the 1 October draft · 27 December 2026

## Editorial judgment and reading route

A reader evaluating the classification needs the two selection rules first.
For the scalar implication read §2, then the cancellation and rigidity in §3,
the construction in §§4–7, and the cap and limit in §§8–9. Only the positive
implication needs §11.1. For the gradient implication read §§12–13, check the
potential and both traces in §15, the third derivative in §16, then the order of
commutation and limits in §§17–18. The lifespan propositions are independent
tests of a flow promising smooth persistence on a common interval.

The introduction should say what is bounded before claiming nonexistence.
Show the two diagonal examples with the statements. Prove the tangent
estimate, logarithmic moment bounds, cap energy inequality and plateau
convergence once. Keep the two equations, choice of state, extension costs,
top commutators and collapse derivatives visible separately. A compact
calculation with both volume factors is more informative than a diagram
of an unshifted cone. The original ending repeats the opening and the
discussion of the graph metric.

**Recommendation for Part III.** Keep the minimal graph, affine example
and a short account of the positive thresholds in the main text. They
explain why the second criterion has a different logical strength. Move
the longer calculations to appendices if retaining them in one paper.
The wedge identity and multiplier test depend on the cubic, the rank-one
ODE leads to the invariant Lagrangians, and the graph connection and
determinant feed the variational, Chaplygin and curvature sections. No
arrow returns from these results to either obstruction or to the converse.
A separate paper would benefit from an independent classification or a
new analytic estimate. The conditional trace product alone is too little.
Retain the results in this revision and make the optional route explicit.

## Mathematical findings

The [blind derivation](../reviews/c2-cap-v1/report.md) preceded this
self-check. The [six-page review](../docs/endpoint-review.pdf) is an
independent object of evaluation. Neither supplies a formal pass.
Line numbers below refer to the archived combined TeX under
`archive/original/papers/combined/`. Labels identify the live arguments.

### Classical agreement, EO05 and DD06

**Proof gap in the October text.** In covariant.tex 927–929 the last
step before `c:eq:smoothcollapse` uses the proof of the smooth Lemma 8.2
with zero initial difference. Even zero initial energy does not justify
differentiating a \(C^2\) solution five times. This is the strongest
objection on p. 3 of the report. It concerns Proposition 10.1. The
selection rules already require smooth approximants. The quantifier
at derivative.tex 800–804 was explicitly over smooth solutions.

**Proposed repair.** Take classical to mean \(C^2\) up to the initial
slice. I make no claim for second derivatives allowed to blow up there.
The blind proof uses a densitized principal matrix. In the paper one
can equivalently exchange \(U,V\) in A03 and reverse the difference.
For \(w=U-V\), expansion of \(\Box_{g(V)}w\) gives
\[
 (q(V)-q(U)):D^2U-C(U)dU\,dU+C(V)dV\,dU.
\]
Splitting the last two terms gives (10.4). On a fixed closed cap the
convex hull of the ranges stays compact in the open interval. Bounded
\(D^2U,dU\) make this a source bounded by \(C(|w|+|dw|)\). In the
reduced case use \((q(dV)-q(dU)):D^2U\) and the first-order connection
of \(h(dV)\) on \(w\). The gradient ball is convex. Neither estimate
differentiates the source. Applying (8.7) with zero base data suffices.
The report's continuity argument using the competitor metric would
also work. At the base its cone agrees, compactness gives a short
strict margin, and zero energy restores the full margin through the
first possible endpoint. Using the reference metric avoids this step.

To check applicability take \(\delta\) fixed with \(k_\delta^{-1}<T_0\).
The smoothed maximum leaves the slope exactly constant on
\([0,\delta/2]\), and \(J\ge1-k_\delta t=:j>0\) before collapse.
At \(y_0=\delta/4\) the squared radial margin is
\(jy_0[2R(1-t)-jy_0]>0\). The cap can shrink separately for each
such \(t\). Its entire base lies strictly inside the extended ball,
where both traces match. The derivatives forced to diverge are
\(\partial_e\Phi_\delta\) and \(\partial_e^2\Phi_\delta\), respectively,
each of magnitude \(k_\delta/(|v'|j)\) with the appropriate speed.
The limiting spacetime point is finite. Only a full-space continuation
past it would require bounded derivatives near it.

The plateau converges strongly. The two squared derivative costs in
\(L^2(y\,dy)\) near zero are \(O(L_\delta^{2\alpha-2})\) for the
smoothed slope and \(O(L_\delta^{2\alpha-1})\) for the original one.
Convergence in \(L^4(y\,dy)\) controls their squares. The primitive
difference is constant, generally nonzero, past \(2\delta\), uniformly
\(O(\delta L_\delta^\alpha)\). The October clarification at lines
951–955 was sound. I incorporated it into the proof. These are designed
sequences. The result says nothing about the lifespans of the exact
mollifications of a single datum.

### Smooth local comparison, A03, EO08, EO01 and DD03

This is the main shared analytic risk. I reconstructed the sign and
derivative counts under the stated smoothness and common-time assumptions.

* For a target with margin \(\gamma\), the closed cap has spatial
  clearance \(\gamma-r_*-\eta(t_*-s)\). The base avoids the tip.
  On the side the *outward* differential is
  \((R+\eta-b\cdot n,n)\). On a future causal vector of unit time
  component its value is at least \(\eta\). Perturbing the field or
  the gradient on the cap costs at most a fixed Lipschitz constant
  times the perturbation. For the minimum normal speed one must
  test the support function at \(-n\).
* With the mass included, \(-Q^a{}_bN^b\) has orthonormal spatial
  component \(-(Nw)\nabla_{\rm sp}w\). Contraction with the conormal
  gives the negative cross term \(-\sigma uv\) in (17.10).
  The top density is \(\sqrt{\det\gamma_H}Q(N,N)\), the bottom its
  negative. Dropping the outgoing term gives (8.7). Only \(C^1\)
  metric bounds on the cap enter. No sign of \(H_{00}\) is used.
* For smooth comparison use the principal matrix of the approximant.
  Adding its connection term to the scalar difference cancels the
  quadratic difference and leaves exactly one mixed term. On each
  moving ball the energy controls \(w\) in \(H^{m+1}\) and \(w_t\)
  in \(H^m\). Solve first for \(w_{tt}\) in \(H^{m-1}\). For \(m\ge5\)
  this also controls low second derivatives in \(L^\infty\). In (17.7)
  an extreme term is \(D_x^m q(dU_j)D^2w\). The first factor is
  bounded in \(L^2\), the second is small in \(L^\infty\). The other
  extreme uses \(D_x q\) in \(L^\infty\) and \(D^2w\) in \(H^{m-1}\).
  Commuting the gradient-dependent connection would ask for
  \(D_x^m D^2U_j\), which the energy does not supply. Conversion in
  (17.8) comes **after** commutation. In (8.10) the corresponding
  coefficient is \(C(U_j)dU_j\) and is controlled in \(H^m\).
* Each fixed cap has a positive lower radius. Smooth initial convergence
  on its closed base starts a small energy bootstrap. Gronwall improves
  the threshold for large \(j\), without information beyond the cap.
  Each additional time derivative follows by differentiating the solved
  equation using the already controlled lower time orders. The finite
  cover in covariant.tex 750–752 and derivative.tex 663–664 needed
  neighborhoods. Move each top slightly later along the center line.
  At the final slab slice use a relative neighborhood. Constants and
  the required index \(j\) can depend on the compact target and order.

At the endpoint the reversed scalar argument would need a new bound
for \(w D^2U\). Estimating the deformation of the rough metric instead
gives a power \(3/4\) of the squared energy in (11.2). Neither argument
establishes weak–strong uniqueness at this regularity. This is a limit
on the conclusion, with no disproof of such uniqueness.

### Construction and concentration, M09, M01, DD01, DD02, EO02 and EO03

For scalar transport the coefficient of \(\psi_s^2\) is
\(P_vv'+P_z+(\log\omega)'P\), zero by differentiating the root.
Dropping the connection loses \(P_z\). Testing \(q'\) on both sheets
in a basis diagonalizing the form kills its mixed part and makes the
spatial block scalar. The scalar factor varies smoothly by taking a
trace, so integrating the matrix ODE gives conformality on the interval.

For gradient dependence normalize the spatial part of a null covector,
reversing its sign for the lower root. Along \(p'=\xi\) one gets
\(V'=\mathcal N/(2B)\), since \(P_v=-2B\). The assertion of equality
with the cubic at derivative.tex 94–95 omitted this factor. Formula
(13.5) was already correct. The symmetric derivative
\(\partial_\beta p_\alpha=\xi_\alpha\xi_\beta a_s\) gives local
compatibility. In (15.4) the derivative of the braces with respect
to \(f\) is \(V'(f)(c_*+f)\). Consequently \(\Phi_y=(c_*+f)J\) at
fixed time and transverse coordinate for the longitudinal part, and
the convective terms cancel in \(\Phi_t\). This gives both traces (15.6)
and the third longitudinal derivative \(f''\) of the initial potential.

Choose compact coefficient bounds and a direction first. Shorten
the slower one-sided window until \(d\le m/(1+M^2)\). Squared motion
of the support point then costs at most \(M^2d/m\) times the speed
deficit. The ellipsoid itself costs \(2\|A\|^2/|A^Te|\), uniformly
bounded. Thus one tangent radius works, including for negative support
speeds. Translate one extension operator with that radius. The worst
initial integral is \(\int^\infty L^{2\alpha-2}dL\), finite exactly
for \(\alpha<1/2\). The inverse profile costs \(\lambda/m\) and
\(V_2\lambda^2/m^3\). The velocity derivative also costs
\(\lambda^2/m\), absorbed for bounded \(m\). Extend the scalar potential
itself. The cutoff of its affine part costs \(C|p_*|\), including the
term with the derivative on the cutoff. This requires the small-state
restriction. Sobolev embedding supplies the global range margin.
The single extension operator at orders 1, 2, 3 and every smooth order
is the external input L03 and EO06, checked at the locations below.

For each datum fix the amplitude before time tends to zero. The average
\(h_0(y)/y\) strictly exceeds \(b_0(y)\), so the return label \(r\) lies
past the fold and \(J>0\) on \([r,\infty)\). Write \(y=r e^u\) for
\(\log 2\le u\le\log 3\). The first two moments of the exponential
kernel give \(\ell J\to\alpha(1+u)\) and
\(\ell(X-v_at)/y\to\alpha u\), uniformly. In either construction
differentiating \(f'/J\) once in the physical coordinate yields
\[
 -\frac{\lambda b_0'}{v'J^3}
 -\frac{v''\lambda^2 b_0^2}{(v')^3J^2}.
\]
The leading lower bound uses an **upper** bound for \(|v'|\).
The absolute remainder relative to it costs
\(O((V_2/m^2)\lambda y\ell^\alpha)\), tending to zero for fixed
parameters. This confirms the report's correction to the old §1.3.
The disk area contributes \(2\pi R\alpha u\,y/\ell\) to leading
order and \(ds=J y\,du\). The normalized squared derivative integral
has density \(2\pi R u/[\alpha^2 v'(a)^2(1+u)^5]\), with \(V'(0)\)
in Part II, confirming (16.8). No lower bound survives replacing the
tangent ball by an arbitrary faster cone without a new inclusion proof.

### Limit and converse, M11, M12, EO04, DD04, EO07 and IC01–IC03

The report is right about covariant.tex 769, derivative.tex 43 and
677–679. The limit is in distributions on the **open** positive slab.
For the fixed data choose one shorter slab and its sequence. On a
fixed closed base, eventually convolution samples only smooth data.
Comparison identifies the distribution on the open intersection, without
a nonlinear limit equation. A countable interior box cover and Fubini
give a common full-measure time set for the spatial derivatives. On
each such slice the lower bound applies to the global norm. A sequence
of isolated large values would not contradict an essential bound.
For small data, \(\lambda_n\le\min(md/(2\|h_0\|_\infty),m/n,m^{3/2}/n)\)
with the corresponding \(m_n,d_n\) makes the two costs at most \(1/n\)
and \(1/n^2\) up to fixed constants. Discard any initial terms without
the range margin. Fix **one** remaining datum before taking either
limit. No uniform threshold in time as the defect vanishes is needed.

**New Corollary 18.2.** The report's first suggestion survives. The
lower bound is \(c\lambda^{-1/\alpha}t^{-1-1/\alpha}\) for a fixed
datum, nonintegrable throughout a punctured interval. Fubini works
under \(L^1_tH^k\). Without any limit, use half-radius disks in the
interior of the band over \([a,b]\), \(a>0\). They retain one quarter
of the squared norm and form a compact set. Smooth convergence there
controls the integral in a fixed ball containing the comparison slices.
Take the lower limit in the sequence **before** \(a\downarrow0\).
This is conditional on existence on a common slab. It gives neither
a mollified lifespan bound nor an infinite norm at fixed positive time.

**Conformal case.** The weak flux in four dimensions is the constant
densitized inverse applied to \(d\mathcal H(u)\), with
\(\mathcal H'=\vartheta\). The spacetime chain rule and
\(H^2 H^1\subset H^1\) give the time trace in both directions, splitting
off constant coefficient tails. The spatial Schur complement is positive
even for spacelike coordinate time vector. Spatial Fourier truncation
justifies the shifted energy for any competitor in the endpoint class.
Strong continuity at one datum gives an inverse-chart margin. For the
actual approximation use \(\mathcal H(F_\epsilon)\) and
\(\vartheta(F_\epsilon)G_\epsilon\), so inversion recovers both original
traces. A uniform small ball follows from the linear estimate at time
one and embedding, independently of support. Uniqueness within the
chart requires no PA. The compact-support qualifier missing in the
first assertion at covariant.tex 106 matches Definition 2.1. For an
interval containing zero there is no claim of solvability outside its
chart, or of necessity for an individual datum.

### Structural checks, NF01–NF11, NF13, CP01, CP02, CP04 and DD05

* Division by the Lorentz quadratic leaves a remainder linear in the
  time covector. Both sheets kill it. Tracing the symmetric coefficient
  gives \((4+2)/3=2\) times the quotient vector. Along a state line,
  \(Q'=\Lambda Q\) propagates nullity. The wedge symbol is constant
  along every such line. The affine cubic cancels identically, yet
  rows 2 and 3 force a Hessian multiplier to be constant, then
  \(2a=-a\). At zero, \(k=(-1,0,1,0)\) gives \(G_{LL}=(0,-2,0,0)\).
  Thus orthogonality does not force alignment.
* The report correctly isolates two scope errors. In null-families.tex
  68–70 a positive multiplier preserves on-cone vanishing, but the
  quotient for \(\lambda q\) gains \(D_\xi\log\lambda\). Already
  \(q=m^{-1},\lambda=e^{p_0}\) tests the ambiguity. At
  variational-families.tex 97–110 the wedge expansion is an identity,
  yet the admissibility of its constant term needs checking. For
  \(Q=2p_0+|p_{\rm sp}|^2\), the Hessian of \(\sqrt Q\) at \((1,0)\)
  is \(2^{-3/2}\operatorname{diag}(-1,2,2,2)\), while the polynomial at
  zero is just \(-\xi_0^2\). Expand about an admissible state instead.
* The invariant ratio solves \(f'=f^2\), because at every nonzero
  state some null covector has \(p^\sharp\cdot\xi\ne0\). Substitution
  of \(2\ell''/\ell'\) gives \(\ell'\ell'''=3(\ell'')^2\).
  The square-root Hessian quotient is \(-3D_\xi Q/(2Q)\).
  For graphs the determinant ratio is \(\tau^2+\delta P\), and
  \(c\mathcal Q_h=\delta\). Twice differentiating the square root
  divided by \(\delta\), or \(P/(2\tau)\) at \(\delta=0,\tau>0\),
  gives \(\mathcal Q_h^{-1/2}q_h\). The Chaplygin flux gives
  \(n^{-1}\nabla\Pi=n^{-3}\nabla n\). The divergence linearization
  uses \(\widehat h=|\det G|^{-1/2}\mathcal Q_h^{-1}h\).
* In the graph metric \(h\), \(\Gamma=ZS\) and
  \(\partial Z=-Z\otimes(ZS)+c q_h S\). The third jets cancel
  off shell. With the paper's curvature sign, only on shell can
  one drop the trace term to obtain \(\operatorname{Scal}_h=-c S_{ab}S^{ab}\).
  For the report's conjugation set \(A=\frac12\log\mathcal Q_h\).
  In \(\Box_h A\), differentiating \(Z\) contributes
  \(-|dA|_{q_h}^2+cS_{ab}S^{ab}\) and differentiating the equation
  contributes \(2|dA|_{q_h}^2\). Here the squares are signed contractions.
  Expanding \(e^A(\Box_h-\operatorname{Scal}_h)e^{-A}\) leaves the
  first-order term \(-2q_h(dA,dv)\), as in (19.38). This is the
  smooth graph representative. A low-regularity estimate for that
  change of unknown remains open.
* On a spatial slice \(H^{7/4}\) coefficients multiply \(H^{3/4}\),
  including in the solved equation for \(\phi_{tt}\). Two \(L^4\)
  factors give \(L^2\) curvature. On a null hypersurface this calculation
  **consumes** extra trace norms, a measure and frame, and, for the
  Sobolev version, an auxiliary embedding. The compact range bounds
  the lapse and its reciprocal. The second fundamental form has zero
  metric trace. Its component averages need not vanish.

### Contribution, L01–L04, EO06, CP03 and NF12

See the [edition and location table](../references/READING_MAP.md#27-december-2026--targeted-author-verification).
Lindblad already has both model thresholds, proper solutions, compact
data and smooth comparison. With his sign reversed, the gradient
model has symbol \(m^{-1}+(d\cdot p)d\otimes d\), cubic
\((d\cdot\xi)^3\), equal to 8 at the displayed reference direction.
His scalar model lacks the connection term used in (3.4). His
infinite positive-time norm conclusion is stronger in time than our
band estimate. Neither PA definition should be attributed verbatim to
his Definition 1.1.

Granowski's 2018 dissertation is closer than the October introduction
suggests. It states a covariant planar obstruction, smooth breakdown
under perturbations and a gradient corollary. The latter is sketched
through a differentiated system at a normalized reference state.
One inference I could not justify is (0.3.0.26) to (0.3.0.27) on
p. 23. Integrating a uniform speed error gives an additive error
\(O(\varepsilon t)\). For the diagonal speed \(1+z\) with
\(z=-\lambda h_0(y)\), \(X-t=y-\lambda t h_0(y)\) and the unit ball
encloses the velocities. At \(y=2r(t)\) inside the comparison ball,
\((X-t)/y\sim\alpha\log 2/\ell\to0\). Changing the fixed logarithmic
scale leaves this leading ratio unchanged. This tests the displayed
reasoning alone. It does not settle the thesis's theorems or the
behavior on a larger development.

The most defensible emphasis is the actual-state coefficient tests,
fixed-support localization even for flat defects, compatible potential,
specified selection of limits, and the scalar if-and-only-if result.
Novelty of those statements as a group is still unverified. Neither
the six-page review nor this source sample establishes priority.

### Assessment of the six-page report

I would adopt the objection to EO05, both off-cone and chart
qualifications, the time and cover clarifications and the two optional
calculations in the restricted forms above. The report's favorable
assessment of the main mechanism is consistent with this reconstruction.
I also checked the review's edition note against
[Lu–Yao v2](https://arxiv.org/pdf/2211.15567v2). Theorem 26(ii)
is on p. 16 there and the construction is (39) on p. 17. The paper
uses v1 throughout, with the earlier numbering in the source table.
The key remaining checks are the moving-cap estimates and the new
implications under their exact quantifiers. The literature comparison
needs scrutiny beyond the report. A targeted technical reading is
appropriate. General circulation as an established result is premature.

### Scope of verification

I read the whole combined text and all six pages of the report. The
live TeX, bibliography and records are listed in [decisions](decisions.md).
No external review or independent pass is recorded. The repair should
be tested against the [specific objection](../reviews/05-classical-v2/question.md)
and the smooth estimates against the [revised comparison packet](../reviews/01-comparison-v2/question.md).

The project checks retained 99 and 81 archived units, ran the algebra
and concentration diagnostics, and passed 24 workflow tests. They
do not certify analytic estimates. For (19.38) I also tested rational
jets with \(G\) having time-space block \(\left(\begin{smallmatrix}5&3\\3&1\end{smallmatrix}\right)\)
and other diagonal entries \(2,3\), \(a=(2,-1,1,3)/7\),
\(p=(1,3,2,-1)/31\), \(\delta=-1,0,1\).
Set \(S_{ij}=((i+1)(j+1)+2\delta_{ij})/11\) except for \(S_{00}\),
solved by the equation. Use \((i+1)(j+1)(l+1)/23\) for the third jet
when at most one index is zero. My first script omitted the free mixed
entries and stopped on a missing key. With these entries supplied,
solve the differentiated equation for \(T_{00i}\), spatial indices
first. Direct Christoffel differentiation gave scalar curvatures
approximately \(2.24153,0,-2.23792\). The zeroth-order residual and
first-order residual tested at \(dv=(3,1,-3,2)/5\) vanished exactly
in all three cases. These are finite checks on smooth jets only.

### Local handoff · 27 December 2026

The anonymous [43-page PDF](../build/endpoint-obstructions.pdf) and
[questions](../SPECIALIST.md) match both entries in the
[local ZIP](../build/specialist-review.zip). I inspected the rendered
pages, contents, table, bibliography, final TeX and Biber logs and
page destinations. The part bookmarks resolve to pp. 5, 21 and 31.
The only TeX warning was the expected disabled shell escape notice.
The review audit reports partial or unmapped dependencies for all 43
entries. No results have been sent.

* PDF SHA-256 `2ce0c05f4b22407d1ae2b6ca0423523c1d5e56f202171fbef534b40f02b1281a`
* ZIP SHA-256 `22338657e909212a047e237065b5f0cff5f6d524dd2ff84a681af8afa0beb8e2`
