# Review record: derivative-dependent extension / 2026-09-30 / primary agent

This is an authoring-agent review, not independent verification. The new
proof is [papers/derivative-obstruction.tex](../papers/derivative-obstruction.tex),
with a separate [PDF](../build/derivative-obstruction.pdf).
The original covariant obstruction manuscript, PDF, and proof notes are
preserved. The user accepts PA and requested this extension before any
combined paper.

The subsequent [comparison and localization review](08-comparison-localization-review.md)
expands Lemma 6.1 and the uniform extension proof, records the precise
initial-time boundedness correction, and records that pass's 12-page build.
The [concentration and smooth-lifespan review](08-growth-persistence-review.md)
completes the focused checks of Sections 5 and 7 and records the current
13-page build. The tests and next-review paragraph below are the
historical record of the initial authoring pass.

## Claim and status

| ID | Status | Statement |
|---|---|---|
| DD01 | identity | The compatible state curve p'=(-v,e) has 2 B V'=N; the explicit potential has gradient p(f(y)) and solves q(d phi):Hess(phi)=0. |
| DD02 | conditional | Compact H3 x H2 potential/velocity data have fixed support, controlled gradient range, and the displayed uniform amplitude costs. |
| DD03 | conditional | Smooth approximation converges locally on strict causal caps, with a high-smooth difference estimate that loses no derivative. |
| DD04 | conditional | Failure of the nonlinear null condition arbitrarily near zero yields arbitrarily small proper-solution counterexamples at H3 x H2. |
| DD05 | identity | The timelike-minimal-graph cubic is a scalar multiple of its characteristic quadratic at every timelike gradient state. |
| DD06 | conditional | Strong smooth approximations of each obstructing datum have full-space classical lifespan tending to zero. |

The conditional statuses retain the exact coefficient, data, and solution
class hypotheses. They do not conceal an assumed curvature flux, optical
estimate, or unproved rough uniqueness statement. Complete proposed proofs
are supplied; their mathematical verification by another reviewer remains
pending. No novelty priority claim is made.

## Assumptions and conventions

The new equation is the homogeneous **reduced** equation

\[
 q^{\alpha\beta}(\partial\phi)\partial_{\alpha\beta}\phi=0.
\]

It is not a replacement for the previously studied covariant equation.
The new scope is explicitly authorized by the user; see D021 and
`agents/08_derivative_extension.md`. q is smooth and Lorentzian on a
neighborhood of a closed gradient ball around zero; q00<0 uniformly.
Dimension is 3+1 and signature is (-+++). No spacetime coordinate change,
lapse normalization, or shift removal is used. The optical check uses
u_opt=-y, mu=J/B, Lt=1. No additional null frame or Riemann convention is
introduced. The slashed derivative macro uses the `slashed` package.

PA3 specifies smooth exact solutions on every common compact time
interval, data mollified with a fixed nonnegative compact mollifier, and
distributional convergence. A proper endpoint solution separately has
C_t H3 and C_t^1 H2 regularity, its initial traces, admissible gradient,
and the equation. The no-limit contradiction needs only PA3 and L-infinity
in time H3. It does not pass a nonlinear weak product to the limit.

The fixed-state theorem deliberately concerns sufficiently small p_*.
Localizing a large affine background within an arbitrary admissible
gradient domain would require another geometric assumption; this is not
claimed. For small p_*, the cutoff affine potential costs C|p_*| and
H3 x H2 controls the complete Cauchy gradient in L-infinity.

## Derivation or obstruction

### 1. Compatibility and the exact potential

For e of unit Euclidean length, use the larger root V of
q00 V^2-2q0i e_i V+qij e_i e_j=0. Its root factor
B=-q00 V+q0i e_i is positive. Along the state ODE p'=(-V,e),
differentiate the root equation to obtain 2 B V'=N. The time component of
this ODE is essential when the coefficients depend on p0; replacing the
state direction by (0,e) gives the wrong cubic.

The spatial gradient is p_*^sp+a e, and
p0(a)=p_*0-integral_0^a V. If a_t+V(a)a_s=0, its spacetime derivative
is the symmetric tensor xi tensor xi times a_s. Thus it is a closed
gradient and the reduced PDE vanishes exactly. More concretely, the
formula (4.4) integrates the potential in original coordinates; direct
differentiation gives phi_t=p0(f(y)) and grad phi=p_*^sp+e f(y).
No independent extension of four gradient components is made.

### 2. Potential localization and regularity

The inverse-speed profile obeys

\[
 f'=-\lambda b_0/V',\qquad
 f''=-\lambda b_0'/V'-V''\lambda^2b_0^2/(V')^3.
\]

The top derivative of the initial potential is f'', while the second
derivative of its velocity is -V f''-V'(f')^2. On the tangent ball the
cross-section area is O(y), and
integral y|b0'|^2 dy is finite precisely for the chosen 0<alpha<1/2.
The b0^2 and b0^4 terms have finite weighted integrals too. Extending
the potential in H3 and the velocity in H2 gives the bound

\[
 \|F\|_{H^3}+\|G\|_{H^2}
 \le C\left(|p_*|+\lambda/m+(1+V_2)\lambda^2/m^3\right).
\]

The same estimate and H2-to-L-infinity embedding control (G,grad F)
globally. Nonnegative convolution preserves its convex state-ball range.
The underlying extension operator is fixed up to translation, so no
amplitude-dependent support radius or extension constant is hidden here.

### 3. Both geometric volume factors and the extra derivative

The one-sided state interval satisfies d<=m/(1+M^2), so its velocity
ellipsoids fit in one tangent ball of uniform radius, even as m tends
to zero. On the outgoing inverse branch y>=r(t)>0, the characteristic
Jacobian is positive. On 2r<=y<=3r, J is comparable to 1/ell and the
physical distance to the left supporting plane is comparable to y/ell.

The third spatial derivative of the potential equals the earlier type of
second derivative of the transported parameter:

\[
 \partial_e^3\Phi
 =-\frac{\lambda b_0'}{V'J^3}
  -\frac{V''\lambda^2b_0^2}{(V')^3J^2}.
\]

The remainder/leading ratio is at most C(V2/m^2) lambda y ell^alpha,
which tends to zero for the fixed datum. The transverse area contributes
y/ell and ds contributes dy/ell. Their product gives
H3(D_t)^2 >= c lambda^2 ell^(2alpha+2), unbounded as t tends to zero.
The norm is finite at each fixed positive time. No zero of J is placed
inside the chosen comparison domain.

### 4. Smooth comparison and the top derivative count

The exact difference equation is

\[
 q^{ab}(\partial U)w_{ab}
 =-\left(\int_0^1q^{ab}_{p_\gamma}
       (\partial\Phi+\theta\partial w)\,d\theta\right)
       w_\gamma\Phi_{ab},\qquad w=U-\Phi.
\]

On a compact cap, a bootstrap in H^{m+1} x H^m, m>=5, makes the
**gradient** difference uniformly small, preserving the strictly
spacelike lateral boundary. The positive massive stress tensor uses
the future unit slice normal; it therefore retains the correct lateral
sign with arbitrary shift and includes the potential's zero-order norm.

Commute the reduced equation first. The highest coefficient derivative
is partial_x^m q(dU), which contains m+1 derivatives of U, already in
the difference energy. The term with two time derivatives is bounded
by solving the difference equation for w_tt in H^{m-1}. Differentiating
the first-order difference source costs m+1 derivatives of w and at
most m+2 derivatives of the fixed smooth Phi. Only after commutation
convert to covariant stress energy; the connection coefficient then
needs just its L-infinity bound, not m additional derivatives.

This supplies E_m(s)<=C E_m(0)+C integral_0^s E_m, with constants depending
on the fixed cap and Phi, not on the approximation index. Smooth initial
convergence closes the bootstrap. It is not a rough endpoint energy
estimate and does not assume bounds outside the cap.

### 5. PA contradiction, smallness, and regularizations

Apply the smooth comparison to a PA sequence on each fixed compact cap.
Distributional convergence identifies its limit with Phi; a countable
cover gives almost-every-time equality. The lower bound holds at every
sufficiently small time, contradicting the essential H3 bound.

For p_n->0 with nonzero cubic, choose amplitudes bounded by
min(m_n d_n/(2||H0||_infinity), m_n/n, m_n^(3/2)/n). Both inverse-speed
costs vanish and the support stays fixed. No uniform lower bound on the
null defect or common singular time across this sequence is used.

Smooth logarithmic cores converge strongly in the required weighted
norms. Their primitives converge uniformly but can have a constant
offset outside the modified slope interval. At a positive core label,
the potential's second derivative blows up like (1-k_epsilon t)^-1
along points inside the causal domain, tending to a finite point at
t=1/k_epsilon. Smooth local uniqueness gives the classical lifespan
bound. These regularizations need not be the mollifications in PA3.

## Derivative and frequency ledger

| Term | Count and norm | Dependence |
|---|---|---|
| F_loc | Third spatial derivative f'' in weighted L2(y dy) | lambda/m and lambda^2/m^3 |
| G_loc | Second derivative -V f''-V' f'^2, same measure | Additional lambda^2/m absorbed with m<=1 |
| Potential at positive time | Third spatial derivative, J^-3 and J^-2 terms | Fixed datum before t tends to zero |
| Physical slice | Area ~y/ell and ds~dy/ell | Both factors retained |
| Difference commutator | At most m+1 derivatives of U; w_tt in H^{m-1} | Fixed smooth cap, no dependence on approximation index |
| Stress coefficients | Second derivatives of U in L-infinity | Controlled by high-energy bootstrap and solved equation |
| PA passage | Distributional equality, then almost-every-time slices | No nonlinear weak product assertion |
| Frequency interactions | No frequency decomposition | No positive dyadic weight or hidden l1 sum |

## Sources

Exact versions, links, and inspected locations are appended to
`references/READING_MAP.md` and `references/manifest.json`.
Lindblad 1998 p. 606 was visually re-read, confirming both proper
solutions and k=3, ell=1. Tataru arXiv:math/0304397v1 Definition 11
supplies the existing nonlinear-null definition. Ai–Ifrim–Tataru v2
Definition 1.2, Theorem 1.3, and metric formulas supply the structured
comparison, not this proof. Lu–Yao v1 Theorem 26(ii), Lemma 27(i), and
(37) supply the H3/H2/smooth extension. Full source proofs were not audited.

## Verification

- `python scripts/dev.py doctor`: Make is not on PATH; existing Python,
  SymPy 1.14.0, pdflatex, and biber are available. Nothing was installed.
- `python checks/derivative_obstruction.py`: seven new finite algebraic
  groups passed, including time-gradient dependence with lapse/shift,
  exact potential reconstruction, derivative counts, the full difference
  coefficient, the minimal-surface identity, and physical H3 volume.
- `python scripts/dev.py check`: the native `make check` equivalent passed
  the three-document audit and all 35 groups (28 existing plus seven new).
  The original 36 high-precision logarithmic density cases also passed.
- `python scripts/dev.py pdf --document derivative`: built only the new
  11-page PDF. The initial sandbox attempt could not read the installed
  TeX Live AppData path; the approved external run reached LaTeX. A
  multiline-equation formatting error was corrected, then the full
  pdflatex/biber/pdflatex build passed with no undefined citations,
  references, overfull boxes, or biber warnings. The log confirms that
  `slashed` is loaded.
- The existing Windows PDF renderer produced pages 1, 6, and 11, which
  were visually inspected. A process-only RemoteSigned policy was used
  after script execution was initially blocked; no persistent policy was
  changed. The selected pages show readable mathematics and references.
- Preservation hashes for the original source, PDF, proof notes,
  bibliography, and workbook PDF are recorded separately in
  `build/derivative-obstruction-preservation.json`.

The checks are finite regressions and build validation, not proof of the
analytic statements or independent review. No agent was launched and no
third-party source file was downloaded. This folder has no Git repository;
no commit was attempted.

## Remaining gap and next proposition

No unfilled analytic estimate was located in this author pass within the
stated PA3 theorem. The result remains a proposed proof until the argument
is independently checked. The most consequential next review is Lemma 6.1:
verify on its moving cap the precise estimate

\[
 E_m(s)\le C E_m(0)+C\int_0^s E_m(r)\,dr,
 \quad E_m\simeq\|w\|_{H^{m+1}}^2+\|w_t\|_{H^m}^2,
 \quad m\ge5,
\]

with a gradient bootstrap, uniform strict boundary margin, and constants
depending only on that cap and the fixed smooth solution. Section 6
displays the attempted commutator and w_tt bounds supporting it. The
second review target is the fixed-support extension estimate (4.11),
including the cutoff affine background and admissible gradient range.

Removing PA and proving a positive endpoint theorem for all nonlinear-null
families are not supplied and are not needed for the stated result. The
minimal graph identity explains why that family is exempt, without
asserting sufficiency for arbitrary families or global regularity.

## Changes proposed and integrated

Added the separate manuscript/PDF, this review, the task file and new
regressions. Extended the native build/check helper, Make targets, and
document audit to include the new document. Appended DD01-DD06, the source
inspection records and D021, with README/STATUS links. Earlier mathematical
claims and the original manuscript/PDF are not rewritten. No combined
paper is produced at this stage.
