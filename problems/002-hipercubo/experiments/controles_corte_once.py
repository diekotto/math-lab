"""Prueba los dos ciclos con un vértice común y reconstruye los tres testigos en Q9."""

from itertools import combinations
from pathlib import Path

from controles_corte_diez import comprobar_fila
from corte_once import tres_caminos
from otras_mitades import cara
from verificar_corte_diez import conjuntos
from verificar_desplazamientos import leer_original


def ciclos_unidos():
    vecinos = [set() for _ in range(256)]
    ciclo = [0, 1, 3, 7, 5, 4, 0]
    for escala in (1, 8):
        for x, y in zip(ciclo, ciclo[1:]):
            vecinos[x*escala].add(y*escala)
            vecinos[y*escala].add(x*escala)
    t = frozenset(ciclo) | {8*x for x in ciclo}
    if set(conjuntos(vecinos, 11)) != {t}:
        raise AssertionError("Dos ciclos de seis unidos en un vértice")


if __name__ == "__main__":
    ciclos_unidos()
    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    if len(set(tres_caminos(alta))) != 8:
        raise AssertionError("Se esperaban ocho conjuntos con tres caminos")

    filas = Path(__file__).with_name("corte_once.txt").read_text().splitlines()
    if len(filas) != 3:
        raise AssertionError("Se esperaban tres certificados")
    for fila in filas:
        comprobar_fila(fila, cubo, baja, alta, original, 11, 1523)
    print("Ciclos unidos, ocho conjuntos, tres testigos y doce alteraciones comprobados")
