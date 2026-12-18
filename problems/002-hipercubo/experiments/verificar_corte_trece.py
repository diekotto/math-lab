"""Contrasta los certificados de trece con los grados exteriores y la extensión de ciclos."""

from verificar_corte_doce import comprobar_cobertura


if __name__ == "__main__":
    comprobar_cobertura(13, "corte_trece.txt", "corte_doce.txt", 732)
