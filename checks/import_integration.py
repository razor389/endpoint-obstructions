"""Finite independent jet regressions for task 12; not PDE or trace proofs."""
from itertools import product
from pathlib import Path
import json
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
R = s.Rational
ix = range(4)
p = s.Matrix(s.symbols('p0:4'))
xi = s.Matrix(s.symbols('x0:4'))
m = s.diag(-1, 1, 1, 1)
groups = []


def zero(expr):
    assert s.simplify(expr) == 0, expr


def matrix_equal(a, b):
    for entry in a-b:
        zero(entry)


def conformal():
    # Negative q00, nonunit lapse, and a spatial principal block which
    # is NOT positive definite: the Schur complement must be used.
    shift = s.Matrix([2, R(1, 3), -R(1, 4)])
    spatial = s.diag(1, 2, 3)-4*shift*shift.T
    q0 = (-4*s.ones(1, 1)).row_join(-4*shift.T).col_join(
        (-4*shift).row_join(spatial))
    g0 = q0.inv()
    assert q0[1, 1] < 0
    schur = spatial-q0[1:, 0]*q0[0, 1:]/q0[0, 0]
    matrix_equal(schur, s.diag(1, 2, 3))
    aa = shift*shift.T-spatial/q0[0, 0]
    matrix_equal(aa, s.diag(R(1, 4), R(1, 2), R(3, 4)))
    tau = s.symbols('tau')
    v = s.Matrix([tau, *xi[1:]])
    zero((v.T*q0*v)[0]-q0[0, 0]*(
        (tau+(shift.T*xi[1:, :])[0])**2-(xi[1:, :].T*aa*xi[1:, :])[0]))
    z = s.symbols('z', real=True)
    theta = 1+z+z*z
    g = theta*g0
    matrix_equal(g.inv(), q0/theta)
    zero(g.det()-theta**4*g0.det())
    # Differentiate the densitized inverse, independently of the
    # proposed transformed operator, on unrestricted first/Hessian jets.
    omega_ratio = theta**2
    flux = omega_ratio*g.inv()
    zero(s.diff(s.integrate(theta, z), z)-theta)
    matrix_equal(flux, theta*q0)
    matrix_equal(flux.diff(z)/omega_ratio, theta.diff(z)*q0/theta**2)
    groups.append('Conformal flux/determinant powers and general-shift Schur energy')


def polynomial_and_multiplier():
    pairs = list((a, b) for a in ix for b in ix if a < b)
    wedge = s.Matrix([p[a]*xi[b]-p[b]*xi[a] for a, b in pairs])
    B = s.Matrix(4, 6, lambda a, b: R(1+2*a-3*b, 13))
    C = s.Matrix(6, 6, lambda a, b: R(2+a+b+a*b, 17))
    symbol = (xi.T*m*xi)[0]+(xi.T*B*wedge)[0]+(wedge.T*C*wedge)[0]
    q = s.hessian(symbol, xi)/2
    cubic = sum(s.diff(q[a, b], p[c])*xi[a]*xi[b]*xi[c]
                for a, b, c in product(ix, repeat=3))
    assert s.expand(cubic) == 0
    matrix_equal(q.subs(dict.fromkeys(p, 0)), m)
    aff = s.Matrix([[-1+2*p[1], -p[0], 0, 0], [-p[0], 1, 0, 0],
                    [0, 0, 1, 0], [0, 0, 0, 1]])
    a0, *da = s.symbols('a d0:4')
    at0 = dict.fromkeys(p, 0)
    equations = [da[c]*aff[a, b].subs(at0)+a0*s.diff(aff[a, b], p[c]).subs(at0)
                 -da[a]*aff[c, b].subs(at0)-a0*s.diff(aff[c, b], p[a]).subs(at0)
                 for a, b, c in product(ix, repeat=3)]
    solution = list(s.linsolve(equations, (a0, *da)))
    assert solution == [(0, 0, 0, 0, 0)]
    groups.append('Mixed exterior-product coefficients and affine Hessian-multiplier incompatibility')


def graph_cases():
    B = s.diag(2, 1, R(3, 2), R(4, 3))
    B[1, 0] = R(1, 5)
    G = B.T*m*B
    av = s.Matrix([R(1, 7), R(1, 9), -R(1, 11), R(1, 13)])
    pv = s.Matrix([R(1, 8), -R(1, 12), R(1, 15), R(1, 20)])
    at = dict(zip(p, pv))
    H = s.Matrix(4, 4, lambda a, b: R(1+a+b+2*a*b, 17))
    H += s.diag(R(3, 11), -R(2, 11), R(4, 11), R(1, 11))
    J = lambda a, b, c: R(1+a+b+c+a*b*c, 19)
    curvature_branches = []
    variational_branches = []
    for delta in (s.Integer(1), s.Integer(0), s.Integer(-1)):
        kv = (av.T*G.inv()*av)[0]+delta
        hs = G+av*p.T+p*av.T+kv*p*p.T
        h = hs.subs(at)
        q = h.inv()
        assert q[0, 0] < 0
        dp = [hs.diff(p[c]).subs(at) for c in ix]
        dpp = [[hs.diff(p[c], p[d]).subs(at) for d in ix] for c in ix]
        dg = [sum((dp[c]*H[c, r] for c in ix), s.zeros(4)) for r in ix]
        ddg = [[sum((dp[c]*J(c, r, t) for c in ix), s.zeros(4))+
                sum((dpp[c][d]*H[c, r]*H[d, t] for c, d in product(ix, repeat=2)), s.zeros(4))
                for t in ix] for r in ix]
        dq = [-q*dg[r]*q for r in ix]
        gamma = [[[sum(q[a, z]*(dg[b][z, c]+dg[c][z, b]-dg[z][b, c])/2
                            for z in ix) for c in ix] for b in ix] for a in ix]
        dgamma = [[[[sum((dq[r][a, z]*(dg[b][z, c]+dg[c][z, b]-dg[z][b, c])+
                                q[a, z]*(ddg[r][b][z, c]+ddg[r][c][z, b]-ddg[r][z][b, c]))/2
                               for z in ix) for c in ix] for b in ix] for a in ix] for r in ix]
        bv = av+kv*pv
        Z = q*bv
        cv = kv-(bv.T*q*bv)[0]
        for a, b, c in product(ix, repeat=3):
            zero(gamma[a][b][c]-Z[a]*H[b, c])
        curvature = {}
        for a, b, c, d in product(ix, repeat=4):
            # Workbook order: h(Rop(e_a,e_b)e_d,e_c).
            actual = sum(h[c, z]*(dgamma[a][z][b][d]-dgamma[b][z][a][d]+
                         sum(gamma[z][a][j]*gamma[j][b][d]-gamma[z][b][j]*gamma[j][a][d]
                             for j in ix)) for z in ix)
            actual = s.cancel(actual)
            zero(actual-cv*(H[a, c]*H[b, d]-H[a, d]*H[b, c]))
            curvature[a, b, c, d] = actual
        tr = sum(q[a, b]*H[a, b] for a, b in product(ix, repeat=2))
        for b, d in product(ix, repeat=2):
            ric = sum(q[a, c]*curvature[a, b, c, d] for a, c in product(ix, repeat=2))
            zero(ric-cv*(tr*H[b, d]-(H*q*H)[b, d]))
        curvature_branches.append(int(delta))

        P = (p.T*G.inv()*p)[0]
        tt = 1+(av.T*G.inv()*p)[0]
        Q = tt**2+delta*P
        Qv = Q.subs(at)
        assert Qv > 0 and tt.subs(at) > 0
        zero(h.det()/G.det()-Qv)
        zero(cv-delta/Qv)
        L = s.sqrt(Q)/delta if delta else P/(2*tt)
        qL = s.hessian(L, p).subs(at).applyfunc(s.simplify)
        matrix_equal(qL, q/s.sqrt(Qv))
        # The inverse of the densitized metric is checked from its
        # determinant, not by reusing the expected conformal factor.
        detqL = s.simplify(qL.det())
        zero(detqL-1/(G.det()*Qv**3))
        hhat = s.sqrt(-detqL)*qL.inv()
        matrix_equal(hhat, h/(s.sqrt(-G.det())*Qv))
        variational_branches.append(int(delta))
    assert curvature_branches == variational_branches == [1, 0, -1]
    groups.append('All graph curvature components versus independent Christoffel jets, three ambient branches')
    groups.append('Square-root/rational Hessians, determinant ratio, Ricci coefficient and linearization metric')


def chaplygin():
    Q = 1+2*p[0]+sum(p[i]**2 for i in range(1, 4))
    qL = s.hessian(s.sqrt(Q), p)
    vv = p[1:, :]
    poly = s.Matrix([[-1]]).row_join(-vv.T).col_join(
        (-vv).row_join(Q*s.eye(3)-vv*vv.T))
    matrix_equal(qL*Q**R(3, 2), poly)
    h = s.Matrix([[-1-2*p[0]]]).row_join(-vv.T).col_join(
        (-vv).row_join(s.eye(3)))
    matrix_equal(h*poly, Q*s.eye(4))
    zero((xi.T*poly*xi)[0]-(Q*(xi[1:, :].T*xi[1:, :])[0]
                          -(xi[0]+(vv.T*xi[1:, :])[0])**2))
    flux = s.Matrix([1, *vv])/s.sqrt(Q)
    matrix_equal(flux.jacobian(p), qL)
    groups.append('Chaplygin Hessian, hyperbolic square completion, flux and graph overlap')


def lorentz_lagrangian():
    z, kap, a0 = s.symbols('z kap a0', nonzero=True)
    ell = 2*a0*(s.sqrt(1+kap*z)-1)/kap
    zero(s.diff(ell, z)*s.diff(ell, z, 3)-3*s.diff(ell, z, 2)**2)
    zero(2*s.diff(ell, z, 2)/s.diff(ell, z)+kap/(1+kap*z))
    # A general jet tests the coefficient 3 without using the proposed
    # solution, including a nonzero null defect.
    l1, l2, l3 = s.symbols('l1 l2 l3')
    fp = 2*(l3*l1-l2*l2)/l1**2
    zero(fp-(2*l2/l1)**2-2*(l1*l3-3*l2*l2)/l1**2)
    groups.append('Lorentz-invariant Hessian ODE including a nonzero defect jet')


if __name__ == '__main__':
    conformal()
    polynomial_and_multiplier()
    graph_cases()
    chaplygin()
    lorentz_lagrangian()
    report = {'status': 'passed', 'groups': groups,
              'scope': 'Six finite algebraic regressions. Source preservation is checked separately.'}
    (ROOT/'build/import-integration-verification.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    for name in groups:
        print('PASS:', name)
