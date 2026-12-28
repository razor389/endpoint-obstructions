# Paper III — reconstruction and author self-check

Working record, 28 December 2026. Inputs are [04](04-gradient-sufficiency.md),
[05, Sections 1–7](05-directional-estimates.md), the [positive source
leads](sources.md#comparison-for-the-positive-gradient-question) and
the conventions and necessity statements in [II](../paper-II.tex).
All calculations here fix the state order \(s=7/4\),
\(\sigma=s-1=3/4\). I am treating (35) and (39) of 04 as separate
claims, including all differentiations for smooth compatible states.

## Reconstruction before drafting

### Cancellations and sign tests

* Divide by \(-q^{00}\). Then \(p_t=F^j\partial_jp\) on the curl
  constraint has top row \((2q^{0j},q^{j1},q^{j2})\). The two-dimensional
  mode vector has reality matrix \(\operatorname{diag}(1,-1)\).
  The projected spatial covector uses \(n\), not \(\mathrm i n\).
  With plane \(e^{\mathrm i x\xi}\), the roots of the generator divided
  by \(\mathrm i\) are \(b\xi\pm\sqrt{H[\xi,\xi]}\). Propagation in
  physical space has the opposite sign. For a wave of direction
  \(n\) and branch \(i\), \(dA[k_i]e_i=0\) because the first component
  is \(|\xi|dq[k_i](k_i,k_i)\), and the second row is constant.
  In particular \(de_i[k_i]=0\). This step requires normalizing
  *before* using the first-order symbol.
* With \(q=m+e\otimes Jp+Jp\otimes e\), \(e=(0,1,0)\),
  \(Jp=(0,-p_2,p_1)\), the contraction of \(k_\theta\) against
  two copies of \(k_0\) at zero is \(-2\sin\theta\), on the plus
  branch with \(n_\theta=(\cos\theta,\sin\theta)\). The cubic on
  the diagonal vanishes for every covector, even off the cone.
  The nonparallel transport denominator is \(1-\cos\theta\) at
  unit frequency. A uniform bound on the quotient without angular
  cutoff fails. There is no nonzero multiplier making the matrix
  a state Hessian even locally at zero. Symmetry with indices
  \(0,0,j\) forces zero spatial derivative of the multiplier at
  zero and then \(1,1,2\) would require \(-2=1\). A time-preserving
  shear gives examples with a zero speed and also two speeds with
  the same sign in some direction. Testing any estimate that divides
  by a single speed would fail on these examples.
* For a left generator and a Weyl energy, at spatial coefficient
  frequencies \(r,u\), midpoint \(\xi\), the product before taking
  the adjoint is \(S_r(\xi+u/2)\mathrm i A_u(\xi-(r+u)/2)\).
  Thus the first real terms are
  \((S_\xi A_x-S_x A_\xi-S A_{x\xi})/2\), followed by the transpose,
  the two lower-order products and \(S_t\). A sign check in the
  scalar transport \(c(x)\partial_x\) at constant unit energy
  gives \(-c_x\). In the frame diagonal the entire coefficient
  multiplying a plane derivative \((n_h k_i)_h\) is zero for
  **any** frozen jet of the weights. Homogeneity kills the
  \(A_{x\xi}\) contribution after summing over \(h\). The remaining
  frame derivatives on \(e_i\) vanish by the preceding eigenvector
  identity. The differentiated weight moves by \(\partial_t-v_i\nabla\).

### Choices for (35)

Use \(a=9/50\), \(b_*=18/25\), \(L\simeq N^{b_*}\). This changes
the angular window slightly from 04. The original \(17/100\)
also works. The following bounds are from the operator calculation,
with positive spatial Fourier majorants, uniform on the indicated
parameter sets.

1. Adding a correction at \(D\le L\) using *the entire* \(P_{\le L}p\)
   would introduce \(L^{1/4}\) from a coefficient time derivative
   even for fixed \(D\). Using \(P_{\le D}p\) and the even smoothed
   previous weight jet instead gives global exponent
   \(k-3/4+(j+1)a\) for \(k\) space or time derivatives and \(j\)
   derivatives in normalized frequency. In a radius \(cD^{-a}\)
   window the exponent is \(k-3/4+(j+1/2)a\) by restricting the
   explicit plane frequency to an enlarged sector. Three globally
   bounded zero-order frequency derivatives follow from
   \(-3/4+4a=-.03\). Even smoothing of the jet therefore costs
   \(D^{-2a}\). After multiplication by \(D^{1/4}\) it is summable.
   Discarding the future weight increments costs \(D^{-1/2+2a}\)
   after that multiplication.
2. The frozen row gives phase \(\mathrm i(\omega_j-v_i\cdot\eta)\).
   The signed near part costs \(D^{1/4-3a/2}=D^{-.02}\).
   In the left placement commutator one frequency derivative costs
   \(D^{-1+2a}\), the generator contributes \(D\), its normalized
   first moment \(D^{1/4}\) and the explicit input \(D^{-3/4}\).
   The full product decays like \(D^{-.14}\), without restricting
   the shift size. A derivative on the previous jet costs
   \(D^{1/4+2a}\) and needs only the window estimate on the explicit
   input, giving \(D^{-1/2+5a/2}=D^{-.05}\).
3. The global bound on the second spacetime derivative of \(S\)
   would give \(N^{-1}L^{5/4+a}\), growing as \(N^{.0296}\).
   The local bound gives \(N^{-1}L^{5/4+a/2}=O(N^{-.0352})\).
   It applies on each row and column separately when the **sum
   of the lengths** of the coefficient shifts is \(O(NL^{-a})\).
   Away from this set each extra moment gains \(L^{1+a}/N\),
   before the fixed polynomial losses. In particular the opposite
   large shifts cannot be discarded just by looking at their sum.
   One off-diagonal Hermitian correction using the branch gap
   suffices. Only two time derivatives of spatial cutoffs enter.
4. In the trilinear terms the exchange on a small background uses
   the real physical low state before projecting onto eigenvectors.
   The weighted high difference comes with one \(1/N\) on each
   segment derivative and two on differentiating that difference.
   The missing frequency in the triangle is \(r=\xi-\eta-\zeta\).
   Only the **symbol** test argument is replaced by \(\eta+\zeta\).
   Inserting this equality in the data or the plane would lose
   coefficient frequencies. The first closure costs the first
   moment of a frequency derivative. The second closure, after
   commuting the three generators, uses the moment of the entire
   product including the normalized difference of two \(A\)'s.
5. I will use the stronger high-to-low argument of (42) in **both**
   estimates. Opposite signs on two large inputs force their signed
   directions to agree to \(O((N/\lambda)\vartheta)\) by transverse
   projection of the closed sum. Their contraction costs
   \(N\vartheta\) instead of \(\lambda\vartheta\). This is valid at
   every intermediate argument where the differentiated multiplier
   is supported. Equal large signs give a denominator of order
   \(\lambda\). After summation a single large ratio can be spent
   in either proof. No separate time estimate from the later
   investigations is needed.
6. For the quotient insert the three left generators first on
   enlarged bands. The angular Cauchy bound uses only the \(L^2\)
   norms of the three arguments and \(\mu\theta^{1/2}\) from
   projected area. It remains valid with an input residual and
   with a shifted small test argument. The residual costs at most
   \(\lambda L^{-3/4}\) times the reference band size. After the
   large ratio sum the critical error is
   \(N L^{-3/2+a/2}=O(N^{-.0152})\). Dropping the angular half
   power would leave \(N L^{-3/2+a}=N^{.0496}\).
   The unshifted quotient derivative has a global bound with
   \(\mu^{2a}\), so the commutator itself needs no angular gain.
   Cutoffs must be differentiated too. The correction is a small
   perturbation in the weighted sum, without a positivity assertion
   on each annulus.

### Separate reconstruction of (39)

For an unconstrained variation of the three-component system there
would be another mode. I use only curl-free variations and the
two-mode equation, with the quadratic symbols built entirely from
the background. The high nonlinear source contains both placements
of the variation. Substituting \(m=1\) in the weighted background
argument fails at the sum of \(K f_K/m_K\).

* On an output \(J\gtrsim L\), the \(K\gg J\) coefficient for
  \(B h^k\partial z_K\) costs \(K^{-s}L^{-(k-1)\sigma}\) in
  \(L^2\), by selecting a largest factor. Projection from \(L^1\)
  to \(L^2\) costs \(J\), and \(K\) from \(\partial z_K\) leaves
  summable \(K^{-\sigma}\). For \(B h^{k-1}z\partial p_K\) the
  background derivative itself gives \(K^{-\sigma}\). In the two
  discarded placements with \(z_{\le L}\) use only its Fourier
  \(L^1\) estimates \(L\|z\|_2,L^2\|z\|_2\) for zero and one
  derivative. They give \(L N^{-\sigma}\) and \(L^2 N^{-s}\)
  relative to \(\|z\|_2\). The first decays as \(N^{-.03}\).
  The quadratic Taylor residual \(NL^{-2\sigma}\) decays as
  \(N^{-.08}\). Thus the single cutoff in 04 suffices.
* A small variation cannot be exchanged with the test. Include the
  full loss \(N/\mu\) on its undifferenced numerator, quotient and
  derivative. The block supplies \(\mu N^{-s}\|z\|_2^2\), so the
  product of the two scale factors is \(N^{-\sigma}\le\mu^{-\sigma}\).
  For a small test the block supplies \(N\lambda^{-s}\|z\|_2^2\).
  Spending two large ratios would lose summability. The use of (42)
  reduces this to one, leaving ratio power \(-3/4\). Errors estimated
  against a global variation norm decay by a strict dyadic power.
  The bounded quadratic operators use actual localized squares.
  These two summations cannot be interchanged.

### Consequences to prove separately

The small-data construction can use the variation estimate directly
for Cauchy convergence in \(L^2\). A weight with arbitrarily slow
growth built for each precompact set of initial states gives the
strong tails. The potential still requires time integration in
\(L^2\). For large data I will replace the zero exterior in 04
by **one small exterior flow**, using a fixed smooth cutoff on
the initial traces far out. This also covers converging data with
no common support. For the localized comparison of a smoothed
arbitrary solution the exterior path need not solve the equation.
The cutoff of a variation must preserve curl and subtract the
potential mean for an \(L^2\) estimate. Smooth finite propagation
can then be applied before the uniform estimate on the variation.
This leaves a separate restart argument at a last time of agreement.


## Source check for this draft

This is a targeted comparison of hypotheses and several proof
passages. I have not verified every argument in the cited works.
The calculations use no result of Paper II beyond the separately
identified necessity statement in the characterization.

* [Smith–Tataru, Annals 162 (2005)](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n1-p05.pdf),
  pp. 291–293, (1.1)–(1.2), Definition 1.1 (WP1)–(WP4), Theorem 1.2.
  Coefficients depend on the unknown, with a quadratic derivative
  source, normalized time coefficient and bounded smooth coefficients
  and derivatives as on p. 291. The strict two-dimensional state
  order is above 7/4, with an additional spacetime derivative
  condition in uniqueness. The gradient interpretation is expressly
  given by the next paper, Theorem 1.1 and footnote 1.
* [Ai–Ifrim–Tataru, published PDF](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf),
  Inventiones 235, 745–891, online 7 December 2023, issue 2024.
  See pp. 750–752, (1.16)–(1.20), Definition 1.2 and Theorem 1.3
  with its continuation. The gradient version of the generic
  threshold is strictly above 11/4 and the graph theorem is
  strictly above 19/8 in two spatial dimensions. Uniqueness there
  is as smooth limits, with a weaker Lipschitz estimate at order
  5/8 for the two-dimensional potential. The theorem does not
  prescribe a kernel. See [preprint v2](https://arxiv.org/abs/2110.15296v2)
  as in the earlier source note. In the journal text pp. 764–767
  I checked the graph reduction and the metric derivative in
  Section 3.5. On pp. 813–814 Lemma 7.4 uses the special
  derivative of the metric in the deformation tensor, through
  (7.29). That computation does not follow here from the contraction
  of a symmetrized cubic on its null cone. The skew example
  distinguishes the assumptions.
* [Tataru, ICM survey, v1](https://arxiv.org/pdf/math/0304397#page=10),
  Definition 11 and Conjecture 12, printed p. 10 of the preprint.
  I use the definition and distinguish the question about an
  improvement below the generic threshold from an endpoint theorem.
* [Ferapontov–Moss v1](https://arxiv.org/pdf/1204.2777#page=3),
  pp. 2–3, equation (3), Section 2.3 Theorem 1 and its traveling-wave
  reduction on pp. 7–8, Section 3 for the quadratic complex
  classification. The open-cone cubic factorization is proved
  directly in Paper III. The classification is background only.
  The journal is Communications in Analysis and Geometry 23
  (2015), 91–127. I could verify the record but not reliably open
  the [full journal text](https://doi.org/10.4310/CAG.2015.v23.n1.a3)
  to compare its numbering. No classification theorem is used.
* [Moschidis–Rodnianski v1](https://arxiv.org/pdf/2504.01244#page=5),
  pp. 1–5, Theorem 1.1 and the geometric uniqueness formulation
  in Theorem 3.3, p. 18. The small data near flat toroidal data
  have three spatial variables and the order is strictly above
  \(5/2+1/6\). The immersion, gauge and Gauss equation are part
  of the result. The theorem has no direct general-symbol
  implication here.
* [Hunter–Ifrim–Tataru–Wong v1](https://arxiv.org/pdf/1301.1947#page=3),
  pp. 2–3 (4)–(5), for normal forms used at the energy level in
  a different equation. [Ifrim–Tataru v2](https://arxiv.org/pdf/2008.05684#page=17),
  Sections 5–6, in particular p. 19, for frequency envelopes
  and the continuity argument. These are methodological
  comparisons only. Standard smooth symmetric hyperbolic Cauchy
  theory is used at classical regularity, with the specific
  symmetrizer and continuation estimate supplied in the paper.

The arXiv version records consulted include the indicated v2
for the minimal graph work and v1 for the 2025 geometric paper.
I checked additional searches for nonlinear nullity, linear
degeneracy, low-regularity local theory, modified energies and
follow-up work. None of the results checked gave this general
statement with this solution convention. This is not a priority
claim.


### Additional source checks

* [Ettinger's dissertation](https://escholarship.org/content/qt8ft305r7/qt8ft305r7.pdf#page=45),
  Berkeley 2013, printed pp. 38–39, (3.1.1)–(3.1.4) and Theorem 3.1.1.
  In two spatial dimensions the data order is \(5/2,3/2\).
  The theorem bounds the homogeneous norms and the initial spatial
  slope, assumes a margin below one in the squared timelike
  constraint, and states uniqueness with the solution written in
  \(C([0,T),H^{5/2})\). This is a graph equation. I did not
  identify that printed solution notation with the full convention
  in Paper III.
* For [Ai–Ifrim–Tataru](https://link.springer.com/content/pdf/10.1007/s00222-023-01231-3.pdf)
  see also pp. 747–748, (1.4)–(1.9), the continuation of the
  theorem on p. 752, Section 11.2 for the smooth low-pass family,
  and (11.43) for the limit. I checked again the replacement
  \(1/2\mapsto5/8\) for differences in dimension two. I used
  [Smith–Tataru](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n1-p05.pdf)
  (WP1) for the additional uniqueness requirement. In the
  [Ferapontov–Moss preprint](https://arxiv.org/pdf/1204.2777)
  Theorem 2 is the list of projective normal forms.
* The [Berkeley manuscript of Hunter et al.](https://escholarship.org/content/qt2j0380hk/qt2j0380hk.pdf)
  also has the step (4) to (5). For the methodological citations
  I used the indicated preprint numbering. The available version
  histories for the two methodological preprints and for
  Moschidis–Rodnianski were checked again. I could not verify
  all final publisher PDFs against those versions, including
  the AMS editions and the Ferapontov–Moss journal text.
  The [Kato article](https://doi.org/10.1007/BF00280740)
  is a background reference only. I did not have a readable
  publisher text of it. Section 8 now gives the needed smooth
  theory directly. No unavailable edition is needed to finish
  a proof here.

## Author self-check of the drafted paper

This is an author check, not an independent verification. References
below are to [Paper III](../paper-III.tex). I compared the two
smooth estimates against their differentiated forms and then
worked forward to the separate conclusions. The strongest claims
in the draft remain proposed results for specialist scrutiny.

### Tests for extra structure

1. For (1.6), at zero on the positive branch, let \(y=(1,0)\)
   and \(u=(\cos\theta,\sin\theta)\). The test jet with only
   \(\nabla_y d_+=(1,0)\) nonzero makes the term from frequency
   differentiation in (4.3) exactly
   \(-\cos\theta\sin\theta\). Thus a bound uniform as
   \(\theta\to0\) on the quotient in (4.5) without its cutoff
   would be false for the very coefficients being transported.
   The proof uses a first angular zero and includes the cost of
   differentiating the inverse angle.
2. As a separate nonlinear example with varying time coefficient
   use \(q=m+(Jp)\otimes(Jp)\), \(Jp=(p_1,-p_0,0)\).
   On a small state ball the signature and slicing persist by
   continuity. For every covector \(v\) the cubic is
   \(2(Jp\cdot v)(Jv\cdot v)=0\). At \(p_*=(0,r,0)\),
   \(0<r\ll1\), the positive covectors are
   \(k_\theta=(c,\sin\theta,\cos\theta)\),
   \(c=(1-r^2)^{-1/2}\). Before normalization,
   \(dq[k_\theta](k_0,k_0)=2rc^2\sin\theta\). Normalization
   multiplies this by \(c^2\) on the cone. A nonvanishing
   Hessian multiplier \(a\) would satisfy \(a_1=0\) by
   derivative symmetry in slots \(2,2,1\) and \(2ra=-ra\)
   in \(0,0,1\). Thus this example also fails the variational
   test. A shear changes the two roots by a common linear
   form in the spatial covector, leaving both phase differences
   unchanged. These checks test the hypotheses, not the estimates.

### Check of Proposition 3.1

* **Inputs and losses.** In (3.12) I get \(D^{-1/2}\) by
  multiplying a coefficient tail \(D^{-3/4}\) by a differentiated
  input cost \(D^{1/4}\), and by summing \(K^{-1/2}\) beyond
  \(D\) in the cancellation to low output. In (3.14) the
  projected product bound with a single variation in \(L^2\)
  is crucial. On \(K\gg J\) it gives
  \(J K^{1-s}L^{-(k-1)\sigma}\), with exponent \(-3/4\) on
  \(K\). The two low-variation terms in (3.17) are bounded by
  \(L^2 N^{-s}\) and \(L N^{-\sigma}\), both decreasing.
  I found no positive-order variation input in the argument.
* **Low generator.** In (4.2)–(4.5) the signed phase must be
  \(\omega_j-v_i\cdot\eta\). An earlier display fixed only its
  magnitude. I made the sign explicit. The time derivative of
  the moving frame uses the low equation with a (3.12) residual.
  The weight is transported with the opposite sign from the
  frequency eigenvalue gradient. The second-order estimate
  (5.2) is local in direction, not uniform with one majorant
  on the entire annulus. Both fixed row and fixed column bounds
  use (5.1) on the individual shifts. Differentiation orders
  and the number of tail moments must be fixed before choosing
  the small radius. The explicit product (5.3) has different
  shifts for the left and Weyl factors. Keeping the mixed
  derivative in (4.2) gives a real symmetric remainder.
  The sign in (5.4) cancels this remainder off the diagonal.
  In (5.7) I added the cutoff commutator argument to avoid
  treating a projected solution as if it solved the projected
  equation without error.
* **Time correction.** In (6.5) the small background must be
  reversed as a full real state, prior to introducing the
  projectors. That exchange is unavailable for a small variation.
  In (6.7) the difference of the \(Q_i\) factors uses (2.8).
  For comparable large inputs and a much smaller test the
  extra ratio in (2.9) applies to the two input covectors.
  In (7.3) the actual test remains \(\xi\), even on the terms
  with shifted coefficient. The two replacements in Section 7.2
  act on different variables. The tensor argument changes by
  \(u\) while its spatial Fourier argument is \(r-u\) on an
  ordinary input and \(r+u\) on the test. In the last closure,
  \(|r|\) is paid on the full product. Applying the angular
  area estimate at fixed shift in (7.5) is necessary for the
  residual row of (7.7). The only remaining ratio after
  charging one large factor is \(R_*^{-3/4}\) or better.
* **Signs, coercivity and limits.** The energies are real.
  The sign of (7.2) uses the complex generator before taking
  the real part. Positivity follows from (5.8), bounded overlap
  and the small correction row of (7.7) in the *sum*. There
  is no coercivity claim for each corrected annulus. First
  differentiate finite trilinear sums for fixed \(N\) on a
  smooth solution and remove the unbounded input cutoff there.
  High smooth bounds justify this operation only. Then use
  the uniform estimates in the sum over \(N\), in integrated
  form. No infinite energy of a rough solution is differentiated.


### Dependency check for the statements

| Claim | What the proof requires |
|---|---|
| Common smooth interval | (8.1)–(8.4), the state estimate (3.5) at orders \(7/4\) and 4, and a strict bootstrap. Smooth norms can enter bounds at order 4 for each datum but not the small radius. |
| Weak stability | Smooth differentiation by divided differences on the compatible subspace, then (3.6), then integration along smooth segments in the small ball. For (1.4) at large data use (9.1) on uniform scaled charts, square and sum on the lattice. |
| Strong convergence | (8.7) controls bounded frequencies. (8.8) is built for a precompact set of initial states and (3.5) propagates it. Interleaving and diagonal approximation give independence and continuity. (8.5) recovers the low potential frequencies and fixes both traces. |
| Higher regularity | Use the slow weights through order four and (8.3) above it. Approximate at the higher order and identify the same endpoint limit. |
| Arbitrary continuous solutions | (1.3) gives a \(C^1_tH^{3/4}\) state. Apply (9.4) only to a smooth spatial regularization, with a curl-free residual. The local derivative bound (9.3) uses a mean-subtracted primitive. No equation or uniform high norm is required outside the comparison ball for the extended path. |
| Localization | (10.1)–(10.3) use the affine temporal component as well as the spatial one. Constants are uniform on a closed neighborhood of the initial range. Use one small exterior flow for convergence with no support restriction. The scaled time at restart need only be positive and uniform in the center at that restart. |
| Propagation | The sharp global speed bound (2.1) is the maximum normal speed of (8.1). The earlier triangle-inequality bound could be larger. Smooth comparison and common convolution preserve agreement on each strictly smaller ball. |
| Corollary 1.2 | The positive direction is Theorem 1.1. The reverse continuous implication uses Paper II Theorem 1.3. Even a universal common-slab subsequence of smoothings requires nullity by its Theorem 1.4. This is the only external mathematical dependency specific to the program. It makes no converse claim about an individual solvable datum. |

### Priority questions for an independent specialist

1. Can one reconstruct (4.6)–(4.8) and (5.2)–(5.5) with the
   majorants uniform **inside** each row and column integral,
   including the twice time-differentiated symbol and the
   opposite large coefficient shifts?
2. Can one recover (7.4) from (6.5)–(6.7) on the full support
   of the differentiated cutoffs, keeping the first moment on
   the correct product in both closures? The input residual
   row of (7.7) has the small exponent margin \(0.0152\).
3. Does the variation proof retain only \(L^2\) of the
   variation throughout (3.13)–(3.18) and Section 7, in
   particular when the small slot changes from background to
   variation or to test?
4. Does the local argument (9.3)–(10.3) cover a competing
   continuous solution throughout the claimed interval without
   any differentiability assumption on a rough flow?

I found no remaining unproved implication essential to the
positive theorem in this self-check. These questions identify
where that judgment most needs a separate reconstruction.
The negative implication would need its own review in Paper II.


### Local artifact check

Built with the existing pdfLaTeX and BibTeX and inspected rendered
previews of all 29 pages. The final logs have no unresolved citations,
references, box warnings or missing characters. Verified unique
labels (100), destinations for the 220 direct references in the
body, ten bibliography keys matching the generated bibliography,
empty PDF author and identical build and delivery PDF hashes.
The files for Paper II (TeX, bibliography and PDF) have the same
hashes as at entry. Build checks carry no mathematical weight.
