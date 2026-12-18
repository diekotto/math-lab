"""Prueba las 1692 extensiones y los repartos 5 + 10, 6 + 9 y 7 + 8."""

from corte_catorce import admite_cuerdas
from corte_doce import generar


if __name__ == "__main__":
    generar(15, "corte_catorce.txt", 1692, 7, admite_cuerdas)
