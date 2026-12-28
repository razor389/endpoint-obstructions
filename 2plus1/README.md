# Endpoint obstructions in 2+1 dimensions

Start a fresh session in this directory with [START.md](START.md).
Read this overview **after** the first calculation. This is a research
question. The statements below are targets and remain unproved here.

## Two distinct questions

Use \(x\in\mathbb R^2\), \(x^0=t\), signature \((-++)\),
\(a,b,c=0,1,2\), spacelike time slices and fixed coordinates. The
coordinate time vector may be spacelike. Take inhomogeneous \(H^r\)
data of compact support, with velocity in \(H^{r-1}\).

1. **Scalar, candidate \(r=7/4\).** For a smooth family of Lorentz metrics
   \(g(z)\) on an open interval \(I\ni0\), write \(q=g^{-1}\), \(q^{00}<0\),
   \(\omega=\sqrt{|\det g|}\). Use the weak equation
   \[
     \partial_a\big(\omega(u)q^{ab}(u)\partial_bu\big)=0.
   \]
   Is proper local solvability for every sufficiently small admissible
   datum equivalent to \(g(z)=\theta(z)g(0)\), \(\theta>0\), near zero?
   Test separately the all-data quantifier with initial field range
   compact in \(I\) and conformality throughout \(I\). Derive the
   conformal change from the **three-dimensional spacetime** determinant,
   check composition and multiplication at the fractional indices and
   keep the inverse chart valid for the original mollified data.
2. **Gradient, candidate \(r=11/4\).** Take a smooth symmetric Lorentz
   symbol \(q(p)\) on a neighborhood of \(\overline{B_\rho(0)}\)
   in covector space with \(q^{00}<0\). Use the homogeneous reduced equation
   \[
     q^{ab}(\partial\phi)\partial_{ab}\phi=0.
   \]
   Does universal small-data proper solvability force
   \(\partial_{p_c}q^{ab}(p)\xi_a\xi_b\xi_c=0\) for every sufficiently
   small \(p\) and every \(q(p)\)-null \(\xi\)? Construct the potential
   and both traces. Sufficiency is a separate problem.

## Proposed selection rule

Fix a nonnegative compactly supported smooth kernel of mass one,
\(\eta_\epsilon(x)=\epsilon^{-2}\eta(x/\epsilon)\). A distribution on
\((0,T)\times\mathbb R^2\) has \(\mathrm{PA}_r\) for \((F,G)\) if for
every \(0<\tau<T\) there are \(\epsilon_j\downarrow0\) and smooth
full-space solutions on \([0,\tau]\) for the exact data
\((\eta_{\epsilon_j}*F,\eta_{\epsilon_j}*G)\), converging to it in
distributions on the **open** shorter slab. The sequence can depend
on \(\tau\). Require values in \(I\) or gradients in \(B_\rho\)
as appropriate. Impose no uniform Sobolev bound on these approximants.

Call a solution proper if it has the prescribed traces, admissible
range, \(C([0,T];H^r)\cap C^1([0,T];H^{r-1})\) regularity,
satisfies the corresponding equation and has \(\mathrm{PA}_r\).
Interpret the scalar divergence in distributions. In the gradient
problem require \((G,\nabla F)\in B_\rho(0)\) pointwise and interpret
the equation as the distributional equality
\[
 \phi_{tt}=-(q^{00})^{-1}
       (2q^{0i}\phi_{ti}+q^{ij}\phi_{ij}),\qquad q=q(\partial\phi).
\]
Justify all the products on the right at the proposed regularity.

A candidate negative result would exclude even a distribution with
this selection property in \(L^\infty((0,T);H^r)\). It would leave
unselected solutions open. A separate sequence of smooth data with
shrinking lifespans cannot settle this statement on its own.

## From the first calculation to the equations

For [the disk test](problems/01-fractional-cap.md), start with
\(g(u)=\operatorname{diag}(-1,V(u)^{-2},1)\) in the scalar case and
\(q(p)=\operatorname{diag}(-1,V(p_1)^2,1)\) in the gradient case.
Verify the equations and the causal enclosure directly. Test a nonlinear
speed as well as \(V(a)=1+a\). Treat the following as separate implications.

* Extend the potential or field and its velocity from the fixed disk
  with compact support, the stated fractional norms and an admissible
  state range. Give a proof or verify the precise extension theorem.
* Show local smooth convergence on each fixed interior cap with base
  away from the tip, conditionally on common-time smooth existence.
  Track the conormal, flux, shift and derivative count independently
  for each operator. Avoid commuting a gradient-dependent connection.
* Identify a distribution on the open moving domain, choose one
  full-measure set of times and justify equality for almost every
  **pair** in each spatial seminorm. Pass to the smooth limit on
  fixed caps before sending time to zero.
* Only then vary the background, direction and coefficients. Test whether
  one support ball works when the speed defect becomes arbitrarily flat.
  Check the cutoff cost for affine potentials and the actual characteristic
  cone throughout the chosen state range. State the best result even if
  one implication fails.

Use [the literature leads](notes/sources.md) to compare the precise
claim reached. No parent checkout, build or package installation is
required to start.
