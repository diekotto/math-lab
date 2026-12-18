"""Contrasta el testigo de 1524 con Bil812 y prueba el rechazo de certificados falsos."""

from itertools import combinations
from pathlib import Path

from corte_ocho import candidatos
from mitades import comprobar
from otras_mitades import cara
from verificar_corte_ocho import verificar
from verificar_desplazamientos import leer_original


if __name__ == "__main__":
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    # Caso sintético para la rama sin testigos en Bil812. Solo el ciclo tiene grado cinco.
    ciclo = {0, 1, 3, 7, 15, 14, 12, 8}
    prueba = cubo - {(x, x+i) for x in ciclo for i in (16, 32, 64)}
    if list(candidatos(cubo, prueba)) != [ciclo]:
        raise AssertionError("Ciclo inducido omitido o duplicado")

    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    (fila,) = Path(__file__).with_name("corte_ocho.txt").read_text().splitlines()
    vertices, mascara, *pares = fila.split()
    t = set(map(int, vertices.split(",")))
    puentes = {x//2 for x, y in original if x ^ y == 1}
    bits = int(mascara, 16)
    if not t <= puentes or bits != sum(1 << x for x in puentes - t):
        raise AssertionError("Los puentes no son los originales menos los ocho cambios")
    grafo = original - {(2*x, 2*x+1) for x in t}
    for x in t:
        for i in range(8):
            y = x ^ (1 << i)
            grafo.symmetric_difference_update([tuple(sorted((2*x+1, 2*y+1)))])
    comprobar(grafo, 1524)

    for k, valor, motivo in [
        (0, vertices + ",48", "Cambio inválido"),
        (1, "-1", "Cota sin certificar"),
        (2, pares[1], "Emparejamiento inválido"),
        (2, "83-211", "Emparejamiento inválido"),  # Solo en la mitad baja.
        (2, "35-163", "Emparejamiento inválido"),  # Solo en la alta.
        (1, f"{bits ^ 1 ^ (1 << 48):064x}", "Cuadrado completo"),
    ]:
        campos = fila.split()
        campos[k] = valor
        try:
            verificar(" ".join(campos), cubo, baja, alta)
        except ValueError as error:
            if str(error) != motivo:
                raise
        else:
            raise AssertionError(f"Se esperaba {motivo}")
    print("Ciclo inducido, 4608 cuadrados del testigo y seis alteraciones comprobados")
