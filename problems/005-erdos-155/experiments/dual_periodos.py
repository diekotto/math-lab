"""Descubre los pesos para excluir periodos del recorte de 28. No se usa para verificarlos."""

from itertools import combinations

import numpy as np
from scipy.optimize import linprog


def genera():
    pares = list(combinations(range(29), 2))
    cortes = np.array([[int(i <= r < j) for r in range(28)] for i, j in pares])
    posiciones = np.tri(29, 28, k=-1, dtype=np.int64)
    t = np.arange(1, len(pares) + 1)
    minimos = t * (t + 1) // 2
    grupos = [np.array([i]) for i, (x, y) in enumerate(pares) if x + 1 == y]

    def lado(k):
        altos = np.repeat(posiciones[::-1], 2, axis=0)
        return 2 * posiciones[:k].sum(0) - altos[:k].sum(0)

    casos = [(18, 0)] + [(s - j, j) for s in (19, 18) for j in range(9, 0, -1)]
    for k, j in casos:
        if j:
            objetivo = j * lado(k) + k * lado(j)[::-1]
            umbral = (587 - 2 * (757 if k + j == 19 else 775)) * k * j
        else:
            objetivo = 2 * (posiciones[:19].sum(0) - posiciones[19:28].sum(0))
            umbral = -2985
        for _ in range(100):
            matriz = np.array([cortes[f].sum(0) for f in grupos])
            cotas = np.array([minimos[len(f) - 1] for f in grupos])
            sol = linprog(objetivo, -matriz, -cotas, [posiciones[-1]], [587],
                          bounds=(None, None), method="highs-ds")
            if not sol.success:
                raise RuntimeError(sol.message)
            if sol.fun > umbral + 1e-6:
                break
            distancias = cortes @ sol.x
            orden = distancias.argsort(kind="stable")
            z = minimos - distancias[orden].cumsum()
            maximos = (z > 1e-6) & (z >= np.r_[0, z[:-1]]) & (z >= np.r_[z[1:], 0])
            grupos.extend(orden[:i + 1] for i in np.flatnonzero(maximos))
        else:
            raise RuntimeError(f"No se alcanzó la cota para {k}, {j}")

        pesos = np.rint(-sol.ineqlin.marginals * 10**7).astype(np.int64)
        if j:
            print()
        print(k, j)
        for grupo, peso in zip(grupos, pesos, strict=True):
            if peso:
                anchos = [0] * 29
                for indice in sorted(grupo):
                    x, y = pares[indice]
                    anchos[x] += 1
                    assert x + anchos[x] == y
                print(peso, "".join("0123456789ABCDEF"[r] for r in anchos))


if __name__ == "__main__":
    genera()
