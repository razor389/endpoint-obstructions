# Optional structural addition: exact curvature for Proposition 19.2

**Target:** “Endpoint obstructions and nonlinear null structure for scalar quasilinear waves,” `endpoint-obstructions.pdf`, 30 September 2026, current Proposition 19.2 and Section 20.

**Status:** The formulas below are additional direct computations for the inverse-metric family already in Proposition 19.2. They are not identities proved in the current PDF, and they are not a positive endpoint theorem. They can be added as a short proposition or remark after Proposition 19.2, separately from insertion of the conformal converse. Check the manuscript's curvature sign convention before integrating them.

## Statement

For a smooth scalar field \(\phi\), let \(p=d\phi\) and take the specific metric representative

$$
h_{\alpha\beta}(p)
=G_{\alpha\beta}+a_\alpha p_\beta+p_\alpha a_\beta+\kappa p_\alpha p_\beta,
\qquad q=h^{-1},
$$

where \(G,a,\kappa\) are constant and \(h\) is nondegenerate on the state range. Define

$$
S_{\alpha\beta}=\partial_{\alpha\beta}\phi,
\qquad \mathfrak b_\alpha=a_\alpha+\kappa p_\alpha,
\qquad Z^\alpha=q^{\alpha\beta}\mathfrak b_\beta,
\qquad c(p)=\kappa-q^{\alpha\beta}\mathfrak b_\alpha\mathfrak b_\beta.
\tag{G1}
$$

Then the Levi-Civita connection has the exact expression

$$
\boxed{\Gamma^\alpha_{\beta\gamma}=Z^\alpha S_{\beta\gamma}.}
\tag{G2}
$$

Use the convention

$$
R^\alpha{}_{\beta\gamma\delta}
=\partial_\gamma\Gamma^\alpha_{\delta\beta}
-\partial_\delta\Gamma^\alpha_{\gamma\beta}
+\Gamma^\alpha_{\gamma\mu}\Gamma^\mu_{\delta\beta}
-\Gamma^\alpha_{\delta\mu}\Gamma^\mu_{\gamma\beta},
\qquad
R_{\alpha\beta\gamma\delta}
=h_{\alpha\mu}R^\mu{}_{\beta\gamma\delta}.
\tag{G3}
$$

With this convention,

$$
\boxed{\displaystyle
R_{\alpha\beta\gamma\delta}
=c(p)\bigl(
S_{\alpha\gamma}S_{\beta\delta}
-S_{\alpha\delta}S_{\beta\gamma}
\bigr).
}
\tag{G4}
$$

In particular, all terms linear in third derivatives of \(\phi\) cancel identically for this metric family. This cancellation holds before imposing the equation for \(\phi\).

If \(\phi\) also solves \(q^{\beta\gamma}(d\phi)S_{\beta\gamma}=0\), then

$$
q^{\beta\gamma}\Gamma^\alpha_{\beta\gamma}=0,
\qquad \Box_h x^\alpha=0,
\tag{G5}
$$

so the original graph coordinates are harmonic for this metric representative. Its Ricci tensor is

$$
\operatorname{Ric}_{\beta\delta}
=c(p)\left[
(q^{\alpha\gamma}S_{\alpha\gamma})S_{\beta\delta}
-q^{\alpha\gamma}S_{\alpha\delta}S_{\beta\gamma}
\right]
=-c(p)q^{\alpha\gamma}S_{\alpha\delta}S_{\beta\gamma}
\tag{G6}
$$

on a solution. It is generally not zero.

## Proof

Since \(p_\alpha=\partial_\alpha\phi\), differentiation of the metric gives

$$
\partial_\gamma h_{\alpha\beta}
=\mathfrak b_\alpha S_{\beta\gamma}
+\mathfrak b_\beta S_{\alpha\gamma}.
\tag{G7}
$$

The symmetry of \(S\) then yields

$$
\begin{aligned}
h_{\alpha\mu}\Gamma^\mu_{\beta\gamma}
&=\frac12\left(
\partial_\beta h_{\alpha\gamma}
+\partial_\gamma h_{\alpha\beta}
-\partial_\alpha h_{\beta\gamma}
\right)\\
&=\mathfrak b_\alpha S_{\beta\gamma},
\end{aligned}
$$

proving (G2).

Write \(Q=q^{\mu\nu}\mathfrak b_\mu\mathfrak b_\nu\). Since

$$
\partial_\gamma\mathfrak b_\mu=\kappa S_{\mu\gamma},
\qquad
\partial_\gamma q=-q(\partial_\gamma h)q,
$$

we obtain

$$
\partial_\gamma Z^\alpha
=-Z^\alpha Z^\mu S_{\mu\gamma}
+(\kappa-Q)q^{\alpha\mu}S_{\mu\gamma}.
\tag{G8}
$$

Insert (G2) and (G8) into (G3). The differentiated Hessian terms cancel because

$$
\partial_\gamma S_{\delta\beta}
=\partial_\delta S_{\gamma\beta}.
$$

The terms containing \(-Z^\alpha Z^\mu S_{\mu\gamma}\) cancel the corresponding quadratic Christoffel terms. The remaining expression is

$$
R^\alpha{}_{\beta\gamma\delta}
=c(p)q^{\alpha\mu}
\left(S_{\mu\gamma}S_{\beta\delta}
-S_{\mu\delta}S_{\beta\gamma}\right).
$$

Lowering the first index proves (G4). Contracting (G2) proves (G5), and contracting (G4) proves (G6). No assumption on the signature or nondegeneracy of the five-dimensional ambient block matrix is needed for these coordinate calculations; only the nondegeneracy of \(h\) used to define \(q\) is required. End of proof.

## Minimal-surface check

For \(G=m\), \(a=0\), and \(\kappa=1\), write \(X=m^{\alpha\beta}p_\alpha p_\beta\). Then

$$
q(p)(p,p)=\frac{X}{1+X},\qquad c(p)=\frac1{1+X}.
$$

Thus (G4) becomes the graph Gauss identity with the expected coefficient \((1+X)^{-1}\).

## How to use this in Section 20

The current statement that a general metric \(h(d\phi)\) has third-derivative curvature terms is correct. Refine it by observing that the specific inverse-metric family in Proposition 19.2 already has a verified exception: its curvature is quadratic in the Hessian, and its solutions satisfy the harmonic-coordinate condition (G5).

This gives an equation-specific geometric starting point for the proposed Klainerman–Rodnianski–Szeftel investigation. It does not provide null curvature flux, an optical-function estimate, a parametrix error bound, a multilinear estimate, or stability under smooth approximation. The nonzero Ricci source in (G6) must be retained in any curvature propagation argument.

These formulas are for the particular representative \(h\) above. Multiplying the reduced principal matrix by a positive scalar leaves its equation and nonlinear null condition unchanged, but changes the inverse metric conformally. Do not transfer (G2)–(G6) unchanged to that different representative.

Do not assert these curvature identities for every nonlinear-null family, or for the affine principal matrices of Proposition 19.1 without a separate calculation. No claim of literature priority is made for this Gauss-type identity.
