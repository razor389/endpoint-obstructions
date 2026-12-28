# Review record: Lemma 7.2 walkthrough / 2026-09-29 / primary agent

## Claim and status

Work through the original [obstruction manuscript](../papers/covariant-obstruction.tex),
Section 7, without modifying its source or PDF. The alternate notation
edition has been discarded at the user's request.

The reviewed implication is: local smooth convergence of the initial data,
plus smooth exact solutions on a common time interval, implies local smooth
convergence to the constructed solution inside the comparison domain.
This is the bridge used by M11 and M12, which retain their **conditional**
tags for the specified PA solution class. A03 is the smooth difference
**identity**, and E01 supplies the smooth stress/current **identities**.
No ledger status changes. This is an author review, not independent review.

## Assumptions and conventions

Keep the manuscript's notation: U_j and V are smooth scalar solutions,
w_j=U_j-V, q=g^{-1}, C=q'+(log sqrt(|det g|))'q, and signature (-+++).
The equation is the full covariant Box_g(phi) phi=0. The time slices are
spacelike, q00<0; the coordinate time vector need not be timelike.

Fix the cap before taking j to infinity. V is smooth on its closure, its
values lie in I_a compactly contained in I, and the slice balls have
positive minimum radius. No global higher norm of U_j is assumed.

## Derivation or obstruction

### 1. The difference identity really has the required derivative count

Equation (7.1) is

$$
\Box_{g(U_j)}w_j
 =[q(V)-q(U_j)]^{ab}\partial_{ab}V
 -C^{ab}(U_j)\partial_aV\partial_bw_j
 -[C(U_j)-C(V)]^{ab}\partial_aV\partial_bV.
$$

The right side is A_j^b partial_b w_j + B_j w_j, where

$$
\begin{aligned}
A_j^b&=-C^{ab}(U_j)\partial_aV,\\
B_j&=-\int_0^1\left[
 q'^{ab}(V+\theta w_j)\partial_{ab}V
 +C'^{ab}(V+\theta w_j)\partial_aV\partial_bV
 \right]d\theta.
\end{aligned}
$$

These coefficients depend on the field values and derivatives of the fixed
V through order two. This is not a claim that their differentiated norms
are independent of w_j; those are bounded using the high-order bootstrap.
The cancellation of the explicit (dw_j)^2 term uses the connection term
of Box_{g(U_j)}. It would be incorrect to replace this operator by its
homogeneous principal part.

### 2. The cap stays inside the smooth comparison domain

Write the cap radius as rho_s=r_*+(R+delta)(t_*-s). Its center relative
to the center of D_s is constant. The exact remaining margin is

$$
 R(1-s)-|x_*-Re-bt_*|-\rho_s
   =\gamma-r_*-\delta(t_*-s)
   \ge\gamma-r_*-\delta t_*>0.
$$

Thus all fixed-cap bounds on V are legitimate, including at the initial
base; no estimate at the singular tip is used.

### 3. The lateral sign works even with shift

The outward coordinate conormal of the shrinking cap is
eta=(R+delta-b dot n,n). Every future causal vector can be written
X=X^0(1,w_c), X^0>0, because the time slices are spacelike. Under the
field-range bootstrap,

$$
 \eta(X)\ge \tfrac12\delta X^0>0.
$$

For the massive stress Q in (7.6), let J^a=-Q^a{}_b N_j^b. In an
orthonormal frame with future time vector N_j, write p=N_j psi and Z for
the spatial derivative of psi. Then

$$
 J^0=\tfrac12(p^2+|Z|^2+\psi^2),\qquad
 |J^{\rm spatial}|=|p|\,|Z|\le J^0.
$$

Thus J is future causal (or zero), and the lateral flux eta(J) is
nonnegative. This is a pointwise frame calculation; no coordinate change
of the PDE unknown is made.

The time-slice flux is also the energy written in the manuscript, with no
missing lapse factor. Let nu=(-q00)^(-1/2), h=(g_ij). Since
N_j^a=-nu q^{a0} and sqrt(|det g|)=nu sqrt(det h),

$$
 J^0\sqrt{|\det g|}
   =Q(N_j,N_j)\sqrt{\det h}.
$$

Consequently the divergence theorem, with the outward coordinate
orientations, reads

$$
 E(s)+\mathrm{Flux}_{\rm lateral}
 =E(0)+\int_{\rm cap}\left[
 -(\Box_{g(U_j)}\psi-\psi)N_j\psi
 -Q^{ab}\nabla_a(N_j)_b\right]d\mathrm{Vol}_{g(U_j)}.
$$

The sign needed to discard the lateral flux is correct. Its nonnegativity
does not require partial_t to be timelike. On the fixed field range the
lapse also compares the spacetime integral to the time integral of slice
energies.

### 4. Close the bootstrap without assuming what it proves

Let Y_m=||w_j||_{H^{m+1}(B_s)}+||partial_t w_j||_{H^m(B_s)}, m>=5.
On the bootstrap Y_m<=epsilon, integer product estimates give
||S||_{H^m}<=C Y_m. Solving the uncommuted difference equation for w_j,tt
gives ||w_j,tt||_{H^{m-1}}<=C Y_m, since q00 stays uniformly negative.
The other second derivatives are already controlled by Y_m.

For the principal commutator, the two schematic bounds are

$$
 \|\partial_x q(U_j)\|_\infty
       \|\partial^2w_j\|_{H^{m-1}}
 +\|q(U_j)\|_{H^m}\|\partial^2w_j\|_\infty
 \le C Y_m.
$$

All coefficient norms here are on the bounded cap slice. The corresponding
first-order coefficient is C(U_j)dU_j; its H^m norm is bounded by V and
Y_m and needs at most m+1 spatial derivatives or m spatial derivatives
of partial_t U_j. The deformation coefficient of N_j needs only dU_j.
Thus there is no uncounted top derivative in this smooth estimate.

Choose epsilon using the fixed Sobolev embedding constant, the distance
of I_a to the edge of a larger compact field interval, and the cap margin
delta. Then the energy bootstrap itself implies the C0 closeness needed
for the boundary sign. Smooth convergence on the compact initial base
gives E_m(0)->0. Equation (7.11) gives

$$
 E_m(s)\le C E_m(0)e^{Cs}.
$$

For sufficiently large j this strictly improves the chosen threshold.
Continuity and the assumed existence of each U_j through t_* close the
bootstrap. The argument does not assert that the initial endpoint norm
alone guarantees that common existence interval.

## Derivative and frequency ledger

| Item | What is used |
|---|---|
| Source | One derivative of w_j; fixed V through order m+2 after commutation |
| Principal commutator | Second derivatives of w_j in H^(m-1), with w_j,tt obtained from the equation |
| First-order commutator | U_j in H^(m+1), partial_t U_j in H^m; no higher varying norm |
| Boundary | Fixed strict margin, small C0 difference, massive stress positivity |
| Measure | Actual induced slice volume; lapse cancels in the time-slice flux |
| Limit order | Cap fixed first, j to infinity second; constants may diverge as caps approach the singular tip |
| Frequency sums | None; this is a smooth integer-order argument |

## Sources

The original manuscript's equations (7.1), (7.3)–(7.11) and Definition 1.1
are the objects checked. The calculations above were rederived locally.
No new external theorem or source inspection is claimed in this walkthrough.
The historical Lindblad comparison reference remains exactly the one
recorded in `references/READING_MAP.md`.

## Verification

The existing symbolic suite already tests A03 and a representative massive
boundary-flux identity. It does not prove the analytic bootstrap above.
The restored two-document project passed `python scripts/dev.py check`:
the structural audit and all 28 regression groups passed. Make is
unavailable in this environment. No PDF rebuild is needed
or performed: the original manuscript has not been edited. All seven
protected originals matched their pre-experiment SHA256 hashes after the
alternate edition was removed.

## Remaining gap and next proposition

This pass finds no sign or derivative-count obstruction to Lemma 7.2 under
its stated smooth/common-time assumptions. It is not independent validation
of the full theorem. The next proof passage to check is Proposition 6.2:
the exact Hessian and both volume factors in (6.6)–(6.8), which produce the
divergent H2 lower bound. Uniform localization in Theorem 1.3 follows after
that.

Removing PA still requires a separate rough weak–strong uniqueness estimate.
The smooth argument above gives no constant controlled only by an endpoint
H2 x H1 norm; its fixed-cap high-regularity bootstrap must not be relabelled
as such an estimate. The E^(3/4) obstruction to the direct rough Gronwall
argument in Section 10 remains unchanged.

## Changes proposed

This walkthrough and decisions D018–D019 only. Keep the original TeX, PDF,
claim ledger, theorem statements, and proof-status tags unchanged pending
further mathematical review.
