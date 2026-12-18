"""Cuenta cuántas de las 7424 posiciones probadas de la mitad alta son conjuntos de aristas distintos.

No importa ningún otro programa de la carpeta.
"""

from itertools import combinations
from pathlib import Path


def intercambio(x, i, j):
    a, b = x >> i & 1, x >> j & 1
    return x - (a << i) - (b << j) + (b << i) + (a << j)


if __name__ == "__main__":
    ruta = Path(__file__).parent / "bil812/edges_q9_1532.txt"
    aristas = [tuple(map(int, linea.split())) for linea in ruta.read_text().splitlines()]
    baja = frozenset((u >> 1, v >> 1) for u, v in aristas if u % 2 == v % 2 == 0)
    alta = [(u >> 1, v >> 1) for u, v in aristas if u % 2 == v % 2 == 1]
    if len(baja) != 682 or len(alta) != 682:
        raise ValueError("Mitades incompletas")

    posiciones = {}
    for bits in [None, *combinations(range(8), 2)]:
        imagen = [x if bits is None else intercambio(x, *bits) for x in range(256)]
        for t in range(256):
            colocada = frozenset(tuple(sorted((imagen[a] ^ t, imagen[b] ^ t))) for a, b in alta)
            posiciones.setdefault(colocada, []).append((bits, t))

    print("Transformaciones", sum(map(len, posiciones.values())), "· mitades altas distintas", len(posiciones))
    print("La original solo aparece en", posiciones[frozenset(alta)])
    print("La mitad baja aparece entre ellas:", baja in posiciones)
    if len(posiciones) != 7424:
        raise SystemExit("Hay posiciones repetidas")
    if posiciones[frozenset(alta)] != [(None, 0)] or baja in posiciones:
        raise SystemExit("La identidad o la coincidencia entre mitades difiere de lo previsto")
