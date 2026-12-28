# Agent handoff: expand the nonlinear-null families in the combined paper

**Target manuscript:** *Endpoint obstructions and nonlinear null structure for scalar quasilinear waves*, `endpoint-obstructions.pdf`, dated 30 September 2026, currently 33 pages.

**Target locations:** Section 19, “Nonlinear-null families and positive regularity results,” with a short corresponding update to Section 20. References to Proposition 19.1, Proposition 19.2, Proposition 19.3, and equations (19.2)–(19.10) refer to the supplied version; use symbolic LaTeX labels in the edited source and let numbering update automatically.

**Purpose:** Restore the substantive structural examples and Lagrangian discussion omitted from the merger. Include proofs, explain overlaps between families, and identify the additional structures relevant to a geometric positive theory. This is not a request to prove a general endpoint existence theorem or to change either obstruction argument.

**Relation to the other handoffs:** This addition is independent of `conformal_converse_agent_handoff.md`. It complements, but does not replace, `inverse_metric_curvature_note.md`. Incorporate those separately. Do not duplicate their proofs here when cross-references suffice.

---

## A. Instructions for integrating the material

### A.1 What is already in the manuscript

Preserve the following existing material, allowing renumbering and consolidation:

- The reference-null but obstructed examples at the start of Section 19, including the infinitely flat example.
- The minimal-graph identity (19.3), and invariance under positive multiplication in (19.4).
- The affine symbols in Proposition 19.1, including its actual displayed matrix (19.5).
- The inverse-metric family in Proposition 19.2.
- The restricted rank-one classification in Proposition 19.3.
- The theorem-level positive-regularity references, with their formulation and strict-threshold qualifications.
- The Klainerman–Rodnianski–Szeftel geometric direction in Section 20.

The new statements below are additions with direct proofs. Do not describe them as results already proved in the current PDF. Do not claim literature priority for these algebraic identities.

### A.2 What to add

The expanded section should contain:

1. The null-cubic factorization and its behavior under a positive scalar multiplier.
2. A polynomial, exterior-product construction encompassing affine and quadratic null-preserving symbols.
3. A gradient-only Lagrangian formulation, including exact divergence-form linearization.
4. Square roots of general quadratic polynomials, not only Lorentz-invariant square roots.
5. An explicit Chaplygin-potential example with its hyperbolicity, null identity, and relation to Proposition 19.2 checked in the original coordinates.
6. The precise overlap between square-root Lagrangians and the existing inverse-metric family; include its rational Lagrangian in the degenerate-ambient branch.
7. The Lagrangian corollary of the existing Lorentz-invariant rank-one classification.
8. A proof that the existing affine example has no gradient-only variational scalar multiplier.
9. A short structural summary distinguishing an algebraic null condition, a variational formulation, and an independently verified curvature identity.

These are not nine pairwise distinct classes. Explaining their overlap is part of the mathematical content.

A workable organization is: general identities; polynomial families and the strengthened affine example; variational families and their graph-metric overlap; the restricted Lorentz-invariant classification; known positive results. Put longer overlap calculations in an appendix only if necessary, retaining the statements and explicit models in Section 19.

### A.3 Scope and notation safeguards

Keep the equation throughout this addition as

\[
q^{\alpha\beta}(d\phi)\phi_{\alpha\beta}=0,
\qquad \alpha,\beta=0,1,2,3.
\]

Do not replace this nonlinear reduced equation by a covariant wave equation without proving the particular identity needed. In particular, a covariant representation of its **linearization** is not automatically a covariant representation of the nonlinear equation.

Every coefficient family must be restricted to an open state neighborhood where the adopted representative has signature \((-+++)\) and \(q^{00}<0\). A small closed ball compactly contained in that neighborhood supplies the uniform constants required in Part II. Positivity of a radicand alone does not guarantee these hypotheses.

Use \(\mathscr L\) for a Lagrangian, \(\mathcal Q\) for a quadratic radicand, and \(\mathcal H_{\alpha\beta}=\phi_{\alpha\beta}\) if a spacetime Hessian is needed. This avoids confusing a radicand with the Hessian tensor in the separate curvature note. Use different notation for the state quotient one-form and the profile amplitude \(\lambda\) from the obstruction proof.

A nonzero constant multiple and an affine function of \(p\) can be added to a Lagrangian in the usual way: the affine addition has zero Hessian, and a nonzero constant multiple does not change its Euler–Lagrange zero set. Nevertheless, choose the overall sign before declaring that its principal matrix has the manuscript's Lorentz-signature convention.

Do not transfer a positive theorem through a transformation that mixes independent and dependent variables without a separate, quantitative Sobolev and Cauchy-surface argument. Do not assert the KRS curvature, flux, or parametrix hypotheses for an example merely because its null cubic vanishes.

---

## B. Manuscript-ready structural identities

### B.1 The cubic quotient and representative choice

Let \(U\subset\mathbb R^4\) be an admissible state neighborhood. Define

\[
Q_p(\xi)=q^{\alpha\beta}(p)\xi_\alpha\xi_\beta,
\qquad
D_\xi=\xi_\gamma\partial_{p_\gamma},
\qquad
\mathcal N(p,\xi)=D_\xi Q_p(\xi).
\tag{NF.1}
\]

In \(D_\xi\), the covector \(\xi\) is held fixed. The all-state nonlinear null condition is

\[
Q_p(\xi)=0\ \Longrightarrow\ \mathcal N(p,\xi)=0
\quad (p\in U).
\tag{NF.2}
\]

It is distinct from the stronger identity \(\mathcal N(p,\xi)=0\) for every \(\xi\), characteristic or not. The stronger identity depends on the scalar representative of the equation.

#### Proposition NF.1 — Null-cubic divisibility

Condition (NF.2) is equivalent to the existence of a unique smoothly state-dependent linear form

\[
\Lambda_p(\xi)=\varpi^\gamma(p)\xi_\gamma
\]

such that

\[
\boxed{\mathcal N(p,\xi)=\Lambda_p(\xi)Q_p(\xi)
\quad\text{for every }\xi.}
\tag{NF.3}
\]

**Proof.** Fix the state. A basis choice for this algebraic calculation puts the quadratic polynomial in the form \(Q=-\tau^2+|z|^2\). Polynomial division of the homogeneous cubic by \(Q\), in the variable \(\tau\), gives

\[
\mathcal N=Q\Lambda+\tau A_2(z)+A_3(z),
\]

where \(\Lambda\) is linear and \(A_j\) is homogeneous of degree \(j\). Evaluation at \(\tau=\pm|z|\) gives

\[
\pm|z|A_2(z)+A_3(z)=0.
\]

Adding and subtracting forces both remainders to vanish identically. Uniqueness follows because multiplication by the nonzero polynomial \(Q\) is injective.

For smooth dependence, put \(h=q^{-1}\) and

\[
T^{\alpha\beta\gamma}
=\frac13\left(
\partial_{p_\gamma}q^{\alpha\beta}
+\partial_{p_\alpha}q^{\beta\gamma}
+\partial_{p_\beta}q^{\gamma\alpha}
\right).
\]

Equality of the cubic polynomials means

\[
T^{\alpha\beta\gamma}
=\frac13\left(
\varpi^\gamma q^{\alpha\beta}
+\varpi^\alpha q^{\beta\gamma}
+\varpi^\beta q^{\gamma\alpha}
\right).
\tag{NF.4}
\]

Contraction in four state dimensions gives

\[
\boxed{\varpi^\gamma=\frac12h_{\alpha\beta}T^{\alpha\beta\gamma}.}
\tag{NF.5}
\]

This is smooth. The basis choice used in polynomial division changes no independent variables in the PDE. ∎

Thus the condition constrains the completely symmetrized state derivative, not each separate derivative of the principal matrix.

The existing rescaling identity (19.4) implies that for \(\widetilde q=cq\), \(c>0\),

\[
\widetilde\Lambda_p(\xi)=\Lambda_p(\xi)+D_\xi\log c.
\tag{NF.6}
\]

In the fixed state coordinates, set \(\boldsymbol\varpi=\varpi^\gamma dp_\gamma\). On a sufficiently small state ball, a positive multiplier with \(\widetilde{\mathcal N}\equiv0\) exists precisely when

\[
d_p\log c=-\boldsymbol\varpi
\tag{NF.7}
\]

is solvable, equivalently when \(\boldsymbol\varpi\) is closed. This is a normalization criterion, not a proof here of a normal form for all nonlinear-null families. The multipliers used below are explicit.

### B.2 A polynomial exterior-product construction

Treat states and covectors as elements of the fixed coordinate space \(\mathbb R^4\), and write

\[
\Omega(p,\xi)=p\wedge\xi,
\qquad
\Omega_{\alpha\beta}=p_\alpha\xi_\beta-p_\beta\xi_\alpha.
\tag{NF.8}
\]

Let \(Q_0\) be a constant admissible Lorentz quadratic form. Let \(\mathfrak B\) be a constant bilinear map on \(\mathbb R^4\times\Lambda^2\mathbb R^4\), and let \(\mathfrak C\) be a constant symmetric bilinear form on \(\Lambda^2\mathbb R^4\).

#### Proposition NF.2 — Polynomial null-preserving families

The symbol

\[
\boxed{
\widetilde Q_p(\xi)=Q_0(\xi)
+\mathfrak B(\xi,p\wedge\xi)
+\mathfrak C(p\wedge\xi,p\wedge\xi)
}
\tag{NF.9}
\]

defines a symmetric principal matrix, polynomial of degree at most two in \(p\), with

\[
\widetilde q(0)=q_0,
\qquad
\widetilde{\mathcal N}(p,\xi)\equiv0.
\tag{NF.10}
\]

It is admissible on a sufficiently small neighborhood of zero.

**Proof.** The expression is homogeneous quadratic in \(\xi\), so polarization defines the symmetric matrix. For fixed \(\xi\),

\[
(p+s\xi)\wedge\xi=p\wedge\xi.
\]

Consequently \(\widetilde Q_{p+s\xi}(\xi)\) is independent of \(s\), and its derivative is precisely \(\widetilde{\mathcal N}\). Admissibility near zero follows from continuity. ∎

This supplies exact null-preserving coefficient perturbations, rather than perturbations satisfying the condition only to a finite order at zero. It does not imply that every such perturbation shares a variational or curvature structure.

The existing matrix (19.5) is obtained with \(Q_0(\xi)=m^{\alpha\beta}\xi_\alpha\xi_\beta\), \(\mathfrak C=0\), and

\[
\mathfrak B(\xi,\Omega)=-2\xi_0\Omega_{01}.
\tag{NF.11}
\]

For minimal graphs, set

\[
X=m^{\alpha\beta}p_\alpha p_\beta,
\quad Y=m^{\alpha\beta}p_\alpha\xi_\beta,
\quad Z=m^{\alpha\beta}\xi_\alpha\xi_\beta.
\]

The positive multiple

\[
\widetilde q_{\rm MS}^{\alpha\beta}
=(1+X)m^{\alpha\beta}-p^\alpha p^\beta
\tag{NF.12}
\]

has symbol \((1+X)Z-Y^2\). It is the choice \(\mathfrak B=0\) and

\[
\mathfrak C(\Omega,\Omega)
=\frac12m^{\alpha\gamma}m^{\beta\delta}
\Omega_{\alpha\beta}\Omega_{\gamma\delta}
=XZ-Y^2.
\tag{NF.13}
\]

Its cubic vanishes for every \(\xi\), whereas the unmultiplied inverse graph metric has the quotient in (19.3). These are two representatives of the same reduced equation.

The construction is naturally related to quadratic line complexes. Cite Ferapontov–Moss for the structural context, not for an unproved four-variable normal-form theorem in this paper. Their detailed eleven-type list concerns three independent variables; their introductory equivalence statement is formulated in dimensions at least three. Neither the three-variable list nor its change-of-variable equivalences automatically gives a fixed-coordinate \(3+1\) Sobolev theory.

### B.3 Strengthen the existing affine example: no variational scalar multiplier

Use the matrix already in the combined manuscript rather than silently replacing it by the spatial variant from the earlier notes:

\[
q_{\rm aff}(p)=
\begin{pmatrix}
-1+2p_1&-p_0&0&0\\
-p_0&1&0&0\\
0&0&1&0\\
0&0&0&1
\end{pmatrix}.
\tag{NF.14}
\]

#### Proposition NF.3 — Nonlinear nullity does not imply a gradient-only variational multiplier

On a connected neighborhood of zero, there is no smooth nonvanishing scalar \(a(p)\) and smooth function \(\mathscr L(p)\) satisfying

\[
a(p)q_{\rm aff}^{\alpha\beta}(p)
=\partial_{p_\alpha p_\beta}\mathscr L(p).
\tag{NF.15}
\]

**Proof.** Hessian compatibility requires

\[
\partial_{p_\gamma}(a q^{\alpha\beta})
=\partial_{p_\alpha}(a q^{\gamma\beta}).
\tag{NF.16}
\]

Since \(q^{22}=1\) and \(q^{\gamma2}=0\) for \(\gamma\ne2\), it follows that \(\partial_{p_\gamma}a=0\) for every \(\gamma\ne2\). Applying the same argument to \(q^{33}=1\), \(q^{23}=0\), gives \(\partial_{p_2}a=0\). Thus \(a\) is constant. But compatibility for \(q^{00}\) and \(q^{10}\) would give

\[
\partial_{p_1}(a q^{00})
=\partial_{p_0}(a q^{10}),
\qquad 2a=-a,
\]

contradicting \(a\ne0\). ∎

The equation is

\[
(-1+2\phi_1)\phi_{tt}
-2\phi_t\phi_{t1}+\Delta_x\phi=0.
\tag{NF.17}
\]

It has a quadratic nonlinearity and an identically vanishing cubic \(\mathcal N\). At \(p=(0,b,0,0)\), the outgoing \(e_1\)-speed is \((1-2b)^{-1/2}\), so its cones vary. The obstruction proof therefore distinguishes compatible self-steepening from arbitrary cone change even in an affine coefficient family.

This proposition rules out the specific representation (NF.15). It does not rule out all reformulations with auxiliary variables, nonlocal variables, explicit coordinate dependence, or transformations mixing the unknown and the independent variables.

**Optional continuity with the earlier notes.** The earlier spatial example can be retained in a brief remark:

\[
q(p)=m^{\alpha\beta}
+2\lambda p_2\,\delta_1^\alpha\delta_1^\beta
-\lambda p_1(\delta_1^\alpha\delta_2^\beta+
\delta_2^\alpha\delta_1^\beta),\qquad\lambda\ne0.
\]

It corresponds to \(\mathfrak B(\xi,\Omega)=-2\lambda\xi_1\Omega_{12}\), giving

\[
-\phi_{tt}+\Delta\phi
+2\lambda(\phi_2\phi_{11}-\phi_1\phi_{12})=0.
\]

The same unused-diagonal-entry argument makes a putative Hessian multiplier constant, after which \(2a\lambda=-a\lambda\) is impossible. This is another explicit member, not a claim of inequivalence to (NF.14) under all transformations.

---

## C. Variational structure and square-root Lagrangians

### C.1 Gradient-only Euler–Lagrange equations

For a smooth gradient-only Lagrangian \(\mathscr L(p)\), its Euler–Lagrange equation is

\[
\partial_\alpha\bigl(\mathscr L_{p_\alpha}(d\phi)\bigr)=0,
\]

or, for smooth fields,

\[
q_{\mathscr L}^{\alpha\beta}(d\phi)\phi_{\alpha\beta}=0,
\qquad
q_{\mathscr L}^{\alpha\beta}
=\mathscr L_{p_\alpha p_\beta}.
\tag{NF.18}
\]

The subscripts denote derivatives in the fixed gradient coordinates, not covariant spacetime derivatives. Assume that this Hessian has the manuscript's hyperbolicity and slicing properties.

Then

\[
Q_{\mathscr L,p}(\xi)=D_\xi^2\mathscr L,
\qquad
\mathcal N_{\mathscr L}(p,\xi)=D_\xi^3\mathscr L.
\tag{NF.19}
\]

#### Proposition NF.4 — Hessian normalization and exact covariant linearization in four dimensions

If \(q_{\mathscr L}\) satisfies the nonlinear null condition, its cubic quotient is

\[
\Lambda_p(\xi)
=\frac12D_\xi\log|\det q_{\mathscr L}(p)|.
\tag{NF.20}
\]

Consequently the positive multiple

\[
\widehat q
=|\det q_{\mathscr L}|^{-1/2}q_{\mathscr L}
\tag{NF.21}
\]

has \(\widehat{\mathcal N}\equiv0\) for every \(\xi\).

Independently of the null condition, the full linearization of (NF.18) about a smooth background is

\[
\partial_\alpha\bigl(q_{\mathscr L}^{\alpha\beta}(d\phi)
\partial_\beta v\bigr)=0.
\tag{NF.22}
\]

For the metric

\[
\widehat h
=|\det q_{\mathscr L}(d\phi)|^{1/2}
q_{\mathscr L}(d\phi)^{-1},
\tag{NF.23}
\]

this equation is exactly \(\Box_{\widehat h}v=0\).

**Proof.** Since \(q_{\mathscr L}\) is a Hessian, the tensor \(T\) in Proposition NF.1 is simply \(\mathscr L_{p_\alpha p_\beta p_\gamma}\). Formula (NF.5) and the derivative-of-determinant identity give

\[
\varpi^\gamma
=\frac12(q_{\mathscr L}^{-1})_{\alpha\beta}
\partial_{p_\gamma}q_{\mathscr L}^{\alpha\beta}
=\frac12\partial_{p_\gamma}\log|\det q_{\mathscr L}|.
\]

The rescaling rule proves (NF.21).

Differentiating the Euler–Lagrange flux proves (NF.22). Equivalently, expanding it produces

\[
q_{\mathscr L}^{\alpha\beta}v_{\alpha\beta}
+\partial_{p_\gamma}q_{\mathscr L}^{\alpha\beta}
\phi_{\alpha\beta}v_\gamma=0,
\]

because the third derivatives of \(\mathscr L\) are completely symmetric. Thus no term of the full linearization has been discarded.

Write \(d=|\det q_{\mathscr L}|^{1/2}\). In four spacetime dimensions, (NF.23) gives

\[
\sqrt{|\det\widehat h|}=d,
\qquad
\widehat h^{-1}=d^{-1}q_{\mathscr L},
\qquad
\sqrt{|\det\widehat h|}\,\widehat h^{-1}=q_{\mathscr L}.
\]

The covariant divergence formula therefore identifies (NF.22) with \(d\Box_{\widehat h}v=0\). ∎

This supplies a concrete structural distinction from Proposition NF.3. It is not an endpoint estimate. In particular, neither the curvature of \(\widehat h\) nor its null flux is controlled by this algebra alone. Also, the nonlinear current is \(\mathscr L_p(d\phi)\), not generally \(q_{\mathscr L}(d\phi)d\phi\); do not infer \(\Box_{\widehat h}\phi=0\) for the original nonlinear field.

### C.2 General square roots of quadratic polynomials

#### Proposition NF.5 — Square-root variational null families

Let

\[
\mathcal Q(p)
=q_*+2\ell^\alpha p_\alpha+A^{\alpha\beta}p_\alpha p_\beta,
\qquad A^{\alpha\beta}=A^{\beta\alpha},
\tag{NF.24}
\]

be positive on a state neighborhood. Let

\[
\mathscr L(p)=\eta\sqrt{\mathcal Q(p)},\qquad\eta\ne0,
\tag{NF.25}
\]

up to an affine addition. Assume \(q_{\mathscr L}=D_p^2\mathscr L\) is admissible there. Then

\[
\boxed{
\mathcal N_{\mathscr L}(p,\xi)
=-\frac{3D_\xi\mathcal Q}{2\mathcal Q}
Q_{\mathscr L,p}(\xi).
}
\tag{NF.26}
\]

Moreover

\[
\boxed{
\widetilde q_{\mathscr L}
=\mathcal Q^{3/2}q_{\mathscr L}
=\eta\left(
\frac{\mathcal Q}{2}D_p^2\mathcal Q
-\frac14d_p\mathcal Q\otimes d_p\mathcal Q
\right)
}
\tag{NF.27}
\]

is polynomial of degree at most two and satisfies
\(\widetilde{\mathcal N}_{\mathscr L}\equiv0\).

**Proof.** Since \(D_\xi^3\mathcal Q=0\),

\[
D_\xi^2\mathscr L
=\eta\left(
\frac{D_\xi^2\mathcal Q}{2\sqrt{\mathcal Q}}
-\frac{(D_\xi\mathcal Q)^2}{4\mathcal Q^{3/2}}
\right),
\]

and

\[
\begin{aligned}
D_\xi^3\mathscr L
&=\eta\left(
-\frac{3(D_\xi\mathcal Q)(D_\xi^2\mathcal Q)}{4\mathcal Q^{3/2}}
+\frac{3(D_\xi\mathcal Q)^3}{8\mathcal Q^{5/2}}
\right)\\
&=-\frac{3D_\xi\mathcal Q}{2\mathcal Q}D_\xi^2\mathscr L.
\end{aligned}
\]

This proves (NF.26). Multiplication by \(\mathcal Q^{3/2}\) cancels the quotient, and differentiating the Hessian gives (NF.27). ∎

No invertibility of the quadratic part \(A\) is assumed. It is the Hessian of \(\sqrt{\mathcal Q}\), not \(A\), that must define an admissible wave symbol. Conversely, a positive \(\mathcal Q\) may have a degenerate or non-Lorentzian Hessian, so the admissibility hypothesis cannot be omitted.

There is an explicit overlap with Proposition NF.2. Set \(v=\ell+Ap\). For \(\eta=1\), the polynomial symbol in (NF.27) is

\[
\widetilde Q_p(\xi)
=\mathcal Q\,A^{\alpha\beta}\xi_\alpha\xi_\beta
-(\ell^\alpha\xi_\alpha+A^{\alpha\beta}p_\alpha\xi_\beta)^2.
\tag{NF.28}
\]

Its constant term is

\[
Q_0(\xi)=q_*A^{\alpha\beta}\xi_\alpha\xi_\beta
-(\ell^\alpha\xi_\alpha)^2.
\]

The remaining terms have the wedge form

\[
\mathfrak B(\xi,\Omega)
=2A^{ij}\ell^k\xi_j\Omega_{ki},
\qquad
\mathfrak C(\Omega,\Omega)
=\frac12A^{ik}A^{jl}\Omega_{ij}\Omega_{kl}.
\tag{NF.29}
\]

Here \(i,j,k,l\) run over all four state coordinates, not just spatial coordinates. A general \(\eta\) multiplies all three pieces. Admissibility of the original Hessian makes this constant term an admissible Lorentz form at zero whenever zero lies in the chosen neighborhood.

Thus the square-root examples have both a variational representative and a polynomial representative with zero cubic. This is a relation between the constructions, not two unrelated classes.

### C.3 Explicit normalized Chaplygin potential

Take

\[
\mathcal Q(p)=1+2p_0+|p_{\rm sp}|^2,
\qquad
\mathscr L(p)=\sqrt{\mathcal Q(p)}.
\tag{NF.30}
\]

Writing \(v=p_{\rm sp}\), its Hessian and polynomial representative are

\[
q_{\mathscr L}(p)
=\mathcal Q^{-3/2}
\begin{pmatrix}
-1&-v^T\\
-v&\mathcal Q I-vv^T
\end{pmatrix},
\qquad
\widetilde q=\mathcal Q^{3/2}q_{\mathscr L}.
\tag{NF.31}
\]

For \(\xi=(\tau,z)\),

\[
\widetilde Q_p(\tau,z)
=\mathcal Q|z|^2-(\tau+v\cdot z)^2.
\tag{NF.32}
\]

This proves Lorentz signature and \(\widetilde q^{00}=-1\) throughout \(\mathcal Q>0\), not merely at zero. The Hessian representative has the same signature and negative time-time coefficient. At zero it equals \(m\). Proposition NF.5 proves the null identity, and \(\widetilde{\mathcal N}\equiv0\).

The explicit reduced equation is

\[
\boxed{
-\phi_{tt}-2\nabla\phi\cdot\nabla\phi_t
+\bigl[(1+2\phi_t+|\nabla\phi|^2)\delta_{ij}
-\phi_i\phi_j\bigr]\phi_{ij}=0.
}
\tag{NF.33}
\]

To identify the normalized fluid interpretation directly, set

\[
n=(1+2\phi_t+|\nabla\phi|^2)^{-1/2},
\qquad u=\nabla\phi.
\]

The Euler–Lagrange flux is \((n,nu)\), so

\[
\partial_t n+\operatorname{div}(nu)=0.
\tag{NF.34}
\]

The defining identity for \(n\) gives

\[
\phi_t+\frac12|u|^2=\frac12(n^{-2}-1).
\]

Taking a spatial gradient, and using irrotationality, gives

\[
\partial_tu+(u\cdot\nabla)u+n^{-3}\nabla n=0.
\tag{NF.35}
\]

This is the pressure law \(\Pi(n)=-n^{-1}\), since \(n^{-1}\nabla\Pi=n^{-3}\nabla n\). Thus (NF.33) is a normalized irrotational Chaplygin-potential equation. The affine shift \(\theta=\phi+t/2\) removes the constant inside its Bernoulli relation; the original perturbation problem remains formulated for \(\phi\).

Cite Jackiw–Polychronakos for the Chaplygin/Born–Infeld/Nambu–Goto context. The calculations above establish the normalization used here without transferring a Cauchy theorem through their changes of parametrization.

**Important overlap with the existing paper.** This model is already in Proposition 19.2 up to a positive scalar multiplier. In that proposition take

\[
G=m,\qquad a=-dt,\qquad\kappa=0.
\]

The resulting metric is

\[
h(p)=
\begin{pmatrix}
-1-2p_0&-v^T\\
-v&I
\end{pmatrix},
\qquad
h^{-1}=\mathcal Q^{-1}\widetilde q,
\qquad
q_{\mathscr L}=\mathcal Q^{-1/2}h^{-1}.
\tag{NF.36}
\]

Multiplication verifies \(h\widetilde q=\mathcal Q I\). Hence this subsection adds an explicit variational and fluid interpretation of an existing algebraic family; it should not be advertised as an unrelated new exception.

---

## D. Relate the Lagrangians to the full inverse-metric family

This subsection is an additional direct calculation, beyond the old structural packet. It prevents redundant or misleading claims about which examples are genuinely outside Proposition 19.2.

Retain the existing notation

\[
h(p)=G+a\otimes p+p\otimes a+\kappa p\otimes p,
\qquad q_h=h^{-1},
\tag{NF.37}
\]

with \(G\) a constant Lorentz matrix and the family admissible near zero. Put

\[
P(p)=G^{\alpha\beta}p_\alpha p_\beta,
\quad r(p)=G^{\alpha\beta}a_\alpha p_\beta,
\quad \delta=\kappa-G^{\alpha\beta}a_\alpha a_\beta,
\]

\[
\tau(p)=1+r(p),\qquad
\mathcal Q_h(p)=\tau(p)^2+\delta P(p).
\tag{NF.38}
\]

Shrink the state neighborhood so that \(\tau(p)>0\) and \(\mathcal Q_h(p)>0\).

#### Proposition NF.6 — Variational representatives of Proposition 19.2

On a sufficiently small neighborhood of zero,

\[
\frac{\det h(p)}{\det G}=\mathcal Q_h(p)>0.
\tag{NF.39}
\]

If \(\delta\ne0\), the Lagrangian

\[
\mathscr L_h(p)=\delta^{-1}\sqrt{\mathcal Q_h(p)}
\tag{NF.40}
\]

satisfies

\[
\boxed{D_p^2\mathscr L_h=\mathcal Q_h^{-1/2}q_h.}
\tag{NF.41}
\]

If \(\delta=0\), the square root in (NF.40) would be affine and does not provide a nondegenerate Lagrangian. Instead, on \(\tau(p)>0\), use

\[
\boxed{
\mathscr L_h(p)=\frac{P(p)}{2\tau(p)},
\qquad
D_p^2\mathscr L_h=\tau(p)^{-1}q_h
=\mathcal Q_h^{-1/2}q_h.
}
\tag{NF.42}
\]

Thus both branches admit a gradient-only variational representative of the same reduced equation. In each branch the multiplier is positive near zero, including when \(\delta<0\).

**Proof.** The matrix determinant lemma for the rank-two update gives

\[
\begin{aligned}
\frac{\det h}{\det G}
&=\det\begin{pmatrix}
1+r&\kappa r+a\cdot G^{-1}a\\
P&1+r+\kappa P
\end{pmatrix}\\
&=(1+r)^2+(\kappa-a\cdot G^{-1}a)P.
\end{aligned}
\tag{NF.43}
\]

For example the update may be written as
\([a,p][p,a+\kappa p]^T\); the order of the displayed two-by-two matrix can be transposed without changing the determinant.

Let \(b=a+\kappa p\) and \(c(p)=\kappa-q_h(b,b)\). From the existing inverse-metric differentiation identity,

\[
D_\xi h=b\otimes\xi+\xi\otimes b,
\qquad
D_\xi q_h=-q_h(D_\xi h)q_h.
\]

It follows that

\[
D_\xi\mathcal Q_h=2\mathcal Q_h q_h(b,\xi),
\qquad
D_\xi c=-2c\,q_h(b,\xi).
\]

Therefore \(c\mathcal Q_h\) is constant; evaluation at zero gives

\[
\boxed{c(p)=\delta/\mathcal Q_h(p).}
\tag{NF.44}
\]

Differentiating \(\sqrt{\mathcal Q_h}\) twice yields

\[
\begin{aligned}
D_\xi^2\sqrt{\mathcal Q_h}
&=\sqrt{\mathcal Q_h}\left[
q_h(b,\xi)^2+D_\xi\{q_h(b,\xi)\}\right]\\
&=\sqrt{\mathcal Q_h}\,c(p)\,q_h(\xi,\xi)
=\frac{\delta}{\sqrt{\mathcal Q_h}}q_h(\xi,\xi).
\end{aligned}
\]

Here \(D_\xi b=\kappa\xi\), and the inverse derivative cancels the squared \(q_h(b,\xi)\) term. Polarization proves (NF.41) when \(\delta\ne0\).

For \(\delta=0\), put \(A_0=G^{-1}a\), \(u_0=G^{-1}p\). Since \(\kappa=a\cdot G^{-1}a\),

\[
h=(I+A_0p^T)^T G(I+A_0p^T),
\qquad \det(I+A_0p^T)=\tau(p).
\]

The inverse is

\[
q_h=G^{-1}
-\frac{A_0u_0^T+u_0A_0^T}{\tau}
+\frac{P\,A_0A_0^T}{\tau^2}.
\tag{NF.45}
\]

Directly differentiating \(P/(2\tau)\) gives \(\tau^{-1}\) times (NF.45), proving (NF.42). These are matrix and state-derivative identities, not an unexamined coordinate change of the Cauchy problem. ∎

The rational branch is a useful additional example. It should not be omitted by incorrectly applying the singular prefactor \(\delta^{-1}\) at \(\delta=0\). For \(a=0\), this branch has \(\kappa=0\) and reduces to the constant-coefficient quadratic Lagrangian \(P/2\).

#### Corollary NF.7 — Every admissible square-root quadratic above is locally represented in Proposition 19.2

Assume zero is in the state neighborhood in Proposition NF.5. Dividing the radicand by its positive value at zero and adjusting \(\eta\), arrange

\[
\mathcal Q=1+2\ell\cdot p+A(p,p),
\qquad \mathscr L=\eta\sqrt{\mathcal Q}.
\]

Let

\[
M=q_{\mathscr L}(0)=\eta(A-\ell\ell^T),
\quad G=M^{-1},
\quad a=G\ell,
\quad \delta=\eta^{-1},
\quad \kappa=\delta+\ell^T G\ell.
\tag{NF.46}
\]

Then the inverse-metric family (NF.37) satisfies

\[
\mathcal Q_h=\mathcal Q,
\qquad
q_h=\sqrt{\mathcal Q}\,q_{\mathscr L}.
\tag{NF.47}
\]

**Proof.** The assumed Hessian is nondegenerate, so \(G\) is defined. Also \(G^{-1}a=\ell\), and \(\kappa-a\cdot G^{-1}a=\delta\). Hence

\[
\mathcal Q_h=(1+\ell\cdot p)^2+\eta^{-1}p^TMp
=1+2\ell\cdot p+A(p,p).
\]

Apply Proposition NF.6, noting \(\delta^{-1}\sqrt{\mathcal Q_h}=\eta\sqrt{\mathcal Q}\). The identity holds on a sufficiently small neighborhood where the matrices remain admissible. ∎

This corollary includes degenerate quadratic parts \(A\), such as the Chaplygin example. It explains exactly why the new Lagrangian discussion expands the structural understanding of the paper without asserting that all these models lie outside its original inverse-metric proposition.

A related useful normalization is

\[
\widetilde q_h=\mathcal Q_h q_h,
\qquad \widetilde{\mathcal N}_h\equiv0.
\tag{NF.48}
\]

Indeed (19.7) gives the quotient \(-2q_h(b,\xi)=-D_\xi\log\mathcal Q_h\). The positive multiplier \(\mathcal Q_h\) cancels it. For \(\delta\ne0\), its polynomial character follows from the square-root formula. For \(\delta=0\), multiply (NF.45) by \(\tau^2\) to see the polynomial directly.

**Geometric qualification.** The ambient constant block matrix

\[
\begin{pmatrix}G&a\\a^T&\kappa\end{pmatrix}
\]

has Schur complement \(\delta\). Because \(G\) has one negative eigenvalue, the ambient matrix has one negative direction if \(\delta>0\), two if \(\delta<0\), and is degenerate if \(\delta=0\). This is an algebraic signature statement. It does not identify all these fixed-coordinate Cauchy problems with the standard timelike minimal-graph theorem.

For \(G=m\), \(a=0\), \(\kappa>0\), constant field rescaling gives the standard minimal-graph equation. Retain \(G=m\) explicitly in that claim; rescaling the field alone does not turn a general constant \(G\) into \(m\) in the original coordinates.

---

## E. Lagrangian corollary of the existing Lorentz-invariant classification

Keep the proof of current Proposition 19.3. Append the following corollary rather than giving a second proof of the principal-symbol classification.

Let

\[
s=m^{\alpha\beta}p_\alpha p_\beta,
\qquad \mathscr L(p)=\ell(s).
\]

Its principal matrix is

\[
q_{\mathscr L}^{\alpha\beta}
=2\ell'(s)m^{\alpha\beta}
+4\ell''(s)p^\alpha p^\beta.
\tag{NF.49}
\]

Assume the nondegenerate admissible branch near zero and choose the overall sign so \(\ell'(0)>0\).

#### Corollary NF.8 — The regular Lorentz-invariant Lagrangian subcase

On an attained interval of \(s\)-values about zero, the all-state nonlinear null condition is equivalent to

\[
\boxed{\ell'\ell'''=3(\ell'')^2.}
\tag{NF.50}
\]

Its solutions are

\[
\ell(s)=\ell_0+a_0s\quad(\kappa=0),
\]

or

\[
\boxed{
\ell(s)=\ell_0+\frac{2a_0}{\kappa}
\left(\sqrt{1+\kappa s}-1\right),
\quad\kappa\ne0,\quad a_0>0.
}
\tag{NF.51}
\]

The state neighborhood must remain admissible and satisfy \(1+\kappa s>0\).

**Proof.** The ratio in the existing rank-one proposition is

\[
f(s)=\frac{2\ell''(s)}{\ell'(s)}.
\]

The ODE \(f'=f^2\) becomes exactly (NF.50). Its solution has

\[
f(s)=-\frac{\kappa}{1+\kappa s},
\qquad
\ell'(s)=a_0(1+\kappa s)^{-1/2}.
\]

Integration proves (NF.51), with the affine limit at \(\kappa=0\). ∎

Up to the positive factor \(2\ell'\), these are the principal matrices

\[
m^{\alpha\beta}
-\frac{\kappa p^\alpha p^\beta}{1+\kappa s}.
\tag{NF.52}
\]

The case \(\kappa=0\) is linear; \(\kappa>0\) is the ordinary minimal-graph branch after constant field rescaling; \(\kappa<0\) is another algebraically admissible branch near zero, not a theorem-level identification with the usual one-time ambient problem.

The restricted canonical/DBI discussion in Mukohyama–Namba–Watanabe is appropriate context. Their planar-simple-wave criterion must not be quoted as a general multidimensional regularity theorem. The direct calculation above uses the manuscript's invariant \(s=m^{\alpha\beta}p_\alpha p_\beta\), which differs from common physics conventions for \(X\) by signs or factors.

The regularity and nondegeneracy hypotheses exclude the superficially similar homogeneous radicand \(\ell(s)=\sqrt{|s|}\). Where smooth, it is homogeneous of degree one in \(p\), so its Hessian annihilates \(p\) and is degenerate; it is also not smooth at the zero state. It is not an omitted admissible wave family under the hypotheses of Part II.

This corollary classifies only the displayed \(\ell(s)\) ansatz. Do not turn it into a classification of all gradient-only Lagrangians or all maps \(p\mapsto q(p)\).

---

## F. Structural summary and the link to Section 20

A short summary table can prevent the examples from looking like an undifferentiated list:

| Construction | Structure proved here | Relation to the other examples |
|---|---|---|
| \(q=c(p)Q_0\) | Fixed cone; reduced equation becomes linear after division | Trivial baseline, not a changing-cone exception |
| Affine symbols with \(C^{(\alpha\beta\gamma)}=0\) | Identically zero cubic; changing cones allowed | Included in the polynomial construction; matrix (19.5) has no gradient-only variational scalar multiplier |
| Exterior-product polynomial construction | Exact null-preserving affine and quadratic coefficient perturbations | Contains affine examples and polynomial representatives of square-root and graph examples; no variational structure asserted for a general member |
| \(\mathscr L=\eta\sqrt{\mathcal Q(p)}\), \(\deg\mathcal Q\le2\) | Hessian principal matrix, all-state nullity, polynomial normalization, exact divergence-form linearization | Locally a positive multiple of a member of Proposition 19.2; includes minimal surface and the explicit Chaplygin model |
| Inverse-metric graph family | Existing null identity; square-root or rational variational representative | Distinguished graph metric can also carry the separately proved Gauss-type curvature identity |
| Regular Lorentz-invariant \(\ell(s)\) | Affine or square-root form within the stated ansatz | A restricted classification, not a classification of the full null class |

Use the following substance for the concluding structural paragraph:

> The all-state nonlinear null condition permits a substantially larger class than conformal dependence on a fixed metric. Minimal graphs are a distinguished regular Lorentz-invariant example, but anisotropic polynomial symbols, including examples without a gradient-only variational scalar multiplier, satisfy the same null test. Square-root Lagrangians exhibit additional structure: an Euler–Lagrange flux, a divergence-form linearization, and an explicit overlap with the graph inverse-metric family. These distinctions identify different starting points for a positive theory; the obstruction theorem establishes no general sufficiency implication among them.

For the geometric program, Proposition NF.4 supplies an exact covariant operator for the **full variational linearization**. It does not supply rough optical geometry, null curvature flux, an admissible parametrix error, or the multilinear and stability estimates required in Section 20.

If the separate curvature note is incorporated, cross-reference its identity for the specific graph representative:

\[
R_{\alpha\beta\gamma\delta}[h]
=c(p)\left(
\mathcal H_{\alpha\gamma}\mathcal H_{\beta\delta}
-\mathcal H_{\alpha\delta}\mathcal H_{\beta\gamma}
\right),
\qquad
c(p)=\frac{\delta}{\mathcal Q_h(p)}.
\tag{NF.53}
\]

The sign convention and proof belong to that note. Formula (NF.44) identifies its coefficient. In particular, the \(\delta=0\) branch is flat for that representative wherever it is nondegenerate, but this observation by itself is not a fixed-coordinate endpoint solution theorem.

The graph metric and the natural variational linearization metric should not be conflated. With the normalized Lagrangians in Proposition NF.6,

\[
q_{\mathscr L}=\mathcal Q_h^{-1/2}q_h,
\qquad
\widehat h=|\det G|^{-1/2}\mathcal Q_h^{-1}h.
\tag{NF.54}
\]

Indeed \(\det q_{\mathscr L}=(\det G)^{-1}\mathcal Q_h^{-3}\) in four dimensions, so (NF.54) follows from (NF.23). Although the reduced equation has not changed, this nonconstant conformal factor changes curvature. Do not copy the Gauss identity (NF.53) to \(\widehat h\) without the conformal-curvature terms. Choosing the favorable representative and estimating the complete linearized equation are separate parts of the geometric analysis.

Keep the positive outlook focused on equation-specific curvature and source propagation, null flux, rough optical functions, KRS-type parametrices and multilinear estimates, and approximation-uniform stability. Do not claim that variational structure is necessary for endpoint well-posedness, or that the all-state null condition is sufficient. No attainable lower endpoint is fixed by the structural computations in this handoff.

---

## G. Literature and attribution instructions

The mathematical proofs in Sections B–F are supplied here as direct derivations. The current PDF is the source for its definitions, compatible-state speed identity, existing examples, and obstruction statements. The following external sources supply narrowly identified historical and structural context.

**Ferapontov–Moss.** *Linearly degenerate PDEs and quadratic line complexes*, arXiv:1204.2777v1. Relevant locations: introduction, printed pages 2–3, especially the symmetrized condition (3) and the sentence following it about dimension; Section 2.3, Theorem 1, printed page 7. The eleven-type classification is for three independent variables. Cite this source for the line-complex connection, not for a four-variable fixed-Sobolev positive theorem.

**Mukohyama–Namba–Watanabe.** *Is the DBI scalar field as fragile as other \(k\)-essence fields?*, arXiv:1605.06418v2. Relevant locations: Section III, equations (26)–(29), and Appendix A on the completely exceptional condition. The source's conclusion concerns generic planar simple waves in its stated class. The Lagrangian ODE (NF.50) and the manuscript's sign conventions are derived explicitly above.

**Jackiw–Polychronakos.** *Fluid Dynamical Profiles and Constants of Motion from d-Branes*, arXiv:hep-th/9902024v1. Relevant locations: Section III, equations (3.5)–(3.9), (3.16)–(3.17), and (3.36)–(3.37); Section IV discusses the different Nambu–Goto parametrizations. Cite for the Chaplygin and scalar Born–Infeld context. The explicit normalization, inverse-metric identification, and hyperbolicity checks in (NF.30)–(NF.36) are provided here.

Keep the existing KRS reference for Section 20. There is no need to repeat the already stated positive-regularity thresholds inside each algebraic example.

Suggested BibTeX entries, using preprints to avoid unverified publication metadata:

```bibtex
@misc{FerapontovMoss2012,
  author        = {Ferapontov, E. V. and Moss, J.},
  title         = {Linearly degenerate {PDEs} and quadratic line complexes},
  year          = {2012},
  eprint        = {1204.2777},
  archivePrefix = {arXiv},
  primaryClass  = {math.DG},
  url           = {https://arxiv.org/abs/1204.2777}
}

@misc{MukohyamaNambaWatanabe2016,
  author        = {Mukohyama, Shinji and Namba, Ryo and Watanabe, Yota},
  title         = {Is the {DBI} scalar field as fragile as other
                   {$k$}-essence fields?},
  year          = {2016},
  eprint        = {1605.06418},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th},
  url           = {https://arxiv.org/abs/1605.06418}
}

@misc{JackiwPolychronakos1999,
  author        = {Jackiw, R. and Polychronakos, A. P.},
  title         = {Fluid Dynamical Profiles and Constants of Motion
                   from d-Branes},
  year          = {1999},
  eprint        = {hep-th/9902024},
  archivePrefix = {arXiv},
  url           = {https://arxiv.org/abs/hep-th/9902024}
}
```

### G.1 Required verification and deliverables

Before finalizing the edit, check the coefficient identities by hand and, where useful, symbolically. In particular verify the factor \(1/2\) in the four-dimensional quotient formula; the powers \(\mathcal Q^{3/2}\) and \(|\det q_{\mathscr L}|^{-1/2}\) in the different normalizations; the off-diagonal signs in the Chaplygin matrix; the positive multipliers in both branches of Proposition NF.6; the \(\ell'\ell'''=3(\ell'')^2\) ODE; and the scalar-multiplier contradiction for the **actual** affine example (19.5). Symbolic checks supplement the displayed proofs; they do not replace them.

Return the updated manuscript sources and compiled PDF, a brief change log, and a proposition/reference map from the old Section 19 to the new numbering. Resolve references to the separate curvature note only if its proof has actually been inserted. Preserve both approximation classes and all obstruction theorem hypotheses unchanged.

The final exposition must explicitly separate: existing manuscript results; newly inserted algebraic propositions proved in the paper; external literature context; and open analytic tasks. It must not present the catalogue as exhaustive or its members as pairwise inequivalent.
