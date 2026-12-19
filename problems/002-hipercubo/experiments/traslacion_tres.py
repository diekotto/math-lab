"""Ensayo opcional de rutas/side-quest-traslacion-tres.md. Requiere python-sat."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations

from pysat.card import CardEnc
from pysat.formula import IDPool
from pysat.solvers import Solver


COLORES = range(4)
ARISTAS = list(combinations(COLORES, 2))
DIRECCIONES = range(6)


def interior(a, b):
    return sum(1 << i for i, e in enumerate(ARISTAS) if b not in e or a in e)


def movimientos():
    base = interior(0, 1)
    for a, b in permutations(COLORES, 2):
        otro = interior(a, b)
        for enlaces in range(16):
            if all((base ^ otro) >> k & 1 or (enlaces >> i ^ enlaces >> j) & 1
                   for k, (i, j) in enumerate(ARISTAS)):
                yield otro, enlaces


def estrellas():
    for pasos in combinations_with_replacement(movimientos(), 6):
        if all(sum(h >> z & 1 for _, h in pasos) == n
               for z, n in enumerate((3, 5, 4, 4))):
            yield pasos


def modelo():
    ids = IDPool()
    clausulas = []
    excepciones, cortas = [], []

    def eje(x, k):
        return ids.id(("interior", x, k))

    def enlace(x, i, z):
        return ids.id(("enlace", x & ~(1 << i), i, z))

    def cuadrado(a, b, c, d):
        for p in (1, -1):
            for q in (1, -1):
                clausulas.append([p*a, p*b, q*c, q*d])

    def minimo(lista, n, salvo=()):
        for grupo in combinations(lista, len(lista)+1-n):
            clausulas.append(list(grupo) + list(salvo))

    for x in range(64):
        peso = x.bit_count()
        if peso > 4:
            continue
        aristas = [eje(x, k) for k in range(6)]
        opuestas = [(aristas[k], aristas[5-k]) for k in range(3)]
        for par, otro in combinations(opuestas, 2):
            cuadrado(*par, *otro)
        if peso > 2:
            cortas.append(ids.id())
            minimo(aristas, 3)
            minimo(aristas, 4, [cortas[-1]])
        else:
            minimo(aristas, 4)
        if peso == 4:
            continue
        for z in COLORES:
            incidentes = [eje(x, k) for k, e in enumerate(ARISTAS) if z in e]
            incidentes += [enlace(x, i, z) for i in DIRECCIONES]
            salvo = []
            if peso >= 2:
                excepciones.append(ids.id())
                salvo = [excepciones[-1]]
            minimo(incidentes, 6, salvo)
            minimo([-i for i in incidentes], 3, salvo)
        libres = [i for i in DIRECCIONES if not x >> i & 1]
        for i in libres:
            for k, (u, v) in enumerate(ARISTAS):
                cuadrado(eje(x, k), eje(x ^ 1 << i, k), enlace(x, i, u), enlace(x, i, v))
        if peso <= 2:
            for i, j in combinations(libres, 2):
                for z in COLORES:
                    cuadrado(enlace(x, i, z), enlace(x ^ 1 << j, i, z),
                             enlace(x, j, z), enlace(x ^ 1 << i, j, z))
    for lista, n in ((excepciones, 6), (cortas, 1)):
        clausulas.extend(CardEnc.atmost(lista, n, vpool=ids).clauses)

    def fijar(pasos):
        signos = {eje(0, k): interior(0, 1) >> k for k in range(6)}
        for i, (otro, h) in enumerate(pasos):
            signos.update({eje(1 << i, k): otro >> k for k in range(6)})
            signos.update({enlace(0, i, z): h >> z for z in COLORES})
        return [v if t & 1 else -v for v, t in signos.items()]

    return clausulas, fijar


if __name__ == "__main__":
    casos = list(estrellas())
    if len(casos) != 206:
        raise ValueError(len(casos))
    formula, fijar = modelo()
    for nombre in ("cadical195", "glucose42"):
        with Solver(name=nombre, bootstrap_with=formula) as solver:
            resultados = Counter(solver.solve(assumptions=fijar(p)) for p in casos)
            print(nombre, resultados)
            if resultados != {False: len(casos)}:
                raise ValueError("Revisar el dominio y los casos sin refutar")
