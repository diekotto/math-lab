"""Enumera 964 extensiones y los cambios conexos con grado final mínimo cinco en T."""

import subprocess
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

from corte_delta import delta
from corte_doce import extensiones
from desplazamientos import certificado, puentes_optimos
from mitades import emparejar
from otras_mitades import cara
from verificar_desplazamientos import leer_original


def barrido():
    fuente = Path(__file__).with_name("barrido_dieciseis.cpp")
    with TemporaryDirectory() as carpeta:
        programa = Path(carpeta) / "barrido"
        subprocess.run(["c++", "-std=c++17", "-O3", fuente, "-o", programa], check=True)
        with (fuente.parent / "bil812/edges_q9_1532.txt").open() as datos:
            filas = subprocess.check_output([programa], stdin=datos, text=True).splitlines()
    conjuntos = {frozenset(map(int, f.split())) for f in filas}
    if len(conjuntos) != len(filas) or any(len(t) != 16 for t in conjuntos):
        raise ValueError("Barrido con repeticiones o conjuntos de tamaño incorrecto")
    return conjuntos


if __name__ == "__main__":
    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    previos = set(extensiones("corte_quince.txt"))
    otros = barrido()
    if len(previos) != 964 or len(otros) != 377 or previos & otros:
        raise ValueError("Cobertura inesperada")
    for t in sorted(previos | otros, key=sorted):
        nueva = alta ^ delta(cubo, t)
        if len(nueva) > 682:
            raise ValueError(t)
        if len(nueva) == 682:
            comunes = baja & nueva
            pares = emparejar(comunes)
            puentes = puentes_optimos(comunes, pares)
            print(certificado(",".join(map(str, sorted(t))), puentes, pares))
