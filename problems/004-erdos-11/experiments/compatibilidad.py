"""Parte finita de proofs/compatibilidad.md para un prefijo local ya fijado.

Solo se permiten factores de la lista finita primos. Un fracaso no descarta
representantes enteros con otros factores o con otro prefijo.
"""
from itertools import combinations, combinations_with_replacement, product
from math import gcd, isqrt, prod


def _cadenas(k, tope, arista):
    pares = list(combinations(range(k), 2))
    triples = [tuple(pares.index(e) for e in combinations(t, 2))
               for t in combinations(range(k), 3)]
    for v in product(range(tope+1), repeat=len(pares)):
        if not v[arista]:
            continue
        if all(a == b for a, b, _ in (sorted(v[i] for i in t) for t in triples)):
            yield v


def completar(x, b, h, grupo, primos, periodos):
    """Prueba la compatibilidad con los periodos indicados y devuelve los b finales."""
    k = len(x)
    s = len(b)
    d = sum(gcd(i, h) == 1 for i in range(h))//len(grupo)
    limite = (s-1)*(d-1)+1
    presupuesto = s*(d-1) if d > 1 and all(d % q for q in range(2, isqrt(d)+1)) else d**s-1
    diferencias = [v-u for u, v in combinations(x, 2)]

    def conserva(m, n):
        return all(m % t == 0 or m*n % t != 0 for t in periodos)

    def corregido(i, m):
        # La división real solo afecta al prefijo. Los nuevos factores son unidades.
        return (diferencias[i]//b[i])*pow(m//b[i], -1, h) % h in grupo

    def opciones(i, m, libres):
        usados = set()
        for r in range(1, d):
            for factores in combinations_with_replacement(libres, r):
                if usados.isdisjoint(factores):
                    n = prod(factores)
                    if corregido(i, m*n) and conserva(m, n):
                        usados.update(factores)
                        yield factores

    def buscar(actual, libres, resto):
        nuevos = list(actual)
        usados = set()
        for i, m in enumerate(actual):
            if corregido(i, m):
                continue
            if not resto:
                return None
            candidatos = []
            for factores in opciones(i, m, libres):
                candidatos.append(factores)
                if len(candidatos) == limite:
                    break
            if len(candidatos) == limite:
                elegidos = next(f for f in candidatos if usados.isdisjoint(f))
                nuevos[i] *= prod(elegidos)
                usados.update(elegidos)
                continue
            # Los factores tentativos de otras aristas siguen disponibles en las ramas.
            for q in sorted(set().union(*candidatos)):
                for v in _cadenas(k, resto, i):
                    if all(conserva(t, q**e) for t, e in zip(actual, v)):
                        hijos = tuple(t*q**e for t, e in zip(actual, v))
                        solucion = buscar(hijos, libres-{q}, resto-max(v))
                        if solucion is not None:
                            return solucion
            return None
        return tuple(nuevos)

    return buscar(b, set(primos), presupuesto)
