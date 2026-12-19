"""Combina estrellas de 1320 grafos manteniendo al menos 169 aristas en cada eje."""

from collections import Counter
from itertools import product

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver

from contraste_cuadrados_impares import cuadrados
from cruzar_682 import aristas, mascaras, pasos
from intercambios_681 import verificar_vecinos
from mitades import comprobar
from puentes_169 import inicio, propuestas


BITS = [1 << i for i in range(9)]


def minimo(g):
    cuenta = Counter(x ^ y for x, y in g)
    return min(cuenta[b] for b in BITS)


def variar(g):
    bit, = [b for b, n in Counter(x ^ y for x, y in g).items() if n == 168]
    p = {x for x, y in g if x ^ y == bit}
    comunes = {(x, y) for x, y in g if not (x | y) & bit and (x + bit, y + bit) in g}
    vecinos = {x: set() for x in range(512) if not x & bit and x not in p}
    for x, y in comunes:
        if x in p:
            vecinos[y].add(x)
        if y in p:
            vecinos[x].add(y)
    bajos = {x for x, v in vecinos.items() if len(v) == 2}
    cambios = [{x} for x in bajos]
    if len(bajos) == 2:
        cambios += [bajos | {v} for v in set.intersection(*(vecinos[x] for x in bajos))]
    for cambio in cambios:
        nuevos = p ^ cambio
        conflictos = [(x, y) for x, y in comunes if x in nuevos and y in nuevos]
        if len(conflictos) != 2:
            raise ValueError("Se esperaban dos conflictos")
        h = g ^ {(x, x + bit) for x in cambio}
        for lados in product((0, bit), repeat=2):
            yield h - {(x + d, y + d) for (x, y), d in zip(conflictos, lados)}


def banco():
    # Mismo orden de bits que en propuestas(), con el bit 3 al final.
    p = [x % 8 + (x >> 4) * 8 + (x & 8) * 32 for x in range(512)]
    originales, nuevos = set(), set()
    for m, _ in pasos(inicio()):
        g = {tuple(sorted((p[x], p[y]))) for x, y in aristas(m)}
        comprobar(g)
        originales.add(tuple(mascaras(g, 9)))
        for h in variar(g):
            comprobar(h, 1531)
            if minimo(h) < 169:
                raise ValueError("Eje con menos de 169 aristas")
            nuevos.add(tuple(mascaras(h, 9)))
    if (len(originales), len(nuevos)) != (240, 1080) or any(
            tuple(mascaras(h, 9)) not in nuevos for _, _, h in propuestas()):
        raise ValueError("Familia de partida inesperada")
    print(len(originales), "grafos de 1532 y", len(nuevos), "de 1531", flush=True)
    filas = [sorted(set(fila), key=lambda m: (-m.bit_count(), m)) for fila in zip(*(originales | nuevos))]
    # En este orden los bits 3 a 7 marcan la capa de cuatro dimensiones.
    nivel = [(((x >> 3) & 31) ^ 1).bit_count() for x in range(512)]
    for x, opciones in enumerate(filas):
        if (len(opciones) == 1) != (nivel[x] <= 1):
            raise ValueError("Han cambiado las capas fijas")
        if nivel[x] == 2:
            interior = sum(b for b in BITS if nivel[x ^ b] <= 2)
            if len({m & interior for m in opciones}) != 1 or any((m & ~interior).bit_count() != 2 for m in opciones):
                raise ValueError("Ha cambiado la frontera")
    return filas


def mezclar(filas, meta):
    ids, f = IDPool(), []
    e = {(x, b): ids.id() for x in range(512) for b in BITS if not x & b}
    for q in cuadrados(9):
        f.append([-e[x, x ^ y] for x, y in q])
    for b in BITS:
        posibles = [e[x, b] for x in range(512) if not x & b and any(m & b for m in filas[x])]
        f.extend(CardEnc.atleast(posibles, 169, vpool=ids, encoding=EncType.totalizer).clauses)
    # La suma de grados en cualquiera de las dos paridades es el tamaño del grafo.
    costes = [[], []]
    maximos = [0, 0]
    for x, opciones in enumerate(filas):
        par = x.bit_count() % 2
        fila = {m: ids.id() for m in opciones}
        f.append(list(fila.values()))
        for b in BITS:
            z = e[x & ~b, b]
            f.append([-z] + [i for m, i in fila.items() if m & b])
            f.append([z] + [i for m, i in fila.items() if not m & b])
            for m, i in fila.items():
                f.append([-i, z if m & b else -z])
        grados = [m.bit_count() for m in opciones]
        maximos[par] += max(grados)
        for d in range(min(grados), max(grados)):
            c = ids.id()
            costes[par].append(c)
            for m, i in fila.items():
                f.append([-i, c if m.bit_count() <= d else -c])
    for v, total in zip(costes, maximos):
        f.extend(CardEnc.atmost(v, total - meta, vpool=ids, encoding=EncType.totalizer).clauses)

    with Solver(name="cadical195", bootstrap_with=f) as s:
        s.conf_budget(40000)
        resultado = s.solve_limited()
        if resultado is None:
            raise RuntimeError(f"Límite de conflictos para {meta}, resultado inconcluso")
        if not resultado:
            return None
        modelo = s.get_model()
    g = {(x, x + b) for (x, b), z in e.items() if modelo[z - 1] > 0}
    comprobar(g, len(g))
    verificar_vecinos(g)
    if len(g) < meta or minimo(g) < 169:
        raise ValueError("No se cumplen los mínimos")
    if any(v not in opciones for v, opciones in zip(mascaras(g, 9), filas)):
        raise ValueError("Estrella ajena al banco")
    return g


if __name__ == "__main__":
    filas = banco()
    control = mezclar(filas, 1531)
    if control is None:
        raise ValueError("No se ha recuperado el control de 1531")
    print("Control", len(control), "aristas", flush=True)
    solucion = mezclar(filas, 1533)
    if solucion is None:
        print("Sin solución de 1533 en estas combinaciones")
    else:
        for x, y in sorted(solucion):
            print(x, y)
