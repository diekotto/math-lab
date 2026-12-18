"""Comprueba los cuatro máximos y distingue los dos testigos de 1532 como grafos."""

from collections import Counter
from itertools import combinations
from pathlib import Path

from controles_corte_diez import comprobar_fila
from corte_catorce import admite_cuerdas
from corte_doce import extensiones, formas
from mitades import comprobar, corte
from otras_mitades import cara
from testigo_dieciseis import construir
from verificar_desplazamientos import leer_original


def ciclos_seis(grafo):
    vecinos = [set() for _ in range(512)]
    for x, y in grafo:
        vecinos[x].add(y)
        vecinos[y].add(x)

    # En ausencia de cuadrados, dos caminos simples de tres pasos con extremos
    # comunes forman un ciclo. Cada ciclo tiene tres pares de extremos opuestos.
    pares = 0
    for x in range(512):
        caminos = Counter(w for y in vecinos[x] for z in vecinos[y] - {x}
                          for w in vecinos[z] - {y} if w > x)
        pares += sum(n*(n-1)//2 for n in caminos.values())
    # Enumeración directa, con el mínimo al principio y una sola orientación.
    def cerrar(camino):
        if len(camino) == 6:
            return int(camino[0] in vecinos[camino[-1]] and camino[1] < camino[-1])
        return sum(cerrar(camino+(v,)) for v in vecinos[camino[-1]]
                   if v > camino[0] and v not in camino)

    total = sum(cerrar((x,)) for x in range(512))
    if pares != 3*total:
        raise AssertionError((pares, total))
    return total


def comprobar_testigo(original, fila):
    ruta = Path(__file__).with_name("testigo_dieciseis.txt")
    lista = [tuple(map(int, linea.split())) for linea in ruta.read_text().splitlines()]
    comprobar(lista)
    grafo = set(lista)
    if grafo != construir(original):
        raise AssertionError("El corte no reproduce el testigo")
    vertices, mascara, *_ = fila.split()
    r = {2*int(x)+1 for x in vertices.split(",")}
    puentes = {x//2 for x, y in grafo if x ^ y == 1}
    if r != {v ^ (1 << i) for v in (397, 413) for i in range(1, 9)} or len(r) != 16:
        raise AssertionError("No corresponde al entorno de los dos centros")
    if sum(1 << x for x in puentes) != int(mascara, 16):
        raise AssertionError("Puentes distintos de los certificados")
    comprobar(original)
    ciclos = ciclos_seis(original), ciclos_seis(grafo)
    if ciclos != (7736, 7733):
        raise AssertionError(ciclos)
    print("Ciclos de seis", ciclos)
    print("Puentes óptimos por dirección", [corte(grafo, bit)[-1] for bit in range(9)])


if __name__ == "__main__":
    for n, total, posibles in ((6, 31, 0), (7, 1146, 39)):
        lista = list(formas(n, 16))
        if len(lista) != total or sum(map(admite_cuerdas, lista)) != posibles:
            raise AssertionError((n, 16-n))
    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    previos = set(extensiones("corte_quince.txt"))
    filas = Path(__file__).with_name("corte_dieciseis.txt").read_text().splitlines()
    for i, fila in enumerate(filas):
        t = frozenset(map(int, fila.split()[0].split(",")))
        impares = sum(v.bit_count() % 2 for v in t)
        if (t in previos) != (i < 2) or min(impares, 16-impares) != (7 if i == 1 else 8):
            raise AssertionError(t)
        comprobar_fila(fila, cubo, baja, alta, original, 16, 1532 if i == 3 else 1520)
    if len(filas) != 4 or len(previos) != 964:
        raise AssertionError("Cobertura inesperada")
    comprobar_testigo(original, filas[3])
    print("Cuatro certificados y 16 alteraciones comprobados")
