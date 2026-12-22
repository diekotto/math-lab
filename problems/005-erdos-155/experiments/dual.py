"""Busca pesos por simetría. Las dos verificaciones exactas admiten reglas arbitrarias."""

from fractions import Fraction
from itertools import combinations
from math import lcm

import numpy as np
from scipy.optimize import linprog


def certificado(n):
    i, j = np.array(list(combinations(range(n), 2))).T
    huecos = np.arange(n - 1)
    reflejo = np.eye(n // 2, dtype=int)[np.minimum(huecos, huecos[::-1])]
    puntos = np.vstack([np.zeros((1, n // 2), int), reflejo.cumsum(0)])
    filas = puntos[j] - puntos[i]
    orden = np.argsort(j - i, kind="stable")
    grupos = [orden[:t] for t in np.flatnonzero(np.diff((j - i)[orden])) + 1] + [orden]
    matriz = [filas[g].sum(0) for g in grupos]
    t = np.arange(1, len(i) + 1)
    triangulos = t * (t + 1) // 2
    cotas = [triangulos[len(g) - 1] for g in grupos]
    for _ in range(200):
        sol = linprog(puntos[-1], -np.array(matriz), -np.array(cotas), method="highs-ds")
        if not sol.success:
            raise RuntimeError(sol.message)
        longitudes = filas @ sol.x
        orden = longitudes.argsort(kind="stable")
        falta = triangulos - longitudes[orden].cumsum()
        if falta.max() < 1e-6:
            break
        indices = np.flatnonzero((falta > 1e-6) & (falta >= np.r_[0, falta[:-1]])
                                 & (falta >= np.r_[falta[1:], 0]))
        for k in indices:
            grupos.append(orden[:k + 1])
            matriz.append(filas[grupos[-1]].sum(0))
            cotas.append(triangulos[k])
    else:
        raise RuntimeError(f"No se estabilizó la separación para {n}")

    activos = []
    for y, g in zip(sol.ineqlin.marginals, grupos, strict=True):
        if y >= -1e-9:
            continue
        peso = Fraction(float(-y)).limit_denominator(10**7)
        a = np.bincount(i[g], minlength=n)
        b = np.bincount(n - 1 - j[g], minlength=n)
        assert np.all(j[g] <= i[g] + a[i[g]]) and np.all(j[g] <= i[g] + b[n - 1 - j[g]])
        if np.array_equal(a, b):
            activos.append((peso, a))
        else:
            activos.extend([(peso / 2, a), (peso / 2, b)])
    escala = lcm(*(peso.denominator for peso, _ in activos))
    for peso, anchos in sorted(activos, key=lambda par: sum(par[1])):
        print(int(escala * peso), "".join("0123456789ABCDEF"[a] for a in anchos))


if __name__ == "__main__":
    for m in (30, 31, 32, 33, 34, 35, 37, 38, 39, 40, 42, 43, 44, 45, 48, 49, 50, 51, 56):
        certificado(m)
