"""Contrasta ambos repartos sin clasificar las formas y verifica los certificados en Q9."""

from collections import Counter
from itertools import combinations
from pathlib import Path

from verificar_corte_ocho import verificar
from verificar_desplazamientos import leer_original


def conjuntos(vecinos, tamano=10):
    """Extiende ciclos hasta diez, once, doce o trece vértices."""
    limite = 1 if tamano == 13 else 2
    longitud = {10: 10, 11: 10, 12: 12, 13: 8}[tamano]

    # Desde un vértice, cerrar un ciclo. Después añadir caminos entre vértices ya incluidos.
    def camino(t, inicio, nuevos, exceso):
        fin = nuevos[-1] if nuevos else inicio
        # Se puede volver al inicio cerrando un ciclo de seis u ocho aristas.
        if nuevos and ((vecinos[fin] & t) - {inicio} or (len(nuevos) in (5, 7) and inicio in vecinos[fin])):
            yield from ampliar(t.union(nuevos), exceso)
        if len(t) + len(nuevos) == tamano:
            return
        for v in vecinos[fin] - t:
            coste = exceso + len(vecinos[v]) - 5
            if coste <= limite and v not in nuevos:
                yield from camino(t, inicio, nuevos + [v], coste)

    def ampliar(t, exceso):
        if len(t) == tamano:
            yield t
        else:
            for x in t:
                yield from camino(t, x, [], exceso)

    def ciclos(p, exceso):
        x, y = p[0], p[-1]
        if len(p) >= 6 and x in vecinos[y] and p[1] < y:
            yield from ampliar(frozenset(p), exceso)
        # Con doce, si el ciclo mínimo tiene longitud doce, todos los grados en B son cinco.
        if len(p) == longitud or (len(p) == 10 and exceso > 0):
            return
        for v in vecinos[y]:
            coste = exceso + len(vecinos[v]) - 5
            if coste <= limite and v > x and v not in p:
                yield from ciclos(p + [v], coste)

    for x in range(256):
        yield from ciclos([x], len(vecinos[x])-5)


def barrido(cubo, alta, tamano=10):
    vecinos = [set() for _ in range(256)]
    cambios = [0] * 256
    inicial = 0
    for i, (x, y) in enumerate(sorted(cubo)):
        cambios[x] |= 1 << i
        cambios[y] |= 1 << i
        if (x, y) in alta:
            inicial |= 1 << i
            vecinos[x].add(y)
            vecinos[y].add(x)
    if min(map(len, vecinos)) < 5:
        raise ValueError("Grado mínimo insuficiente")

    conteo = Counter()
    soluciones = []
    for t in set(conjuntos(vecinos, tamano)):
        grafo = inicial
        for x in t:
            grafo ^= cambios[x]
        pares = sum(x.bit_count() % 2 == 0 for x in t)
        reparto = tuple(sorted((pares, tamano-pares)))
        n = grafo.bit_count()
        conteo[reparto, n] += 1
        if n >= 682:
            soluciones.append(tuple(sorted(t)))
    repartos = {10: ((4, 6), (5, 5)), 11: ((5, 6),), 12: ((5, 7), (6, 6)), 13: ((5, 8), (6, 7))}[tamano]
    for reparto in repartos:
        print(reparto, {n: k for (r, n), k in sorted(conteo.items()) if r == reparto})
    return sorted(soluciones)


if __name__ == "__main__":
    original = leer_original()
    baja, alta = ({(x//2, y//2) for x, y in original if x % 2 == y % 2 == v} for v in (0, 1))
    cubo = {(x, x ^ (1 << i)) for x in range(256) for i in range(8) if not (x >> i) & 1}
    filas = Path(__file__).with_name("corte_diez.txt").read_text().splitlines()
    certificados = [verificar(fila, cubo, baja, alta, 10) for fila in filas]
    if certificados != barrido(cubo, alta):
        raise SystemExit("Los certificados no coinciden con la extensión de ciclos")
