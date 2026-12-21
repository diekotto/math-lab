"""Cruces óptimos con perfiles fijos para el modelo relajado al 7."""
from collections import Counter

from criba7 import _lista

BASE = 11026


def _transporte(filas, columnas, coste):
    """Minimiza la suma de coste[i][j] / BASE**t[i][j] con los márgenes dados."""
    n, m = len(filas), len(columnas)
    t = [[0]*m for _ in filas]
    for i, j in zip((i for i, v in enumerate(filas) for _ in range(v)),
                    (j for j, v in enumerate(columnas) for _ in range(v)), strict=True):
        t[i][j] += 1

    while True:
        # Arcos residuales. Se ha quitado el factor común BASE-1.
        arcos = []
        for i, a in enumerate(filas):
            for j, b in enumerate(columnas):
                x = t[i][j]
                v = coste[i][j] // BASE**x
                if x < min(a, b):
                    arcos.append((i, n+j, -(v//BASE)))
                if x:
                    arcos.append((n+j, i, v))

        dist = [0]*(n+m)
        previo = [None]*(n+m)
        for _ in range(n+m):
            fin = None
            for u, v, peso in arcos:
                if dist[u]+peso < dist[v]:
                    dist[v] = dist[u]+peso
                    previo[v] = u
                    fin = v
            if fin is None:
                return t

        # Bellman-Ford encontró un ciclo negativo. Enviar una unidad por él.
        for _ in range(n+m):
            fin = previo[fin]
        v = fin
        while True:
            u = previo[v]
            if u < n:
                t[u][v-n] += 1
            else:
                t[v][u-n] -= 1
            v = u
            if v == fin:
                break


def cruce(celdas, c, ps, qs):
    """Costes sin intersecciones para los ocho resultados variables y reparto óptimo."""
    def precio(p, q):
        tam = sum(p)+sum(q)
        return 3*BASE**tam + sum(BASE**(tam+celdas[s]-p[s]-q[s]) for s in range(6) if s != c)

    coste = [[precio(p, q) for q in qs] for p in ps]
    return coste, _transporte([p[c] for p in ps], [q[c] for q in qs], coste)


def optimizar_cruces(a):
    """Devuelve exponentes para el corte. Las colisiones posteriores requieren otra prueba."""
    a = _lista(a)
    if len(a) > 121:
        raise ValueError("No caben más de 121 bloques individuales en el primo 11")
    celdas = Counter(x % 6 for x in a)

    def bloques(m):
        pesos = Counter((x % m, x % 6) for x in a)
        return [tuple(pesos[r, s] for s in range(6)) for r in range(m)]

    p, q = bloques(20), bloques(21)
    salida = []
    usados = Counter()
    for c in sorted(celdas):
        ps = [i for i in range(20) if p[i][c]]
        qs = [j for j in range(21) if q[j][c]]
        _, t = cruce(celdas, c, [p[i] for i in ps], [q[j] for j in qs])
        for i, fila in zip(ps, t):
            for j, n in zip(qs, fila):
                # 20 es -1 módulo 21.
                r = 1+(i+20*((i-j) % 21)-1) % 420
                for _ in range(n):
                    salida.append(r+420*usados[r])
                    usados[r] += 1
    return tuple(sorted(salida))
