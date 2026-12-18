"""Contrasta por fuerza bruta el emparejamiento y por adyacencia los cortes."""

from itertools import combinations
from pathlib import Path

from mitades import comprobar, corte, emparejar


def cubo_pequeno():
    aristas = [(u, v) for u, v in combinations(range(8), 2) if (u ^ v).bit_count() == 1]
    cubiertas = []
    for vertices in range(256):
        cubiertas.append((vertices.bit_count(), {
            (u, v) for u, v in aristas if vertices & ((1 << u) | (1 << v))
        }))
    for mascara in range(4096):
        grafo = {e for i, e in enumerate(aristas) if mascara & (1 << i)}
        pares = emparejar(grafo)
        assert pares <= grafo
        assert len({x for par in pares for x in par}) == 2 * len(pares)
        assert len(pares) == min(n for n, cubiertas_por_vertices in cubiertas
                                 if grafo <= cubiertas_por_vertices)


def ejemplo():
    ruta = Path(__file__).parent / "bil812/edges_q9_1532.txt"
    aristas = [tuple(map(int, linea.split())) for linea in ruta.read_text().splitlines()]
    vecinos = [set() for _ in range(512)]
    for u, v in aristas:
        vecinos[u].add(v)
        vecinos[v].add(u)
    assert all(len(a & b) <= 1 for a, b in combinations(vecinos, 2))
    for bit in range(9):
        m = 1 << bit
        mitad = [v for v in range(512) if not v & m]
        baja = sum(len(vecinos[v] - {v ^ m}) for v in mitad) // 2
        alta = sum(len(vecinos[v ^ m] - {v}) for v in mitad) // 2
        puentes = sum((v ^ m) in vecinos[v] for v in mitad)
        comunes = sum(v in vecinos[u] and (v ^ m) in vecinos[u ^ m]
                      for u, v in combinations(mitad, 2))
        assert corte(aristas, bit) == (baja, alta, comunes, 256 - puentes, puentes)

    resto = aristas[:-1]
    for datos in (resto, resto + [aristas[0]], resto + [(0, 3)], resto + [(0, 8)]):
        try:
            comprobar(datos)
        except ValueError:
            continue
        raise AssertionError("El verificador aceptó una lista inválida")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecuta el contraste sin -O")
    cubo_pequeno()
    ejemplo()
    print("Comprobados 4096 subgrafos de Q3, 130816 parejas de Q9, 9 cortes y 4 controles negativos")
