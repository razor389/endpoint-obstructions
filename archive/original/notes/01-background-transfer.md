# Gate 0 follow-up: exact compression and an endpoint obstruction candidate

2026-09-29. Primary agent; no second reviewer or additional agent.
Claims M04 (**identity**), M05 and M06 (**conditional**), L01
(**established_source**, restricted to the passages identified below).
This is a proposed proof for independent review, not an assertion about every
nonconformal equation or every distributional solution.

**Review update:** [01-construction-audit.md](01-construction-audit.md)
checks the extension, causal comparison and volume factors. It identifies
\(\mu=J/c\), proves that the smooth full-space lifespan cannot exceed
\(1/k\), and rejects the interpretation as norm inflation without
characteristic collapse. This is an authoring-agent audit, not a second
reviewer. [01-general-cone-test.md](01-general-cone-test.md) proposes a
broader conditional cone-change obstruction with its scope stated explicitly.

## 1. Equation and the non-shock distinction

Retain the original coordinates, signature (-+++), and the default model

\[
 g=-dt^2+(1+\phi^2)^{-2}(dx^1)^2+(dx^2)^2+(dx^3)^2,
 \qquad \Box_{g(\phi)}\phi=0.                         \tag{T.1}
\]

Write \(c=1+\phi^2\). On fields independent of the transverse variables,
the **complete covariant** equation is

\[
 -\phi_{tt}+c^2\phi_{11}+\frac{c'}c\phi_t^2
                         +cc'\phi_1^2=0.             \tag{T.2}
\]

Set \(L=\partial_t+c\partial_1\),
\(U=\partial_t-c\partial_1\), \(P=L\phi\), \(Q=U\phi\).
These satisfy \(Lt=1\) and \(g(L,U)=-2\); the user's bad derivative
\(\bar L\phi\) is \(Q\) in this planar frame. Direct differentiation gives

\[
 LQ=\frac{c'}{2c}Q(P+Q),\qquad
 UP=\frac{c'}{2c}P(P+Q).                              \tag{T.3}
\]

In particular \(P=0\) is an exact simple-wave reduction, and

\[
 LQ=\frac{c'}{2c}Q^2,\qquad
 \phi(t,X(t,y))=f(y),\quad X(t,y)=y+c(f(y))t,
 \quad X_y=1+t c'(f)f'.                              \tag{T.4}
\]

The squared bad derivative is present with \(N=0\). Its coefficient is
constant along each simple-wave generator, since \(L\phi=0\).
The identity \(G(0)=0\) does not remove it on a generator with \(f(y)\ne0\).
There is no conflict with a small-data theorem requiring small high Sobolev
norms: the concentrated smooth approximations below have unbounded higher
norms. An actual-cone source \(N=nq\) also vanishes on these planar simple
waves and does not remove (T.4).

The homogeneous **reduced** equation \(q^{ab}(\phi)\partial_{ab}\phi=0\)
is a different choice of source: \(N=-H\) in the workbook notation
\(\Box_g\phi=q^{ab}\partial_{ab}\phi-H^{ab}p_ap_b\).
For the reduced homogeneous equation the planar identities instead are

\[
 LQ=-\frac{c'}{2c}P(P-Q),\qquad
 UP=\frac{c'}{2c}Q(P-Q).                              \tag{T.5}
\]

Consequently \(P=0\) with nonconstant \(\phi\) is generally not an invariant
reduction of that equation. None of the construction below silently changes
the source to \(N=-H\).

## 2. What the supplied Lindblad paper establishes

The user's file `lindblad_quasilinear_counterexamples.pdf` is the published
18-page paper, *Mathematical Research Letters* **5** (1998), 605--622,
received August 31, 1998. SHA256:
`bff0df14613dc11515bf9e5bad777c22ba7fe918e0cd7444493cbd74571d0516`.
Pages 605--612 and 618--622 were rendered and read directly. Pages 613--617
have not been audited. No OCR or guessed theorem numbers were used.

- Definition 1.1, p. 606, requires a distributional solution that is a weak
  limit of smooth solutions with mollified initial data (a proper solution).
- Theorem 1.2 and (1.7), p. 606, concern
  \(\Box u=(D^\ell u)D^{k-\ell}u\),
  \(D=\partial_1-\partial_t\), \(0\le\ell\le k-\ell\le2\),
  \(\ell=0,1\), with endpoint index \(\gamma=k\).
  The undifferentiated quasilinear case is \((k,\ell)=(2,0)\),
  namely \(\Box u=uD^2u\). The theorem's small compactly supported data
  admit no proper solution in the displayed continuous homogeneous Sobolev
  topology. It is not stated for an arbitrary added lower-order source.
- Definition 1.6, p. 607, defines a domain of dependence using the causal past
  for the solution metric. Lemma 1.7, p. 608, provides local smooth convergence
  on that domain. The proof on pp. 618--621 uses spacelike caps and smooth
  difference energy estimates; it is not an endpoint difference estimate.
- Proposition 2.1, p. 611, distinguishes \(\ell=0\) from \(\ell=1\).
  In the former, the characteristic Jacobian is positive at every positive
  label and (2.9) bounds it by an exponential tending to zero toward the
  singular tip. Equation (2.16), p. 612, gives the corresponding exact
  exponential Jacobian in the paper's auxiliary variables. Thus the user's
  warning about concentration without an ordinary interior shock is relevant.

Dictionary: Lindblad's flat \(\Box=\partial_t^2-\Delta\) has the opposite
sign to the workbook flat operator. His \(D\) is minus the flat incoming
derivative; it is not the variable-metric \(U\) of (T.3). His \(g^{ij}\)
denotes reduced principal coefficients, not an instruction to include the
covariant connection terms. His characteristic-map symbol \(\phi\) is not
our unknown. We do not import his auxiliary coordinates for the solution.

The independent construction that follows uses the same general idea of
concentration at a characteristic tip, but uses an exact simple wave of
(T.1), not an application of Theorem 1.2 to different coefficients.
The 1996 semilinear paper remains optional background for this construction.

## 3. A smooth logarithmic cap with small three-dimensional data

Fix \(0<\alpha<1/2\), a large constant \(K\), and a nonnegative smooth cutoff
\(\chi\) equal to one on \([0,1/4]\) and zero on \([1/2,\infty)\), with
\(0\le\chi\le1\). Choose a fixed smooth \(r(s)\), \(s\ge0\), equal to
one for \(s\le1\), equal to \(s\) for \(s\ge2\), satisfying
\(r\ge1\), \(r(s)\asymp\max(1,s)\), and bounded first derivative.
For \(0<\epsilon<1/16\), define

\[
 b_\epsilon(y)=\chi(y)
       \left[\log\frac K{\epsilon r(y/\epsilon)}\right]^\alpha,
 \quad h_\epsilon(y)=\int_0^y b_\epsilon(s)\,ds,
 \quad B_\epsilon=\left[\log\frac K\epsilon\right]^\alpha. \tag{T.6}
\]

Only values on the cutoff support are used inside the logarithm; set the
function to zero beyond that support. Take \(K\) large enough that the
logarithm there is positive. Then \(0\le b_\epsilon\le B_\epsilon\) and
\(b_\epsilon=B_\epsilon\) on \([0,\epsilon]\).
The integrals of \(b_\epsilon\) are uniformly bounded. Fix \(\eta>0\)
so small that \(\eta h_\epsilon\le1/2\) for all \(y\ge0\) and all
\(\epsilon\), and put, for \(0<a\le a_0<1\),

\[
 f_{a,\epsilon}(y)=a\sqrt{1-\eta h_\epsilon(y)},\qquad
 c_a=1+a^2,\qquad k=\eta a^2B_\epsilon.               \tag{T.7}
\]

Thus \(a/\sqrt2\le f\le a\),
\(c(f)=c_a-\eta a^2h_\epsilon\), and on the cap \(0\le y\le\epsilon\),

\[
 c(f)=c_a-ky,\quad f=\sqrt{a^2-ky},\quad
 f'=-\frac{k}{2f},\quad f''=-\frac{k^2}{4f^3}.        \tag{T.8}
\]

Use the original-coordinate ellipsoid

\[
 \Omega_a=\left\{\left(\frac{x^1-c_a}{c_a}\right)^2
                      +|x^\perp|^2<1\right\}.       \tag{T.9}
\]

Prescribe \(\phi_0=f(x^1)\), \(\phi_1=-c(f)f'(x^1)\) on \(\Omega_a\).
Its transverse section at \(x^1=y\) has area
\(A_0(y)=\pi(2y/c_a-y^2/c_a^2)\le C y\), for \(0<y<2c_a\).
The estimates needed for the data are

\[
 \int_0^{2c_a} y\big(b_\epsilon^2+b_\epsilon^4
                              +|b_\epsilon'|^2\big)\,dy\le C. \tag{T.10}
\]

For the derivative term away from the smoothing transition, the only
improper integral is bounded by

\[
 \alpha^2\int_0^{1/4}\frac{dy}
             {y[\log(K/y)]^{2-2\alpha}}<\infty.      \tag{T.11}
\]

The interval \([\epsilon,2\epsilon]\) contributes at most
\(C[\log(K/\epsilon)]^{2\alpha-2}\); \(b_\epsilon'=0\) below it.
The cutoff region has uniform bounds, and the terms with powers of
\(b_\epsilon\) in (T.10) are integrable with the factor \(y\).
For \(w=1-\eta h_\epsilon\),

\[
 f'=-\frac{a\eta b_\epsilon}{2\sqrt w},\qquad
 f''=-\frac{a\eta b_\epsilon'}{2\sqrt w}
      -\frac{a\eta^2b_\epsilon^2}{4w^{3/2}},\qquad
 (cf')'=2f(f')^2+cf''.                               \tag{T.12}
\]

Consequently, with constants independent of \(a,\epsilon\),

\[
 \|\phi_0\|_{H^2(\Omega_a)}+
 \|\phi_1\|_{H^1(\Omega_a)}\le Ca.                   \tag{T.13}
\]

Extend these data to \(C_c^\infty(\mathbb R^3)\) using a smooth-domain
extension operator, bounded on \(H^2\) and \(H^1\), followed by a fixed
cutoff equal to one near \(\overline{\Omega_a}\). The ellipsoids have
uniformly smooth geometry for \(1\le c_a\le2\), so the extension constants
and support radius can be chosen uniformly. This is the ordinary Sobolev
extension fact for smooth bounded domains; no constraint equation is present.
Smoothness is required here, not merely an extension that matches one normal
derivative. The extension is applied to the two Cauchy data separately and
need not satisfy the simple-wave relation outside \(\Omega_a\).
Denote the extended pair by \((F_{a,\epsilon},G_{a,\epsilon})\). It satisfies

\[
 \|F_{a,\epsilon}\|_{H^2(\mathbb R^3)}+
 \|G_{a,\epsilon}\|_{H^1(\mathbb R^3)}\le C a.        \tag{T.14}
\]

There is no global planar field or nonintegrable constant background in
(T.14). Small \(a\) also makes the extended initial field small in
\(L^\infty\) by the ordinary \(H^2(\mathbb R^3)\) embedding.

## 4. Exact solution and causal localization before compression

For \(0\le t<k^{-1}\), the map

\[
 X(t,y)=y+c(f(y))t,\quad
 X_y=1-\eta a^2 t b_\epsilon(y)\ge1-kt>0             \tag{T.15}
\]

maps \([0,\infty)\) onto \([c_at,\infty)\).
Define \(\Phi(t,X(t,y),x^\perp)=f(y)\).
This is a smooth exact solution of (T.1), with the prescribed data, on

\[
 D_a=\{0\le t<\min(k^{-1},1),\quad
       ((x^1-c_a)/c_a)^2+|x^\perp|^2<(1-t)^2\}.      \tag{T.16}
\]

To check the domain of dependence, \(c(\Phi)\le c_a\). Every causal curve
of this solution, parameterized by the original \(t\), satisfies

\[
 (\dot x^1/c_a)^2+|\dot x^\perp|^2
 \le (\dot x^1/c(\Phi))^2+|\dot x^\perp|^2\le1.     \tag{T.17}
\]

The triangle inequality for this fixed ellipsoidal norm shows that the
backward causal past of any interior point remains in (T.16) back to
\(\Omega_a\). On compact subsets there is a positive margin, so slightly
enlarged cones and strictly spacelike caps can be used for smooth difference
energies. This verifies the causal inclusion for the actual nonlinear
solution. It does not assume a ray restriction estimate or use a changed
coordinate representation of the unknown. The variable \(y\) only labels
the exact characteristics.

Any smooth full-space solution with data (T.14), while it exists, agrees
with \(\Phi\) in (T.16). One proves this locally on the strictly spacelike
caps by difference energy and then covers compact subsets. The coefficients
and high derivatives on each such compact are finite for each fixed
\((a,\epsilon)\); no uniform bound on those high norms is needed for exact
equality. There is no transverse cutoff error inside this domain.

## 5. The quantitative second-derivative lower bound

Put \(\delta=1-kt\). On \(y\in[\epsilon/2,\epsilon]\),

\[
 x^1=c_at+\delta y,\quad dx^1=\delta\,dy,\qquad
 \partial_1^2\Phi=-\frac{k^2}{4 f(y)^3\delta^2}.      \tag{T.18}
\]

The transverse area in (T.16) over this point is exactly

\[
 A_t(X(t,y))=\pi\left(\frac{2(1-t)\delta y}{c_a}
                         -\frac{\delta^2y^2}{c_a^2}\right). \tag{T.19}
\]

For \(t\le1/2\), \(\epsilon<1/16\), \(c_a\le2\), it follows that

\[
 \|\partial_1^2\Phi(t)\|_{L^2(D_{a,t})}^2
 \ge \frac{3\pi}{512}\frac{k^4\epsilon^2}{a^6\delta^2}. \tag{T.20}
\]

Indeed, substitute (T.18)--(T.19), use \(f\le a\), and integrate
\(y\) from \(\epsilon/2\) to \(\epsilon\). This retains both the
longitudinal Jacobian and the shrinking transverse area.
Choose

\[
 t_{a,\epsilon}=\frac{1-\epsilon}{k},\qquad
 \delta=\epsilon,\qquad
 \|\Phi(t_{a,\epsilon})\|_{H^2(D_{a,t_{a,\epsilon}})}
       \ge C\frac{k^2}{a^3}.                        \tag{T.21}
\]

These times are strictly before the planar collapse time \(k^{-1}\).
For a completely explicit sequence take

\[
 \alpha=\tfrac14,\quad a_n=n^{-1},\quad
 \epsilon_n=K e^{-n^{12}},\quad
 B_{\epsilon_n}=n^3,\quad k_n=\eta n.               \tag{T.22}
\]

For sufficiently large \(n\), all previous restrictions hold, and

\[
 \|(F_n,G_n)\|_{H^2\times H^1}\le C/n\longrightarrow0,
 \quad t_n=\frac{1-\epsilon_n}{\eta n}\longrightarrow0,
 \quad \|\Phi_n(t_n)\|_{H^2(D_{a_n,t_n})}
                 \ge C\eta^2 n^5\longrightarrow\infty. \tag{T.23}
\]

There is no dyadic summation assumption: (T.10)--(T.12) directly bound the
full Sobolev integrals. The logarithmic concentration is part of the data.

## 6. Precisely what follows on R3

**M05, conditional smooth-solution dichotomy.** The smooth compactly
supported data (T.22)--(T.23) have the following property. If the maximal
classical lifespan \(T_n\) is greater than \(t_n\), its classical solution
obeys \(\|\phi_n(t_n)\|_{H^2(\mathbb R^3)}\ge C\eta^2n^5\).
Otherwise \(T_n\le t_n\). Thus there is a subsequence with shrinking
classical lifespans or a subsequence with the displayed norm inflation.
We have not asserted that the smooth full-space solutions all reach \(t_n\).

**M06, conditional flow obstruction.** There is no common-time solution map
near zero that is continuous at zero into
\(C_tH^2_x\cap C_t^1H^1_x\), takes zero data to zero, and has the following
local classical consistency property:

> If smooth data agree with a smooth local solution on the base of its
> domain of dependence, the assigned solution agrees with that local solution
> throughout the common part of this domain and the assigned time interval.

Proof: apply this property to each \(\Phi_n\). On any common interval
\([0,T]\), \(t_n<T\) eventually and (T.23) contradicts continuity at zero.
This is an obstruction with its solution-class hypothesis displayed. A
distributional existence statement without this property is not refuted here.

For the analogue of Lindblad's proper class, local consistency can be
obtained by the smooth approximation argument, not by an unproved rough
difference estimate. With a fixed smooth local solution \(v\), a smooth
approximation \(u\), and \(w=u-v\), the complete reduced difference is

\[
 q(u)^{ab}\partial_{ab}w
 =[q(v)-q(u)]^{ab}\partial_{ab}v
   +B(u)^{ab}(2\partial_av\partial_bw+\partial_aw\partial_bw)
   +[B(u)-B(v)]^{ab}\partial_av\partial_bv,           \tag{T.24}
\]

where \(B=H\) is the full coefficient in (M.2). On a compact strictly
spacelike cap, bootstrap \(u-v\) small in \(C^1\) so the boundary stays
spacelike. A sufficiently high smooth energy \(E_N\) (for example, control
through \(N+1\) derivatives with \(N\ge8\)) obeys the usual local inequality
\(E_N(t)\le C_K(E_N(0)+\int_0^t(E_N+E_N^2)\,ds)\) while the bootstrap
holds. The highest derivatives of \(v\), coefficients, and cap geometry are
bounded for each fixed compact; product factors in (T.24) are controlled by
this high energy and ordinary Sobolev embedding. Commutators have at most
\(N+1\) derivatives of \(w\), so this argument has no derivative loss at
its **high smooth** level. Initial convergence in all smooth seminorms on
the compact base closes the bootstrap and gives convergence on the cap.
This applies to mollifications of each smooth extended data pair, so a weak
limit of those smooth solutions agrees locally with \(v\). Constants are
allowed to depend on \(n\); one first fixes \(n\) and then takes its
approximation limit. This is not uniform endpoint stability.

## 7. Failed shortcut retained and proof limits

The first unregularized guess \(f(y)=a-\lambda\int_0^y[\log(K/s)]^\alpha ds\)
does not yield the needed comparison using the simple fixed cone (T.16).
At a candidate compression time \(t_y=-1/(c'(f(y))f'(y))\),
\(X(t_y,y)-c_at_y\) is asymptotically
\(-\alpha y/\log(K/y)\), with smaller nonlinear corrections. It lies on
the wrong side of that cone's tip. A larger adapted domain might change
this conclusion; that attempt was not completed. The speed-affine smooth
cap (T.8) fixes this particular issue: before collapse the gap is exactly
\(\delta y>0\), and (T.19) quantifies the available transverse area.

The remaining review task is consequential: independently check the uniform
smooth extension, the causal comparison/local consistency argument, and
(T.20). The symbolic regressions only check the smooth algebra and the
area/Jacobian factors. Until that review, keep this as an obstruction
candidate with a complete proposed proof, not a settled theorem in the TeX.
Even if confirmed, it addresses (T.1) and any precisely proved extensions
of that model, not every genuinely nonconformal coefficient class.

The conditional optical proposition O11 remains meaningful on slabs where
its geometric inputs hold. The construction here gives no full KRS curvature
flux and changes no null-frame convention.
