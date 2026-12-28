#!/usr/bin/env python3
"""Finite algebra/asymptotic diagnostics for the proposed proper obstruction.

The comparison lemma, Sobolev extension and PDE nonexistence statements are
proved in the notes, not by these computations. mpmath is a SymPy dependency.
"""
from pathlib import Path
import json
import sympy as s
import mpmath as mp


def run():
    groups = []

    def eq(left, right, name):
        residual = s.simplify(left-right)
        assert residual == 0, (name, residual)

    def done(name):
        groups.append(name)
        print('PASS:', name, flush=True)

    def symmetric(prefix):
        return s.Matrix(4, 4, lambda i, j: s.Symbol(f'{prefix}{min(i,j)}{max(i,j)}'))

    Cu, Cv = symmetric('Cu'), symmetric('Cv')
    pv = s.Matrix(s.symbols('v0:4'))
    pw = s.Matrix(s.symbols('w0:4'))
    D = s.Symbol('principal_background_difference')
    principal_w = D+(pv.T*Cv*pv)[0]-((pv+pw).T*Cu*(pv+pw))[0]
    covariant_w = principal_w+((pv+pw).T*Cu*pw)[0]
    expected = D-(pv.T*Cu*pw)[0]+(pv.T*(Cv-Cu)*pv)[0]
    eq(s.expand(covariant_w), s.expand(expected), 'complete covariant difference')
    V, pt, pn, pa, pb, psi = s.symbols('V pt pn pa pb psi')
    energy = (pt**2+pn**2+pa**2+pb**2+psi**2)/2
    flux = V*energy-pt*pn
    nonnegative = ((V-1)*(pt**2+pn**2)+(pt-pn)**2
                   +V*(pa**2+pb**2+psi**2))/2
    eq(flux, nonnegative, 'massive stress flux on a faster shrinking boundary')
    done('full covariant difference cancellation and positive massive boundary flux')

    lam, t, b, bp, vp, vpp = s.symbols('lam t b bp vp vpp', nonzero=True)
    J = 1-lam*t*b
    fp = -lam*b/vp
    fpp = -lam*bp/vp-vpp*lam**2*b**2/vp**3
    Jy = -lam*t*bp
    hessian = (fpp*J-fp*Jy)/J**3
    expected = -lam*bp/(vp*J**3)-vpp*lam**2*b**2/(vp**3*J**2)
    eq(hessian, expected, 'rough-branch Hessian, including the derivative of J')
    eq(hessian.subs(vpp, 0), -lam*bp/(vp*J**3), 'affine speed retains rough Hessian')
    done('exact rough-branch Hessian and the affine-speed case')

    invL, alpha, d = s.symbols('invL alpha d', real=True)
    A = 1+alpha*invL+alpha*(alpha-1)*invL**2
    shifted_power = (1-d*invL)**alpha
    jac = 1-shifted_power/A
    shifted_A = A.subs(invL, invL/(1-d*invL))
    gap = 1-shifted_power*shifted_A/A
    eq(s.diff(jac, invL).subs(invL, 0), alpha*(1+d), 'leading Jacobian coefficient')
    eq(s.diff(gap, invL).subs(invL, 0), alpha*d, 'leading distance coefficient')
    ell, y, radius, amplitude = s.symbols('ell y radius amplitude', positive=True)
    weighted = amplitude**2*ell**(2*alpha+4)/y**2*(y/ell)/ell
    eq(s.integrate(weighted, (y, 2*radius, 3*radius)),
       amplitude**2*ell**(2*alpha+2)*s.log(s.Rational(3, 2)),
       'norm growth with both actual volume factors')
    done('logarithmic moment expansion and full weighted H2 growth exponent')

    mp.mp.dps = 55

    def moment(ell_value, alpha_value):
        return mp.quad(lambda z: mp.exp(-z)*(ell_value+z)**alpha_value,
                       [0, 1, mp.inf])

    cases = 0
    for av in [mp.mpf(1)/4, mp.mpf(2)/5]:
        for L in [mp.mpf(40), mp.mpf(100), mp.mpf(400)]:
            A0 = moment(L, av)
            time = 1/A0
            assert 0 < time < mp.mpf('0.5')
            root = 16*mp.exp(-L)
            for rho in [mp.mpf(2), mp.mpf(3)]:
                log_rho = mp.log(rho)
                label = rho*root
                shifted = L-log_rho
                A1 = moment(shifted, av)
                bvalue = shifted**av
                bpvalue = -av*shifted**(av-1)/label
                primitive = label*A1
                jacobian = 1-bvalue/A0
                distance = label*(1-A1/A0)
                jratio = L*jacobian/(av*(1+log_rho))
                dratio = L*(distance/label)/(av*log_rho)
                assert mp.mpf('0.8') < jratio < mp.mpf('1.2'), jratio
                assert mp.mpf('0.8') < dratio < mp.mpf('1.2'), dratio
                # lambda=1; these profiles also have positive physical speeds.
                models = [
                    ('affine_positive', mp.mpf(1), mp.mpf(0), mp.mpf(1), mp.mpf(3)),
                    ('affine_negative', mp.mpf(-1), mp.mpf(0), mp.mpf(-1), mp.mpf(3)),
                    ('quadratic', 2*mp.sqrt(4-primitive), mp.mpf(2), mp.mpf(4), mp.mpf(5)),
                ]
                for name, vprime, vsecond, vprime_at_a, R in models:
                    phi_ss = (-bpvalue/(vprime*jacobian**3)
                              -vsecond*bvalue**2/(vprime**3*jacobian**2))
                    area = mp.pi*(2*R*(1-time)*distance-distance**2)
                    assert area > 0
                    # dy=y*d(log rho): this is the exact logarithmic-label density.
                    density = phi_ss**2*area*jacobian*label
                    leading_density = (L**(2*av+2)*2*mp.pi*R*(1-time)*log_rho
                                       /(vprime_at_a**2*av**2*(1+log_rho)**5))
                    ratio = density/leading_density
                    assert mp.mpf('0.7') < ratio < mp.mpf('1.3'), (name, str(ratio))
                    cases += 1
    done(f'high-precision moment and norm-density diagnostics ({cases} cases)')

    # A shift family with g'(0)=0 and very small directional speed derivative:
    # K(z)=beta(z)+B(0,1), beta(z)=(z^4,z^2,0), e=(1,0,0).
    # The fixed tangent enclosing radius R=3 works on a shrinking state interval.
    for background in [s.Rational(1, 10), s.Rational(1, 100), s.Rational(1, 1000)]:
        width = background**3/10
        for z in [background, background-width/2, background-width]:
            center_distance_squared = ((2+z**4-background**4)**2
                                       +(z**2-background**2)**2)
            assert center_distance_squared <= 4
            assert 4*z**3 > 0
    done('uniform tangent comparison radius for a reference-null shift family')

    report = {
        'status': 'passed',
        'groups': groups,
        'numeric_cases': cases,
        'numeric_precision_decimal_digits': mp.mp.dps,
        'scope': 'Five finite regression/diagnostic groups; no computational proof of PDE nonexistence or the smooth comparison lemma.'
    }
    target = Path(__file__).resolve().parents[1]/'build/proper-obstruction-verification.json'
    target.write_text(json.dumps(report, indent=2)+'\n')


if __name__ == '__main__':
    run()
