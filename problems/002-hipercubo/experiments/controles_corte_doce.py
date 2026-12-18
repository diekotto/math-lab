"""Revisa las formas, los ciclos disjuntos y los tres certificados de doce vértices."""

from collections import Counter
from itertools import combinations
from pathlib import Path

from controles_corte_diez import comprobar_fila
from corte_doce import extensiones, formas
from otras_mitades import cara
from verificar_corte_diez import conjuntos
from verificar_desplazamientos import leer_original


def ciclos_disjuntos():
    # Dos ciclos de seis sin enlaces, con uno y con dos. Solo el último admite otro camino.
    vecinos = [set() for _ in range(256)]
    ciclo = [0, 1, 3, 7, 5, 4, 0]
    for base in (0, 8):
        for x, y in zip(ciclo, ciclo[1:]):
            vecinos[base+x].add(base+y)
            vecinos[base+y].add(base+x)
    t = frozenset(ciclo) | {8+x for x in ciclo}
    for v in (None, 0, 7):
        if v is not None:
            vecinos[v].add(8+v)
            vecinos[8+v].add(v)
        if set(conjuntos(vecinos, 12)) != ({t} if v == 7 else set()):
            raise AssertionError(v)


if __name__ == "__main__":
    ciclos_disjuntos()
    if Counter(sum(map(len, g)) for g in formas(5)) != {14: 3, 15: 2}:
        raise AssertionError("Reparto 5 + 7")
    seis = list(formas(6))
    if Counter(sum(map(len, g)) for g in seis) != {12: 2, 13: 4, 14: 15, 15: 8, 16: 1}:
        raise AssertionError("Reparto 6 + 6")
    if not any(len(grupo) == 5 for g in seis for grupo in g):
        raise AssertionError("Se omitió el grado cinco")

    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    filas = Path(__file__).with_name("corte_doce.txt").read_text().splitlines()
    if len(filas) != 3:
        raise AssertionError("Se esperaban tres certificados")
    previos = set(extensiones())
    for i, fila in enumerate(filas):
        t = frozenset(map(int, fila.split()[0].split(",")))
        if (t in previos) != (i != 0) or sum(v.bit_count() % 2 for v in t) != 6:
            raise AssertionError(t)
        comprobar_fila(fila, cubo, baja, alta, original, 12, 1524 if i == 0 else 1522)
    print("Ciclos disjuntos, 35 formas, tres testigos y doce alteraciones comprobados")
