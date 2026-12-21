"""Óptimo exacto del modelo relajado al 7. El tamaño del cálculo depende de k."""
from functools import cache
from itertools import product

from criba7 import por_bloques
from cruces import BASE
from finalistas import _cruces, _histograma
from global_check import layouts
from separacion import pesos7

FILAS = ((0, 1, 2), (3, 4, 5))
COLUMNAS = ((0, 3), (1, 4), (2, 5))


def _repartir(f, d, z, t):
    """Coste mínimo de añadir z unidades en t casillas con coste convexo f."""
    a, b = divmod(z, t)
    return (t-b)*f(d+a) + (b*f(d+a+1) if b else 0)


def _disposiciones(w, tope, union):
    k = len(w)-1

    def cota(grupos, cap, vacios, t, blancos):
        @cache
        def coste(d):
            return blancos*w[d]+_repartir(w.__getitem__, d, k-d, t)

        @cache
        def linea(d, z):
            return _repartir(coste, d, z, cap)

        def minimo(c):
            def resto(d, s):
                return vacios*coste(d)+sum(linea(d, sum(c[i] for i in g if i != s)) for g in grupos)

            return 3*resto(0, -1)+sum(resto(d, i) for i, d in enumerate(c))

        return minimo

    p = cota(FILAS, 10, 5, 21, 28)
    q = cota(COLUMNAS, 7, 28, 20, 5)
    for c in layouts(k, union-1 if union < k else k):
        if p(c) <= tope and q(c) <= tope:
            yield c


def _coste(c, b, w, otras, cap, vacios):
    total = 0
    for s in range(-1, 6):
        v = tuple(0 if i == s else x-y for i, (x, y) in enumerate(zip(c, b)))
        d = sum(c)-sum(v)
        z = vacios*w[d]
        for g in otras:
            z += _repartir(w.__getitem__, d, sum(v[i] for i in g), cap)
        total += (3 if s == -1 else 1)*z
    return total


def _linea(c, grupo, cap, salidas, union, coste, tope):
    """Minimizar la cota de una línea y enumerar solo los perfiles que pueden empatar."""
    v = tuple(x if i in grupo else 0 for i, x in enumerate(c))
    n = min(cap, sum(v))
    ceros = ((0,)*6,)*(salidas-n)
    base = sum(map(coste, ceros))
    bloques = [b for b in product(*(range(x+1) for x in v))
               if 1 <= sum(b) <= sum(v)-n+1
               and all(x+sum(b)-y <= union for x, y in zip(c, b))]
    bloques.sort(key=coste)

    def pasos(v, t, desde, limite):
        for i in range(desde, len(bloques)):
            b = bloques[i]
            if t*coste(b) > limite:
                break
            u = tuple(x-y for x, y in zip(v, b))
            if min(u) >= 0 and sum(u) >= t-1:
                yield i, b, u

    @cache
    def minimo(v, t):
        if not t:
            return tope+1 if any(v) else 0
        mejor = tope+1
        for _, b, u in pasos(v, t, 0, tope):
            if t*coste(b) >= mejor:
                break
            mejor = min(mejor, coste(b)+minimo(u, t-1))
        return mejor

    def perfiles(v, t, desde, margen):
        if not t:
            if not any(v):
                yield ceros
            return
        for i, b, u in pasos(v, t, desde, margen):
            if coste(b)+minimo(u, t-1) <= margen:
                for resto in perfiles(u, t-1, i, margen-coste(b)):
                    yield (b,)+resto

    return base+minimo(v, n), lambda limite: list(perfiles(v, n, 0, limite-base))


def _opciones(c, w, tope, union, filas):
    if filas:
        grupos, cap, salidas, otras, t, blancos = FILAS, 10, (15, 10), COLUMNAS, 7, 28
    else:
        grupos, cap, salidas, otras, t, blancos = COLUMNAS, 7, (35, 7, 7), FILAS, 10, 5

    @cache
    def coste(b):
        return _coste(c, b, w, otras, t, blancos)

    lineas = [_linea(c, g, cap, s, union, coste, tope) for g, s in zip(grupos, salidas)]
    margen = tope-sum(x for x, _ in lineas)
    if margen < 0:
        return []
    return [perfiles(x+margen) for x, perfiles in lineas]


def exacto(k):
    """Devuelve el único histograma ganador del modelo y un juego de perfiles."""
    if type(k) is not int or not 1 <= k <= 120:
        raise ValueError("Se necesita 1 ≤ k ≤ 120")
    w = pesos7()[:k+1][::-1]
    if not (w[0] > 0 and w[0] < w[1] and all(x+z > 2*y for x, y, z in zip(w, w[1:], w[2:]))):
        raise ValueError("Se requieren pesos positivos, crecientes y convexos")
    tope = sum(x*y for x, y in zip(por_bloques(range(1, k+1)), w))
    j = max(i for i, x in enumerate(w) if x <= tope)
    m = k-j
    union = j-1-int(m >= 21 or (m+1)*w[j] > tope) if m else k
    modulo = BASE**(k+1)

    def valor(codigo):
        # La parte baja conserva las cifras del histograma y la alta su coste aditivo.
        precio, v = 0, codigo
        for x in w:
            v, h = divmod(v, BASE)
            precio += x*h
            if not v:
                return precio*modulo+codigo
        raise ValueError("Grado mayor que k")

    mejor = None
    for c in _disposiciones(w, tope, union):
        filas = _opciones(c, w, tope, union, True)
        if not filas:
            continue
        columnas = _opciones(c, w, tope, union, False)
        if not columnas:
            continue
        for qs, arriba, abajo in _cruces(c, filas, columnas, valor):
            a, b = min(arriba), min(abajo)
            if mejor is None or a+b < mejor:
                mejor = a+b
                perfiles = c, (arriba[a], abajo[b]), qs
                tope = min(tope, mejor//modulo)
    if mejor is None:
        raise ValueError("La poda no conservó ningún candidato")
    return _histograma(mejor % modulo, k), perfiles
