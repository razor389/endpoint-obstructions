# Can a plane wave concentrate at the ordinary two-dimensional endpoint?

Work in the physical spatial coordinates \(x=(s,z)\in\mathbb R^2\).
Determine what the following construction actually proves. A precise
failure is as valuable as a positive result. Give a derivation for general
\(V\) as far as possible and isolate any step using an affine speed.

## Test family

Let \(V\) be smooth and positive near zero, \(V(0)=1\), \(V'(0)\ne0\).
Take \(K>2\), \(\alpha>0\), and a nonnegative smooth nonincreasing cutoff
\(\chi\) on \([0,\infty)\) equal to one through \(1/4\) and zero from
\(1/2\) onwards. For \(y>0\) put
\[
 b(y)=\chi(y)\log^\alpha(K/y),\qquad h(y)=\int_0^y b(u)\,du,\qquad
 V(f(y))=1-\lambda h(y).
\]
Use the logarithm only on the cutoff support. Take \(\lambda>0\) small
enough for the branch with \(f(0)=0\). Write
\[
 X(t,y)=y+tV(f(y)),\qquad
 D_t=\{(s,z):(s-1)^2+z^2<(1-t)^2\},\quad 0\le t<1/2.
\]
For \(s>t\) try the largest positive root of \(X(t,y)=s\).
Set \(a(t,s)=f(y(t,s))\). Justify the inverse, its domain and its
connection to the initial trace. If \(X(t,r)=t\) has a positive root,
test labels \(2r\le y\le3r\), or give a better choice.

The two pairs of local Cauchy data on \(D_0\) are
\[
 (f(s),-V(f(s))f'(s)),\qquad
 \left(\int_0^s f(u)\,du,\ -\int_0^{f(s)}V(u)\,du\right).
\]
The first corresponds to the field \(a\). The second is intended for
a potential \(\phi\) with \(\partial_s\phi=a,\ \partial_z\phi=0\)
and \(\partial_t\phi=-\int_0^a V(u)\,du\). Check compatibility.

## Tasks

1. Derive the borderline fractional order from the geometry of the
   disk. Test \(H^{7/4}\times H^{3/4}\) for the first pair and
   \(H^{11/4}\times H^{7/4}\) for the second. Which \(\alpha\) work?
   Give estimates in \(\lambda\) for the initial norms. At a proposed
   equality case decide whether each endpoint integral converges.
2. For \(0<\sigma<1\), use the intrinsic seminorm
   \[
   [w]^2_{\sigma,E}=\iint_{E\times E}
   \frac{|w(x)-w(x')|^2}{|x-x'|^{2+2\sigma}}\,dx\,dx'
   \]
   or justify another norm. For \(k+\sigma\) differentiate in the
   physical variables through integer order \(k\). Account for pairs
   at comparable and separated distances from the initial tip.
   Keep the two transverse variables in the measure until their
   contribution to the kernel has been established.
3. On \(D_t\) decide whether the local field norms force a lower bound
   tending to infinity on **every** sufficiently small positive time,
   or only along selected times, or neither. Track the Jacobian, the
   physical separation of the points, their oscillation and the measure
   of the set of pairs. A large pointwise derivative alone gives no
   fractional lower bound. A useful lower estimate should hold for
   every full-space extension agreeing on \(D_t\).
4. State which estimates are uniform, which depend on fixed \(\lambda\)
   and which would require an extension theorem. Distinguish divergence
   toward zero from loss of regularity on an individual positive slice.
   If possible, test time integrability using compact interior subsets.

This first problem asks for a local calculation. No convergence of
approximants, global existence, or uniqueness is assumed. Do not
replace the indicated spaces with logarithmically weighted variants
without identifying the estimate that changes.
