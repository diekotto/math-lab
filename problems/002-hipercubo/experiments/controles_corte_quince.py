"""Contrasta el reparto 6 + 9 desde sus centros y comprueba los certificados en Q9."""

from collections import Counter
from itertools import combinations
from pathlib import Path

from controles_corte_diez import comprobar_fila
from corte_catorce import admite_cuerdas
from corte_doce import extensiones, formas
from otras_mitades import cara
from verificar_desplazamientos import leer_original


def comprobar_formas():
    for n, total, posibles in ((5, 1, 0), (6, 50, 2), (7, 691, 108)):
        lista = list(formas(n, 15))
        if len(lista) != total or sum(map(admite_cuerdas, lista)) != posibles:
            raise AssertionError((n, 15-n))


def comprobar_centros(alta):
    vecinos = [set() for _ in range(256)]
    for x, y in alta:
        vecinos[x].add(y)
        vecinos[y].add(x)
    conteo = Counter()
    for z, presentes in enumerate(vecinos):
        ausentes = {z ^ (1 << i) for i in range(8)} - presentes
        for k in (3, 4):
            if k == 4 and len(presentes) != 5:
                continue
            for u in combinations(presentes, k):
                for w in combinations(ausentes, 6-k):
                    if any(len(vecinos[x]) > 6 for x in u+w):
                        continue
                    # El otro vecino común de x e y en el cubo es x XOR y XOR z.
                    if all(len(vecinos[x ^ y ^ z]) == 5 and {x, y} <= vecinos[x ^ y ^ z]
                           for x in u for y in w):
                        exceso = sum(len(vecinos[x])-5 for x in u+w)
                        conteo[k, exceso] += 1
    if conteo != {(3, 5): 1, (4, 5): 3, (4, 6): 4}:
        raise AssertionError(conteo)
    print("Vecinos presentes del centro y exceso", dict(sorted(conteo.items())))


if __name__ == "__main__":
    comprobar_formas()
    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    comprobar_centros(alta)
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    frecuencia = Counter(extensiones("corte_catorce.txt"))
    if Counter(frecuencia.values()) != {1: 1690, 2: 2}:
        raise AssertionError("Multiplicidades incorrectas")
    filas = Path(__file__).with_name("corte_quince.txt").read_text().splitlines()
    for fila, veces in zip(filas, (1, 1, 1, 2), strict=True):
        t = frozenset(map(int, fila.split()[0].split(",")))
        impares = sum(v.bit_count() % 2 for v in t)
        if frecuencia.pop(t) != veces or min(impares, 15-impares) != 7:
            raise AssertionError(t)
        comprobar_fila(fila, cubo, baja, alta, original, 15, 1521)
    print("742 formas, cuatro testigos y 16 alteraciones comprobados")
