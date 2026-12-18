"""Intercambia dos bits de la mitad alta antes de aplicar cada XOR del corte 0."""

from itertools import combinations
from pathlib import Path

from desplazamientos import certificado, desplazar
from mitades import comprobar


def intercambiar(x, i, j):
    if (x >> i) & 1 != (x >> j) & 1:
        return x ^ (1 << i) ^ (1 << j)
    return x


def generar(aristas):
    comprobar(aristas)
    baja = {(u // 2, v // 2) for u, v in aristas if u % 2 == v % 2 == 0}
    alta = {(u // 2, v // 2) for u, v in aristas if u % 2 == v % 2 == 1}
    for i, j in combinations(range(8), 2):
        imagen = [intercambiar(x, i, j) for x in range(256)]
        permutada = {(imagen[u], imagen[v]) for u, v in alta}
        for t, puentes, pares in desplazar(baja, permutada):
            yield f"{i} {j} {certificado(t, puentes, pares)}"
            if len(puentes) >= 169:
                return


if __name__ == "__main__":
    ruta = Path(__file__).parent / "bil812/edges_q9_1532.txt"
    aristas = [tuple(map(int, linea.split())) for linea in ruta.read_text().splitlines()]
    for fila in generar(aristas):
        print(fila)
