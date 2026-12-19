"""Construye exteriores de 605 y verifica cuántos enlaces impiden sus cuadrados."""

from collections import Counter, defaultdict
from itertools import combinations

from contraste_cuadrados_impares import cuadrados
from cruzar_682 import aristas, pasos
from puentes_169 import inicio


def interior(v):
    return ((v >> 4) ^ 1).bit_count() <= 2


CUBO = {(u, u + (1 << i)) for u in range(512) for i in range(9) if not u >> i & 1}
FUERA = {(x, y) for x, y in CUBO if not interior(x) and not interior(y)}
ENLACES = {(x, y) for x, y in CUBO if interior(x) != interior(y)}
EXTERNOS = [set(q) for q in cuadrados(9) if FUERA.issuperset(q)]
MIXTOS = [(set(q) - ENLACES, set(q) & ENLACES) for q in cuadrados(9) if ENLACES.intersection(q)]


def ampliar(b):
    bloqueos = defaultdict(list)
    for q in EXTERNOS:
        faltan = q - b
        if not faltan:
            raise ValueError("Cuadrado en el exterior")
        if len(faltan) == 1:
            bloqueos[faltan.pop()].append(q)
    if bloqueos.keys() != FUERA - b:
        raise ValueError("Existe un alta directa")
    opciones = defaultdict(list)
    for e, lista in bloqueos.items():
        if len(lista) == 1:
            for f in lista[0] - {e}:
                opciones[f].append(e)
    for f, altas in opciones.items():
        for e, d in combinations(altas, 2):
            h = (b - {f}) | {e, d}
            if not any(q <= h for q in EXTERNOS):
                yield h


def emparejar(g):
    vecinos = defaultdict(set)
    for fijos, cruce in MIXTOS:
        if fijos <= g:
            x, y = cruce
            vecinos[x].add(y)
            vecinos[y].add(x)

    def clave(x):
        return len(vecinos[x]), x

    pares = []
    while vecinos:
        x = min(vecinos, key=clave)
        y = min(vecinos[x], key=clave)
        pares.append((x, y))
        for v in (x, y):
            for u in vecinos.pop(v, ()):
                vecinos[u].remove(v)
                if not vecinos[u]:
                    del vecinos[u]
    usados = {v for par in pares for v in par}
    if len(usados) != 2 * len(pares) or not usados <= ENLACES:
        raise ValueError("El emparejamiento repite enlaces")
    for x, y in pares:
        vertices = set(x + y)
        if len(vertices) == 3:
            u, v, w = vertices
            vertices.add(u ^ v ^ w)
        lados = {e for e in combinations(sorted(vertices), 2) if e in CUBO}
        if len(lados) != 4 or lados - {x, y} != lados & g:
            raise ValueError("Los enlaces no cierran un cuadrado")
    return len(pares)


def comprobar_frontera(g):
    for y in (1, 2, 4, 8, 16):
        ejes = [16 << i for i in range(5) if not y >> i & 1]
        for x in range(16):
            u = x + 16 * (y ^ 1)
            conflictos = set()
            for a, b in combinations(ejes, 2):
                v = u ^ a ^ b
                if tuple(sorted((u ^ a, v))) in g and tuple(sorted((u ^ b, v))) in g:
                    conflictos.add((a, b))
            if any(conflictos.isdisjoint(combinations(t, 2)) for t in combinations(ejes, 3)):
                raise ValueError("Tres enlaces podrían coexistir")


def ensayo():
    base = inicio()
    a = base - FUERA - ENLACES
    if len(a) != 608 or len(ENLACES) != 480 or any(len(c) != 2 for _, c in MIXTOS):
        raise ValueError("Partición incorrecta")
    if emparejar(base - ENLACES) != 160:
        raise ValueError("No se certifican los 320 enlaces del control")
    cuentas = Counter()
    for m, _ in pasos(base):
        g = aristas(m)
        b = g & FUERA
        if g - FUERA - ENLACES != a or len(b) != 604 or len(g & ENLACES) != 320:
            raise ValueError("No corresponde a la partición de partida")
        comprobar_frontera(g)
        for h in ampliar(b):
            fijos = a | h
            ejes = Counter(x ^ y for x, y in fijos)
            if min(ejes[1 << i] for i in range(4)) < 169:
                cuentas["eje"] += 1
                continue
            n = emparejar(fijos)
            if len(fijos) + len(ENLACES) - n >= 1533:
                raise ValueError("Queda una pareja por estudiar")
            cuentas[n] += 1
    if cuentas != Counter({"eje": 240, 163: 420, 164: 60, 166: 60}):
        raise ValueError(f"Recuento inesperado {cuentas}")
    print("Intercambios", cuentas.total(), "por eje insuficiente o pares disjuntos", dict(cuentas))


if __name__ == "__main__":
    ensayo()
