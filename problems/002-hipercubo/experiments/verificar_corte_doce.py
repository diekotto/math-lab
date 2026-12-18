"""Contrasta los certificados de doce por grados exteriores, extensión de ciclos y flujo."""

from collections import Counter
from itertools import combinations
from pathlib import Path

from verificar_corte_diez import barrido
from verificar_corte_ocho import verificar
from verificar_desplazamientos import leer_original


def extensiones(cubo, baja, alta, archivo, tamano, distintas, bases=3):
    filas = Path(__file__).with_name(archivo).read_text().splitlines()
    tamanos = {}
    for fila in filas:
        base = verificar(fila, cubo, baja, alta, tamano-1)
        grados = Counter()
        for x, y in cubo:
            if ((x, y) in alta) ^ (x in base) ^ (y in base):
                grados.update((x, y))
        for v in set(range(256)) - set(base):
            t = tuple(sorted((*base, v)))
            n = 682 + 8 - 2*grados[v]
            if tamanos.setdefault(t, n) != n:
                raise ValueError("La extensión repetida da tamaños distintos")
    if len(filas) != bases or len(tamanos) != distintas:
        raise ValueError("Cobertura incompleta de las extensiones")
    print("Extensiones distintas", len(tamanos), dict(sorted(Counter(tamanos.values()).items())))
    return {t for t, n in tamanos.items() if n >= 682}


def comprobar_cobertura(tamano, archivo, anterior, distintas, bases=3, contraste=barrido):
    original = leer_original()
    baja, alta = ({(x//2, y//2) for x, y in original if x % 2 == y % 2 == v} for v in (0, 1))
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    filas = Path(__file__).with_name(archivo).read_text().splitlines()
    certificados = [verificar(fila, cubo, baja, alta, tamano) for fila in filas]
    candidatos = extensiones(cubo, baja, alta, anterior, tamano, distintas, bases)
    candidatos.update(contraste(cubo, alta, tamano))
    if certificados != sorted(candidatos):
        raise SystemExit(f"Los certificados no coinciden con el barrido de {tamano} vértices")


if __name__ == "__main__":
    comprobar_cobertura(12, "corte_doce.txt", "corte_once.txt", 734)
