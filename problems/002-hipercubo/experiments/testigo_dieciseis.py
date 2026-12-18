"""Construye el segundo testigo de 1532 desde la lista de Bil812 por un solo corte."""

from mitades import comprobar
from verificar_desplazamientos import leer_original


def construir(original):
    # En la mitad impar, los dos centros son vecinos entre sí.
    r = {v ^ (1 << i) for v in (397, 413) for i in range(1, 9)}
    corte = {tuple(sorted((v, w))) for v in r for i in range(9)
             if (w := v ^ (1 << i)) not in r}
    return original ^ corte


if __name__ == "__main__":
    grafo = construir(leer_original())
    comprobar(grafo)
    for x, y in sorted(grafo):
        print(x, y)
