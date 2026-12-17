"""Revisión del cierre de filas por composición de relaciones."""
from functools import cache
from itertools import combinations

from auditoria import admite, perfiles


def revisar(n, marcas, control):
    @cache
    def grupos(k):
        return [sum(1 << j for j in c) for c in combinations(range(n), k)]

    def girar(x):
        return ((x << 1) & ((1 << n) - 1)) | (x >> (n - 1))

    @cache
    def transiciones(h, p, q, r):
        # A tiene tamaño h. Los tres B consecutivos tienen tamaños p, q y r.
        pasos = {}
        for a in grupos(h):
            if a & girar(girar(a)):
                continue
            for y in grupos(q):
                if girar(a) & y or a & girar(y):
                    continue
                for x in grupos(p):
                    if x & a:
                        continue
                    for z in grupos(r):
                        if not z & (x | a):
                            pasos.setdefault((x, y), set()).add((y, z))
        return pasos

    def cierre(a, b):
        filas = [transiciones(a[i], b[i-1], b[i], b[(i+1) % n]) for i in range(n)]
        k = min(range(n), key=lambda i: len(filas[i]))
        # Cada bit identifica un par inicial. Se conserva al unir caminos.
        inicio = {par: 1 << j for j, par in enumerate(filas[k])}
        estado = inicio
        for pasos in filas[k:] + filas[:k]:
            nuevo = {}
            for par, origenes in estado.items():
                for destino in pasos.get(par, ()):
                    nuevo[destino] = nuevo.get(destino, 0) | origenes
            if not nuevo:
                return False
            estado = nuevo
        return any(estado.get(par, 0) & bit for par, bit in inicio.items())

    if not cierre(*control):
        raise ValueError(f"n={n}: control positivo rechazado")
    total = 0
    for a, b in perfiles(n, marcas):
        if cierre(a, b):
            raise ValueError(f"n={n}: cierre encontrado para {a}, {b}")
        total += 1
    return total


if __name__ == "__main__":
    if not admite(9, 108) or admite(9, 107):
        raise ValueError("n=9: discrepancia con 108")
    print("n=9: admite 108 y excluye 107")
    for n, marcas, control, esperado in [
        (8, 91, ((4, 2, 2, 2, 2, 2, 2, 2), (0, 2, 3, 4, 1, 2, 4, 2)), 129046),
        (11, 164, ((4,) * 11, (3,) * 11), 247),
    ]:
        total = revisar(n, marcas, control)
        if total != esperado:
            raise ValueError(f"n={n}: se esperaban {esperado} perfiles, se obtuvieron {total}")
        print(f"n={n}: admite el control de {marcas + 1} y excluye {total} perfiles de {marcas}")
