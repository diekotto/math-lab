"""Compara TRC4C8(R)[11,11] de Afshari y Maghasedi (p. 2) con el tablero."""
from collections import Counter

from contraste import grafo_formula, grafo_geometrico
from once import N, construccion


def nanotoro(n):
    indices = range(1, n + 1)
    grafo = {(j, i, t): set() for i in indices for j in indices for t in range(4)}

    def unir(u, v):
        grafo[u].add(v)
        grafo[v].add(u)

    for i in indices:
        for j in indices:
            for a, b in [(0, 1), (0, 2), (1, 3), (2, 3)]:
                unir((j, i, a), (j, i, b))
            unir((j, i, 0), (j % n + 1, i, 3))
            unir((j, i, 1), (j, i % n + 1, 2))
    return grafo


def tablero(v):
    j, i, t = v
    return i - 1, j - 1, "NESO".index("ESNO"[t])


if __name__ == "__main__":
    grafo = nanotoro(N)
    traducido = {tablero(v): set(map(tablero, vecinos)) for v, vecinos in grafo.items()}
    if len(traducido) != len(grafo) or not traducido == grafo_formula(N) == grafo_geometrico(N):
        raise ValueError("El cambio de coordenadas no preserva el grafo")

    banda = construccion()
    marcas = {v for v in grafo if tablero(v) in banda}
    cobertura = Counter(len(vecinos & marcas) for vecinos in grafo.values())
    if len(marcas) != 165 or cobertura != {1: 473, 2: 11}:
        raise ValueError(f"Cobertura inesperada con {len(marcas)} marcas: {cobertura}")
    print(f"{len(grafo)} vértices, {sum(map(len, grafo.values())) // 2} aristas")
    print(f"{len(marcas)} marcas, vértices por número de vecinos marcados: {dict(cobertura)}")
