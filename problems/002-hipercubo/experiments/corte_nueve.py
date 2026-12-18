"""Comprueba las extensiones del cambio de ocho y los conjuntos de grado interno mínimo dos."""

from collections import Counter
from itertools import combinations
from pathlib import Path

from corte_delta import delta
from otras_mitades import cara
from verificar_desplazamientos import leer_original


def nucleos(alta):
    vecinos = [set() for _ in range(256)]
    for x, y in alta:
        vecinos[x].add(y)
        vecinos[y].add(x)

    # Cada pareja del lado pequeño tiene a lo sumo un vecino común.
    via = [{} for _ in vecinos]
    for z, adyacentes in enumerate(vecinos):
        for x, y in combinations(adyacentes, 2):
            if y in via[x]:
                raise ValueError("Cuadrado en la mitad alta")
            via[x][y] = via[y][x] = z

    # Las cinco parejas son ab, ac, bc, ad y bd. La pareja cd queda fuera.
    for a in range(256):
        for b in via[a]:
            if a >= b:
                continue
            for c, d in combinations(via[a].keys() & via[b].keys(), 2):
                t = {a, b, c, d, via[a][b], via[a][c], via[b][c], via[a][d], via[b][d]}
                if len(t) == 9:
                    yield t


if __name__ == "__main__":
    alta = cara(leer_original(), 0, 1)
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    (fila,) = Path(__file__).with_name("corte_ocho.txt").read_text().splitlines()
    ocho = set(map(int, fila.split()[0].split(",")))
    if len(ocho) != 8 or len(alta ^ delta(cubo, ocho)) != 682:
        raise ValueError("Cambio de ocho inválido")

    extensiones = Counter(len(alta ^ delta(cubo, ocho | {v})) for v in set(range(256)) - ocho)
    testigo = alta ^ delta(cubo, ocho | {0})
    if 0 in ocho or len(testigo) != 680:
        raise ValueError("La extensión con cero no alcanza 680")
    lados = Counter()
    for i, j in combinations([1 << k for k in range(8)], 2):
        for x in range(256):
            if not x & (i | j):
                cara_cuadrada = {(x, x+i), (x, x+j), (x+i, x+i+j), (x+j, x+i+j)}
                lados[len(testigo & cara_cuadrada)] += 1
    if lados != {1: 308, 3: 1484}:
        raise ValueError(lados)

    internos = Counter()
    for t in nucleos(alta):
        corte = delta(cubo, t)
        if len(corte) != 48:
            raise ValueError(f"Se esperaban doce aristas internas en {t}")
        internos[len(alta ^ corte)] += 1

    if extensiones != {680: 166, 678: 80, 676: 2} or internos.total() != 17045:
        raise ValueError((extensiones, internos))
    for nombre, histograma in (("Extensiones", extensiones), ("Grado mínimo dos", internos)):
        print(nombre, histograma.total(), dict(sorted(histograma.items())))
        if max(histograma) != 680:
            raise ValueError(histograma)
