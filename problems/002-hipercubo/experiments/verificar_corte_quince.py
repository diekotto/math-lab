"""Contrasta los cambios de quince por grados exteriores, grados pendientes y flujo."""

from verificar_corte_catorce import por_grados
from verificar_corte_doce import comprobar_cobertura


if __name__ == "__main__":
    comprobar_cobertura(15, "corte_quince.txt", "corte_catorce.txt", 1692, 7, por_grados)
