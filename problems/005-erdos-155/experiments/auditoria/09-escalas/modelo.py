"""Auditoría 09 · intento de refutar las desigualdades del bloque en el modelo.

Construye listas que cumplen el presupuesto conjunto P(D) <= D (las de
proofs/cuadratica.md y una variante voraz) y comprueba sobre ellas, con
aritmética exacta donde es barato:
  - proofs/rangos.md (1) para selecciones de filas aleatorias,
  - proofs/escalas.md (1) para pesos q decrecientes aleatorios,
  - proofs/escalas.md (8),
  - el máximo de h_j/j^2 frente a 2 log t + c_* de proofs/raiz.md.
Estas desigualdades solo usan el presupuesto y las 2j marcas hasta h_j,
así que una violación refutaría la prueba. Uso: python3 modelo.py
"""

import random
from bisect import bisect_right
from fractions import Fraction
from math import ceil, sqrt, log, floor

GAMMA = 0.57721566490153286061
C_ESTRELLA = 2.2620331788


def presupuesto(listas):
    dist = sorted(y - x for l in listas for i, x in enumerate(l) for y in l[i + 1:])
    return all(d >= k for k, d in enumerate(dist, 1))


def cuadratica(t):
    n = 2 * t
    u = 0.5 * log(2 * n) + GAMMA - 0.5 + n ** -0.2
    cola = [floor(u * i * i) for i in range(2, n)]
    return [0, 1, *cola], [0, 2, *cola]


def voraz(t):
    """Dos listas iguales salvo el inicio; cada marca es la menor que respeta P(D) <= D."""
    a, b = [0, 1], [0, 2]
    cuenta = {1: 1, 2: 1}
    while len(a) < 2 * t:
        x = max(a[-1], b[-1]) + 1
        while True:
            nuevas = {}
            for l in (a, b):
                for y in l:
                    nuevas[x - y] = nuevas.get(x - y, 0) + 1
            total = dict(cuenta)
            for d, c in nuevas.items():
                total[d] = total.get(d, 0) + c
            acum, ok = 0, True
            for d in sorted(total):
                acum += total[d]
                if acum > d:
                    ok = False
                    break
            if ok:
                break
            x += 1
        a.append(x)
        b.append(x)
        cuenta = total
    return a, b


def alturas(a, b, t):
    C = [max(a[i] + b[s - i] for i in range(s + 1)) for s in range(2 * t)]
    return [0] + [C[2 * j - 1] for j in range(1, t + 1)]


def comprueba(nombre, a, b, t, rng):
    assert len(a) == len(b) == 2 * t and presupuesto([a, b]), nombre
    h = alturas(a, b, t)
    for j in range(1, t + 1):
        assert sum(x <= h[j] for x in a) >= 2 * j and sum(x <= h[j] for x in b) >= 2 * j
    T = t
    R = sqrt(T / 2)
    # rangos.md (1)
    for _ in range(300):
        ds = rng.sample(range(1, 2 * T), rng.randint(1, min(40, 2 * T - 1)))
        filas = [(d, rng.randint(d // 2 + 1, T)) for d in ds]
        P = 2 * sum(2 * j - d for d, j in filas)
        assert P * (P + 1) <= 4 * sum(d * h[j] for d, j in filas), (nombre, filas)
    # escalas.md (1)
    peor = 0.0
    for _ in range(300):
        q = sorted((rng.random() ** rng.choice((1, 3, 8)) for _ in range(T)), reverse=True)
        corte = rng.randint(1, T)
        q = [x if i < corte else 0.0 for i, x in enumerate(q)]
        izq = 8 * max(0.0, sum(q) - R * q[0]) ** 2
        der = sum((h[j] - h[j - 1]) * q[j - 1] ** 2 for j in range(1, T + 1))
        assert izq <= der * (1 + 1e-12), (nombre, izq, der)
        peor = max(peor, izq / der)
    # escalas.md (8), exacto salvo R
    z = [max(0.0, j - R) for j in range(T + 1)]
    s8 = sum((z[j] ** 2 - z[j - 1] ** 2) / h[j] for j in range(1, T + 1))
    assert s8 <= 0.5
    r = ceil(sqrt(t))
    cmax = max(Fraction(h[j], j * j) for j in range(r, t + 1))
    print(f"{nombre} t={t}: max (1)izq/der={peor:.3f}, (8)={s8:.3f}, "
          f"max h_j/j^2 - 2log t = {float(cmax) - 2 * log(t):.3f} (raiz: >= {C_ESTRELLA:.3f} - o(1))")


def main():
    rng = random.Random(20261222)
    for t in (32, 128, 256):
        comprueba("cuadratica", *cuadratica(t), t, rng)
    for t in (32, 96):
        comprueba("voraz", *voraz(t), t, rng)


if __name__ == "__main__":
    main()
