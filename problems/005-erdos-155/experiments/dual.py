"""Busca cotas por sumas de distancias. El certificado se comprueba por enteros aparte."""

from fractions import Fraction
from itertools import combinations
from math import lcm

import numpy as np
from scipy.optimize import linprog


def certificado(n):
    pares = list(combinations(range(n), 2))
    filas = np.array([[int(i <= k < j) for k in range(n - 1)] for i, j in pares])
    orden = np.argsort(filas.sum(1), kind="stable")
    grupos = [orden[:i] for i in range(1, len(pares) + 1)]
    matriz = filas[orden].cumsum(0)
    t = np.arange(1, len(pares) + 1)
    triangulos = t * (t + 1) // 2
    cotas = triangulos
    for _ in range(200):
        sol = linprog(np.ones(n - 1), -matriz, -cotas, bounds=(1, None), method="highs-ds")
        if not sol.success:
            raise RuntimeError(sol.message)
        longitudes = filas @ sol.x
        orden = longitudes.argsort(kind="stable")
        falta = triangulos - longitudes[orden].cumsum()
        if falta.max() < 1e-6:
            break
        indices = np.where((falta > 1e-6) & (falta >= np.r_[0, falta[:-1]])
                           & (falta >= np.r_[falta[1:], 0]))[0]
        grupos.extend(orden[:i+1] for i in indices)
        matriz = np.vstack([matriz, filas[orden].cumsum(0)[indices]])
        cotas = np.hstack([cotas, triangulos[indices]])
    else:
        raise RuntimeError(f"No se estabilizó la separación para {n}")

    activos = [(Fraction(float(-y)).limit_denominator(10**6), grupo)
               for y, grupo in zip(sol.ineqlin.marginals, grupos, strict=True) if y < -1e-8]
    escala = lcm(*(peso.denominator for peso, _ in activos))
    for peso, grupo in sorted(activos, key=lambda par: len(par[1])):
        anchos = [0] * n
        for k in sorted(grupo):
            i, j = pares[k]
            assert j == i + anchos[i] + 1
            anchos[i] += 1
        print(int(escala * peso), "".join("0123456789ABCDEF"[a] for a in anchos))


if __name__ == "__main__":
    for m in range(30, 36):
        certificado(m)
