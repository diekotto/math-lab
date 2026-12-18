"""Comprueba la poda de formas, el recorrido por grados y los siete certificados."""

from collections import Counter
from itertools import combinations
from pathlib import Path

from controles_corte_diez import comprobar_fila
from corte_catorce import admite_cuerdas
from corte_doce import extensiones, formas
from otras_mitades import cara
from verificar_corte_catorce import conjuntos
from verificar_desplazamientos import leer_original


def comprobar_formas():
    for n, total, posibles in ((5, 1, 0), (6, 60, 3), (7, 273, 84)):
        lista = list(formas(n, 14))
        if len(lista) != total or sum(map(admite_cuerdas, lista)) != posibles:
            raise AssertionError((n, 14-n))


def comprobar_grados(alta):
    vecinos = [set() for _ in range(256)]
    for x, y in alta:
        vecinos[x].add(y)
        vecinos[y].add(x)
    # Los dos casos de trece que no venían de doce deben sobrevivir.
    filas = Path(__file__).with_name("corte_trece.txt").read_text().splitlines()
    previos = {frozenset(map(int, f.split()[0].split(","))) for f in filas}
    esperados = previos - set(extensiones("corte_doce.txt"))
    encontrados = set(conjuntos(vecinos, 13))
    if len(esperados) != 2 or encontrados & previos != esperados:
        raise AssertionError("El contraste no reproduce el caso de trece")


if __name__ == "__main__":
    comprobar_formas()
    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    comprobar_grados(alta)
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    frecuencia = Counter(extensiones("corte_trece.txt"))
    if Counter(frecuencia.values()) != {1: 1456, 2: 1}:
        raise AssertionError("Multiplicidades incorrectas")
    filas = Path(__file__).with_name("corte_catorce.txt").read_text().splitlines()
    totales = (1522, 1520, 1522, 1522, 1520, 1522, 1522)
    repartos = (7, 7, 6, 7, 7, 6, 7)
    for fila, total, menor in zip(filas, totales, repartos, strict=True):
        t = frozenset(map(int, fila.split()[0].split(",")))
        impares = sum(v.bit_count() % 2 for v in t)
        if frecuencia.pop(t) != (2 if fila == filas[0] else 1) or min(impares, 14-impares) != menor:
            raise AssertionError(t)
        comprobar_fila(fila, cubo, baja, alta, original, 14, total)
    print("334 formas, contraste de trece, siete testigos y 28 alteraciones comprobados")
