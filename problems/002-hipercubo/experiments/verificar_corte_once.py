"""Contrasta las 492 extensiones por grados y el reparto 5 + 6 por extensión de ciclos."""

from collections import Counter
from itertools import combinations
from pathlib import Path

from verificar_corte_diez import barrido
from verificar_corte_ocho import verificar
from verificar_desplazamientos import leer_original


def extensiones(cubo, alta):
    soluciones = set()
    primero, segundo = barrido(cubo, alta)
    for ciclo in (primero, segundo):
        grados = Counter()
        for x, y in cubo:
            if ((x, y) in alta) ^ (x in ciclo) ^ (y in ciclo):
                grados.update((x, y))
        fuera = set(range(256)) - set(ciclo)
        print("Grados exteriores", dict(sorted(Counter(grados[v] for v in fuera).items())))
        for v in fuera:
            if grados[v] <= 4:
                soluciones.add(tuple(sorted((*ciclo, v))))
    return soluciones


if __name__ == "__main__":
    original = leer_original()
    baja, alta = ({(x//2, y//2) for x, y in original if x % 2 == y % 2 == v} for v in (0, 1))
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    filas = Path(__file__).with_name("corte_once.txt").read_text().splitlines()
    certificados = [verificar(fila, cubo, baja, alta, 11) for fila in filas]
    candidatos = extensiones(cubo, alta)
    candidatos.update(barrido(cubo, alta, 11))
    if certificados != sorted(candidatos):
        raise SystemExit("Los certificados no coinciden con el barrido de once vértices")
