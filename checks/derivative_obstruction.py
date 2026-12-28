#!/usr/bin/env python3
"""Finite identity regressions for the separate derivative-dependent extension.

These do not prove Sobolev extension, smooth comparison, or PDE nonexistence.
See papers/combined/derivative.tex and archive/original/papers/derivative-obstruction.tex.
"""
from pathlib import Path
import json
import mpmath as mp
import sympy as s


def run():
    groups = []

    def eq(left, right, name):
        residual = s.factor(s.cancel(left - right))
        assert residual == 0, (name, residual)

    def done(name):
        groups.append(name)
        print("PASS:", name, flush=True)

    p = s.Matrix(s.symbols('p0:4'))
    xi_free = s.Matrix(s.symbols('z0:4'))
    flat = s.diag(-1, 1, 1, 1)

    def cubic(q, xi):
        return sum(q[i, j].diff(p[k])*xi[i]*xi[j]*xi[k]
                   for i in range(4) for j in range(4) for k in range(4))

    # Nonunit lapse and shift with genuine dependence on the time gradient.
    nu = 1+p[0]**2/4+p[1]/10
    beta = s.Matrix([p[0]/5+p[2]**2/10, p[1]/7, p[3]/9])
    advector = s.Matrix([1, *beta])
    q = s.diag(0, 1, 1, 1)-advector*advector.T/nu**2
    speed = beta[0]+nu
    xi = s.Matrix([-speed, 1, 0, 0])
    eq((xi.T*q*xi)[0], 0, 'outgoing root with lapse and shift')
    B = -q[0, 0]*speed+q[0, 1]
    eq(B, 1/nu, 'positive root factor')
    state_speed_derivative = sum(speed.diff(p[k])*xi[k] for k in range(4))
    eq(cubic(q, xi), 2*B*state_speed_derivative,
       'nonlinear-null cubic along the compatible gradient curve')
    # A mistaken state direction (0,e) drops the time-gradient contribution.
    assert s.simplify(state_speed_derivative-speed.diff(p[1])) != 0
    done('cubic/speed identity with time-gradient dependence, lapse, and shift')

    t, y, a, c = s.symbols('t y a c')
    f = s.Function('f')(y)
    V = s.Function('V')(a)
    P0 = s.Function('P0')(a)
    VF, P0F = V.subs(a, f), P0.subs(a, f)
    hp = s.diff(P0+V*(c+a), a).subs(s.diff(P0, a), -V)
    eq(hp, s.diff(V, a)*(c+a), 'potential generator derivative')
    J = 1+t*s.diff(VF, y)
    potential_y = c+f+t*hp.subs(a, f)*s.diff(f, y)
    eq(potential_y, (c+f)*J, 'label derivative of potential')
    eq(potential_y/J, c+f, 'spatial derivative of reconstructed potential')
    eq(P0F+VF*(c+f)-VF*potential_y/J, P0F,
       'time derivative of reconstructed potential')
    # Pullback of dPhi: Phi_yy must not be confused with Phi_ss.
    phi_ss = s.diff(potential_y/J, y)/J
    eq(phi_ss, s.diff(f, y)/J, 'second derivative of potential')
    phi_sss = s.diff(phi_ss, y)/J
    eq(phi_sss, (s.diff(f, y, 2)*J-s.diff(f, y)*s.diff(J, y))/J**3,
       'third derivative of potential')
    done('exact potential reconstruction and spatial derivative count')

    lam, b, bp, vp, vpp = s.symbols('lam b bp vp vpp', nonzero=True)
    jac = 1-lam*t*b
    fp = -lam*b/vp
    fpp = -lam*bp/vp-vpp*lam**2*b**2/vp**3
    third = (fpp*jac+fp*lam*t*bp)/jac**3
    expected = -lam*bp/(vp*jac**3)-vpp*lam**2*b**2/(vp**3*jac**2)
    eq(third, expected, 'exact third spatial derivative on rough branch')
    speed_symbol = s.Symbol('speed')
    velocity_second = -speed_symbol*fpp-vp*fp**2
    eq(velocity_second, speed_symbol*lam*bp/vp
       +speed_symbol*vpp*lam**2*b**2/vp**3-lam**2*b**2/vp,
       'initial velocity H2 derivative and inverse-speed costs')
    eq(third.subs(vpp, 0), -lam*bp/(vp*jac**3),
       'affine speed still gives third-derivative concentration')
    done('H3 potential and H2 velocity terms, including affine speed')

    # A quadratic coefficient tensor tests the full finite-difference formula,
    # including mixed time/spatial gradient terms and its sign.
    pV = s.Matrix(s.symbols('v0:4'))
    dw = s.Matrix(s.symbols('w0:4'))
    theta = s.Symbol('theta')
    q_test = s.Matrix(4, 4, lambda i, j:
                      flat[i, j]+p[i]*p[j]+(i+j+1)*sum(p))
    substitution = dict(zip(p, pV+theta*dw))
    qV = q_test.subs(dict(zip(p, pV)), simultaneous=True)
    qU = q_test.subs(dict(zip(p, pV+dw)), simultaneous=True)
    for i in range(4):
        for j in range(4):
            integral = s.integrate(sum(q_test[i, j].diff(p[k]).subs(
                substitution, simultaneous=True)*dw[k] for k in range(4)),
                (theta, 0, 1))
            eq(qV[i, j]-qU[i, j], -integral, 'reduced difference coefficient')
    done('full four-dimensional reduced difference coefficient and sign')

    D = 1+(p.T*flat*p)[0]
    raised = flat*p
    minimal = flat-raised*raised.T/D
    k = (raised.T*xi_free)[0]
    # Contracting first keeps the rational expression small while preserving
    # all four independent state and characteristic covector components.
    quadratic = (xi_free.T*minimal*xi_free)[0]
    directional = sum(quadratic.diff(p[j])*xi_free[j] for j in range(4))
    eq(directional, -2*k*quadratic/D, 'minimal graph all-state null identity')
    factor = 1+p[0]**2+p[2]**2
    rescaled = sum((factor*quadratic).diff(p[j])*xi_free[j] for j in range(4))
    eq(rescaled, (sum(factor.diff(p[j])*xi_free[j] for j in range(4))
                  -2*factor*k/D)*quadratic, 'conformal invariance on the cone')
    done('minimal-surface exception and conformal invariance of the cubic test')

    model = s.diag(-1, (1+p[1]**2)**2, 1, 1)
    speed_model = 1+p[1]**2
    xi_model = s.Matrix([-speed_model, 1, 0, 0])
    eq(cubic(model, xi_model), 4*p[1]*(1+p[1]**2),
       'reference-null family with genuine nearby nonlinearity')
    for variable in p:
        assert model.diff(variable).subs(dict.fromkeys(p, 0)) == s.zeros(4)
    background = s.Symbol('background')
    Vcurve = 1+(background+a)**2
    Pcurve = -(1+background**2)*a-background*a**2-a**3/3
    eq(s.diff(Pcurve, a), -Vcurve, 'explicit compatible polynomial curve')
    done('explicit reference-null obstructed family and its compatible curve')

    alpha, ell, root, radius, label = s.symbols('alpha ell root radius label', positive=True)
    density = lam**2*ell**(2*alpha+4)/label**2*(label/ell)/ell
    eq(s.integrate(density, (label, 2*root, 3*root)),
       lam**2*ell**(2*alpha+2)*s.log(s.Rational(3, 2)),
       'H3 growth with both physical volume factors')
    # Symbolic leading logarithmic-label density in the potential norm.
    u, v0prime = s.symbols('u v0prime', positive=True)
    jac_lead = alpha*(1+u)/ell
    gap_lead = label*alpha*u/ell
    third_lead = lam*alpha*ell**(alpha-1)/(label*v0prime*jac_lead**3)
    density_exact_lead = third_lead**2*(2*s.pi*radius*gap_lead)*jac_lead*label
    eq(density_exact_lead,
       lam**2*ell**(2*alpha+2)*2*s.pi*radius*u/
       (alpha**2*v0prime**2*(1+u)**5), 'positive limiting third-derivative density')
    done('physical H3 volume and positive limiting concentration density')

    # Direct coordinate stress/current calculation with a spacelike d/dt.
    lapse = s.Integer(2)
    spatial = s.diag(4, 9, 1)
    shift = s.Matrix([3, 1, -s.Rational(1, 2)])
    normal = s.Matrix([1, *shift])/lapse
    metric = s.zeros(4)
    metric[0, 0] = -lapse**2+(shift.T*spatial*shift)[0]
    metric[0, 1:4] = -shift.T*spatial
    metric[1:4, 0] = -spatial*shift
    metric[1:4, 1:4] = spatial
    inverse = metric.inv()
    assert metric[0, 0] > 0  # A coordinate-time multiplier is not positive.
    eq((normal.T*metric*normal)[0], -1, 'unit slice normal with large shift')
    dz = s.Matrix(s.symbols('dz0:4'))
    value = s.Symbol('value')
    stress = dz*dz.T-metric*((dz.T*inverse*dz)[0]+value**2)/2
    current = -inverse*stress*normal
    nz = (normal.T*dz)[0]
    slice_energy = (nz**2+(dz[1:4, 0].T*spatial.inv()*dz[1:4, 0])[0]
                    +value**2)/2
    eq((normal.T*stress*normal)[0], slice_energy, 'positive slice energy')
    eq(s.sqrt(-metric.det())*current[0],
       s.sqrt(spatial.det())*slice_energy, 'coordinate slice density')
    normals = [s.Matrix([1, 0, 0]), s.Matrix([-1, 0, 0]),
               s.Matrix([-s.Rational(2, 3), s.Rational(1, 3), s.Rational(2, 3)])]
    R, eta = s.Integer(8), s.Rational(1, 4)
    drift = shift-s.Matrix([R-1, 0, 0])
    for n in normals:
        zeta = s.Matrix([R+eta-(drift.T*n)[0], *n])
        sigma = s.sqrt((n.T*spatial.inv()*n)[0])
        azeta = (zeta.T*normal)[0]
        assert azeta > sigma
        vn = (n.T*spatial.inv()*dz[1:4, 0])[0]/sigma
        transverse_squared = (dz[1:4, 0].T*spatial.inv()*dz[1:4, 0])[0]-vn**2
        positive_flux = ((azeta-sigma)*(nz**2+vn**2)
                         +sigma*(nz-vn)**2
                         +azeta*(transverse_squared+value**2))/2
        eq((zeta.T*current)[0], positive_flux,
           'outward moving-cap flux with anisotropic spatial metric')
    done('massive slice energy and outward cap flux with spacelike coordinate time')

    # Verify the post-commutation conversion by differentiating in spacetime,
    # independently of the coefficient formula using a gradient Hessian.
    coords = s.Matrix(s.symbols('x0:4'))
    origin = dict.fromkeys(coords, 0)
    jets = [
        (s.Matrix([s.Rational(1, 3), -s.Rational(1, 4), s.Rational(1, 5), 0]),
         s.Matrix([[2, 1, -1, 0], [1, 3, 2, -2],
                   [-1, 2, -1, 1], [0, -2, 1, 2]])),
        (s.Matrix([-s.Rational(1, 2), s.Rational(1, 3), 0, s.Rational(1, 4)]),
         s.Matrix([[1, -2, 0, 3], [-2, 1, 1, 0],
                   [0, 1, 4, -1], [3, 0, -1, 2]])),
    ]
    eq(q.det(), -1/nu**2, 'volume determinant for the variable-gradient metric')
    for state, hessian in jets:
        state_sub = dict(zip(p, state))
        gradient_field = state+hessian*coords
        field_sub = dict(zip(p, gradient_field))
        q_field, nu_field = q.subs(field_sub), nu.subs(field_sub)
        for g in range(4):
            direct = sum(s.diff(nu_field*q_field[a, g], coords[a]).subs(origin)
                         for a in range(4))/nu.subs(state_sub)
            coefficient = sum(
                (q[a, g].diff(p[d])+q[a, g]*nu.diff(p[d])/nu).subs(state_sub)
                *hessian[a, d] for a in range(4) for d in range(4))
            eq(direct, coefficient, 'contracted conversion includes all time jets')
        q0 = q.subs(state_sub)
        spatial_w = s.Matrix([[2, 1, -1], [1, 0, 3], [-1, 3, 4]])
        mixed_w = s.Matrix([1, -2, 3])
        source = s.Symbol('first_order_source')
        solved_tt = (-2*sum(q0[0, i+1]*mixed_w[i] for i in range(3))
                     -sum(q0[i+1, j+1]*spatial_w[i, j]
                          for i in range(3) for j in range(3))-source)/q0[0, 0]
        w_hessian = s.zeros(4)
        w_hessian[0, 0] = solved_tt
        w_hessian[0, 1:4], w_hessian[1:4, 0] = mixed_w.T, mixed_w
        w_hessian[1:4, 1:4] = spatial_w
        eq(sum(q0[i, j]*w_hessian[i, j] for i in range(4) for j in range(4)),
           -source, 'normalized two-time-derivative equation')
    done('solved time derivatives and covariant conversion with full spacetime jets')

    core_k, core_y, core_R = s.symbols('core_k core_y core_R', positive=True)
    drift = s.Matrix(s.symbols('drift0:3'))
    direction = s.Matrix([1, 0, 0])
    support_point = drift+core_R*direction
    core_j = 1-core_k*t
    curve = t*support_point+core_j*core_y*direction
    center = core_R*direction+t*drift
    eq(core_R**2*(1-t)**2-((curve-center).T*(curve-center))[0],
       core_j*core_y*(2*core_R*(1-t)-core_j*core_y),
       'exact squared interior margin with arbitrary transverse drift')
    for i in range(3):
        eq(curve[i].subs(t, 1/core_k), support_point[i]/core_k,
           'finite limiting point on the moving lateral boundary')
    eq(core_R**2*(1-1/core_k)**2
       -((curve-center).T*(curve-center))[0].subs(t, 1/core_k),
       0, 'collapse point is on the boundary')
    core_vprime = s.Symbol('core_vprime', nonzero=True)
    eq((-core_k/(core_vprime*core_j))*core_j, -core_k/core_vprime,
       'nonzero second-derivative blowup coefficient on a flat core')
    done('smooth core collapse curve, strict interior margin, and finite boundary point')

    # Integrate the exact third-derivative density, rather than testing only
    # its leading symbolic expression. This remains a finite diagnostic.
    mp.mp.dps = 70
    numeric_bands = []

    def moment(L, exponent):
        # Substitution z+L=s in the defining exponential moment.
        return mp.exp(L)*mp.gammainc(exponent+1, L, mp.inf)

    for av in [mp.mpf(1)/4, mp.mpf(2)/5]:
        for model_name, first, second in [
                ('affine_negative', -mp.mpf(2), mp.mpf(0)),
                ('quadratic_small_positive_slope', mp.mpf(1)/10, mp.mpf(2))]:
            errors = []
            for L in [mp.mpf(80), mp.mpf(240), mp.mpf(720)]:
                amplitude, Rn = mp.mpf(1), mp.mpf(3)
                A0 = moment(L, av)
                time = 1/(amplitude*A0)
                assert 0 < time < mp.mpf('0.5')
                root_n = 16*mp.exp(-L)

                def normalized_density(u):
                    label_n = root_n*mp.exp(u)
                    shifted = L-u
                    b_n = shifted**av
                    bp_n = -av*shifted**(av-1)/label_n
                    H_n = label_n*moment(shifted, av)
                    jac_n = 1-b_n/A0
                    distance = label_n*(1-moment(shifted, av)/A0)
                    assert jac_n > 0 and 0 < distance < 2*Rn*(1-time)
                    # For V(a)=V0+first*a+second*a^2/2, this is V'(f)
                    # on the inverse branch continuous from f=0.
                    vprime_n = mp.sign(first)*mp.sqrt(first**2-2*second*amplitude*H_n)
                    leading = -amplitude*bp_n/(vprime_n*jac_n**3)
                    remainder = -second*amplitude**2*b_n**2/(vprime_n**3*jac_n**2)
                    area = mp.pi*(2*Rn*(1-time)*distance-distance**2)
                    return ((leading+remainder)**2*area*jac_n*label_n
                            /(amplitude**2*L**(2*av+2)))

                mass = mp.quad(normalized_density, [mp.log(2), mp.log(3)])
                limiting = (2*mp.pi*Rn/(av**2*first**2)
                            *mp.quad(lambda u: u/(1+u)**5, [mp.log(2), mp.log(3)]))
                # Retain the exact (1-t) to expose the O(1/L) logarithmic error.
                ratio = mass/((1-time)*limiting)
                error = abs(ratio-1)
                assert mp.mpf('0.75') < ratio < mp.mpf('1.25')
                errors.append(error)
                numeric_bands.append({
                    'alpha': str(av), 'model': model_name, 'ell': str(L),
                    'exact_mass_over_finite_time_leading_mass': mp.nstr(ratio, 15),
                })
            assert errors[-1] < errors[0]/3 and errors[-1] < mp.mpf('0.03')
    done(f'exact integrated third-derivative band diagnostics ({len(numeric_bands)} cases)')

    report = {
        'status': 'passed', 'groups': groups,
        'numeric_band_precision_decimal_digits': mp.mp.dps,
        'numeric_band_cases': numeric_bands,
        'scope': 'Eleven finite identity/diagnostic groups; no computational proof of smooth comparison, Sobolev extension, or PDE nonexistence.'
    }
    target = Path(__file__).resolve().parents[1]/'build/derivative-obstruction-verification.json'
    target.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    run()
