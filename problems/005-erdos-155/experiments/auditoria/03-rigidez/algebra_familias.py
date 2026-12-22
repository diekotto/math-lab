"""Auditoría de identidades algebraicas de rigidez, ventana, cadenas-campos y cubica.

- Fórmulas de tau y phi de Bose–Chowla y Ruzsa contra colisiones por fuerza bruta.
- Identidad de la norma y tabla de posiciones de proofs/cubica.md.
- Congruencias de la construcción de Singer (rigidez, cortes, ventana).
Ejecutar: python3 -B algebra_familias.py
"""


def bose_chowla(p):
    # F_{p^2} = K[th]/(th^2 - T th + N) con el primer polinomio irreducible.
    T, N = next((T, N) for T in range(p) for N in range(1, p)
                if all((x * x - T * x + N) % p for x in range(p)))

    def mul(x, y):
        a, b = x
        c, d = y
        bd = b * d  # th^2 = T th - N
        return ((a * c - bd * N) % p, (a * d + b * c + bd * T) % p)

    elems = [(a, b) for a in range(p) for b in range(p) if (a, b) != (0, 0)]
    inv = {x: next(y for y in elems if mul(x, y) == (1, 0)) for x in elems}
    casos = 0
    for d, e in elems:
        if e == 1:
            continue  # delta en th+K sería una marca
        di = inv[(d, e)]
        for z in range(p):
            sols = []
            for s in range(p):
                r = mul(mul((z, 1), (s, 1)), di)
                if r[1] == 1:
                    sols.append((s, r[0]))
            den = (e * z - d) % p
            if den == 0:
                continue  # parámetro excluido (polo de tau)
            iden = pow(den, -1, p)
            tau = (d * z - d * d + (1 - e) * (d * T + e * N)) * iden % p
            phi = (z + (1 - e) * (z * z + T * z + N) * iden) % p
            assert sols == [(tau, phi)], (p, d, e, z, sols, tau, phi)
            casos += 1
    return casos


def ruzsa(p):
    casos = 0
    for b in range(p):
        for c in range(1, p):
            if b == c:
                continue
            for z in range(1, p):
                sols = [(w, f) for w in range(1, p) for f in range(1, p)
                        if (z + w - f - b) % p == 0 and (z * w - f * c) % p == 0]
                if z == c:
                    continue
                iz = pow(z - c, -1, p)
                tau, phi = c * (z - b) * iz % p, z * (z - b) * iz % p
                esperado = [(tau, phi)] if tau and phi else []
                assert sols == esperado, (p, b, c, z, sols)
                casos += 1
    return casos


def pmul(a, b):  # producto en GF(2)[u], polinomios como enteros
    r = 0
    while b:
        if b & 1:
            r ^= a
        a, b = a << 1, b >> 1
    return r


def cubica():
    u = 0b10
    U = pmul(u, u) ^ u
    C = 1 ^ U ^ pmul(U, U)
    izq = pmul(pmul(u, u), u) ^ pmul(C, u) ^ pmul(U, C)
    der = pmul(pmul(U, U), pmul(u ^ 1, u ^ 1))
    assert izq == der
    tabla = {}
    for k in range(3, 80, 2):
        Q = 2 ** k
        w = Q * Q - 1
        for eps, b, B, J in ((0, 4 * Q - 1, 4 * Q + 1, 15), (1, 2 * Q + 1, 2 * Q - 1, 3)):
            assert b * B == (J + 1) * w + J
            c = pow(b, -1, J)
            clave = (eps, k % 4 if eps == 0 else None)
            tabla.setdefault(clave, set()).add((c, f"{J - c}/{J}"))
    assert tabla == {(0, 1): {(13, "2/15")}, (0, 3): {(1, "14/15")}, (1, None): {(2, "1/3")}}
    return tabla


def singer(r, q):
    R, T = 2 ** r, 2 ** (3 * r - 1)
    v = q * q + q + 1
    num = (R - 1) * v - 1
    assert num % (T - 1) == 0
    s = num // (T - 1)
    assert (T - 1) * (-s) % v == 1 and 0 < s < v
    ti = pow(T - 1, -1, v)
    # Imágenes de y, Ty, 2y, 2Ty bajo z -> (z-y)/((T-1)y), en exponentes.
    imgs = [(c - 1) * ti % v for c in (1, T, 2, 2 * T)]
    assert imgs == [0, 1, v - s, v - s + 2]
    return s / v


def ventana_potencias(r=2, hmax=10 ** 6):
    T = 2 ** (3 * r - 1)
    x = lambda j: (T ** j - 1) // (T - 1)
    pres = {2 * (x(j) - 1) for j in range(2, 8)}
    for h in range(1, hmax + 1):
        n = 2 * T + (T - 1) * h
        assert (n & (n - 1) == 0) == (h in pres), h


if __name__ == "__main__":
    print("Bose–Chowla, casos:", {p: bose_chowla(p) for p in (3, 5, 7, 11, 13)})
    print("Ruzsa, casos:", {p: ruzsa(p) for p in (5, 7, 11, 13)})
    print("cúbica:", cubica())
    for r in range(2, 7):
        R, T = 2 ** r, 2 ** (3 * r - 1)
        print("rigidez r", r, "s/v", singer(r, R * T))
        for l in (2, 3):
            singer(r, R * T ** l)
    singer(2, 4 * 32 ** 64)  # ventana: q = R T^{2T} con r=2
    ventana_potencias()
    print("congruencias de Singer y marcas prescritas de la ventana: correctas")
