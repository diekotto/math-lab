"""Contrasta el barrido por grados pendientes, las extensiones y los máximos por flujo."""

from verificar_corte_catorce import por_grados
from verificar_corte_doce import comprobar_cobertura


if __name__ == "__main__":
    comprobar_cobertura(16, "corte_dieciseis.txt", "corte_quince.txt", 964, 4, por_grados)
