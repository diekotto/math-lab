"""Contraste de 38 a 43 por coeficientes positivos. No usa los pesos de separación."""
from functools import cache
from itertools import product
from math import ceil, floor

from comparador import _cola, cocientes
from contraste import primos
from criba7 import por_residuos
from global_check import layouts, profiles

LISTAS = {
    38: (1, 6, 9, 11, 13, 15, 17, 19, 22, 24, 28, 29, 30, 31, 32, 33,
         34, 35, 36, 37, 38, 39, 40, 41, 44, 45, 47, 50, 52, 54, 56, 58,
         60, 62, 63, 65, 67, 68),
    39: (2, 4, 6, 8, 15, 18, 19, 20, 22, 24, 26, 27, 28, 30, 31, 32,
         33, 34, 36, 37, 38, 40, 41, 43, 45, 49, 52, 53, 54, 55, 56, 59,
         63, 65, 67, 71, 77, 81, 89),
    40: (1, 5, 13, 17, 19, 22, 23, 26, 27, 29, 31, 34, 35, 36, 37, 38,
         39, 40, 41, 44, 45, 48, 49, 50, 51, 52, 53, 56, 58, 60, 62, 63,
         66, 67, 70, 72, 74, 75, 84, 88),
    41: (1, 6, 7, 8, 12, 14, 16, 18, 19, 20, 22, 24, 25, 26, 30, 32,
         34, 36, 37, 38, 40, 42, 44, 51, 53, 55, 57, 59, 63, 65, 69, 70,
         71, 73, 75, 77, 81, 83, 87, 88, 89),
    42: tuple(range(1, 43)),
    43: tuple(range(1, 44)),
}

R = ((0, 1, 2), (3, 4, 5))
C = ((0, 3), (1, 4), (2, 5))
T = 200


@cache
def pesos():
    n, k = 4000, 43
    unidad = 10**150
    v = [(floor(x*unidad), ceil(y*unidad)) for x, y in _cola(k, n)]
    for p in reversed(list(primos(n))[4:]):
        d = p*p
        for i in range(k, 0, -1):
            a, b = v[i]
            x, y = v[i-1]
            v[i] = (a*(d-i)+i*x)//d, (b*(d-i)+i*y+d-1)//d
    return v


def opciones(k, h):
    # Equilibrar añadiendo una etiqueta por vez.
    f = [x for x, _ in pesos()[:k+1]][::-1]
    limite = sum(a*y for a, (_, y) in zip(reversed(h), pesos()))
    assert 0 < f[0] < f[1] and all(x+z > 2*y for x, y, z in zip(f, f[1:], f[2:]))
    j = max(i for i, x in enumerate(f) if x <= limite)
    assert 21 <= k-j and T*cocientes(k)[k-j] < 1

    def repartir(n, t):
        b = [0]*t
        for i in range(n):
            b[i % t] += 1
        return b

    @cache
    def resto(d):
        return 28*f[d]+sum(f[d+i] for i in repartir(k-d, 21))

    @cache
    def fila(d, n):
        return sum(resto(d+i) for i in repartir(n, 10))

    for c in layouts(k, j-3):
        cortes = [c]*3+[c[:s]+(0,)+c[s+1:] for s in range(6)]
        inferior = 0
        for v in cortes:
            d = k-sum(v)
            inferior += 5*resto(d)+fila(d, sum(v[:3]))+fila(d, sum(v[3:]))
        if inferior > limite:
            continue

        def filtrar(grupos, cap, salida, otros, t, nulos):
            @cache
            def coste(b):
                a = 0
                for v in cortes:
                    r = [max(0, x-y) for x, y in zip(v, b)]
                    d = k-sum(r)
                    a += nulos*f[d]
                    for s in otros:
                        a += sum(f[d+i] for i in repartir(sum(r[z] for z in s), t))
                return a

            vs = [profiles(c, g, cap, m, j-2) for g, m in zip(grupos, salida)]
            if not all(vs):
                return []
            pares = [[(sum(map(coste, a)), a) for a in vs0] for vs0 in vs]
            minimos = [min(x for x, _ in v) for v in pares]
            return [[a for x, a in v if x+sum(minimos)-m <= limite] for v, m in zip(pares, minimos)]

        qs = filtrar(C, 7, (35, 7, 7), R, 10, 5)
        if not qs or not all(qs):
            continue
        ps = filtrar(R, 10, (15, 10), C, 7, 28)
        if ps and all(ps):
            yield j, c, ps, qs


def comprobar(a):
    k, base = len(a), 11026
    assert min(a) > 0 and max(a)-min(a) <= 109 and len(set(a)) == k
    h = por_residuos(a)

    @cache
    def puntos(codigo):
        v = []
        while codigo:
            codigo, d = divmod(codigo, base)
            v.append(d)
        for i in range(len(v)-2, -1, -1):
            v[i] += T*v[i+1]
        return tuple(v+[0]*(k+1-len(v)))

    objetivo = puntos(sum(n*base**j for j, n in enumerate(h)))
    n = 0
    for j, c, ps, qs in opciones(k, h):
        assert not any(h[j+1:]) and max(c)*16 < T
        n += 1

        @cache
        def par(b, d):
            tam = sum(b)+sum(d)
            return 3*base**tam+sum(base**(tam+x-y-z) for x, y, z in zip(c, b, d))

        @cache
        def ahorros(i, b, d):
            # Coste con cruce n menos coste sin cruce. Una celda no cambia.
            v = par(b, d)-base**(c[i]+sum(b)-b[i]+sum(d)-d[i])
            return [v//base**t-v for t in range(min(b[i], d[i])+1)]

        @cache
        def restas(medidas, t):
            return [(v, tuple(x-y for x, y in zip(medidas, v))) for v in
                    product(*(range(min(t, m)+1) for m in medidas)) if sum(v) == t]

        @cache
        def dp(i, p, q, medidas):
            if not p:
                assert not any(medidas)
                return 0
            b = p[0]
            pesos = tuple(ahorros(i, b, d) for d in q)
            return min(sum(u[s] for u, s in zip(pesos, v))+dp(i, p[1:], q, r)
                       for v, r in restas(medidas, b[i]))

        def celda(i, p, q):
            x = tuple(b for b in p if b[i])
            y = tuple(d for d in q if d[i])
            return sum(par(b, d) for b in p for d in q)+dp(i, x, y, tuple(d[i] for d in y))

        def fila(r):
            arr = [[[celda(3*r+i, p, q) for p in ps[r]] for q in qs[i]] for i in range(3)]
            for terna in product(*arr):
                valores = {x+y+z for x, y, z in zip(*terna)}
                yield tuple(map(min, zip(*(puntos(v) for v in valores))))

        for x, y in zip(fila(0), fila(1), strict=True):
            assert all(u+v >= z for u, v, z in zip(x, y, objetivo, strict=True))
        dp.cache_clear()
    assert n
    return n


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    for k, lista in LISTAS.items():
        assert len(lista) == k
        print(k, comprobar(lista), flush=True)
