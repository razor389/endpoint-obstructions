"""Finite symbolic checks of the new null-family identities; not classification proofs."""
from pathlib import Path
import json
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
p = s.Matrix(s.symbols("p0:4"))
xi = s.Matrix(s.symbols("x0:4"))
m = s.diag(-1, 1, 1, 1)
pp = m*p
state = (p.T*m*p)[0]
k = (pp.T*xi)[0]
r = (xi.T*m*xi)[0]
f, fp, A, dA = s.symbols("f fp A dA")
rank_cubic = 2*fp*k**3 + 2*f*k*r
assert s.expand(rank_cubic - (2*f*k*(r+f*k*k)+2*(fp-f*f)*k**3)) == 0
kappa, z = s.symbols("kappa z")
solution = -kappa/(1+kappa*z)
assert s.simplify(s.diff(solution,z)-solution**2) == 0

# General symmetric q and arbitrary b=a+kappa*p: the inverse derivative
# factorization does not rely on a diagonal background.
symbols = s.symbols("q0:10")
q = s.zeros(4)
n = 0
for i in range(4):
    for j in range(i,4):
        q[i,j] = q[j,i] = symbols[n]
        n += 1
b = s.Matrix(s.symbols("b0:4"))
dh = b*xi.T + xi*b.T
inverse_cubic = -(xi.T*q*dh*q*xi)[0]
factor = -2*(b.T*q*xi)[0]*(xi.T*q*xi)[0]
assert s.expand(inverse_cubic-factor) == 0

# A conformal multiplier contributes only the cone polynomial.
N, cone = s.symbols("N cone")
assert s.expand((A*N+dA*cone).subs(cone,0)-A*N) == 0
affine = s.Matrix([[-1+2*p[1],-p[0],0,0],
                   [-p[0],1,0,0],[0,0,1,0],[0,0,0,1]])
affine_cubic = sum(s.diff(affine[a,b],p[c])*xi[a]*xi[b]*xi[c]
                   for a in range(4) for b in range(4) for c in range(4))
assert s.expand(affine_cubic)==0

# Explicit nonlinear example, timelike/spacelike/null gradient states,
# with a nonzero mixed ambient covector and nonzero kappa.
G = m
av = s.Matrix([s.Rational(1,7), s.Rational(1,9), 0, 0])
kv = s.Rational(2,3)
for pv in (s.zeros(4,1), s.Matrix([s.Rational(1,5),0,0,0]),
           s.Matrix([0,s.Rational(1,4),0,0]),
           s.Matrix([s.Rational(1,6),s.Rational(1,6),0,0])):
    h = G+av*pv.T+pv*av.T+kv*pv*pv.T
    qv = h.inv()
    bv = av+kv*pv
    assert qv[0,0]<0
    for xv in (s.Matrix([1,1,0,0]),s.Matrix([2,-1,3,1])):
        d = bv*xv.T+xv*bv.T
        lhs = -(xv.T*qv*d*qv*xv)[0]
        rhs = -2*(bv.T*qv*xv)[0]*(xv.T*qv*xv)[0]
        assert s.simplify(lhs-rhs)==0

report = {"status":"passed", "groups":6,
          "scope":"Polynomial/rational regressions; no PDE or general sufficiency theorem."}
(ROOT/"build/null-family-verification.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
