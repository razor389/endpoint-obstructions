#!/usr/bin/env python3
"""Finite checks for the proposed background-transfer obstruction.

These verify exact smooth algebra and geometric weights, not the Sobolev
extension or smooth-to-rough local consistency argument in M05/M06.
"""
from pathlib import Path
import json
import sympy as s


def run():
    groups = []

    def eq(left, right, name):
        residual = s.simplify(left - right)
        assert residual == 0, (name, residual)

    def done(name):
        groups.append(name)
        print('PASS:', name, flush=True)

    c, cp, pt, px, ptx, pxx = s.symbols('c cp pt px ptx pxx', nonzero=True)
    P, Q = pt + c*px, pt - c*px
    # The full covariant equation, with both generated quadratic terms.
    ptt = c*c*pxx + cp/c*pt*pt + c*cp*px*px
    LQ = ptt - c*c*pxx - cp*(pt+c*px)*px
    UP = ptt - c*c*pxx + cp*(pt-c*px)*px
    eq(LQ, cp/(2*c)*Q*(P+Q), 'covariant LQ')
    eq(UP, cp/(2*c)*P*(P+Q), 'covariant UP')
    eq(LQ.subs(pt, -c*px), (cp/(2*c)*Q*Q).subs(pt, -c*px), 'Riccati restriction')
    # A different equation: the homogeneous reduced operator.
    eq(-cp*(pt+c*px)*px, -cp/(2*c)*P*(P-Q), 'reduced LQ')
    eq(cp*(pt-c*px)*px, cp/(2*c)*Q*(P-Q), 'reduced UP')
    done('covariant null derivatives, exact Riccati reduction, and reduced-operator contrast')

    a, k, t, x, y = s.symbols('a k t x y', positive=True)
    ca = 1+a*a
    J = 1-k*t
    # Fixed-coordinate formula inside the speed-affine cap.
    v = s.sqrt((a*a+k*(t-x))/J)
    cv = 1+v*v
    vt, vx = s.diff(v, t), s.diff(v, x)
    eq(vt+cv*vx, 0, 'simple wave in original coordinates')
    residual = (-s.diff(v, t, 2)+cv*cv*s.diff(v, x, 2)
                +2*v/cv*vt*vt+cv*2*v*vx*vx)
    eq(residual, 0, 'full covariant residual')
    eq(s.diff(v, x, 2), -k*k/(4*v**3*J**2), 'cap Hessian')
    X = ca*t+J*y
    eq(s.diff(X, y), J, 'longitudinal Jacobian')
    eq((v*v).subs(x, X), a*a-k*y, 'profile along generator')
    done('exact affine-speed cap solves the complete covariant equation')

    delta, eps, c0 = s.symbols('delta eps c0', positive=True)
    area = s.pi*((1-t)**2-((c0*t+delta*y-c0)/c0)**2)
    expected = s.pi*(2*(1-t)*delta*y/c0-delta**2*y*y/c0**2)
    eq(area, expected, 'transverse section area')
    # Both shrinking transverse area and longitudinal dx=delta dy matter.
    integrand = k**4/(16*a**6*delta**4)*expected*delta
    eq(integrand, s.pi*k**4/(16*a**6*delta**2)
       *(2*(1-t)*y/c0-delta*y*y/c0**2), 'weighted Hessian square')
    lower = s.integrate(s.pi*k**4/(64*a**6*delta**2)*y, (y, eps/2, eps))
    eq(lower, 3*s.pi*k**4*eps**2/(512*a**6*delta**2), 'integrated lower bound')
    # Check a nondegenerate point satisfying all cap/domain restrictions.
    values = {a:s.Rational(1, 4), k:s.Rational(3), t:s.Rational(1, 5),
              c0:s.Rational(17, 16), delta:s.Rational(2, 5), eps:s.Rational(1, 1000)}
    for yy in [values[eps]/2, values[eps]]:
        assert expected.subs(values).subs(y, yy) > 0
        assert values[a]**2-values[k]*yy > 0
    done('moving section area, longitudinal measure and n^5 norm-inflation lower bound')

    alpha, ell, ell0, n, eta = s.symbols('alpha ell ell0 n eta', positive=True)
    primitive = ell**(2*alpha-1)/(2*alpha-1)
    eq(s.diff(primitive, ell), ell**(2*alpha-2), 'logarithmic integrability exponent')
    eq(alpha**2*ell0**(2*alpha-1)/(1-2*alpha),
       -alpha**2*primitive.subs(ell, ell0), 'finite tail for alpha below 1/2')
    an, Bn = 1/n, n**3
    kn = eta*an**2*Bn
    eq(kn, eta*n, 'compression rate')
    eq(kn**2/an**3, eta**2*n**5, 'lower-bound growth')
    done('endpoint logarithmic integral and explicit small-data sequence scaling')

    report = {
        'status': 'passed',
        'groups': groups,
        'scope': 'Four finite symbolic checks; no proof of extension, local consistency, or unrestricted rough nonexistence.'
    }
    target = Path(__file__).resolve().parents[1]/'build/background-transfer-verification.json'
    target.write_text(json.dumps(report, indent=2)+'\n')


if __name__ == '__main__':
    run()
