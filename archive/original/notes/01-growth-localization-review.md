# Review of the endpoint norm growth and uniform localization

This pass checks Proposition 6.2 and Theorem 1.3 of the original
[obstruction manuscript](../papers/covariant-obstruction.tex), following the
[smooth comparison walkthrough](01-comparison-walkthrough.md). The Hessian,
both volume factors, and the uniform localization argument survive this
review. No change to the stated obstruction is indicated. One sentence in
Proposition 9.1 needs a narrower reading: the regularized slope changes only
near the tip, but its primitive and the resulting data can change elsewhere.
The proof's uniform-convergence argument handles this difference.

## Claim and status

This is an author review dated 2026-09-29, not independent mathematical
review. M11 and M12 retain their **conditional** tags for the stated PA
solution class. The exact Hessian and section-area computations below are
smooth **identities** supporting M11. The limiting integral is a
**conditional** asymptotic calculation for that same explicit construction.
The extension input remains L03, **established_source**, with the existing
targeted verification scope. Proposition 9.1 is the smooth-persistence
consequence attached to M10. No claim-ledger entry or status is changed.

## Assumptions and conventions

The equation remains the covariant scalar equation with N=0, signature
(-+++), and g depending smoothly on the undifferentiated scalar. All H2 and
H1 norms and spatial measures use the original coordinates. General lapse
and shift remain in the coefficient family and the causal enclosure.

Fix a state a and direction e with v'(a,e) nonzero, a one-sided interval
I_a with |v'|>=m>0 and v<=v_a, and a tangent enclosing ball of radius R.
Fix 0<alpha<1/2, K, the cutoff, and lambda>0 satisfying the range condition.
These choices are fixed before t tends to zero. The constants in the
growth proof may depend on them. No uniform lower bound on m is imposed
when subsequently choosing a sequence of small data.

## Derivation or obstruction

### The initial singularity has exactly the stated integrability

Set L_y=log(K/y). For y<1/4,

$$
 b_0=L_y^\alpha,\qquad b_0'=-\frac{\alpha L_y^{\alpha-1}}{y},
 \qquad A_0(y)=\pi(2Ry-y^2).
$$

Consequently the derivative contribution to the initial norm has the
integrability condition

$$
 \int_0^{1/4}y|b_0'|^2\,dy
 =\alpha^2\int_{\log(4K)}^\infty L^{2\alpha-2}\,dL<\infty.
$$

This requires alpha<1/2. The terms with b_0 squared or to the fourth power
are integrable against y dy because the logarithmic substitution supplies
exponential decay. The initial velocity adds v'(f)(f')^2 to v(f)f'';
that term has the same integrable b_0 squared profile. There is no omitted
velocity contribution to the H2 x H1 datum.

### The inverse branch and its band remain inside the domain

The map X=v_a t+y-lambda t h_0(y) has derivative J=1-lambda t b_0(y).
Since h_0(y)>y b_0(y) for every y>0, h_0(y)/y is strictly decreasing
from infinity to zero. The return equation r=lambda t h_0(r) has one
positive solution, and J(t,r)>0. Monotonicity of b_0 then makes J positive
on the entire branch y>=r. This is an injectivity argument on the specified
branch, rather than an inference from a local Jacobian on the folded map.

With ell=log(K/r), the exact moment identity gives

$$
 \mathcal A_\alpha(L)=\int_0^\infty e^{-z}(L+z)^\alpha\,dz,
 \qquad \lambda t\mathcal A_\alpha(\ell)=1.
$$

Taylor's integral remainder is bounded by
alpha(1-alpha)L^(alpha-2) after integration: the pointwise remainder has
absolute value at most alpha(1-alpha) z^2 L^(alpha-2)/2 and the second
moment of exp(-z) is 2. Thus

$$
 \mathcal A_\alpha(L)=L^\alpha+\alpha L^{\alpha-1}
                       +O_\alpha(L^{\alpha-2}).
$$

For y=r rho, 2<=rho<=3, write d=X-v_a t. Substitution into the exact
formulas in Lemma 6.1 yields, uniformly on this closed rho interval,

$$
 J=\frac{\alpha(1+\log\rho)}{\ell}+O(\ell^{-2}),\qquad
 \frac d y=\frac{\alpha\log\rho}{\ell}+O(\ell^{-2}).
$$

Both leading coefficients have positive lower bounds. For sufficiently
small t the whole band has y<1/4 and 0<d<2R(1-t). It therefore lies in
D_t and on the outgoing branch, with J comparable to ell^-1 and d
comparable to y/ell. Also r=K exp(-ell), so any fixed power of ell times
r tends to zero.

### Differentiating the Jacobian gives the essential extra power

On the branch, partial_s=J^-1 partial_y and Phi_s=f'/J. Hence

$$
 \Phi_{ss}=\frac{f''J-f'J_y}{J^3}
 =\frac{f''-t v''(f)(f')^3}{J^3}
 =-\frac{\lambda b_0'}{v'(f)J^3}
  -\frac{v''(f)\lambda^2b_0^2}{v'(f)^3J^2}.
$$

The cancellation in the middle expression uses
J_y=t(v''(f)(f')^2+v'(f)f''). Substituting f'' from (4.3) then uses
1-lambda t b_0=J to reduce the second term to J^-2. This confirms (6.6),
including its sign and its affine-speed case.

For a quantitative comparison, let V_1 bound |v'| above and V_2 bound
|v''| on the fixed interval. The first term T_1 satisfies

$$
 |T_1|\ge c_{\alpha,V_1}\frac{\lambda\ell^{\alpha+2}}{y}.
$$

The exact ratio of the remainder T_2 to T_1 obeys

$$
 \frac{|T_2|}{|T_1|}
 =\frac{|v''(f)|}{|v'(f)|^2}
      \lambda J\frac{b_0^2}{|b_0'|}
 =\frac{|v''(f)|}{|v'(f)|^2}
      \frac{\lambda J y L_y^{\alpha+1}}{\alpha}
 \le C_\alpha\frac{V_2}{m^2}\lambda y\ell^\alpha.
$$

This tends to zero uniformly on the band for each fixed datum. The factor
V_2/m^2 is allowed in the constant here. It would be a mistake to call
this comparison uniform over states with m tending to zero. When v''=0,
the remainder vanishes and the leading term persists.

### Both spatial volume factors are necessary

The center of D_t has longitudinal coordinate v_a t+R(1-t). Therefore
its transverse section at s=X=v_a t+d has exactly the Euclidean area

$$
 A_t(X)=\pi\bigl(2R(1-t)d-d^2\bigr).
$$

For t<1/2 and the above small band, this is comparable to R y/ell.
The longitudinal measure is separately ds=J dy, comparable to dy/ell.
Transverse shift only changes the center of a section and contributes no
extra area or Jacobian factor. These are spatial Lebesgue measures, not
curvature flux or restrictions of a bulk norm to a ray.

Since Phi depends only on s=e dot x, its coordinate Hessian is
e_i e_j Phi_ss. Its Frobenius norm is exactly |Phi_ss|, and the usual H2
seminorm controls this with a dimension-only constant, uniformly over e.
Thus the contribution from the band is bounded below by

$$
 c\int_{2r}^{3r}
   \frac{\lambda^2\ell^{2\alpha+4}}{y^2}
   \frac y\ell\frac{dy}{\ell}
 =c\lambda^2\ell^{2\alpha+2}\log(3/2).
$$

This proves the lower bound in Proposition 6.2 from the stated construction.
Each fixed positive-time norm is finite: the closed slice corresponds to a
compact label interval bounded away from zero on which J is positive.

One sharper check keeps the rho-dependent coefficients. Let the band in
physical space be B_t={x in D_t: 2r<=y(t,e dot x)<=3r}. Uniform convergence
on 2<=rho<=3, together with f(r rho)->a, gives

$$
 \lim_{t\downarrow0}
 \frac{\displaystyle\int_{B_t}|\partial_e^2\Phi|^2\,dx}
      {\lambda^2\ell^{2\alpha+2}}
 =\frac{2\pi R}{\alpha^2v'(a,e)^2}
       \int_2^3\frac{\log\rho}{(1+\log\rho)^5}\frac{d\rho}{\rho}>0.
$$

Indeed A_t J dy is asymptotic to
2 pi R alpha^2 y log(rho)(1+log(rho)) ell^-2 dy, while the square of
T_1 contributes the reciprocal sixth power of 1+log(rho). The integral
is finite and positive on this fixed interval. This verifies the exponent
and rules out a leading cancellation; log(3/2) in the manuscript is a
convenient lower-bound factor, not a claimed exact leading coefficient.

### The PA limit gives a contradiction to an essential time bound

Lemma 7.2 is used after fixing a compact cap inside D. Smooth convergence
there identifies the distributional PA limit with Phi there. A countable
cover then gives equality almost everywhere on D; Fubini gives equality
on D_t for almost every t. On those slices the weak spatial derivatives
agree, so the norm lower bound applies to u(t).

The lower bound diverges for every sufficiently small positive time,
apart from the null set introduced by slicing. Every sufficiently short
time interval therefore has a positive-measure set on which the norm
exceeds any prescribed bound. This contradicts L-infinity in time, not
just continuity at zero. It does not require a nonlinear weak-limit
argument or an equation for the limit. PA remains an explicit assumption.

### Shrinking the state interval keeps the spatial support fixed

On a fixed compact state neighborhood J_0 of zero, the lapse, spatial
metric eigenvalues, coefficient derivatives, and support-point derivatives
are uniformly bounded, with the required positive eigenvalue lower bounds.
Compactness in e on S2 makes C_0, M, V_1, and V_2 uniform.

At a varying state set m=|v'(a,e)|/2. First choose a one-sided interval
with |v'|>=m and v<=v_a. It can then be shortened to satisfy
d_a<=m/(1+M^2). The tangent-ball requirement becomes

$$
 \frac{M^2d_a}{m}\le\frac{M^2}{1+M^2}\le1,
 \qquad R\ge\max(C_0,1).
$$

Thus R is fixed over all selected states and directions. The centers of
the initial balls are Re. Translating one extension operator on B(0,R)
and one cutoff gives uniform operator norms and support within one ball
centered at zero. No scaling by m, or dilation of the data, occurs.

For clarity, weighted norms below use the actual section area A_0(y) dy.
All profile norms of b_0, b_0', and b_0 squared in these estimates are
fixed once R, K, alpha, and the cutoff are chosen. The derivative bounds are

$$
 \begin{aligned}
 |f-a|&\le\lambda H_0/m, & |f'|&\le\lambda b_0/m,\\
 |f''|&\le\lambda|b_0'|/m+V_2\lambda^2b_0^2/m^3,\\
 |(vf')'|&\le V_0\lambda|b_0'|/m
       +(1/m+V_0V_2/m^3)\lambda^2b_0^2,
 \end{aligned}
$$

where V_0 bounds |v| and H_0=||h_0||_infinity. The term lambda^2/m
is absorbed by a constant times lambda^2/m^3 because m is bounded above
uniformly, not because m has a uniform positive lower bound. Applying the
fixed extension gives exactly the type of estimate claimed in (8.3):

$$
 \|F\|_{H^2}+\|G\|_{H^1}
 \le C\left(|a|+\frac\lambda m
                    +(1+V_2)\frac{\lambda^2}{m^3}\right).
$$

For the sequence in (8.4), the three relevant bounds are explicit:

$$
 \lambda_nH_0\le\tfrac12m_nd_n,\qquad
 \frac{\lambda_n}{m_n}\le\frac1n,\qquad
 \frac{\lambda_n^2}{m_n^3}\le\frac1{n^2}.
$$

The local range stays in I_a, and the global H2 norm tends to zero with
|a_n|+1/n. Sobolev embedding then puts the global values in a common
compact interval near zero. This supplies the global range control that a
non-positive extension operator does not give by itself. The proof applies
the fixed-datum contradiction separately for each n, and only afterward
selects n for a desired data size. No common t_0 or m is needed. Cone change
that is infinitely flat at zero is therefore not lost in this argument.

### Precision point in the smooth regularization argument

In Proposition 9.1, b_epsilon-b_0 and their derivative difference are
supported in [0,2 epsilon]. But for y>=2 epsilon,

$$
 h_\epsilon(y)-h_0(y)
  =\int_0^{2\epsilon}(b_\epsilon-b_0)(r)\,dr,
$$

which is a constant that need not be zero. Thus the sentence saying that
the only changing region is 0<y<2 epsilon should refer specifically to
the slope profiles. It does not assert that f_epsilon-f, or the extended
data, vanish outside that region.

This causes no gap in the subsequent convergence argument. The primitive
difference tends to zero uniformly, with the crude bound
O(epsilon [log(K/epsilon)]^alpha). Hence f_epsilon->f uniformly on the
fixed label interval. Smooth coefficient functions evaluated at these
profiles converge uniformly. Combining that convergence with
b_epsilon->b_0 in weighted L2 and L4 and b_epsilon'->b_0' in weighted L2
gives f_epsilon''->f'' and (v(f_epsilon)f_epsilon')'->(v(f)f')'
in the required weighted L2 space. In particular, the products with
b_epsilon squared converge because weighted L4 convergence implies
weighted L2 convergence of the squares. The fixed extension then gives
the asserted strong H2 x H1 convergence. No manuscript edit is made here.

### The smooth collapse points remain inside the comparison domain

The rest of Proposition 9.1 can also be checked directly. Put
k=k_epsilon, T_*=1/k, y_0=epsilon/2, delta=1-kt, and
b_perp=b-(e dot b)e. Since b_epsilon=B_epsilon on [0,epsilon],
h_epsilon(y_0)=B_epsilon y_0 and

$$
 x_\epsilon(t)=(v_a t+\delta y_0)e+t b_\perp.
$$

Relative to the center Re+bt of D_t this is the vector
(delta y_0-R(1-t))e. The exact interior condition is therefore

$$
                 0<\delta y_0<2R(1-t).
$$

It holds throughout 0<=t<T_* once T_*<T_0<1/2 and epsilon/2<R.
The regularized map is strictly increasing there because
J_epsilon>=1-kt>0. Smooth local uniqueness on fixed compact caps gives
agreement with any full-space classical solution for as long as that
solution exists before T_*.

At the displayed points,

$$
 |\partial_s\Phi_\epsilon(t,x_\epsilon(t))|
 =\frac{k}{|v'(f_\epsilon(y_0))|\delta}
 \ge\frac{k}{V_1\delta}\longrightarrow\infty.
$$

The points tend to the finite point (T_*, w(a,e)/k), since
v_a e+b_perp=w(a,e). A classical solution extending past T_* has bounded
first derivatives in a compact neighborhood of that point, a contradiction.
This proves the claimed upper lifespan bound once the data-extension and
local-comparison inputs are in place.

With state-dependent transverse drift, this particular curve need not be
a full null generator. The argument only needs evaluation points inside D
and a finite limiting point. It therefore retains general shift without
an additional assumption about a generator remaining in the domain.

## Derivative and frequency ledger

| Quantity | Norm, measure, and dependence |
|---|---|
| Initial Hessian and velocity derivative | Two spatial derivatives of f and one of the velocity; weighted L2 with A_0(y) dy, bounded by C y dy |
| Evolved Hessian | Exact J^-3 leading term and J^-2 remainder; coefficients fixed before t tends to zero |
| Cancellation control | Remainder ratio bounded by C (V_2/m^2) lambda y ell^alpha; not uniform as m tends to zero |
| Spatial volume | Transverse section A_t comparable to y/ell and ds=J dy comparable to dy/ell |
| PA passage | Fix compact caps, take the smooth limit, then use a countable cover and almost-every-time slicing |
| Uniform small data | Fixed extension/support; lambda/m and lambda^2/m^3 costs; global field range from H2 embedding |
| Smooth regularization | Weighted L2 and L4 slope convergence plus uniform primitive/coefficient convergence on the entire fixed interval |
| Frequency summation | None; there is no frequency weight or hidden l1 sum |

## Sources

The passages checked are the original manuscript's Lemmas 4.1 and 6.1,
Proposition 6.2, equations (4.3)–(4.6), (5.1)–(5.3), (6.1)–(6.8),
and the Theorem 1.3 proof at (8.2)–(8.4). The precision point concerns
the proof of Proposition 9.1 around (9.2)–(9.3).

These calculations were rederived locally. The extension theorem is used
with the previously recorded scope of L03: Lu–Yao arXiv:2211.15567v1,
Theorem 26(ii), Lemma 27(i), and (37), printed pp. 15–16. This turn does
not claim a new external source inspection or a full audit of that theorem.
No Lindblad or Speck theorem is imported to justify the growth calculation.

## Verification

`python scripts/dev.py check` passed the two-document structural audit and
all 28 existing regression groups. This is the native equivalent of
`make check`; Make remains unavailable in this environment. The existing
proper-obstruction checks cover the
exact Hessian including affine speed, both volume factors, the logarithmic
expansion, 36 high-precision density cases, and finite examples of a fixed
comparison radius near a reference-null state. Those finite tests do not
prove the analytic statements above or provide independent review.
No TeX was edited, and no PDF was rebuilt. The original manuscript and PDF
are checked against the SHA256 baseline retained before the typography
experiment; the original bibliography, claim ledger, and review artifacts
are also kept unchanged.

## Remaining gap and next proposition

This pass finds no fatal defect in the reviewed M11/M12 steps. It does not
promote them to independently reviewed theorems. The previous Lemma 7.2
walkthrough and the present growth/localization review together cover the
main new analytic bridge, but both are author reviews.

The regularization and classical-persistence mechanism of Proposition 9.1
also survive the explicit checks above. These regularizations need not be
the spatial mollifications in PA. The two conclusions use separate
approximation arguments, and no identification between them is claimed.

The obstruction without PA still requires the E03 weak–strong uniqueness
estimate described in Section 10. No endpoint difference estimate,
curvature-flux estimate, or H2 local well-posedness theorem has been supplied.
One precise next conditional proposition is local weak–strong uniqueness
on the same cap for a distributional solution u in C_t H2 intersect
C_t^1 H1, with values in a fixed compact hyperbolic interval and the same
initial data as the smooth V. A sufficient estimate is
E(s)<=C E(0)+integral_0^s A(r) E(r) dr for the H1 x L2 difference energy,
where the strict boundary margin is maintained by a C0 bootstrap and A is
integrable with its integral bounded by the endpoint norm of u, fixed
smooth norms of V, and fixed cap/coefficient constants. Section 10's
direct estimate gives only a three-quarter power of E. No control of the
required A by the scalar PDE has been proved in these reviews.

## Changes proposed

Add this review and a status/decision entry. Preserve the original TeX,
PDF, bibliography, ledger, and earlier review artifacts. A future wording
edit to Proposition 9.1 should clarify the support of b_epsilon-b_0
without changing the theorem or the uniform-convergence argument.
