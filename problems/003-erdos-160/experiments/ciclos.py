"""Coloraciones de los grupos cíclicos de orden 1 a 79 con hasta siete colores."""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from math import gcd


def indices(m):
    while m:
        yield (m & -m).bit_length() - 1
        m &= m-1


def filas(p):
    for d in range(1, p):
        for a in range(p):
            yield {(a+j*d) % p for j in range(4)}


def grandes(p, minimo):
    """Máscaras de clases posibles que contienen el residuo cero."""
    vetos = [[0]*p for _ in range(p)]
    pares = [0]*p
    for f in filas(p):
        for x, y in combinations(f, 2):
            if len(f) == 3:
                pares[x] |= 1 << y
                pares[y] |= 1 << x
            else:
                resto = sum(1 << z for z in f if z != x and z != y)
                vetos[x][y] |= resto
                vetos[y][x] |= resto

    def elegir(m, libres):
        if m.bit_count() >= minimo:
            yield m
        while libres and m.bit_count()+libres.bit_count() >= minimo:
            x = (libres & -libres).bit_length()-1
            libres &= libres-1
            opciones = libres & ~pares[x]
            for y in indices(m):
                opciones &= ~vetos[x][y]
            yield from elegir(m | (1 << x), opciones)

    yield from elegir(1, ((1 << p)-2) & ~pares[0])


def orbitas(p, minimo):
    assert 3 <= p <= 79 and p % 2 == 1
    pendientes = set(grandes(p, minimo))
    unidades = [i for i in range(1, p) if gcd(i, p) == 1]
    while pendientes:
        a = min(pendientes)
        orbita = {sum(1 << ((i*u+t) % p) for i in indices(a))
                  for u in unidades for t in range(p)}
        pendientes -= orbita
        yield a, orbita


def candidatas(p, minimo, clases, raices):
    """Familias compatibles que aún podrían cubrir p con las clases pequeñas."""
    contiene = [0]*p
    for i, a in enumerate(clases):
        for x in indices(a):
            contiene[x] |= 1 << i
    complementos = defaultdict(set)
    for f in filas(p):
        if len(f) == 4:
            for x, y in combinations(sorted(f), 2):
                u, v = f-{x, y}
                complementos[x, y].add((u, v))

    @lru_cache(None)
    def incompatibles(a):
        s = 0
        for x in indices(a):
            s |= contiene[x]
        for par in combinations(indices(a), 2):
            for u, v in complementos[par]:
                s |= contiene[u] & contiene[v]
        return s

    def buscar(elegidas, disponibles, suma, huecos):
        if suma + huecos*(minimo-1) >= p:
            yield elegidas
            return
        if not huecos:
            return
        disponibles &= ~incompatibles(elegidas[-1])
        while disponibles:
            b = clases[(disponibles & -disponibles).bit_length()-1]
            disponibles &= disponibles-1
            if suma + huecos*b.bit_count() < p:
                break
            yield from buscar(elegidas+[b], disponibles, suma+b.bit_count(), huecos-1)

    todos = (1 << len(clases))-1
    for a in raices:
        yield from buscar([a], todos, a.bit_count(), 6)


def preparar(p, minimo):
    k = (p+6)//7
    raices, clases = [], []
    for a, orbita in orbitas(p, minimo):
        if a.bit_count() >= k:
            raices.append(a)
        clases.extend(orbita)
    clases.sort(key=int.bit_count, reverse=True)
    return clases, raices


def excluir(p):
    k = (p+6)//7
    minimo = k-1 if p in (25, 37) else k
    clases, raices = preparar(p, minimo)
    assert next(candidatas(p, minimo, clases, raices), None) is None, p
    print(p, k, len(raices), sum(a.bit_count() >= k for a in clases))
    return len(raices)


def normalizar(w):
    nombres = {}
    return ''.join(nombres.setdefault(x, str(len(nombres))) for x in w)


def palabras(p):
    if p == 1:
        yield "0", {"0"}
        return
    clases, raices = preparar(p, 1)
    pendientes = set()
    for elegidas in candidatas(p, 1, clases, raices):
        w = ['.']*p
        for c, m in enumerate(elegidas):
            for i in indices(m):
                w[i] = str(c)
        assert '.' not in w
        pendientes.add(normalizar(w))
    while pendientes:
        w = min(pendientes)
        orbita = {normalizar(w[(a+i*d) % p] for i in range(p))
                  for a in range(p) for d in range(1, p) if gcd(p, d) == 1}
        pendientes -= orbita
        yield min(orbita), orbita


def listas(p):
    familias = list(palabras(p))
    todas = set().union(*(s for _, s in familias))
    assert len(todas) == sum(len(s) for _, s in familias)
    return len(familias), sorted(todas)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con las aserciones habilitadas')
    total = 0
    for p in range(1, 24, 2):
        n, ejemplos = listas(p)
        total += len(ejemplos)
        print(p, n, len(ejemplos), sorted(Counter(len(set(w)) for w in ejemplos).items()))
    assert total == 479033
    assert sum(excluir(p) for p in range(25, 80, 2)) == 40
