# Review record: covariant construction / 2026-09-29 / primary-agent audit

## Claim and status

This is a second pass by the authoring agent, not an independent reviewer.
The algebra, extension, causal localization, and both volume factors in
[M04--M06](01-background-transfer.md) survive this audit. Their conditional
solution-class statement is retained. The proposed stronger interpretation
as a construction without characteristic collapse does **not** survive.

- M07 (**identity**): the optical normalization gives \(\mu=J/c(f)\).
- M08 (**diagnostic**): these smooth data cannot have global classical
  solutions; their higher norms diverge, and the simple-wave norms stay
  bounded uniformly in the smoothing parameter if \(J\) stays bounded below.
- L02 (**established_source**): Speck's reference-state null criterion and
  the sufficiently regular small-data scope described in his introduction.
- L03 (**established_source**): the simultaneous smooth/Sobolev extension
  theorem specified below.

The useful surviving distinction is between an equation with classical-null
small-data global existence and its behavior for data small only in
\(H^2\times H^1\). It is not a distinction between this construction and a
collapse mechanism. Neither the construction nor this review proves a
general distributional nonexistence theorem.

## Assumptions and conventions

Keep \(\Box_{g(\phi)}\phi=0\), \(N=0\), and
\[
 g=-dt^2+c(\phi)^{-2}(dx^1)^2+|dx^\perp|^2,
 \qquad c(z)=1+z^2.
\]
All norms and derivatives use the original coordinates in \(3+1\)
dimensions. Write \(f=f_{a,\epsilon}\), \(c_a=1+a^2\),
\(k=\eta a^2 B_\epsilon\), and use (T.6)--(T.23) from the construction.
The characteristic label \(y\) is an auxiliary variable, not a new solution
gauge. The assertions about a rough flow require M06's local classical
consistency property, denoted LC below.

## Derivation or obstruction

### 1. What the null criterion does establish

For \(G=g'\), the only nonzero component is
\[
 G_{11}(z)=-\frac{4z}{(1+z^2)^3}.
\]
Thus \(G(0)=0\): in particular the contraction with every flat null
direction at zero vanishes. All quadratic perturbative terms about zero
in this equation vanish. This meets the classical null condition described
in Speck, Section 1.4. His small-data discussion concerns sufficiently high
regularity. It does not give global existence for every smooth datum small
only in \(H^2\times H^1\).

Our explicit sequence has, already initially on its cap,
\[
 |\partial_1F_n|=\frac{k_n}{2f_n}
       \ge\frac{k_n}{2a_n}=\frac{\eta}{2}n^2,
 \qquad |G_n|=c(f_n)|\partial_1F_n|\ge\frac{\eta}{2}n^2.
 \tag{R.1}
\]
Here the derivative is attained at interior points of the initial ellipsoid,
so changing the extension does not remove it. The embeddings
\(H^3(\mathbb R^3)\subset W^{1,\infty}\) and
\(H^2(\mathbb R^3)\subset L^\infty\) give
\[
 \|F_n\|_{H^3}+\|G_n\|_{H^2}\ge c\eta n^2.
 \tag{R.2}
\]
These data are outside that high-regularity small-data regime. No threshold
for the global null theorem is inferred from Speck's separate shock norms.

### 2. The compression is exactly optical collapse

For a general pre-collapse simple wave let
\[
 X(t,y)=y+c(f(y))t,\qquad J=X_y=1+t c'(f)f'>0,
 \qquad \Phi(t,X(t,y),x^\perp)=f(y).
\]
Use the optical function \(u=-y(t,x^1)\). Differentiating the implicit map,
\[
 u_t=\frac{c(f)}J,\qquad u_1=-\frac1J,\qquad
 q^{ab}u_a u_b=0.
\]
The workbook definitions now give
\[
 \mu=(-q^{0b}u_b)^{-1}=\frac J{c(f)},\quad
 L=-\mu q^{ab}u_b\partial_a=\partial_t+c\partial_1,
 \quad U=\partial_t-c\partial_1,
 \quad Lt=1,\quad g(L,U)=-2.                  \tag{R.3}
\]
On the cap \(J=1-kt\); \(c(f)\) is constant along each generator.
Consequently \(\mu(t)/\mu(0)=1-kt\). At the test time,
\(J(t_n)=\epsilon_n\), and at \(T_n^*=1/k_n\) the planar map collapses.
The choices \(u=-y\) and \(Lt=1\) fix the sign and scale here. The label
\(y\) is not an angular parameter \(\omega\).

In fact, every smooth full-space solution extending these data has maximal
classical lifespan
\[
 T_n\le T_n^*=\frac1{k_n}                     \tag{R.4}
\]
for large \(n\). To see this, suppose it exists past \(T_n^*<1/2\).
Fix \(y_0\in(\epsilon_n/2,\epsilon_n)\). The points
\((t,X(t,y_0),0)\) belong to \(D_{a_n}\) for every \(t<T_n^*\), as is
also seen directly from the positive area (T.19). Smooth local uniqueness
identifies the solution there with \(\Phi_n\). But
\[
 \partial_1\Phi_n(t,X(t,y_0),0)=\frac{f_n'(y_0)}{1-k_nt}
\]
diverges as these points approach the finite point
\((T_n^*,c_{a_n}T_n^*,0)\), while \(\Phi_n=f_n(y_0)\) stays bounded.
This contradicts smoothness in a neighborhood of that point. A singularity
elsewhere could occur earlier; (R.4) does not identify the first singularity
of an arbitrary extension. It does rule out global smooth approximants for
this particular sequence.

### 3. Audit of the extension and causal comparison

An extension bounded on \(H^2\) alone need not preserve smoothness across
the boundary. Use a single smooth-domain operator \(E\) for the unit ball,
bounded on \(H^1\) and \(H^2\), preserving \(C^\infty\), with support
in a fixed larger ball. L03 gives exactly this choice. Let
\[
 A_a(z)=(c_a(1+z^1),z^2,z^3),\qquad
 E_aF=[E(F\circ A_a)]\circ A_a^{-1}.
\]
The derivatives of \(A_a,A_a^{-1}\) and their volume factors are uniformly
bounded for \(1\le c_a\le2\). The chain rule through order two therefore
gives a uniform \(H^j\) extension constant for \(j=1,2\), and uniform
compact support. This affine map only constructs the initial extension;
the PDE and the solution topology are unchanged. Apply the operator to the
two Cauchy data separately.

For causal comparison set
\(r_a(x)=|((x^1-c_a)/c_a,x^\perp)|\). On the exact local solution every
causal velocity obeys (T.17). A backward causal curve from \((t,x)\)
therefore satisfies
\(r_a(x(s))\le r_a(x)+(t-s)<1-s\).
This proves inclusion for the actual metric of \(\Phi\).

For a compact comparison set up to a fixed time \(T<1/k\), its minimum
margin \(1-t-r_a(x)\) is positive. Enlarge the comparison speed slightly,
by less than this margin divided by a fixed multiple of \(1+T\). Its
backward cones still lie inside \(D_a\); their lateral boundaries can be
chosen strictly spacelike for \(\Phi\). The boundary flux in smooth
difference energy has the outgoing sign. Under a local \(C^1\) bootstrap
the boundaries stay spacelike for the comparison solution as well.
Equation (T.24) contains all coefficient and source differences. At a high
smooth level, the principal difference has two derivatives of the fixed
smooth solution times \(w\); commutators and differentiated quadratic terms
require at most the derivatives controlled by that smooth energy.

This establishes equality for smooth solutions and the local convergence
argument for smooth approximations whose initial data converge smoothly on
the compact base. Constants depend on the fixed local solution and hence on
\(n\). The order is: fix \(n\) and a compact set, pass to its smooth
approximation limit, then use the sequence in \(n\). This supplies LC for
the indicated proper approximation class; it is not an endpoint difference
estimate or a claim that arbitrary weak solutions satisfy LC.

### 4. The volume factors and a negative test without degeneration

Substitution into the original ellipsoid gives precisely
\[
 A_t(X)=\pi\left(\frac{2(1-t)\delta y}{c_a}
                       -\frac{\delta^2y^2}{c_a^2}\right),
 \qquad dx^1=\delta\,dy,\qquad \delta=1-kt.
\]
The lower bound (T.20) retains both factors and is valid under its stated
restrictions. Thus the norm growth asserted in M05 is not an artifact of
omitting the shrinking transverse area.

Conversely, suppose \(J\ge j_0>0\) on the whole local solution up to a
time \(T\le1\). For this compressive profile \(J\le1\), and
\[
 s=X-c_at=y-\eta a^2t h_\epsilon(y),\qquad
 j_0y\le s\le y,\qquad A_t(X)\le C y.
\]
The relevant labels are in \([0,2c_a]\). Exact differentiation gives
\[
 \Phi_1=\frac{f'}J,\qquad
 \Phi_{11}=\frac{f''-2t(f')^3}{J^3},\qquad
 \Phi_t=-c\Phi_1,\qquad
 \Phi_{t1}=-c\Phi_{11}-c'\Phi_1^2.             \tag{R.5}
\]
Besides (T.10), one has
\(\int_0^{2c_a}y b_\epsilon^6\,dy\le C\), uniformly in \(\epsilon\).
Equations (T.12), (R.5), \(dx^1=Jdy\le dy\), and the area bound imply
\[
 \|\Phi(t)\|_{H^2(D_{a,t})}
       +\|\Phi_t(t)\|_{H^1(D_{a,t})}
       \le C(j_0)a,\qquad 0\le t\le T.          \tag{R.6}
\]
The zero-order terms use the bounded domain volume. This negative test is
specific to this family and this local domain; it is not a general optical
criterion for the PDE. It shows exactly why this ansatz cannot provide the
requested norm inflation with uniformly nondegenerate characteristics.

## Derivative and frequency ledger

| Quantity | Count, measure, and dependence |
|---|---|
| Initial \(f''\), \((cf')'\) | Two scalar derivatives, respectively one derivative of the velocity; \(y\,dy\) is the actual transverse-area weight; uniform in \(a,\epsilon\) after extracting \(a\) |
| Evolved \(\Phi_{11}\) | Two original-coordinate spatial derivatives; both \(A_t\) and \(dx^1=Jdy\) included |
| \(\mu\) | Exact smooth identity for a specified optical function; no ray-trace theorem |
| Extension | Bounded linear map on the full \(H^2\) and \(H^1\) norms; no frequency weights |
| Smooth comparison | High smooth energy on strictly spacelike compact caps; constants may depend on the fixed profile; no rough product limit asserted |
| Summation | Direct Sobolev integrals; no dyadic \(\ell^1\) sum or positive frequency power |

## Sources

- [Speck, arXiv:1407.6320v1](https://arxiv.org/pdf/1407.6320v1),
  margin 23 July 2014, title page 24 July 2014: Section 1.4,
  (1.4.1a)--(1.4.1c), (1.4.4), Remarks 1.4.1--1.4.2, printed pp. 8--10;
  introductory regularity discussion, printed p. 2. Definition 11.2.1 and
  (11.2.1), printed p. 127, were checked separately: their \(H^{25}\times
  H^{24}\) size belongs to the shock analysis, not an asserted optimal
  regularity threshold for the global null theorem. The classical global
  existence result is discussed by Speck, not proved anew in this review.
- [Lu--Yao, arXiv:2211.15567v1](https://arxiv.org/pdf/2211.15567v1),
  28 November 2022, *On Seeley-type Universal Extension Operators for Upper
  Half Space*: Theorem 1(ii), printed p. 1; Theorem 26(ii), Lemma 27(i),
  printed p. 15; bounded-domain construction (37), printed p. 16.
  Theorem 26 supplies compactly supported simultaneous \(W^{k,p}\) and
  \(C^k\) extensions. These statements and the domain reduction were read;
  the full half-space proof was not audited.
- Lindblad 1998: targeted original-text scope and dictionary remain as
  recorded in the preceding construction and `references/READING_MAP.md`.
  No claim of a stronger noncollapse mechanism is attributed to our example.

## Verification

See `build/CONSTRUCTION_REVIEW_REPORT.md` for the commands and actual results.
The new exact-arithmetic regressions check (R.3), (R.5), and the general
simple-wave cancellation in the companion note. They do not verify the
functional-analytic extension theorem, LC, or a global existence theorem.
No additional agent or independent mathematical reviewer participated.

## Remaining gap and next proposition

The current family cannot achieve the proposed stronger goal. A construction
using global smooth approximants with diverging endpoint norms would need a
different mechanism. To demonstrate that collapse is not responsible,
one should in addition keep the relevant optical/characteristic maps
uniformly nondegenerate on the observation intervals. Global existence for
each member alone does not imply this uniform control.

For the question about other nonconformal families, the next concrete
proposition is M10 in [01-general-cone-test.md](01-general-cone-test.md):
variation of a characteristic speed at an admissible state obstructs an
endpoint flow satisfying LC near a constructed datum. That note gives a
proposed proof with lapse and shift retained, for independent review. Its
consequence would concern unrestricted data on the stated field interval;
restricted data classes require their own test. The conditional optical
proposition O11 remains separate and supplies no such scalar endpoint flow.

## Changes proposed / integrated by the orchestrator

Added this review, the general-cone note, and `checks/construction_review.py`.
Integrated their statuses and limitations into the ledger, STATUS, README,
the source map/manifest, and decisions D012--D013. Added the check to Makefile.
The original failed calculation is retained. No TeX theorem was promoted,
no source PDF was added, and no commit was made.
