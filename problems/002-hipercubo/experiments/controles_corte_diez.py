"""Contrasta el reparto 4 + 6, las formas sin testigo y las dos construcciones en Q9."""

from itertools import combinations
from pathlib import Path

from corte_diez import formas
from corte_nueve import nucleos
from mitades import comprobar
from otras_mitades import cara
from verificar_corte_ocho import verificar
from verificar_desplazamientos import leer_original


def comprobar_cuatro_seis(alta):
    vecinos = [set() for _ in range(256)]
    for x, y in alta:
        vecinos[x].add(y)
        vecinos[y].add(x)
    total = 0
    for t in nucleos(alta):
        # Al retirar una de las seis parejas, sus extremos quedan con grado dos.
        a, b = [v for v in t if len(vecinos[v] & t) == 3]
        c, d = [v for v in t if (v ^ a).bit_count() % 2 == 0 and v not in (a, b)]
        if (vecinos[c] & vecinos[d]) - t:
            raise AssertionError(t)
        total += 1
    if total != 17045:
        raise AssertionError(total)


def comprobar_formas():
    # Grafos sintéticos con extremos 0 y 1. Los vecinos exteriores solo ajustan los grados.
    for tipo, t in (("3+3+5", {0, 1, 2, 6, 7, 5, 8, 9, 16, 17}),
                    ("3+3+3+3", {0, 1, 2, 3, 4, 5, 8, 9, 16, 17})):
        vecinos = [set() for _ in range(256)]
        for x, y in combinations(t, 2):
            if (x ^ y).bit_count() == 1 and {x, y} != {0, 1}:
                vecinos[x].add(y)
                vecinos[y].add(x)
        for x in t:
            grado = 6 if x == 0 and tipo == "3+3+3+3" else 5
            for i in (32, 64, 128):
                if len(vecinos[x]) < grado:
                    vecinos[x].add(x+i)
                    vecinos[x+i].add(x)
        if list(formas({(0, 1)}, vecinos)) != [(tipo, t)]:
            raise AssertionError(tipo)


def comprobar_fila(fila, cubo, baja, alta, original, cantidad, total):
    previos = {x//2 for x, y in original if x ^ y == 1}
    t = set(verificar(fila, cubo, baja, alta, cantidad))
    vertices, mascara, *pares = fila.split()
    bits = int(mascara, 16)
    if bits != sum(1 << x for x in previos ^ t):
        raise AssertionError("Los puentes no coinciden con el cambio de color")
    grafo = set(original)
    for x in t:
        grafo.symmetric_difference_update([(2*x, 2*x+1)])
        for i in range(8):
            y = x ^ (1 << i)
            grafo.symmetric_difference_update([tuple(sorted((2*x+1, 2*y+1)))])
    comprobar(grafo, total)

    x, y = map(int, pares[0].split("-"))
    libre = next(v for v in (x, y) if not bits >> v & 1)
    quitar = next(v for v in range(256) if bits >> v & 1 and v not in (x, y))
    movida = bits ^ (1 << libre) ^ (1 << quitar)
    for k, valor, motivo in [
        (0, vertices + ",0", "Cambio inválido"),
        (1, "-1", "Cota sin certificar"),
        (2, pares[1], "Emparejamiento inválido"),
        (1, f"{movida:064x}", "Cuadrado completo"),
    ]:
        campos = fila.split()
        campos[k] = valor
        try:
            verificar(" ".join(campos), cubo, baja, alta, cantidad)
        except ValueError as error:
            if str(error) != motivo:
                raise
        else:
            raise AssertionError(f"Se esperaba {motivo}")


if __name__ == "__main__":
    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    comprobar_cuatro_seis(alta)
    comprobar_formas()

    filas = Path(__file__).with_name("corte_diez.txt").read_text().splitlines()
    if len(filas) != 2:
        raise AssertionError("Se esperaban dos certificados")
    for fila, total in zip(filas, (1522, 1524)):
        comprobar_fila(fila, cubo, baja, alta, original, 10, total)
    print("Reparto 4 + 6, dos formas sintéticas, dos construcciones y ocho alteraciones comprobados")
