# Agent handoff: add the conformal converse to the current endpoint paper

## Task and target

Revise the existing manuscript **“Endpoint obstructions and nonlinear null structure for scalar quasilinear waves”**, in the version represented by `endpoint-obstructions.pdf`, dated 30 September 2026, 33 pages.

This is a targeted revision of the already combined paper, not an instruction to merge the original two drafts again. Find the corresponding TeX sources in the project and edit those sources. The numbered locations below refer to the supplied PDF before revision; use existing LaTeX labels and add semantic labels rather than hard-coding the final numbering.

Add the conformal positive converse, with its complete endpoint proof, and update the paper's description of its scalar-dependent conclusion. The new result turns necessary conformality into an exact characterization of **universal proper endpoint solvability** for the covariant scalar class. It does not establish sufficiency of the derivative-dependent nonlinear null condition.

The proof below is additional material, not a result already present in the current PDF. Keep the distinctions between the existing results and the new addition explicit while editing.

### Scope to preserve

- Part I concerns precisely the full covariant equation (2.2), including its connection terms. Part II concerns precisely the reduced homogeneous equation (12.1). Do not interchange them.
- Preserve Definitions 2.1 and 12.1, including the exact original-data mollifications, common compact time intervals, admissible ranges, and distributional convergence requirements. The scalar property is now named \(P_{A2}\), not \(P_A\).
- Retain \(P_{A2}\) and \(P_{A3}\) on every negative approximation-limit conclusion. The new uniqueness result is for the conformal subclass only; it does not remove either hypothesis from an obstruction theorem.
- Keep the original spacetime coordinates, general lapse and shift, and inhomogeneous Sobolev spaces on \(\mathbb R^3\).
- Retain the geometric Klainerman–Rodnianski–Szeftel orientation of Section 20. Do not introduce a different positive-theory methodology. The new scalar theorem uses an exact linearization, independently of that derivative-dependent research program.
- Keep the existing positive minimal-surface results as bibliographic context only. Remove the methodological sentence in the first paragraph of Section 19.3 that discusses the proof of reference [1] and cites its Theorem 1.4. Retain its Theorem 1.3, the strict \(s>11/4\) threshold, and the solution-class qualifications. Do not replace a strict threshold by an attained endpoint.
- Do not claim a new general nonlinear-null classification or a positive endpoint theorem for all nonlinear-null derivative-dependent equations.

## 1. Placement in this manuscript

Use the following organization, unless the source's existing labels make a very small adjustment preferable.

**In Section 2:** retain Theorems 2.2–2.3 and the current necessary-condition Corollary 2.4. Immediately afterward, announce the positive theorem below as a new theorem, provisionally **Theorem 2.5**, and the characterization as a new corollary, provisionally **Corollary 2.6**. The latter may contain both its small-data and all-admissible-data assertions. The current Corollary 2.4 remains the short necessary-condition statement; its proof in Section 9 need not be rewritten.

Suggested labels:

```tex
\label{thm:conformal-endpoint-positive}
\label{cor:conformal-endpoint-characterization}
\label{sec:conformal-endpoint-converse}
\label{eq:scalar-densitized-weak}
\label{eq:conformal-linearization}
\label{eq:conformal-transformed-data}
```

**At the end of the current Section 11:** replace the paragraph beginning “Finally, conformality near zero is a necessary condition...” and insert a subsection **“Conformal endpoint well-posedness”** containing the proof below and the characterization proof. Rename Section 11, for example, **“Reference-state structure, solution classes, and the conformal converse.”** This placement keeps the numbering of Sections 12–20 unchanged. Put the new result in the main text, not an appendix.

The subsection may refer back to the theorem statement in Section 2 rather than repeating it in full. Its preliminary product and composition estimates may be incorporated into the proof or stated as a short lemma.

## 2. Clarify the scalar distributional formulation

Immediately before or within the proper-solution paragraph of Definition 2.1, specify the following convention. This clarifies the equation already intended; it does not alter the approximation property or any negative proof.

For fields with the regularity (2.5), the distributional meaning of (2.2) is its densitized divergence form:

$$
\partial_a\bigl(\omega(u)q^{ab}(u)\partial_bu\bigr)=0,
\qquad \omega(z)=\sqrt{|\det g(z)|}.
\tag{C1}
$$

Equivalently,

$$
\int_{(0,T)\times\mathbb R^3}
\omega(u)q^{ab}(u)\partial_bu\,\partial_a\zeta\,dt\,dx=0
\quad\text{for every }\zeta\in C_c^\infty((0,T)\times\mathbb R^3).
\tag{C2}
$$

Use this identity at rough regularity; do not define the equation by multiplying an arbitrary distribution by the nonsmooth prefactor \(\omega(u)^{-1}\). For smooth fields this is exactly (2.2), since \(\omega>0\).

In the obstruction proofs no equation for the distributional limit was used, so this clarification changes none of their arguments. Do not impose this scalar weak formulation on Part II.

## 3. Positive theorem to add

### Theorem: conformal endpoint well-posedness and proper approximation

Under the assumptions of Section 2, suppose an open interval \(J\) containing zero satisfies

$$
J\subset I,\qquad
 g(z)=\vartheta(z)g_\circ\quad(z\in J),
\qquad g_\circ=g(0),\quad \vartheta\in C^\infty(J),\quad \vartheta>0.
\tag{C3}
$$

In particular \(\vartheta(0)=1\). Let \((F,G)\) be compactly supported \(H^2(\mathbb R^3)\times H^1(\mathbb R^3)\) data, with the values of \(F\) contained in a compact interval \(K\) lying in \(J\) and containing zero.

There are \(T>0\), a compact interval \(K_*\) lying in \(J\), and a solution

$$
u\in\mathcal X_T
:=C([0,T];H^2(\mathbb R^3))\cap C^1([0,T];H^1(\mathbb R^3))
\tag{C4}
$$

Here \(\mathcal X_T\) carries the norm

$$
\|u\|_{\mathcal X_T}:=\sup_{0\le t\le T}
\bigl(\|u(t)\|_{H^2}+\|u_t(t)\|_{H^1}\bigr).
$$

The field solves (C1), with initial data \((F,G)\) and all its values in \(K_*\). The solution is unique among solutions in this endpoint class with the same traces while the compared solutions remain in compact subintervals of \(J\). Near each fixed datum, the solution map is locally Lipschitz into \(\mathcal X_T\), on a common positive interval and with a common compact range.

For the fixed nonnegative mollifier in Definition 2.1, let

$$
F_\epsilon=\rho_\epsilon*F,\qquad
G_\epsilon=\rho_\epsilon*G.
\tag{C5}
$$

For every sufficiently small \(\epsilon\), these exact data have a smooth solution \(u_\epsilon\) on the same interval \([0,T]\), with values in \(J\), and

$$
\sup_{0\le t\le T}
\left(\|u_\epsilon(t)-u(t)\|_{H^2}
+\|\partial_tu_\epsilon(t)-\partial_tu(t)\|_{H^1}\right)\longrightarrow0.
\tag{C6}
$$

Thus \(u\) satisfies \(P_{A2}\) and is a proper endpoint solution in Definition 2.1. Higher integer Sobolev regularity persists on the same interval; smooth compact data give smooth solutions.

Moreover, there exist \(\delta_*>0\) and \(T_*>0\), depending only on a fixed conformal neighborhood and its coefficients, such that every compact datum with

$$
\|F\|_{H^2}+\|G\|_{H^1}<\delta_*
\tag{C7}
$$

has such a solution on \([0,T_*]\), with a common compact field range. Neither the time nor the smallness threshold needs to depend on the spatial support of the data.

Compact support is needed here only to match Definition 2.1. The endpoint construction and dependence statement also hold for general \(H^2\times H^1\) data with the same compact field-range hypothesis; do not silently redefine \(P_{A2}\) for those more general data.

## 4. Complete proof for the new subsection

The symbols `C1`, `C2`, etc. are temporary labels in this handoff. Convert them to the manuscript's ordinary equation environments and semantic cross-references.

### Step 1. Exact change of dependent variable

Write

$$
q_\circ=g_\circ^{-1},\qquad
\omega_\circ=\sqrt{|\det g_\circ|},\qquad
\mathcal H(z)=\int_0^z\vartheta(r)\,dr.
\tag{C8}
$$

The notation \(\mathcal H\) avoids confusion with the logarithmic primitive \(H_0\) in Part II. Since \(\mathcal H'=\vartheta>0\), the map \(\mathcal H:J\to \mathcal H(J)\) is a smooth increasing diffeomorphism. Denote its inverse by \(\Psi\). Both maps take zero to zero.

There are four spacetime dimensions, so

$$
\omega(z)=\vartheta(z)^2\omega_\circ,
\qquad q^{ab}(z)=\vartheta(z)^{-1}q_\circ^{ab}.
\tag{C9}
$$

Consequently the flux satisfies

$$
\omega(u)q^{ab}(u)\partial_bu
=\omega_\circ q_\circ^{ab}\vartheta(u)\partial_bu
=\omega_\circ q_\circ^{ab}\partial_b\mathcal H(u).
\tag{C10}
$$

For smooth fields this yields

$$
\boxed{\displaystyle
\Box_{g(u)}u=\vartheta(u)^{-2}\Box_{g_\circ}\mathcal H(u).
}
\tag{C11}
$$

The exponent is \(-2\). At endpoint regularity we use the flux identity (C10), justified by the Sobolev chain rule, rather than multiplying distributions in (C11).

The transformed Cauchy problem is therefore

$$
\Box_{g_\circ}w=0,\qquad
w(0)=\mathcal H(F),\qquad
w_t(0)=\vartheta(F)G.
\tag{C12}
$$

The desired field is \(u=\Psi(w)\) while the values of \(w\) lie in \(\mathcal H(J)\). Only the dependent variable is changed. No coordinate normalization is made, and no additional quadratic source has been introduced.

### Step 2. Endpoint composition and multiplication

On a bounded \(H^2\) set with values in a fixed compact interval, composition by a smooth function \(A\) with \(A(0)=0\) is locally Lipschitz from \(H^2\) to itself. To see this, use

$$
\nabla A(f)=A'(f)\nabla f,
\qquad
\nabla^2 A(f)=A'(f)\nabla^2f+A''(f)\nabla f\otimes\nabla f.
\tag{C13}
$$

The embeddings \(H^2\hookrightarrow L^\infty\) and \(H^1\hookrightarrow L^4\) in three spatial dimensions bound these terms. The zero-order bound follows from \(|A(f)|\le C|f|\). Subtracting the formulas for two functions, using the bounded coefficient derivatives and \(H^2\hookrightarrow L^\infty\), gives local Lipschitz continuity. The relevant coefficient functions may first be extended smoothly from the compact chart.

Also,

$$
\|ab\|_{H^1}\le C\|a\|_{H^2}\|b\|_{H^1}.
\tag{C14}
$$

Indeed,

$$
\|ab\|_2\le\|a\|_\infty\|b\|_2,
\qquad
\|\nabla(ab)\|_2
\le\|a\|_\infty\|\nabla b\|_2
+\|\nabla a\|_3\|b\|_6.
$$

Here \(\nabla a\) belongs to \(L^3\) and \(b\) to \(L^6\) by the stated Sobolev regularities.

Coefficients such as \(\vartheta(F)\) have nonzero constant parts and need not themselves belong to \(H^2(\mathbb R^3)\). Decompose

$$
\vartheta(F)=\vartheta(0)+[\vartheta(F)-\vartheta(0)],
\tag{C15}
$$

and apply (C14) to the bracket. Treat \(\Psi'(w)\) in the same way. We obtain local Lipschitz continuity of

$$
(F,G)\longmapsto(\mathcal H(F),\vartheta(F)G),
\qquad
(w,v)\longmapsto(\Psi(w),\Psi'(w)v)
\tag{C16}
$$

in \(H^2\times H^1\), on bounded sets with fixed compact charts.

The normalizations \(\mathcal H(0)=\Psi(0)=0\) ensure that composition does not introduce a constant background at spatial infinity. No \(L^\infty\) bound on \(G\) is assumed.

### Step 3. The constant-coefficient wave equation with shift

The assumption \(q_\circ^{00}<0\) does not imply that the spatial block \(q_\circ^{ij}\) is positive definite. Use the Schur complement instead.

Set

$$
c^i=\frac{q_\circ^{0i}}{q_\circ^{00}},\qquad
\mathfrak a^{ij}=c^ic^j-\frac{q_\circ^{ij}}{q_\circ^{00}}.
\tag{C17}
$$

The Lorentz signature and the negative `00` pivot imply that

$$
S^{ij}=q_\circ^{ij}-\frac{q_\circ^{0i}q_\circ^{0j}}{q_\circ^{00}}
$$

is positive definite. Hence \(\mathfrak a=-S/q_\circ^{00}\) is positive definite, and

$$
q_\circ^{ab}\partial_{ab}
=q_\circ^{00}\left((\partial_t+c\cdot\nabla)^2
-\mathfrak a^{ij}\partial_i\partial_j\right).
\tag{C18}
$$

The associated conserved derivative energy, summed through one spatial derivative, is

$$
\mathscr E_1[w](t)
=\frac12\sum_{|I|\le1}\int_{\mathbb R^3}
\left(
|(\partial_t+c\cdot\nabla)\partial_x^I w|^2
+\mathfrak a^{ij}\partial_i\partial_x^I w\,
\partial_j\partial_x^I w
\right)dx.
\tag{C19}
$$

It controls \(\nabla w\) in \(H^1\) and \(w_t\) in \(H^1\), because the transport derivative differs from \(w_t\) by a constant linear combination of spatial derivatives. Recover the missing zero-order term from

$$
\|w(t)\|_2\le\|w(0)\|_2+\int_0^t\|w_t(s)\|_2\,ds.
$$

Fourier solution of the constant-coefficient equation, followed by completion in this energy, gives a unique global linear solution and the finite-time estimate

$$
\sup_{0\le t\le T}
\left(\|w(t)\|_{H^2}+\|w_t(t)\|_{H^1}\right)
\le C_{g_\circ,T}
\left(\|w(0)\|_{H^2}+\|w_t(0)\|_{H^1}\right).
\tag{C20}
$$

The same estimate holds for differences. This argument uses the original coordinates and does not require \(\partial_t\) to be timelike.

### Step 4. Construct the endpoint field and control its range

The transformed data in (C12) are in \(H^2\times H^1\) by Step 2. Solve the linear equation globally in time.

The initial values \(\mathcal H(F)\) belong to the compact interval \(\mathcal H(K)\) in the open interval \(\mathcal H(J)\). Choose a larger compact interval \(K_w\) in \(\mathcal H(J)\) with \(\mathcal H(K)\) in its interior. Strong continuity of the linear solution gives

$$
w(t)\longrightarrow\mathcal H(F)
\quad\text{in }H^2\hookrightarrow L^\infty
\quad(t\downarrow0).
\tag{C21}
$$

Thus there is \(T>0\) on which the entire range of \(w\) lies inside \(K_w\), with a positive margin to its boundary. Define

$$
u=\Psi(w),\qquad
u_t=\Psi'(w)w_t=\frac{w_t}{\vartheta(u)}.
\tag{C22}
$$

The composition and product estimates imply \(u\in \mathcal X_T\), with the prescribed initial traces and values in \(\Psi(K_w)\), a compact subinterval of \(J\).

For completeness, the time chain rule can be justified by smoothly approximating the linear data. Estimate (C20) gives uniform convergence in the endpoint norm, hence uniform convergence of the fields in \(L^\infty\). All sufficiently close approximations remain in a slightly larger fixed inverse chart. Step 2 then passes both \(\Psi(w_n)\) and \(\Psi'(w_n)(w_n)_t\) to their respective limits in \(C_tH^2\) and \(C_tH^1\). This proves the time derivative formula without assuming differentiability into \(H^2\).

The first-derivative flux identity (C10) now holds distributionally and converts the linear equation to (C1). There is no unidentified nonlinear weak limit.

The constructed solution also satisfies \(u_tt\in C_tL^2\), if that observation is useful for reconciling the smooth and expanded formulations: \(w_tt\in C_tL^2\) follows from the linear equation, and

$$
u_{tt}=\Psi'(w)w_{tt}+\Psi''(w)w_t^2\in C_tL^2,
$$

since \(w_t\in C_tH^1 \to  C_tL^4\). This is a consequence, not an extra hypothesis on the data.

For a fixed large datum the time here is obtained from its actual continuity at zero. Do not infer uniform strong continuity of the linear group over an arbitrary bounded \(H^2\times H^1\) set. A neighborhood of the fixed datum is handled by stability in Step 6.

### Step 5. Verify exactly the mollifications in Definition 2.1

Use the original mollifications (C5) and solve the linear equation with data

$$
w_\epsilon(0)=\mathcal H(F_\epsilon),\qquad
(w_\epsilon)_t(0)=\vartheta(F_\epsilon)G_\epsilon.
\tag{C23}
$$

Nonnegativity of \(\rho\) and convexity of the interval \(K\) keep all values of \(F_\epsilon\) in \(K\). Both transformed data are smooth and compactly supported. Since convolution converges strongly at the endpoint, Step 2 gives convergence of these transformed data in \(H^2\times H^1\). Estimate (C20) implies

$$
(w_\epsilon,(w_\epsilon)_t)\longrightarrow(w,w_t)
\quad\text{in }C([0,T];H^2\times H^1).
\tag{C24}
$$

The uniform range margin from Step 4, together with \(H^2\hookrightarrow L^\infty\), keeps all sufficiently small-\(\epsilon\) linear solutions in a common compact inverse chart on this same interval. Set

$$
u_\epsilon=\Psi(w_\epsilon).
\tag{C25}
$$

These fields are smooth solutions of the original covariant equation, take values in \(J\subset I\), and have exactly the required initial data:

$$
u_\epsilon(0)=F_\epsilon,\qquad
\partial_tu_\epsilon(0)
=\frac{\vartheta(F_\epsilon)G_\epsilon}{\vartheta(F_\epsilon)}
=G_\epsilon.
\tag{C26}
$$

The inverse map in (C16) gives (C6). In particular the full sufficiently small mollification family converges strongly on a common interval. Restrict to any \(0<\tau<T\) and choose any sequence \(\epsilon_j \downarrow 0\) to obtain exactly \(P_{A2}\).

**Do not mollify the transformed data first.** In general, \(\rho_\epsilon*\mathcal H(F)\) is not \(\mathcal H(\rho_\epsilon*F)\), and the same issue applies to the velocity. Inverting a solution with the former data would not give the original-data mollifications specified in Definition 2.1.

### Step 6. Uniqueness, dependence, and smooth persistence

Let \(\widetilde u\) be another endpoint solution of (C1), with the same traces, whose values stay in a compact subinterval of \(J\). Step 2 and the chain rule put \(\mathcal H(\widetilde u)\) in the linear endpoint class. By (C10) it solves the same constant-coefficient linear equation with the same initial data as \(w\). Linear uniqueness gives \(\mathcal H(\widetilde u)=w\), hence \(\widetilde u=u\).

This uniqueness proof does not assume \(P_{A2}\) for the competing solution, but it does use conformality on the full range being compared and the endpoint weak formulation. It proves no weak–strong uniqueness statement for a nonconformal family.

For data near the fixed datum, the first map in (C16) and the difference estimate (C20) keep the linear solutions uniformly close to \(w\) on \([0,T]\). The same compact inverse chart remains valid. The second map in (C16) yields, on a sufficiently small bounded neighborhood,

$$
\|u-\widetilde u\|_{\mathcal X_T}
\le C\left(\|F-\widetilde F\|_{H^2}
+\|G-\widetilde G\|_{H^1}\right).
\tag{C27}
$$

Thus the time is common on that neighborhood and the solution map is locally Lipschitz in the endpoint topology.

For each integer \(r\ge 2\), smooth composition and multiplication preserve \(H^r\times H^{r-1}\) on the same compact charts; use that \(H^{r-1}\) is an algebra when \(r\ge 3\), with Step 2 treating \(r=2\). The linear equation preserves the corresponding regularity. The time is still determined by the endpoint range argument. Higher regularity therefore persists on the same interval, and smooth compact data give smooth solutions.

### Step 7. Uniform local solvability for small data

Fix any finite \(T_*>0\), for example \(T_*=1\). Choose \(b>0\) so that \([-2b,2b]\) lies compactly inside \(\mathcal H(J)\). For sufficiently small

$$
M=\|F\|_{H^2}+\|G\|_{H^1},
$$

the initial field lies in one fixed compact neighborhood of zero in \(J\), and the estimates above give

$$
\|\mathcal H(F)\|_{H^2}+\|\vartheta(F)G\|_{H^1}\le C M.
\tag{C28}
$$

By (C20) and Sobolev embedding,

$$
\sup_{0\le t\le T_*}\|w(t)\|_\infty
\le C_{g_\circ,T_*,\vartheta}M.
\tag{C29}
$$

Choose \(\delta_*\) so the right side is at most \(b\) whenever \(M<\delta_*\). Every such solution remains in a common compact inverse chart on \([0,T_*]\). The original mollifications obey the same smallness bound, so their smooth solutions also have this common time. The constants do not depend on the spatial support.

This proves the theorem. The result being inserted is local endpoint well-posedness and proper approximation; no global theorem is needed for the characterization below.

## 5. Characterization to state after the positive theorem

### Corollary: universal proper endpoint solvability

Under the assumptions of Section 2:

**Small-data assertion.** The following are equivalent:

1. There is \(\delta>0\) such that every admissible compactly supported \(H^2\times H^1\) datum of norm less than \(\delta\) admits a proper local endpoint solution in Definition 2.1.
2. There is an open interval \(J\subset I\) containing zero on which \(g(z)=\vartheta(z)g(0)\) for a smooth positive \(\vartheta\).

**All-data assertion.** Every compactly supported \(H^2\times H^1\) datum whose initial field takes values in a compact subinterval of \(I\) admits a proper local endpoint solution if and only if \(g\) is conformal to \(g(0)\) throughout \(I\).

**Proof.** For the small-data assertion, necessity is Theorem 2.3, or the first assertion of Corollary 2.4, by contraposition. Sufficiency is the small-data part of the new positive theorem, which in fact supplies a common positive time and strong convergence of the prescribed mollifications.

For the all-data assertion, necessity is the second assertion of Corollary 2.4, using the fixed-state obstruction and cone rigidity. For sufficiency apply the new theorem with \(J=I\) to each datum. The time may depend on that datum and its range margin. Neither surjectivity of \(\mathcal H:I\to \mathbb R\) nor a globally defined inverse on all of \(\mathbb R\) is required. End of proof.

The equivalence concerns solvability for **every datum in the indicated class**, not solvability of an individual datum. A nonconformal family may still have many solvable data. Conformality only near zero gives the small-data converse, not universal solvability for data reaching a distant nonconformal state.

## 6. Required surrounding edits

### Abstract

Update the scalar conclusion to include both directions, while preserving the distinction from Part II. A possible replacement is:

> We study two scalar quasilinear wave equations in fixed 3+1 coordinates. For the full covariant equation \(\Box_{g(\phi)}\phi=0\), variation of a characteristic support speed produces compact \(H^2\times H^1\) data with no bounded-\(H^2\) limit of common-time smooth solutions with mollified data. If the metric is nonconformal on every neighborhood of zero, the data can be arbitrarily small with fixed support. Conversely, conformal families admit an exact scalar linearization, giving local endpoint well-posedness and strong convergence for the prescribed mollifications. Thus conformality near zero characterizes universal small-data proper endpoint solvability in this class. For the homogeneous reduced equation \(q^{\alpha \beta}(\partial \phi)\partial_{\alpha \beta}\phi=0\), the analogous \(H^3\times H^2\) obstruction is governed by the nonlinear null cubic on the actual characteristic cone. Compatible simple waves, logarithmic concentration, and local comparison on smooth causal caps give uniform localization even when the nonlinear defect is infinitely flat at the reference state. The derivative-dependent null condition permits nonconformal families, including timelike minimal graphs. We describe several such families and a restricted classification; general sufficiency of that null condition is not asserted.

Convert the inline notation to the paper's normal mathematical typesetting. Do not add a priority claim for the elementary conformal transformation.

### Section 1.1

Replace the sentence that says small-data proper endpoint existence merely “requires conformality” by a statement of the new equivalence, with references to both the obstruction and the positive theorem/characterization. Make clear that Part II still gives a necessary condition, not an equivalence.

### Section 1.3 and the roadmap

Update the roadmap: Part I now gives both the covariant obstruction and its conformal converse; Part II gives the gradient-dependent obstruction; Part III studies surviving null families and the separate geometric positive problem.

### Section 2

Make the weak convention (C1)–(C2) explicit. Add the new theorem and corollary. Change “The proof will exclude...” to “The obstruction proofs exclude...” where necessary, since the section will also announce a positive theorem.

### Section 11

Keep the reference-state and infinitely flat examples. Keep the discussion around (11.3), but identify its unresolved weak–strong comparison issue as an issue for **nonconformal families**. Do not present it as a gap in the new conformal theorem.

Remove the obsolete paragraph saying conformal sufficiency is not proved. Insert the new subsection and proofs. A suitable transition is:

> The conformal subclass is different: its endpoint equation can be linearized exactly. This yields a positive converse and uniqueness within a conformal range, without resolving the approximation-class issue for the nonconformal obstruction. We prove that converse next.

### Section 19.3

Retain the accurate theorem statements and formulation distinctions for the cited minimal-surface results, but remove the proof-method discussion identified under “Scope to preserve.” The section should provide context, not redirect Section 20's proposed approach.

### Section 20

Rewrite the first paragraph to say that the scalar-dependent part has a complete universal-solvability characterization, whereas the derivative-dependent part leaves a genuine sufficiency problem. Preserve the exact linearized equation (20.1) and the KRS-oriented research program.

In the final scope paragraph, distinguish removal of approximation hypotheses from the **negative** results from the conformal uniqueness theorem, which does not need that hypothesis for a competing endpoint solution in its chart.

## 7. Two small corrections identified in the current PDF

These are local changes, not new obstruction arguments.

**After Proposition 19.2, page 30:** the sentence beginning “For kappa>0 and a=0...” must also assume \(G=m\) if it says the rescaling gives the same standard Minkowski minimal-graph equation in the original coordinates. Replace it by:

> For \(G=m\), \(a=0\), and \(\kappa>0\), the constant field rescaling \(\psi=\sqrt{\kappa}\phi\) reduces the equation to the standard timelike minimal-graph equation in the original coordinates. For general constant \(G\), the rescaled metric is \(G+d\psi\otimes d\psi\); identifying it with the standard Minkowski formulation requires a separate coordinate discussion.

The algebraic Proposition 19.2 itself is correct and should be retained.

**Proposition 10.1, page 15:** “the only changing region is \(0<y<2\epsilon\)” should explicitly refer to \(b_\epsilon\) and its derivative. Their primitives, and hence the inverse-speed profiles, also change outside that interval. Add:

$$
h_\epsilon(y)-h_0(y)
=\int_0^{2\epsilon}(b_\epsilon-b_0)(r)\,dr
\quad (y\ge2\epsilon),
$$

which is generally a nonzero constant tending to zero. Uniform convergence of the coefficients in the next paragraph already handles this difference. The derivative-dependent proof in Proposition 18.1 states this point correctly.

## 8. Verification and deliverables

Check the determinant power in (C9), the \(-2\) power in (C11), the exact transformed velocity in (C12), the Schur-complement sign in (C17), and the exact recovery of both mollified initial data in (C26).

Check that every claimed inverse composition takes place on a common compact chart, that nonzero coefficient constants are separated before using \(H^2\) multiplier estimates, and that no stronger regularity of \(G\) has entered the proof.

Check that the scalar characterization has the universal-data quantifier and the correct local-versus-global coefficient interval. No all-state nonlinear-null sufficiency statement should have appeared in Part II or Part III.

Preserve the existing equation-specific comparison proofs, concentration factors, and limit order. Shared-proof consolidation can be a later editorial pass; do not refactor those proofs while inserting this converse.

Deliver the revised TeX sources, a compiled PDF, and a short change log identifying the new theorem, characterization, weak-form clarification, and surrounding edits. Inspect the compiled equation labels, cross-references, table of contents, and page breaks. Report any unresolved mathematical issue explicitly instead of silently weakening or strengthening a theorem.
