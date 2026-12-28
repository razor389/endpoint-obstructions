# General covariant obstruction: a single rough datum and small-data localization

The standalone full writeup is now
[papers/covariant-obstruction.tex](../papers/covariant-obstruction.tex), with
[its own PDF](../build/covariant-obstruction.pdf). This originating note and
its failed-shortcut discussion are retained. The manuscript expands the
proof without changing PA or promoting the claims to independent review.

2026-09-29. Primary-agent proof draft, following the user's instruction to
prioritize the general obstruction and accept characteristic collapse.
Claims M11 and M12 are **conditional** on the explicitly defined solution
class. A03 is a smooth **identity**. This is a further authoring-agent
review, not a second-person verification or a literature novelty claim.

## 1. Statements and the solution class

Let \(I\) be an open scalar interval containing zero. Let \(g(z)\) be a
smooth Lorentzian metric family on \(I\), in the original \(3+1\)
coordinates, with \(q^{00}(z)<0\), \(q=g^{-1}\). Consider only
\[
                         \Box_{g(\phi)}\phi=0.       \tag{P.1}
\]
No lapse or shift is normalized away. For a Euclidean unit spatial covector
\(e\), let \(v(z,e)\) be the larger characteristic root (C.1).

We use the following precise approximation clause. A distribution
\(u\) on \((0,T)\times\mathbb R^3\) has property **PA** for the
prescribed data if, for every \(0<\tau<T\), it is a distributional limit on
\((0,\tau)\times\mathbb R^3\) of smooth solutions \(u_j\) existing on
\([0,\tau]\times\mathbb R^3\). Their initial data are mollifications of
the prescribed data with smoothing scales tending to zero. It suffices more
generally that the initial approximations converge in every smooth seminorm
on each compact subset where both prescribed data are smooth. Subsequences
may depend on \(\tau\). No uniform high Sobolev bound for \(u_j\) is
required. A proper endpoint solution must separately satisfy the equation
and its initial traces in \(C_tH^2\cap C^1_tH^1\), in addition to PA.
The no-limit argument below only uses PA and a spatial \(H^2\) bound,
so it does not need to define nonlinear products for an arbitrary rough
distribution or infer the limit equation from weak convergence.

PA follows the proper-solution convention of Lindblad, Definition 1.1,
but is stated here in the inhomogeneous endpoint setting. The smooth local
convergence argument for our full covariant operator is proved in Section 6;
it is not imported from the different operator in Lindblad's theorem.
We do not assume that every distributional \(H^2\) solution satisfies PA.

**M11, fixed-state proper-solution obstruction.** If
\(\partial_zv(a,e)\ne0\) at some \(a\in I\), there are compactly
supported \((F,G)\in H^2(\mathbb R^3)\times H^1(\mathbb R^3)\), with
\(F\) taking values in a compact subset of \(I\), for which there is no
PA limit with \(u\in L^\infty((0,T);H^2)\), for any \(T>0\).
In particular there is no PA solution in
\(C([0,T];H^2)\cap C^1([0,T];H^1)\).
The contradiction only uses local agreement and the spatial \(H^2\) bound;
it does not require continuity of a solution map.

**M12, obstruction arbitrarily near zero.** If \(g\) is not conformal to
\(g(0)\) on any neighborhood of zero, then for every \(\varepsilon>0\)
the data in M11 can be chosen with
\[
             \|F\|_{H^2}+\|G\|_{H^1}<\varepsilon,  \tag{P.2}
\]
and with support in one fixed ball independent of \(\varepsilon\).
No finite-order nonvanishing condition at zero is assumed. In particular,
the conclusion is compatible with the reference-state classical null
condition, including \(g'(0)=0\).

These statements leave arbitrary distributional solutions without PA
untouched. They do rule out a PA endpoint existence theory for all small
data when cones change arbitrarily close to zero. A family conformal on a
neighborhood of zero but nonconformal elsewhere is outside M12's hypothesis.

## 2. Review of the general simple wave and the comparison cone

Write \(s=e\cdot x\). Set
\[
 C^{ab}(z)=q'^{ab}(z)
       +\partial_z\log\sqrt{|\det g(z)|}\ q^{ab}(z).
\]
Thus \(\Box_{g(\phi)}\phi=q^{ab}(\phi)\partial_{ab}\phi
+C^{ab}(\phi)\partial_a\phi\partial_b\phi\), and
\(C=-H\) in the workbook's contracted-Christoffel notation. For
\(\psi_t+v(\psi)\psi_s=0\), direct substitution gives
\[
 \Box_{g(\psi)}\psi
 =P\psi_{ss}+(P_vv'+P_z+\sigma P)\psi_s^2=0,
 \quad P(z,v(z))=0,\quad
 \sigma=\partial_z\log\sqrt{|\det g|}.             \tag{P.3}
\]
This independently checks which connection terms cancel. It would not hold
for the homogeneous reduced equation in general.

For completeness, let \(h=(g_{ij})\),
\(\beta=-h^{-1}(g_{0i})\),
\(\nu^2=-g_{00}+g_{0i}(h^{-1})^{ij}g_{0j}\), and \(A=\nu h^{-1/2}\).
The causal velocities at \(z\), with \(dt=1\), are
\(K(z)=\beta+A\overline{B(0,1)}\). Their support point in direction
\(e\) is \(w(z,e)\), with \(e\cdot w(z,e)=v(z,e)\).

Choose a short one-sided interval \(I_a\), ending at \(a\), on which
\(|v'|\ge m>0\) and \(v(z)\le v_a=v(a,e)\). If
\(|\partial_z w|\le M\) there and
\(C_0=\sup_{I_a}2\|A\|^2/|A^Te|\), then for \(w\in K(z)\),
\[
 \begin{split}
 |w-w(z,e)|^2&\le C_0[v(z,e)-e\cdot w],\\
 |w-w(a,e)|^2&\le
   2C_0[v(z,e)-e\cdot w]
       +\frac{2M^2\operatorname{diam}I_a}{m}[v_a-v(z,e)].
 \end{split}                                      \tag{P.4}
\]
The first inequality follows by writing \(w=\beta+A u\), \(|u|\le1\),
and using \(|u-u_0|^2\le2(1-u\cdot u_0)\) for
\(u_0=A^Te/|A^Te|\). The second follows by the triangle inequality
squared and \(v_a-v(z,e)\ge m|z-a|\).
Choose \(R>0\) so that twice \(R\) bounds both coefficients on the
right of (P.4), and set \(b=w(a,e)-Re\). Then
\[
 K(z)\subset\overline{B(b,R)},\qquad e\cdot b+R=v_a. \tag{P.5}
\]
Indeed \(|w-b|^2-R^2=|w-w(a,e)|^2-2R[v_a-e\cdot w]\le0\).
The tangency in (P.5), rather than an arbitrary speed bound, is essential.

Define the initial ball and its shrinking, translating domain by
\[
 \Omega=B(Re,R),\qquad
 D=\{0\le t<T_0,\ |x-Re-bt|<R(1-t)\},\quad T_0<1/2. \tag{P.6}
\]
Its left supporting plane is \(s=v_at\). Every causal velocity of a
field taking values in \(I_a\) lies in \(B(b,R)\). A backward causal
curve from an interior point of \(D\) therefore stays inside \(D\)
back to \(\Omega\), by the triangle inequality. This remains a statement
in the original coordinates, with the actual metric of the local solution.

## 3. One rough datum, smooth away from the initial tip

Fix \(0<\alpha<1/2\), a sufficiently large \(K\), and a smooth
nonincreasing cutoff \(\chi\) equal to one for \(0\le y\le1/4\) and
zero for \(y\ge1/2\). Put
\[
 b_0(y)=\chi(y)[\log(K/y)]^\alpha,\qquad
 h_0(y)=\int_0^y b_0(r)\,dr,\qquad y>0,\quad h_0(0)=0. \tag{P.7}
\]
The logarithm is used only on the cutoff support. The function \(b_0\)
is nonnegative and nonincreasing. Choose a fixed \(\lambda>0\) small
enough that \(v_a-\lambda h_0(y)\in v(I_a)\), and define
\[
 f(y)=v^{-1}(v_a-\lambda h_0(y)).                    \tag{P.8}
\]
It is smooth for \(y>0\), with continuous value \(f(0)=a\). Its
derivatives are
\[
 f'=-\frac{\lambda b_0}{v'(f)},\qquad
 f''=-\frac{\lambda b_0'}{v'(f)}
       -\frac{v''(f)\lambda^2b_0^2}{v'(f)^3}.       \tag{P.9}
\]
The transverse section of \(\Omega\) at \(s=y\) has area
\(\pi(2Ry-y^2)\le C_Ry\). Consequently
\[
 \int_0^{2R}y\big(b_0^2+b_0^4+|b_0'|^2\big)\,dy<\infty,
 \quad
 \int_0^{1/4}y|b_0'|^2dy
   =\alpha^2\int_{\log(4K)}^\infty L^{2\alpha-2}dL<\infty. \tag{P.10}
\]
Equations (P.9)--(P.10) show that the data
\(f(s),-v(f(s))f'(s)\) belong to \(H^2(\Omega)\times H^1(\Omega)\).
They are smooth on the open ball; the singular tip lies on its boundary.

Use a fixed compactly supported smooth-domain extension \(E\), bounded on
\(H^2\) and \(H^1\) (L03). Let \(\chi_0\) be a smooth cutoff, equal
to one near \(\overline\Omega\), with \(0\le\chi_0\le1\). Set
\[
 F=a\chi_0+E(f-a),\qquad G=E(-v(f)f').              \tag{P.11}
\]
The resulting global data are compactly supported and have the required
inhomogeneous Sobolev regularity. At a fixed state \(a\), their deviation
from \((a\chi_0,0)\) tends to zero with \(\lambda\).
Small \(\lambda\) also makes \(F\) take values in a compact subset of
\(I\), by \(H^2(\mathbb R^3)\subset L^\infty\) and the fact that the
segment between zero and \(a\) lies in \(I\).

## 4. The outgoing inverse branch

The unregularized characteristic map is
\[
 X(t,y)=v_at+y-\lambda t h_0(y),\qquad
 J=X_y=1-\lambda t b_0(y).                          \tag{P.12}
\]
It is not globally invertible for positive \(t\). We do not invert it on
the folded portion. Since \(h_0(y)/y\) decreases strictly from infinity
to zero, there is a unique positive \(r(t)\) with
\[
 r(t)=\lambda t h_0(r(t)).                          \tag{P.13}
\]
Also \(b_0(r)<h_0(r)/r\), so \(J(t,r)>0\). On \([r(t),\infty)\),
\(J\) stays positive and \(X\) maps bijectively onto
\([v_at,\infty)\). Define \(y(t,s)\) using this branch and
\[
                    \Phi(t,x)=f(y(t,e\cdot x)).    \tag{P.14}
\]
At \(t=0,s>0\), set \(y=s\). The implicit-function theorem on each
compact set with positive initial label makes \(\Phi\) smooth throughout
the relative open domain \(D\), including its initial slice \(\Omega\).
For each sufficiently small positive time it is also smooth up to the
spatial boundary of that slice. It solves (P.1) by (P.3), has the data in
(P.11) on \(\Omega\), and its values lie in \(I_a\). Thus (P.6) is an
actual causal domain for this exact solution.

For the optical function \(u_{\mathrm{opt}}=-y\) (the workbook's optical
\(u\), distinguished here from a proposed PA limit),
\[
 \mu=\frac{J}{-q^{00}(f)v(f)+q^{0i}(f)e_i},\qquad Lt=1. \tag{P.15}
\]
The denominator is positive and bounded away from zero on \(I_a\).
The null generators have spatial velocity \(w(f,e)\); their full spatial
Jacobian, including transverse drift, is \(J\). We have not equated
\(v(f)e\) with the full null velocity when there is shift.

The earlier failed unregularized shortcut in the background-transfer note
is retained: the zero of \(X_y\) lies outside the selected comparison
domain. The present argument uses the positive inverse branch in (P.14)
and its growth as \(t\downarrow0\), not an interior zero of \(J\).

## 5. Quantitative norm growth toward the initial tip

For \(y\le1/4\) write \(L_y=\log(K/y)\). Changing variables in the
primitive in (P.7) gives the exact expression
\[
 \frac{h_0(y)}y=\mathcal A_\alpha(L_y),\qquad
 \mathcal A_\alpha(L)=\int_0^\infty e^{-z}(L+z)^\alpha dz.
 \tag{P.16}
\]
Taylor's formula and \(\int_0^\infty e^{-z}z^2dz=2\) give
\[
 \mathcal A_\alpha(L)=L^\alpha+\alpha L^{\alpha-1}
                              +O(L^{\alpha-2}).    \tag{P.17}
\]
This remainder is uniform for large \(L\): the absolute second derivative
of \((L+z)^\alpha\) is at most \(C_\alpha L^{\alpha-2}\) for \(z\ge0\).

Put \(\ell=\log(K/r(t))\). For small time, \(3r(t)<1/4\), and (P.13)
is equivalent to
\[
 \lambda t\mathcal A_\alpha(\ell)=1,\qquad
                         \ell\longrightarrow\infty\quad(t\downarrow0).
 \tag{P.18}
\]
On the band \(y=\rho r(t)\), \(2\le\rho\le3\), let
\(d=X(t,y)-v_at\). The exact formulas and (P.17) give, uniformly in
\(\rho\),
\[
 \begin{split}
 J&=1-\frac{(\ell-\log\rho)^\alpha}{\mathcal A_\alpha(\ell)}
     =\frac{\alpha(1+\log\rho)}\ell+O(\ell^{-2}),\\
 \frac d y&=1-\frac{\mathcal A_\alpha(\ell-\log\rho)}
                        {\mathcal A_\alpha(\ell)}
     =\frac{\alpha\log\rho}\ell+O(\ell^{-2}).
 \end{split}                                      \tag{P.19}
\]
In particular \(J\asymp\ell^{-1}\) and \(d\asymp y/\ell>0\).
This is the characteristic concentration that the argument uses.

The Hessian requires care because the Jacobian varies with the label.
Differentiating \(\Phi_s=f'/J\), and using (P.9), gives exactly
\[
 \begin{split}
 \Phi_{ss}
  &=\frac{f''-t v''(f)(f')^3}{J^3}\\
  &=-\frac{\lambda b_0'}{v'(f)J^3}
        -\frac{v''(f)\lambda^2b_0^2}{v'(f)^3J^2}.
 \end{split}                                      \tag{P.20}
\]
The first term has absolute value at least
\(c\lambda\ell^{\alpha+2}/y\). The second is at most
\(C\lambda^2\ell^{2\alpha+2}\). Their ratio is bounded by
\(C\lambda y\ell^\alpha\to0\), uniformly on this band. The constants
are for the fixed \(a,e,I_a,\lambda\); \(T_0\) can be decreased after
they are fixed. Thus
\[
                  |\Phi_{ss}|\ge c\lambda\ell^{\alpha+2}/y.
 \tag{P.21}
\]
This also works when \(v''=0\), because the unregularized logarithmic
profile has \(b_0'\ne0\). It does not reuse the affine-core Hessian
bound that failed for affine speeds in the smooth-cap argument.

The area of the slice of \(D_t\) at \(s=X(t,y)\) is
\[
 A_t(X)=\pi\big(2R(1-t)d-d^2\big)\ge c_Ry/\ell,
                \qquad ds=Jdy\ge c\ell^{-1}dy.    \tag{P.22}
\]
Here \(t<1/2\) and \(d\) is sufficiently small. Retaining both factors,
\[
 \begin{split}
 \|\Phi(t)\|_{H^2(D_t)}^2
 &\ge c\int_{2r(t)}^{3r(t)}
     \frac{\lambda^2\ell^{2\alpha+4}}{y^2}
                     \frac y\ell\frac{dy}\ell\\
 &=c\lambda^2\ell^{2\alpha+2}\log(3/2).
 \end{split}                                      \tag{P.23}
\]
Therefore \(\|\Phi(t)\|_{H^2(D_t)}\to\infty\) as \(t\downarrow0\),
although its initial data have finite endpoint norm. The bound holds for
every sufficiently small positive time, not just a selected sequence.
All derivatives and Euclidean volumes in this calculation are in the
original coordinates; \(|e|=1\) bounds the directional Hessian by the
full spatial Hessian. No frequency decomposition is involved.

## 6. Local smooth comparison proves the needed consistency under PA

Here is the operator-specific comparison argument. Let \(v\) now denote
a fixed smooth local solution (not the speed function in Sections 2--5),
let \(u_j\) be smooth solutions as in PA, and put \(w=u_j-v\).
The exact covariant difference identity A03 is
\[
 \Box_{g(u_j)}w
   =[q(v)-q(u_j)]^{ab}\partial_{ab}v
    -C^{ab}(u_j)\partial_av\partial_bw
    -[C(u_j)-C(v)]^{ab}\partial_av\partial_bv.       \tag{P.24}
\]
To verify it, the reduced difference contains
\(-C(u_j)(2\,dv\,dw+dw\,dw)\). Replacing its principal operator by
\(\Box_{g(u_j)}\) adds \(C(u_j)\,du_j\,dw\), leaving exactly
\(-C(u_j)\,dv\,dw\). Thus no connection-generated term has been lost.
The derivatives of \(v\) on the right are fixed smooth coefficients.

Fix a compact target in \(D\) with positive distance from its lateral
boundary. It is enough to treat a small target ball centered at \(x_*\)
at time \(t_*\). There are \(r_*>0\) and \(\delta>0\) such that
the closed shrinking balls
\[
 B_s=B\big(x_*+b(s-t_*),\ r_*+(R+\delta)(t_*-s)\big),
                 \qquad 0\le s\le t_*,            \tag{P.25}
\]
all lie in \(D_s\), with a uniform positive margin. Choose
\(r_*+\delta t_*\) smaller than the target's margin in (P.6).
Their initial closed base is a compact subset of \(\Omega\).

The outward lateral normal covector is proportional to
\(\eta=(R+\delta-b\cdot n,n)\), where \(|n|=1\). For every future
causal velocity \(w_c\in K(v)\),
\[
                 \eta(1,w_c)\ge\delta>0.          \tag{P.26}
\]
Thus the lateral boundary is strictly spacelike for \(g(v)\). If
\(u_j-v\) is sufficiently small in \(C^0\), continuity of the compact
family of causal cones makes the bound at least \(\delta/2\) for
\(g(u_j)\). No speed bound outside these balls is needed.

Commute (P.24) with spatial Cartesian derivatives through a fixed order
\(m\ge5\). Use the positive scalar stress energy for \(g(u_j)\) with
its future unit normal \(N_j\) to the original time slices. Include the
zero-order term by using the massive scalar stress
\(Q_{ab}[\psi]=\partial_a\psi\partial_b\psi
-\tfrac12g_{ab}(q^{cd}\partial_c\psi\partial_d\psi+\psi^2)\).
Its additional divergence term is only \(-\psi\,d\psi\). This choice
also gives a nonnegative lateral flux for the zero-order energy even when
the original coordinate vector \(\partial_t\) is not timelike.
On these compact balls the resulting energy
\(E_m(s)\) is uniformly equivalent, under a small high-energy bootstrap,
to
\[
 \|w(s)\|_{H^{m+1}(B_s)}^2+
                      \|\partial_tw(s)\|_{H^m(B_s)}^2.
\]
The metric stress current \(-Q[\partial^I w]^a{}_bN_j^b\) is future
causal. Its contraction with (P.26) is nonnegative, so the lateral flux
is outgoing and can be discarded from the upper energy inequality.

The top commutators are of the forms
\[
 (\partial^{I_1}q(u_j))\partial^2\partial^{I_2}w,
 \qquad
 \partial^{I_1}(C(u_j)\,du_j)\,\partial\partial^{I_2}w,
 \quad I_1\ne0,\quad I_1+I_2=I.                  \tag{P.27}
\]
In the first, at most \(m+1\) derivatives fall on \(w\); the term with
two time derivatives is eliminated with (P.24), using \(q^{00}<0\).
In the second, at most \(m+1\) derivatives fall on \(u_j=v+w\), all
controlled by this energy and the fixed smooth solution. The differentiated
right side of (P.24) has at most one extra derivative on \(w\), and
derivatives of the fixed \(v\) through order \(m+2\). The factors with
few derivatives are in \(L^\infty\) by high smooth Sobolev embedding on
balls of radius at least \(r_*\). The coefficient derivatives in the
stress-energy divergence are bounded by the same \(C^1\) bootstrap.
These product estimates give, while \(E_m\) is sufficiently small,
\[
            E_m(s)\le C E_m(0)+C\int_0^s E_m(r)\,dr. \tag{P.28}
\]
The constants depend on the compact cone, \(m\), and the fixed smooth
solution, not on \(j\). No endpoint energy estimate is used here.

Initial convergence in smooth seminorms on the compact base gives
\(E_m(0)\to0\). Gronwall and continuation of the small bootstrap give
\(E_m\to0\) on (P.25). Repeating at any finite order and covering compact
targets proves \(u_j\to v\) in \(C^\infty_{\mathrm{loc}}(D)\).
Higher time derivatives follow recursively from the equation and
\(q^{00}<0\), after the spatial and first-time derivative convergence.
In particular, the PA limit equals the local solution \(\Phi\) from
(P.14) as a distribution on \(D\).

An exhaustion by countably many compact sets gives this equality on almost
every time slice for an \(L^\infty_tH^2_x\) limit. The lower bound (P.23)
holds at every sufficiently small positive time, so
\(\operatorname*{ess\,sup}_{0<t<T}\|u(t)\|_{H^2}=\infty\).
This proves M11 in the stated class. There is no passage to a quadratic
weak limit in this argument: equality is obtained from smooth local
convergence, and a global distributional equation is part of the definition
of a proposed PA solution, not inferred from weak convergence alone.

## 7. Uniform localization near zero proves M12

Choose a compact scalar interval \(J_0\subset I\) containing a neighborhood
of zero, on which the metric and spacelike-slice constants are uniformly
bounded. In (P.4), \(C_0\) and a bound \(M\) for
\(\partial_z w(z,e)\) can then be chosen uniformly for all \(e\in S^2\)
and \(z\in J_0\).

At any \(a\in\operatorname{int}J_0\) with \(v'(a,e)\ne0\), put
\(m=|v'(a,e)|/2\). Shrink the appropriate one-sided interval \(I_a\)
until \(|v'|\ge m\) there and
\[
                d_a:=\operatorname{diam}I_a\le\frac{m}{1+M^2}.
 \tag{P.29}
\]
Then \(2M^2d_a/m\le2\). Thus a single radius
\(R\ge\max(C_0,1)\) works in (P.5) for every such \(a,e\), even if
\(v'(a,e)\) is extremely small. The translating velocity \(b\) stays
uniformly bounded. The initial balls have the same radius and centers
\(Re\), so their extension norms and enclosing support ball can be
chosen uniformly by translation of one fixed extension operator.

Let \(V_2\) uniformly bound \(|v''(z,e)|\) on \(J_0\times S^2\).
Equations (P.9)--(P.11) now give a uniform constant \(C\) with
\[
 \|F\|_{H^2}+\|G\|_{H^1}
       \le C\left(|a|+\frac{\lambda}{m}
                      +(1+V_2)\frac{\lambda^2}{m^3}\right).
 \tag{P.30}
\]
For the velocity, the additional differentiated product is
\(v'(f)(f')^2=\lambda^2b_0^2/v'(f)\). It is absorbed in (P.30)
because \(m\) has a uniform upper bound; all constants may depend on
\(J_0\) and the fixed logarithmic cutoff. The value range is secured by
\(\lambda\|h_0\|_\infty\le m d_a\).

If cones change in every neighborhood of zero, there are
\(a_n\to0\) and unit \(e_n\) with \(v'(a_n,e_n)\ne0\).
Indeed, otherwise cone rigidity would give \(g'=\rho g\) on a
neighborhood, and integration would make it conformal there. If a varying
speed already occurs at zero, one can instead keep \(a_n=0\).
Choose \(m_n,d_n\) as above and positive \(\lambda_n\) so that
\[
 \lambda_n\|h_0\|_\infty\le m_nd_n,\qquad
 \lambda_n/m_n\longrightarrow0,\qquad
                 \lambda_n^2/m_n^3\longrightarrow0. \tag{P.31}
\]
Such choices are always possible, regardless of how fast \(m_n\to0\).
The data norms tend to zero by (P.30), their supports stay in a fixed ball,
and each datum separately has the M11 obstruction. All constants in its
small-time norm blowup are fixed before taking that datum's \(t\downarrow0\)
limit; no uniform blowup time in \(n\) is needed. This proves M12.

## 8. Strong classical-persistence formulation

There is also a conclusion requiring neither PA nor an abstract LC axiom.
For the smooth data \((F_\epsilon,G_\epsilon)\) in (C.11), any full-space
classical solution has lifespan at most \(k_\epsilon^{-1}\) once that
number is less than \(1/2\). If it existed longer, smooth local uniqueness
on (C.12) would give
\(\Phi_s=f_\epsilon'/(1-k_\epsilon t)\) along points with a fixed core
label and transverse position at the center of each section. These points
approach a finite boundary point as \(t\uparrow k_\epsilon^{-1}\), and
their gradient is unbounded. This contradicts smooth extension through that
point. An earlier singularity elsewhere only shortens the lifespan.

The data converge strongly to (P.11). Hence no common-time endpoint theory
near that datum can also assert smooth persistence for all smooth data on
its whole existence interval. This is an explicit obstruction to that
usual strong-LWP package. Smooth persistence on an endpoint interval is a
property being tested, not something deduced here from mere weak existence
and uniqueness. M11 supplies the more direct no-proper-solution statement.

## 9. Scope, sources, and remaining review

The fixed-state and near-zero assertions concern the full covariant scalar
equation, \(N=0\), and the original \(H^2\times H^1\) topology on
\(\mathbb R^3\). They assume neither curvature flux nor a parametrix.
The null criterion at a single state cannot remove cone change at neighboring
states. General source terms and derivative-dependent metrics are outside
the proposition.

The source anchors are L01 (Lindblad 1998, Definition 1.1, p. 606;
Lemma 1.7 and Theorem 1.8, p. 608; comparison proof pp. 618--621), and L03
(Lu--Yao, arXiv:2211.15567v1, Theorem 26(ii), printed p. 15, construction
(37), p. 16). The already supplied Lindblad pages were visually re-read.
Our local norm diverges as \(t\downarrow0\); Lindblad's Theorem 1.8 states
a different, infinite-at-positive-time local norm property for his model.
The equations and conclusions are not identified by analogy.

The proof and its solution-class restrictions need independent mathematical
review. The main points to review are (P.20)--(P.23), the compact spacelike
comparison in Section 6, and the uniform choice (P.29). The authoring-agent
review and actual tests are recorded in
[01-general-obstruction-review.md](01-general-obstruction-review.md).
