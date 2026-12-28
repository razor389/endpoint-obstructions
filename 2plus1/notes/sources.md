# Source comparisons for the second phase

These are leads from a targeted inspection of two preprints on
27 December 2026. They do not decide the present questions.

* G. Ohlmann, [arXiv:2107.03732v2](https://arxiv.org/pdf/2107.03732v2#page=4),
  printed p. 4, model (12)–(13), discussion after Remark 1.3 and
  Theorem 1.4. The displayed theorem uses logarithmically modified
  homogeneous data spaces at orders \(11/4,7/4\) with \(\beta>1/2\).
  The preceding discussion flags a difficulty placing the blow-up point
  in the domain of dependence for ordinary endpoint data. Check the
  equations, Fourier convention, solution definition and Appendix A
  against the claim actually reached. The title alone does not settle
  membership of the datum in the ordinary space.
* G. Ohlmann, [arXiv:2407.08409v1](https://arxiv.org/pdf/2407.08409v1#page=3),
  printed p. 3, (6)–(7), Theorem 1.3 and Definition 2.1. The theorem
  there recalls the earlier model \(\Box u=(Du)D^2u\) with
  \(D=\partial_{x_1}-\partial_t\). Separate this restatement from
  the later perturbation results. Check which orders belong to the
  potential and which to the differentiated state.

Before making a source claim, verify the relevant proof passages,
editions and any later results. The full proofs, subsequent versions
and priority are unchecked here. In particular compare a singularity
at a positive time with growth on interior bands as time approaches
zero. A datum selected in a larger space needs an independent ordinary
Sobolev estimate. Document any access gap. Do not download source files.

## Comparison after the first calculation

**Question checked.** Does either cited theorem already give ordinary
\(H^{11/4}\times H^{7/4}\) data with the precise exact-convolution
obstruction of [Section 5](02-obstruction.md), or the unselected
conclusion of Sections 9 and 11? I could not infer either statement
from these versions.

* [2107.03732v2, pp. 4–6](https://arxiv.org/pdf/2107.03732v2#page=4)
  uses the reduced potential equation, with the opposite overall
  sign for its symbol. Equations (21)–(25) transport \(v=Du\) at
  speed \((1+v)/(1-v)\) on planes. Theorem 1.4 gives compact small
  **weighted** data for the potential and time derivative at
  \(11/4,7/4\), \(\beta>1/2\). It excludes proper solutions in the
  corresponding continuous class and also states an exclusion at
  slightly lower powers. Differentiation lowers the orders by one.
  This is distinct from a general covariant equation for the scalar.
* [Equations (14)–(15) and (31), pp. 5 and 7](https://arxiv.org/pdf/2107.03732v2#page=7)
  use the homogeneous weight
  \[
      \frac{|\xi|^s}{(1+|\log|\xi||)^\beta}
  \]
  on the Fourier transform. Equation (14) uses the phase
  \(-2\pi i x\cdot\xi\). Reversing its sign in the integral in (31)
  leaves the radial weighted \(L^2\) norm unchanged.
  Ordinary \(H^s\) controls this norm. For compactly supported
  \(L^1\) data the bounded Fourier transform controls low frequencies,
  and the weighted bound gives \(H^{s-\varepsilon}\) at every small
  positive loss. Compact support cannot undo the high-frequency
  division by the logarithm. [Lemma 3.3](https://arxiv.org/pdf/2107.03732v2#page=8)
  retains the logarithmic modification.
* The method uses a slope cutoff [(27)–(29)](https://arxiv.org/pdf/2107.03732v2#page=6),
  a narrowing transverse cutoff [(45)](https://arxiv.org/pdf/2107.03732v2#page=11),
  positive-time concentration [(93), Theorem 8.1](https://arxiv.org/pdf/2107.03732v2#page=18),
  and rescaling and translation [(167)–(170)](https://arxiv.org/pdf/2107.03732v2#page=33).
  The discussion after Remark 1.3 points to Appendix A for an
  ordinary-space variant. The [actual Appendix A, pp. 36–37](https://arxiv.org/pdf/2107.03732v2#page=36)
  estimates lateral causal travel, using the width with the logarithmic
  denominator and condition (74) in (178). I found no ordinary extension
  estimate there. See the calculation below for the displayed cutoff.
* [2407.08409v1, pp. 2–5](https://arxiv.org/pdf/2407.08409v1#page=3)
  gives the weighted norm in Definition 1.1 and recalls the earlier
  result in Theorem 1.3 for (6)–(7). Definition 2.1 concerns the
  causal domain, Definition 2.2 the regularization. The perturbations
  in Sections 3–4 have separate equations and quantifiers, for example
  [Theorem 4.2](https://arxiv.org/pdf/2407.08409v1#page=14) refers to
  (64). In both preprints I located the word “proper” in the cited
  statements but found no definition requiring the project's kernel,
  common shorter slabs and distributional convergence. I do not
  identify these solution classes.

### Direct test of the transverse cutoff in v2

This is our calculation for the formulas as displayed, independent of
the papers' proof of breakdown. Write \(s=x_1,\ z=x_2,\ L_s=|\log s|\),
\(N=|\log\epsilon|\) and \(w_s=\sqrt{s}L_s^{-\delta}\), using the
source's \(\alpha,\delta\) in this paragraph. Consider the velocity
factor in [v2 (89)–(90)](https://arxiv.org/pdf/2107.03732v2#page=18)
on \(e^{-N/2}\le s\le e^{-N/4}\). Any additional longitudinal cutoff
described on p. 17 is constant there for large \(N\).
Up to a sign the factor is
\(\chi_\epsilon(s)\psi(z/w_s)\), with
\(|\chi_\epsilon'(s)|=L_s^\alpha\),
\(|\chi_\epsilon(s)|\le C s L_s^\alpha\).
These estimates hold also at fixed small positive multiples of \(s\).

Take \(z/w_s\) in a short interval about a fixed
\(0<r_0<1/4\). There the longitudinal derivative has magnitude
\(L_s^\alpha\). Choose \(r_1>r_0\) in the nonzero set of the smooth
cutoff near its outer support endpoint where both \(|\psi|\) and
\(|\psi'|\) are as small as needed. By continuity use an entire
short interval there with \(\psi\ne0\).
Take \(s'/s\) in a sufficiently short fixed interval about
\((r_0/r_1)^2\) and \(|z'-z|\le c s\). For large \(N\),
\(w_{s'}/w_s\) tends uniformly to \(\sqrt{s'/s}\) in the sense
that their difference tends to zero, and \(s/w_s\to0\).
Thus both points can be kept **inside** the packet, the second in
the chosen outer interval. Since \(s'|w'_{s'}|/w_{s'}=O(1)\), the
derivative there has magnitude at most \(L_s^\alpha/2\) by the
cutoff choice. The kernel has size comparable to \(s^{-7/2}\),
and the \(z,s',z'\) measure at each \(s\) is bounded below by
\(c w_s s^2\). The ordinary squared \(\dot H^{7/4}(\mathbb R^2)\)
cost of this packet is therefore at least
\[
          c\int_{e^{-N/2}}^{e^{-N/4}} L_s^{2\alpha-\delta}\,\frac{ds}{s}
                 \gtrsim N^{1+2\alpha-\delta}.
\]
In particular, for [condition (74)](https://arxiv.org/pdf/2107.03732v2#page=15),
\(\alpha>2\delta>0\), there is no uniform ordinary bound for these
cutoffs. In [v2 (158), (167)–(170)](https://arxiv.org/html/2107.03732v2)
the velocity scales as \(g_\epsilon(n^{-4}x)\), giving the squared
factor \(n^{-6}\), and \(N\ge n^{6/\alpha}\). Even the individual
rescaled lower bounds diverge. With disjoint packet supports the
same lower bound on interior pairs holds for the sum. Thus the
\(H_{x_1}\) notation in (171) cannot be used as a proof of ordinary
isotropic \(H^{7/4}(\mathbb R^2)\) membership for that prescription.
This test concerns the displayed extension. The disk extension in
Section 2 of our note allows nonzero values across the initial tip.

### Scope of the check

The [first version history](https://arxiv.org/abs/2107.03732) lists
v2 and the [second](https://arxiv.org/abs/2407.08409) lists v1 as
their latest versions at this check. I could verify the
[journal record](https://msp.org/index/ail.php?jpath=paa&l=O)
but could not inspect the [journal full text](https://doi.org/10.2140/paa.2023.5.507).
Related searches also return [An, Chen and Yin, 2206.14012](https://arxiv.org/abs/2206.14012)
on a multiple-speed elasticity system, a different problem.
This is a targeted comparison of the passages above, with no full
proof audit, exhaustive literature search or priority claim.

## Comparison for the positive gradient question

The precise question is whether the null identity alone in the
homogeneous reduced scalar equation gives existence at ordinary
\(H^{11/4}\times H^{7/4}\). I checked A. Ai, M. Ifrim and D. Tataru,
[arXiv:2110.15296v2, pp. 3–4](https://arxiv.org/pdf/2110.15296v2#page=3),
(1.4)–(1.13), and [pp. 6–7](https://arxiv.org/pdf/2110.15296v2#page=6),
Definition 1.2, (1.18), Theorem 1.3 and (1.19). Their nonlinear
null condition specializes to (1) of [the gradient derivation](04-gradient-sufficiency.md).
The equation in Theorem 1.3 is the timelike minimal graph equation.
The metric is \(m+du\otimes du\) with Minkowski signature
\((-+\cdots+)\). In this problem the covariant equation has
the reduced expression (1.8). The null verification is in
[Section 3.5, p. 19](https://arxiv.org/pdf/2110.15296v2#page=19).
This uses special metric identities.

In two space dimensions their critical order is \(2\), and
(1.19) takes the potential order strictly above \(19/8\).
The ordinary pair has Fourier weights \(\langle\xi\rangle^s\)
and \(\langle\xi\rangle^{s-1}\) in \(L^2\). Their initial
constraint is \(u_1^2-|\nabla u_0|^2<1\), with no small Sobolev
norm requirement. The conclusions include continuity in the
data topology, persistence of higher regularity and uniqueness
as smooth limits. On a compactly admissible datum in this special
case one can take the prescribed convolution approximations by
ordinary norm convergence, uniform convergence of the gradient,
the common local time and persistence. This last application is
our inference. The theorem does not prescribe the selection
rule of the overview. Its range includes the proposed endpoint
for that metric, but the theorem statement supplies no general
implication from Definition 1.2 to solvability for arbitrary
symbols. This comparison is with the indicated preprint, with
no claim to have audited the full proof or subsequent literature.
