**Blind derivation · `c2-cap-v1`, question 11 · 2026-12-27**

**Finding.** The hypotheses force agreement on the closed cap. One can use \(V\)’s cone throughout. The price is a bound on \(D^2U\) on this one compact cap, available at the stated regularity.

Write \(A=\sqrt{|\det g|}\,q\) and \(w=U-V\). Subtract the expanded equations, placing the principal part at \(V\). Then
\[
 A^{ab}(V)w_{ab}
 =[A^{ab}(V)-A^{ab}(U)]U_{ab}
 +[A'^{ab}(V)-A'^{ab}(U)]U_aU_b
 -A'^{ab}(V)(w_aU_b+V_aw_b).
\]
The closed convex hull of the two compact ranges lies in \(I\). Bounds there on \(A,A',A''\), the reciprocal density and the first two derivatives of the fields on the cap give
\[
 |q^{ab}(V)w_{ab}|\le C(|w|+|\partial w|).
\]
In particular the differentiated density is included.

Put \(h=g(V)\), \(N=-h^{-1}dt/\sqrt{-h^{00}}\), and use the current
\[
 T^a{}_b=\partial^a w\,\partial_b w
 -\tfrac12\delta^a_b h^{-1}(dw,dw),\qquad
 J^a=-T^a{}_bN^b+\tfrac12 w^2N^a .
\]
It is \(C^1\). In an \(h\)-orthonormal frame with time axis \(N\), its time component is \(\tfrac12((Nw)^2+|\nabla_{\rm sp}w|^2+w^2)\), and its spatial part is \(-(Nw)\nabla_{\rm sp}w\). Thus \(J\) is future causal or zero. Since \(dt=-\sqrt{-h^{00}}\,h(N,\cdot)\), \(J^0\) is uniformly comparable on the cap to \(w^2+|\partial w|^2\). This uses no sign for \(h_{00}\).

The divergence is
\[
 \nabla_aJ^a=-(\Box_h w)Nw-T^a{}_b\nabla_aN^b
             +wNw+\tfrac12w^2\nabla_aN^a.
\]
The connection adds bounded first-order terms to the estimate above. Hence \(|\partial_a(\sqrt{|\det h|}J^a)|\le C\sqrt{|\det h|}J^0\).

For the lateral defining function \(F=|x-x_*-b(s-T)|-r-(R+\eta)(T-s)\), the interior is \(F\le0\). With \(\omega\) the outward radial unit vector,
\[
 dF(J)=J^0\big[R+\eta+\omega\cdot(J^{\rm sp}/J^0-b)\big]\ge\eta J^0
\]
when \(J\ne0\). The outward Euclidean unit conormal divides this expression by \(|dF|_{\rm E}\). The top and bottom have conormals \(+dt\) and \(-dt\). Integrating the density in coordinate volume through any truncated cap gives
\[
 E(s)\le E(0)+C\int_0^s E(\sigma)\,d\sigma,\qquad
 E(s)=\int_{\mathrm{cap}(s)}\sqrt{|\det h|}\,J^0\,dx .
\]
The base data give \(w=w_t=0\), with spatial derivatives zero in the interior and up to its edge by continuity. Grönwall and continuity give \(w=0\) throughout, including the sides and top.

**Scope and consequence.** The estimate runs on the entire fixed cap without a continuation assumption on \(U\)’s velocities. For each time strictly before collapse one needs a smooth comparison field near the corresponding closed cap, the asserted enclosure there and full base agreement. Constants may deteriorate with that time or the particular \(C^2\) field. This proves no agreement at collapse or for a merely distributional competitor. No external results beyond the divergence theorem and Grönwall were needed. No files changed or tests run. Applicability to the paper remains to be checked.
