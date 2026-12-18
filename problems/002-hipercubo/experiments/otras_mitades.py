"""Combina la cara baja del corte 0 con las caras de 682 de los otros ocho cortes."""

from pathlib import Path

from desplazamientos import certificado, desplazar
from mitades import comprobar


def cara(aristas, i, valor):
    def borrar(x):
        return (x & ((1 << i) - 1)) | ((x >> (i+1)) << i)

    return {(borrar(u), borrar(v)) for u, v in aristas if (u >> i) & 1 == (v >> i) & 1 == valor}


def generar(aristas):
    comprobar(aristas)
    baja = cara(aristas, 0, 0)
    if len(baja) != 682:
        raise ValueError("La mitad fija debe tener 682 aristas")
    for i in range(1, 9):
        caras = [cara(aristas, i, valor) for valor in (0, 1)]
        (valor,) = [v for v in (0, 1) if len(caras[v]) == 682]
        for t, puentes, pares in desplazar(baja, caras[valor]):
            yield f"{i} {valor} {certificado(t, puentes, pares)}"
            if len(puentes) >= 169:
                return


if __name__ == "__main__":
    ruta = Path(__file__).parent / "bil812/edges_q9_1532.txt"
    aristas = [tuple(map(int, linea.split())) for linea in ruta.read_text().splitlines()]
    for fila in generar(aristas):
        print(fila)
