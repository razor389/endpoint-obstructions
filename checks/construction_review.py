#!/usr/bin/env python3
"""Finite regressions for the construction audit and general cone test.

These do not prove the extension theorem, causal comparison for rough
solutions, small-data global existence, or the conditional classification.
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

    a, k, t, x = s.symbols('a k t x', positive=True)
    ca, J = 1+a*a, 1-k*t
    # u=-y fixes the optical scale and sign, rather than postulating mu=J.
    u = -(x-ca*t)/J
    c = 1+(a*a+k*(t-x))/J
    ut, ux = s.diff(u, t), s.diff(u, x)
    mu = 1/ut
    eq(-ut*ut+c*c*ux*ux, 0, 'optical equation')
    eq(mu, J/c, 'workbook inverse foliation density')
    eq(mu*ut, 1, 'Lt=1')
    eq(-mu*c*c*ux, c, 'normalized outgoing spatial component')
    eq(-1+c*(-c)/c**2, -2, 'g(L,U)=-2')
    n, eta = s.symbols('n eta', positive=True)
    eq((k/(2*a)).subs({k:eta*n, a:1/n}), eta*n**2/2,
       'initial gradient lower-bound scaling')
    done('optical scale, null-frame signs and initial high-norm obstruction')

    fp, fpp, cp, cpp = s.symbols('fp fpp cp cpp')
    Jy = t*(cpp*fp**2+cp*fpp)
    Jgen = 1+t*cp*fp
    # Differentiate phi_x=f'/J in y and then divide by J.
    hessian = (fpp*Jgen-fp*Jy)/Jgen**3
    eq(hessian, (fpp-t*cpp*fp**3)/Jgen**3,
       'general chain rule, including the speed curvature term')
    eq(hessian.subs(cpp, 2), (fpp-2*t*fp**3)/Jgen**3,
       'R.5 for c=1+phi^2')
    done('non-affine-cap Hessian needed for the uniform-J upper bound')

    z, r, hess = s.symbols('z r hess', real=True)
    lapse, speed = 1+z, 1+z*z
    beta = s.Matrix([z/3, z*z/5, 0])
    spatial = s.diag(speed**-2, 1, 2+z*z)
    metric = s.zeros(4)
    metric[0, 0] = -lapse**2+(beta.T*spatial*beta)[0]
    for i in range(3):
        metric[0, i+1] = metric[i+1, 0] = -(spatial*beta)[i]
        for j in range(3):
            metric[i+1, j+1] = spatial[i, j]
    q = metric.inv().applyfunc(s.factor)
    det = s.factor(metric.det())
    sigma = s.diff(det, z)/(2*det)
    v = beta[0]+lapse*speed
    vp = s.diff(v, z)
    xi = s.Matrix([-v, 1, 0, 0])
    eq((xi.T*q*xi)[0], 0, 'larger null root with nonzero lapse and shift')
    H = s.zeros(4)
    H[0, 0] = v*v*hess+2*v*vp*r*r
    H[0, 1] = H[1, 0] = -v*hess-vp*r*r
    H[1, 1] = hess
    principal = sum(q[i, j]*H[i, j] for i in range(4) for j in range(4))
    connection = r*r*(xi.T*(q.diff(z)+sigma*q)*xi)[0]
    eq(principal+connection, 0, 'full covariant simple-wave residual')
    assert s.simplify(principal.subs({z:1, r:1, hess:0})) != 0
    # Future null generator: q xi divided by its positive time component.
    null_direction = q*xi
    eq(null_direction[1]/null_direction[0], v, 'longitudinal group velocity')
    eq(null_direction[2]/null_direction[0], beta[1], 'transverse shift retained')
    done('full covariant cancellation for a variable-lapse, nonzero-shift metric')

    v0, vp0, vpp0, delta = s.symbols('v0 vp0 vpp0 delta', nonzero=True)
    f1 = -k/vp0
    f2 = -vpp0*f1*f1/vp0
    phi_ss = f2/delta**2
    phi_ts = -(vp0*f1*f1+v0*f2)/delta**2
    eq(phi_ts+v0*phi_ss, -k*k/(vp0*delta**2), 'combined endpoint derivative')
    eq(phi_ss.subs(vpp0, 0), 0, 'affine-speed spatial Hessian degeneracy')
    eq(phi_ts.subs(vpp0, 0), -k*k/(vp0*delta**2),
       'affine-speed velocity derivative persists')
    done('combined H2 x H1 lower bound including affine characteristic speeds')

    R, d, Y, Z, y, eps, bparallel = s.symbols('R d Y Z y eps bparallel')
    eq((R-d)**2+Y**2+Z**2-R**2,
       d**2+Y**2+Z**2-2*R*d, 'tangent enclosing ball identity')
    va = bparallel+R
    X = va*t+delta*y
    area = s.pi*(R**2*(1-t)**2-(X-(R+bparallel*t))**2)
    expected = s.pi*(2*R*(1-t)*delta*y-delta**2*y*y)
    eq(area, expected, 'moving-ball section with general shift')
    eq(s.integrate(k**4/delta**4*(delta*y)*delta, (y, eps/2, eps)),
       3*k**4*eps**2/(8*delta**2), 'two volume factors in general lower bound')
    transverse1, transverse2 = s.symbols('transverse1 transverse2')
    full_map_jacobian = s.Matrix([[delta, 0, 0],
                                 [t*transverse1, 1, 0],
                                 [t*transverse2, 0, 1]])
    eq(full_map_jacobian.det(), delta, 'actual null-generator Jacobian')
    done('tangent comparison ball, transverse drift and full volume factors')

    report = {
        'status': 'passed',
        'groups': groups,
        'scope': 'Five finite symbolic regressions, not a proof of extension, LC, global existence, or classification.'
    }
    target = Path(__file__).resolve().parents[1]/'build/construction-review-verification.json'
    target.write_text(json.dumps(report, indent=2)+'\n')


if __name__ == '__main__':
    run()
