"""Prueba las formas, los ciclos unidos y los seis testigos de trece vértices."""

from collections import Counter
from itertools import combinations
from pathlib import Path

from controles_corte_diez import comprobar_fila
from corte_doce import extensiones, formas
from otras_mitades import cara
from verificar_corte_diez import conjuntos
from verificar_desplazamientos import leer_original


def comprobar_ciclos():
    # Grafos sintéticos para probar el recorrido, sin aplicar las cotas de la mitad real.
    vecinos = [set() for _ in range(256)]

    def unir(camino):
        for x, y in zip(camino, camino[1:]):
            vecinos[x].add(y)
            vecinos[y].add(x)

    unir([0, 1, 2, 3, 4, 5, 0])
    unir([6, 7, 8, 9, 10, 11, 6])
    unir([0, 12, 6])
    if set(conjuntos(vecinos, 13)):
        raise AssertionError("Dos ciclos unidos solo por un camino")
    unir([3, 8])
    if set(conjuntos(vecinos, 13)) != {frozenset(range(13))}:
        raise AssertionError("Falta el caso con un segundo enlace")

    vecinos = [set() for _ in range(256)]
    unir([0, 1, 2, 3, 4, 5, 0])
    unir([0, 6, 7, 8, 9, 10, 11, 12, 0])
    if set(conjuntos(vecinos, 13)) != {frozenset(range(13))}:
        raise AssertionError("Ciclos de seis y ocho con un vértice común")


if __name__ == "__main__":
    comprobar_ciclos()
    if Counter(sum(map(len, g)) for g in formas(5, 13)) != {16: 2, 17: 1}:
        raise AssertionError("Reparto 5 + 8")
    if Counter(sum(map(len, g)) for g in formas(6, 13)) != {14: 5, 15: 18, 16: 25, 17: 5, 18: 1}:
        raise AssertionError("Reparto 6 + 7")

    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    filas = Path(__file__).with_name("corte_trece.txt").read_text().splitlines()
    previos = set(extensiones("corte_doce.txt"))
    if len(previos) != 732 or len(filas) != 6:
        raise AssertionError("Cobertura incorrecta")
    for fila, total in zip(filas, (1523, 1523, 1521, 1523, 1521, 1523)):
        t = frozenset(map(int, fila.split()[0].split(",")))
        if sum(v.bit_count() % 2 for v in t) not in (6, 7):
            raise AssertionError(t)
        previos.discard(t)
        comprobar_fila(fila, cubo, baja, alta, original, 13, total)
    if len(previos) != 728:
        raise AssertionError("Se esperaban cuatro extensiones válidas")
    print("Ciclos unidos, 57 formas, seis testigos y 24 alteraciones comprobados")
