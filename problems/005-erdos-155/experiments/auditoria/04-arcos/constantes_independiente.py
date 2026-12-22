"""Recalcula desde el texto las constantes de proofs/arcos.md y proofs/ordenes.md.

No importa los programas del repositorio. Solo Fraction; pi se sustituye por
cotas racionales en el sentido que hace válida cada desigualdad.
Uso: python3 -B constantes_independiente.py
"""

from fractions import Fraction as Q

PI_LO = Q(314159265358979, 10**14)
PI_HI = Q(314159265358980, 10**14)


def cos_inf(y):
    """cos y >= 1 - y^2/2 para todo y real."""
    return 1 - y*y/2


def arcos():
    c, eps, eta = Q(1, 10**4), Q(11, 10**5), Q(1, 10**8)
    # Errores W_k <= (k(k+2)/3 + 14k + 3(2k+4) + 2k) eps + (k(k+5)/3 + k) eta <= (25k+12) eps.
    for k in range(1, 6):
        w = (Q(k*(k+2), 3) + 14*k + 3*(2*k+4) + 2*k)*eps + (Q(k*(k+5), 3) + k)*eta
        assert w <= (25*k+12)*eps
    W = [0] + [25*k+12 for k in range(1, 6)]
    C = [None, 3, 1] + [W[r-2] + W[r-3] for r in range(3, 8)]
    assert C[1:] == [3, 1, 37, 99, 149, 199, 249]
    total = sum((8-r)*C[r] for r in range(1, 8))
    assert total == 1702
    # Integral de referencia: 2/(3 pi) cos(3 pi tau), |tau| <= 17 eps.
    ref = 2/(3*PI_HI)*cos_inf(3*PI_HI*17*eps)
    assert ref > Q(21, 100)
    cota = 8 - 2*28*Q(21, 100) + 2*3*PI_HI*eps*total
    assert cota < -Q(22, 100)
    print("arcos: cota del lema", float(cota), "(texto: < -0,22)")
    # Aplicación circular: m > 5000 y b = c - 2/m en [-3 eps, eps].
    m = 5001
    assert -3*eps <= c - Q(2, m) and c <= eps and 2*c <= 2*eps
    # Aplicación en la recta.
    rho, K = Q(2, 10**12), 10**6
    B = Q(K, K+1)*(1-(K+1)*rho/2)**2
    assert B >= 1 - Q(3, 10**6)
    U = Q(5, 2) + c + Q(1, 2*10**12)
    mov = 22*7*rho
    assert mov < eta and 4*rho*sum(r*(8-r) for r in range(1, 8)) < eta
    assert 2*U - 2 - 3*B + 2*mov <= 2*eps and U - Q(1, 2) - 2*B + mov <= eps
    # Comparación con la cota elemental: 5(m-1)/2 + 2/m supera 2,5001 m - 5/2 solo si m^2 < 20000.
    assert all((Q(5*(m-1), 2) + Q(2, m) > Q(25001, 10000)*m - Q(5, 2)) == (m*m < 20000) for m in range(3, 400))
    print("arcos: la cota elemental ya da 2,5001 m - 5/2 exactamente para m <= 141")


def w_ordenes(k, j):
    if j == 0:
        return Q(0)
    if k >= 2:
        return Q(2*j*j + 7*j + 4)
    H = sum(Q(1, s) for s in range(1, j+1))
    return Q(402, 100)*(1+j)*(1+j+H) - 2 - j


def ordenes():
    delta = Q(1, 10**10)
    S = {}
    cotas = {}
    for k in range(1, 30):
        N = max(8, k+1)
        eps = Q(7, 10**5) if k == 1 else Q(26, 10**5)
        s = sum((N-r)*(2*(k-r)+1 if r <= k else w_ordenes(k, r-k) + w_ordenes(k, r-k-1))
                for r in range(1, N))
        S[k] = s
        # Coeficiente de e negativo en la sección 3.
        for j in range(1, 8-k):
            if k >= 2:
                coef = -2*(j+1)*(2*k-1) - 2*j*(j+2)*k + j*k + Q(j*(j+1), 2)
            else:
                b = Q(201, 100)*(1+j)
                par = b - 1 + b*sum(Q(r, r-1) for r in range(2, j+2))
                assert par > 2*(j+1)**2 - 1
                coef = -2*par + j + Q(j*(j+1), 2)
            assert coef < 0
        omega_sup = 3*PI_HI - Q(1, 2)
        assert omega_sup < 9
        cos14 = cos_inf(Q(1, 4))
        assert cos14 >= Q(31, 32)
        tau = Q(28, 2000) + Q(26, 10**5)
        integ = 2*cos14/9*cos_inf(9*tau)
        assert integ > Q(213, 1000)
        cotas[k] = N*(1 - Q(213, 1000)*(N-1)) + 18*eps*s + Q(18*N*N, 10**6)
        assert cotas[k] < 0
    print("ordenes: S_1..S_7 =", [float(S[k]) for k in range(1, 8)])
    peor = max(cotas, key=cotas.get)
    print("ordenes: mayor cota de (5)", cotas[peor], "en k =", peor)
    # Sección 5.
    n, h, eps = 30, Q(3, 10), Q(26, 10**5)
    assert Q(58, 2000) + eps < Q(3, 100)
    sup = Q(1, 4) + Q(3, 100)**2 + 59*(eps + 2*delta)
    Vv = 1/(n*h) + Q(n-1, n)*(1 + delta/h + 1/(4000*h*h))
    inf = Q(314, 100)**2/(32*Vv) - h/(3*n) - Q(n-1, n)*(h*h/6 + delta*h/3 + Q(1, 4000))
    assert PI_LO > Q(314, 100) and inf > Q(267, 1000) > Q(2663, 10000) > sup
    print("ordenes: D_0 >=", float(inf), " D <=", float(sup))


def nucleos():
    """Comprueba por integración exacta K(d), R(d) y sus integrales con h = 3/10."""
    h = Q(3, 10)

    def integra_lineal_por_tramos(f, puntos):
        # Simpson es exacto para polinomios de grado <= 3 en cada tramo.
        tot = Q(0)
        for p, q in zip(puntos, puntos[1:]):
            tot += (q-p)/6*(f(p) + 4*f((p+q)/2) + f(q))
        return tot

    K = lambda v: max(0, h-abs(v))/h**2
    for d in [Q(0), Q(1, 10), Q(-7, 100), Q(29, 100), Q(3, 10), Q(1, 2)]:
        R = integra_lineal_por_tramos(lambda v: (abs(d+v)-abs(d))*K(v),
                                      sorted({-h, h, Q(0), -d} | ({-d} if abs(d) < h else set())))
        assert R == max(0, h-abs(d))**3/(3*h*h), (d, R)
    assert integra_lineal_por_tramos(K, [-h, Q(0), h]) == 1
    Rf = lambda d: max(0, h-abs(d))**3/(3*h*h)
    assert integra_lineal_por_tramos(Rf, [-h, Q(0), h]) == h*h/6
    print("ordenes: K y R comprobados por integración exacta")


def identidades(semilla=155):
    """Contraste numérico (coma flotante, no es prueba) de las identidades de cuadrado
    de módulo en arcos.md (signos alternos, 3 pi), ordenes.md (5) y fases.md (2)."""
    import cmath
    import math
    import random
    rnd = random.Random(semilla)
    for _ in range(20):
        m = rnd.randint(9, 40)
        g = [rnd.uniform(0, 3) for _ in range(m)]
        X = lambda i, r: sum(g[(i+l) % m] for l in range(r))
        C = rnd.uniform(0.9, 1.1)
        casos = [(8, lambda j: (-1)**j, lambda x, r: 3*math.pi*x),
                 (8, lambda j: 1, lambda x, r: (3*math.pi-0.5)*(x-r*C)),
                 (9, lambda j: (j+1)*(9-j), lambda x, r: 11*math.pi/4*(x-r))]
        for N, v, fase in casos:
            izq = sum(abs(sum(v(j)*cmath.exp(1j*fase(X(i, j), j)) for j in range(N)))**2
                      for i in range(m))/m
            der = sum(v(j)**2 for j in range(N)) + 2*sum(
                v(j)*v(j+r)*sum(math.cos(fase(X(i, r), r)) for i in range(m))/m
                for r in range(1, N) for j in range(N-r))
            assert abs(izq-der) < 1e-8*max(1, abs(izq)), (izq, der)
    print("identidades de cuadrado de módulo: 60 casos aleatorios coinciden")


def vacuidad():
    """La inclusión [L+1, L+2,501m-9/2] en D+D se sigue de contar diferencias si
    floor(L+2,501m-9/2) <= m(m-1): ningún periodo P <= m(m-1) admite m(m-1) restos distintos.
    Óptimos G(m), m <= 28, de OEIS A003022 (tal como los cita literature.md)."""
    G = [0, 1, 3, 6, 11, 17, 25, 34, 44, 55, 72, 85, 106, 127, 151, 177, 199, 216, 246,
         283, 333, 356, 372, 425, 480, 492, 553, 585]
    for m in range(3, 29):
        L = G[m-1]
        assert (L + Q(2501, 1000)*m - Q(9, 2)) // 1 <= m*(m-1), m
    # Frontera 585: m = 29, L = 587 (hipotético).
    assert (587 + Q(2501, 1000)*29 - Q(9, 2)) // 1 <= 29*28
    saltos = [m for m in range(3, 29) if G[m-1] - G[m-2] == 2]
    print("vacuidad: para 3 <= m <= 29 (con L=587 en m=29) la inclusión es consecuencia del recuento;"
          " saltos de 2 conocidos en m =", saltos)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    arcos()
    ordenes()
    nucleos()
    identidades()
    vacuidad()
