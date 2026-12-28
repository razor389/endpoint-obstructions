# Paper II — author self-check

This is a working record of a reconstruction, not an independent review.
The principal inputs are [01](01-fractional-cap.md),
[02](02-obstruction.md), [03](03-scalar-comparison.md)
and the [source leads](sources.md). The positive gradient theory
and the lower data-order program are outside this assignment.

## Before drafting

* **Initial norm.** Integrating first in the transverse difference
  gives \(C\sqrt{x}(u-x)^{-1-2\sigma}\) for \(x<u\). The failed
  separated-scale bound by absolute values at \(3/4\) integrates
  \(L^{2\alpha}\,dx/x\). Weighted Cauchy between \(x\) and \(u\)
  instead costs \(\log(u/x)\). After Fubini the weight on \(|W'|^2\)
  is \(v^{5/2-2\sigma}\) on both parts. At \(3/4\) the near lower
  bound tests \(L^{2\alpha-2}\,dx/x\), including divergence for
  \(\alpha=1/2\). This calculation is for differences on the disk.
  Zero extension fails even for a nonzero constant on the disk.
* **Location.** For \(y=qr,\ M(r)=1/(\lambda t)\) the image
  excess is \((\alpha q\log q+o(1))r/L\). The two Jacobians
  contribute \(L^{-2}\). The shared transverse interval has
  width comparable to \(\sqrt{r/L}\), with differences \(O(r/L)\).
  Taking the full width for both factors loses the kernel scale.
  The fixed disk misses the fold since \(h(y)>yb(y)\). A single
  tangent disk at the fold would also weight the putative divergent
  integral by a vanishing section. The translations of radius \(1/4\)
  disks give a positive interval at each fixed time by moving the
  initial transverse center through an interval of length \(\sqrt a\).
  Constants in smooth comparison can diverge as \(a\downarrow a_c\).
  Use only closed truncations before the countable union.
* **Cones and cutoffs.** With inward spatial normal \(n\), the
  conormal time component must dominate \(S(n)\), even when the
  shift is large. A tangent unit velocity ball obtained by taking
  the entire unit ball at the background gives no angular slack.
  The half-radius normalization leaves \(|n-e_1|^2/4\). A
  longitudinal tip velocity alone leaves a linear angular error
  if the supporting vector has transverse component. Use the
  full supporting vector. The inverse-speed cost may diverge as
  the defect tends to zero. Fix the uniform support for a compact
  family first, the defective state second and the perturbation
  amplitude last. Near the gradient ball boundary, use a separate
  logarithmically slow cutoff of the affine background.
* **Smooth comparison.** Counting derivatives above first order
  gives at most \(m+1\) in a commutator, strictly below \(2(m-1)\)
  for \(m\ge4\). All jets of time order at least two on the base
  are recovered from the two traces by the solved equation. In
  the lifespan proof exact convolution preserves planarity on
  the sampled bases but generally destroys the simple-wave
  relation. Use both transported variables, and control only
  \((R_s)_+\) and \(|L_s|\) on the side. The bound on the
  derivative of the weighted slope is for one hypothetical smooth
  solution on a compact set. Choose the speed surplus afterwards.
  For a fixed regularization the supremum of smooth times need
  not be attained.
* **Gradient comparison.** The trace contraction in (31) of 02
  gives \((3-2)D^2m+Q\,\mathrm{tr}(Q^{-1}D^2m)=0\). Its trace
  gives \(4\,\mathrm{tr}(Q^{-1}D^2m)=0\). The correction eliminates
  the entire \(|h|^2|\partial h|\) term with the curl-free state.
  A bare quadratic current would require an unavailable derivative
  bound. For the larger class use the dyadic proof at the end of
  Section 9 of 02 with an extension bounded on both local \(L^2\)
  and global dyadic norms.
* **Scalar comparison.** Checked Sections 8–12 of 03 without the
  special matrix-span assumptions. The chart derivative must be
  \(-A^{00}\), before taking the Taylor remainder, so the latter
  contributes no second time derivative. Directly summing the
  critical derivative estimates loses a logarithm. With
  \(K\simeq e^{-4/3}\), the low frequencies of the field cost
  \(O(A_I)\) from the zero traces and the upper tail costs
  \(O(K^{-1}(1+K A_I)^{1/4})\). The high cubic pieces have
  exponent \(7/16-3/2=-17/16\) before taking cube roots.
  The energy identity requires a commutator limit, not an assumed
  energy inequality. To localize a spatial divergence forcing
  it is insufficient to match just positive extension jets.
  The transpose must cancel the face jets, including the
  zeroth one for \(H^{-1}\). Use moments \(-3,\ldots,3\) in
  the reflection. Backward adjoint support must stay strictly
  inside. For the pointwise-in-time dyadic upgrade use a fixed
  local time cylinder up to the base before treating moving disks.
  On a restart where the traces vanish on the open disk choose
  zero extensions of both, even with nonzero exterior data.
* **Implications.** Conditional comparison never assumes bounded
  approximants. It first identifies the limit on open sets,
  then spatial derivatives on a common full-measure set of times.
  The exact-convolution result independently excludes a common
  slab. Unselected comparisons use neither implication. A
  varying smooth sequence by itself settles neither fixed-data
  assertion.

## Primary comparisons for this draft

These are location checks in the editions linked here. They are not
certifications of the proofs or an exhaustive priority search.

* [Ohlmann v2, 20 March 2022](https://arxiv.org/abs/2107.03732).
  The [text](https://arxiv.org/pdf/2107.03732) has (12)–(13),
  the discussion of the domain of dependence and Theorem 1.4
  on printed p. 4. The equation has the opposite overall sign,
  \(D=\partial_1-\partial_t\). The theorem uses homogeneous
  log-divided norms, \(\beta>1/2\), also excluding the indicated
  slightly lower proper class. See (14)–(15), (21)–(25), (31)
  on pp. 5–7. For the localization and formation mechanism
  I checked (44)–(45), (74), (89)–(93), Theorem 8.1,
  Theorem 8.5, (170) and Appendix A ending in (178)–(179).
  The denominator in (31) matters at high frequency.
  In particular a loss in the conclusion about solution norms
  cannot supply the stronger data membership. I do not use the
  more specific packet critique in the source leads in the paper.
  [MSP](https://msp.org/index/ail.php?jpath=paa&l=O) lists
  Pure and Applied Analysis 5 (2023), 507–540. The
  [journal text](https://doi.org/10.2140/paa.2023.5.507) was
  inaccessible, so equation and theorem numbers refer to v2.
* [Ohlmann v1, 11 July 2024](https://arxiv.org/abs/2407.08409),
  [text](https://arxiv.org/pdf/2407.08409), pp. 2–5,
  Definition 1.1, (6)–(7), Theorem 1.3, Definitions 2.1–2.2.
  Theorem 1.3 recalls the earlier result. Theorem 4.2,
  pp. 13–14, (64),(69)–(70), concerns a modified problem with
  a source, a longitudinal wave operator and a parameterized
  family. I did not identify either preprint's word “proper”
  with this paper's selection. The arXiv records at this check
  list v2 and v1 respectively as latest. The author's
  [publication list](https://sites.google.com/site/gaspardohlmann/home/publications)
  also lists the sequel as an arXiv paper.
* Important qualification to the lead on elasticity in sources.md.
  [An, Chen and Yin v1](https://arxiv.org/abs/2206.14012),
  [printed p. 4](https://arxiv.org/pdf/2206.14012#page=4),
  Theorem 1.1 **and Remark 1.1**, (1.11), explicitly include
  a scalar application. The theorem on the system uses compact
  smooth data with small homogeneous norms and shrinking smooth
  shock times, plus local \(H^2\) breakdown. Section 1.2 and the
  data construction discuss plane symmetry and cutoff geometry.
  I do not attribute a single-datum selection result or a gap to
  this paper. [An's list](https://sites.google.com/view/xinliangan/research)
  lists the paper as forthcoming in Pure and Applied Mathematics
  Quarterly. Only the preprint is compared.
* [Lindblad, Journées ÉDP 1994](https://www.numdam.org/item/JEDP_1994____A10_0.pdf#page=3),
  p. X-2, Definition 0.1, Theorem 0.2 and Remark 0.3, distinguishes
  approximation of a given pair from a varying sequence. I checked
  [the author's bibliography, item 13](https://math.jhu.edu/~lindblad/publications.pdf)
  for the 1998 paper. The [1998 full text](https://doi.org/10.4310/MRL.1998.v5.n5.a5)
  could not be inspected. The draft uses 1994 for the comparison.
* [Smith and Tataru, Annals 2005](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n1-p05.pdf),
  pp. 291–293, (1.1)–(1.2), Definition 1.1 and Theorem 1.2.
  The threshold is strict. Their formulation includes derivative
  control and coefficient hypotheses. [Ai, Ifrim and Tataru v2](https://arxiv.org/pdf/2110.15296#page=6),
  Definition 1.2 and (1.18), for the term nonlinear null condition.
  No positive theory is inferred from this comparison. Kato is
  cited for classical symmetric hyperbolic theory only. I checked
  bibliographic metadata, not a specific numbered assertion there.


## Author self-check of the completed manuscript

Checked 28 December 2026 against [the manuscript](../paper-II.tex).
The numbering below refers to this draft. This is a check by its
author. I found no unresolved implication necessary for the stated
theorems after the changes below. I would give the most scrutiny to
Proposition 8.1 and Theorem 9.1. A clean build or agreement with
the candidate notes gives no mathematical certification.

### Theorems 1.2 and 1.3 and Corollary 1.5

* The conformal test uses all null directions of the actual symbol.
  Vanishing gives \(q'=\gamma q\) separately at each state,
  with \(\gamma=(q^{00})'/q^{00}\) smooth on the interval.
  A constant shift with large norm causes no loss in the constant
  wave solution after the time-preserving translation. In (2.4)
  the exponent on \(\theta\) in the density is \(1/2\).
  Multiplication (2.3) uses \(3/4>1/2\) and \(3/4<1\) at
  different steps. Both transformed traces use the original
  convolutions. Exit from the inverse chart is excluded locally
  by a compact margin, including for nearby data. This is a local
  positive statement in a specified conformal interval.
* I tested the distinction in the quantifiers against a family
  flat on a whole interval about the origin with variable speed
  outside it, and against a speed \(1+\exp(-1/z^2)\) for \(z>0\),
  one for \(z\le0\). For the former a single exterior defect
  obstructs only the all-data assertion. For the latter a fixed
  perturbation size as the states tend to zero is unjustified.
  Equation (4.2) keeps the shift term and takes the amplitude
  last. The logarithmically slow cutoff controls the extra
  gradient without requiring uniformly bounded support right
  up to the chart boundary. Constants for near-zero backgrounds
  are uniform except for the state-dependent perturbation cost.
* In the gradient problem the necessary identity is on a
  neighborhood for small data and on the open ball for all data.
  Its extension as an identity to the sphere follows by continuity
  of the simple roots. No data on that sphere were admitted.
  Corollary 1.5 needs Theorem 1.4(ii) and the conformal construction
  only. There is no uniqueness claim between general rough solutions.

### The three implications of Theorem 1.4

* For (iii) I rechecked Lemma 4.1, (4.1)–(4.4) and (5.1)–(5.4).
  The two logarithmic scales are integrated together in the upper
  bound. At equality of the profile exponent with \(1/2\) the
  lower integral diverges. The model cutoff in Remark 4.2 has
  squared cost at least \(\int \ell^{2\alpha-d}dy/y\), already
  infinite at \(d=0\). This is an independent extension test.
  It makes no assertion about an author's complete construction.
  On the evolved bands I get two longitudinal factors of
  \(\varrho/L\) and transverse factors \(\sqrt{\varrho/L}\) and
  \(\varrho/L\). The lower bound uses actual image distances.
  A time chosen first allows a compact truncation depending on it.
* For the fold the sign of (3.2) uses the inward spatial normal.
  The mixed angular error in (3.5) is absorbed by the quadratic
  gap and the favorable linear change in speed. The tilt in (5.1)
  cancels the first angular variation. Once the base and time
  truncation are fixed, the estimates in Section 5.2 allow large
  smooth constants. They use one high difference factor at worst
  and the solved equation for higher Cauchy jets. Passing to the
  countable union comes only after agreement. In (5.4) the
  \(L^2\) divergence is at the *open* left edge, on a strip
  of positive transverse length for each time. There is no trace
  claim on the singular curve. The local time-integrability
  contradiction uses compact positive time intervals.
* For (ii) I checked (6.1)–(6.5) with both signs of \(V'(0)\).
  Parametrizing the transported plus variable by speed gives
  \(v_R(R,0)=1\) in either case. In (6.2) a mixed term on the
  other family cancels by the integrating factor. A large negative
  slope improves the upper support estimate near tangency.
  The transverse derivative has both zero traces on the moving
  base. Strictness first gives planarity, then transport and the
  one-sided slope bounds improve strictness. The surplus in the
  tip ODE can be arbitrarily small for a **fixed** candidate smooth
  solution. The threshold for convolution may depend on the kernel
  and fixed defect. The limiting order is \(\epsilon\downarrow0\)
  for fixed \(\nu,\beta\), then \(\nu\downarrow0\), then
  \(\beta\uparrow1\). No claim that the maximal time is attained,
  that the solution first breaks at that tip, or that the upper
  bound has a matching lower bound is needed.
* For (i) no smooth sequence is taken. In Theorem 7.1 I recomputed
  the polynomial trace contraction and symmetric derivative in
  (7.1). Symmetry of the spacetime Hessian is essential. The
  remaining integral is bounded by \(C(1+M^2)E^2\) with
  \(M\in L^2_t\), using the local \(L^2\) extension bound rather
  than a norm of the candidate on an exterior collar. The assumed
  continuous state supplies the side sign. In Section 10 the data
  have zero displacement everywhere. The extra traveling term in
  \(\phi_{ss}\) is smooth at each fixed fold and smaller than the
  leading term on the two bands. There the initial disk is in
  the original model frame. The gradient chart can be made small
  by decreasing the speed amplitude.

### Main questions for independent specialist review

1. **Does Proposition 8.1 localize the inhomogeneous estimate at
   the full derivative count?** I checked (2.2) by multiplying
   the exterior transpose coefficient by the inverse normal
   Jacobian. Its normal jet of order \(l\) has factor
   \(1-\sum c_j(-j)^{-1-l}\). The zeroth cancellation removes
   ambiguity of negative-order extensions, all three permit
   the integration by parts in (8.9). For the adjoint test,
   (8.1) holds on all slightly reduced disks, and the time-reversed
   exterior problem has outgoing flux. The Duhamel velocity
   impulse has sign minus and the negative energy estimate is
   for the system including displacement. Neither a time
   derivative of extension nor an \(H^1\) bound on the forcing
   has entered. Check independently the identification of the
   restricted velocity at every restart.
2. **Is there any logarithmic loss from (8.4)–(8.10) through
   (9.10)?** I checked the two signs separately in the kernel
   estimate. The near-diagonal Hessian error is small relative
   to the time separation, including the spatial error from
   varying the base point. The shift has zero frequency Hessian
   at the initial time. The positive input estimate uses the
   supremum over annuli, and its partial sums need converge
   only at order zero. At zero initial difference the low
   output uses only the impulse estimate. On subsequent partition
   pieces use the full cutoff data bound. The two high powers
   \(-9/16\) and \(-17/16\) enter different sums. A bound on
   all first derivatives summed in the mixed wave norm would
   be unsupported.
3. **Does Theorem 9.1 require extra time regularity or a hidden
   energy admissibility condition?** I checked the time average
   in (9.3) including the integration constant and the finitely
   many low frequencies. The small regularity loss is only for
   continuity, composition and trace arguments. The uniform
   dyadic exponents are recovered on every slice. In (9.4) the
   missing temporal remainder is exactly zero. In (9.5) the
   commutator is a local spacetime \(L^2\) limit and the side
   flux uses spatial traces above \(1/2\). Check the inner
   layer limit and restart at the supremum of agreement times.
4. **Can the moving disks actually be used up to every claimed
   point?** In particular check the distinction between the
   prescribed reference centers in Section 5 and solution-dependent
   centers in Section 6, the rational transverse translations,
   and the uniformity in the surplus at fixed regularization.
   This issue is separate from both rough comparison arguments.

The first unsupported further implication in this direction is
from (iii) to smooth lifespan collapse for *arbitrary* perturbations
converging smoothly only on compact interior bases. The comparison
would force divergent norms on surviving slabs. It does not bound
the existence times of those perturbations. The proof of (ii)
requires exact planarity there. I have not inferred a converse
lifespan asymptotic, or an obstruction in unrestricted distributional
classes. Sufficiency of the nonlinear null identity is outside this
paper.

### Local build and inspection

Run pdfLaTeX on `paper-II.tex`, BibTeX on `paper-II` and pdfLaTeX
twice more in a directory with both source files. I used the installed
TeX Live tools with auxiliary output in `build/`, ran BibTeX on
`build/paper-II` and copied the resulting [PDF](../paper-II.pdf)
to the project directory. The final 25 pages have a blank author
entry. The log checks found no unresolved references, TeX warnings,
missing glyphs or box warnings. I checked the 77 label definitions
against 157 references in the document body, the eight bibliography
keys against the typeset list, the rendered pages including the fold
diagram, and agreement of the delivered PDF with the build output.
