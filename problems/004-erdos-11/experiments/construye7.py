"""Buscar un óptimo sin introducir el testigo. El corte al 7 puede ser insuficiente."""
from itertools import permutations

from criba7 import por_bloques
from cruces import cruce
from comparador import verificar_testigo
from finalistas import modelo
from convexidad7 import exacto


def incidencias(celdas, filas, columnas):
    for c, n in enumerate(celdas):
        if not n:
            continue
        r, s = divmod(c, 3)
        p = {i: x for i, x in enumerate(filas[r]) if x[c]}
        q = {i: x for i, x in enumerate(columnas[s]) if x[c]}
        _, t = cruce(celdas, c, list(p.values()), list(q.values()))
        for i, fila in zip(p, t):
            for j, v in zip(q, fila):
                for _ in range(v):
                    yield r, i, s, j


def encajar(aristas, tope, nodos):
    """Cobertura exacta por componentes del grafo de bloques módulo 20 y 21."""
    pendientes = set(aristas)
    if len(pendientes) != len(aristas):
        return None  # Una repetición necesita una diferencia de al menos 420.
    grupos = []
    while pendientes:
        grupo = {min(pendientes)}
        while True:
            pendientes -= grupo
            nuevos = {e for e in pendientes if any(e[:2] == a[:2] or e[2:] == a[2:] for a in grupo)}
            if not nuevos:
                break
            grupo |= nuevos
        grupos.append(grupo)

    # Un bit por residuo y uno por componente. Nunca repetir un bit.
    obligatorios = [1 << (41+i) for i in range(len(grupos))]
    if len({e[:2] for e in aristas}) == 20:
        obligatorios.extend(1 << i for i in range(20))
    if len({e[2:] for e in aristas}) == 21:
        obligatorios.extend(1 << i for i in range(20, 41))

    def colocar(es, f, c, u, v, bits, datos, opciones):
        next(nodos)
        if not es:
            opciones[bits] = datos
            return
        a = max(es, key=lambda e: ((e[:2] in u)+(e[2:] in v), e))
        i, j = a[:2], a[2:]
        xs = range(1, tope+1)
        if i in u:
            xs = range(1+(u[i]-1) % 20, tope+1, 20)
        elif j in v:
            xs = range(1+(v[j]-1) % 21, tope+1, 21)
        for x in xs:
            if f[x%2] != i[0] or c[x%3] != j[0]:
                continue
            if (u[i] != x%20 if i in u else x%20 in u.values()):
                continue
            if (v[j] != x%21 if j in v else x%21 in v.values()):
                continue
            nuevos = bits | (1 << (x%20)) | (1 << (20+x%21))
            colocar(es-{a}, f, c, {**u, i: x%20}, {**v, j: x%21},
                    nuevos, datos+(x,), opciones)

    def cubrir(opciones, libres):
        next(nodos)
        if not libres:
            return ()
        ramas = min(([b for b in opciones if b & bit] for bit in libres), key=len)
        for b in ramas:
            resto = cubrir({t: xs for t, xs in opciones.items() if not t & b},
                           [t for t in libres if not t & b])
            if resto is not None:
                return opciones[b]+resto

    for f in permutations(range(2)):
        for c in permutations(range(3)):
            opciones = {}
            for i, grupo in enumerate(grupos):
                colocar(grupo, f, c, {}, {}, 1 << (41+i), (), opciones)
            resultado = cubrir(opciones, obligatorios)
            if resultado is not None:
                return tuple(sorted(resultado))


def buscar(k, tope=89, limite=240000):
    """Una elección de perfiles. None significa que el intento no certificó una lista."""
    if not 1 <= k <= tope <= 89:
        raise ValueError("Se necesita 1 ≤ k ≤ tope ≤ 89")
    resultado = modelo(k) if k <= 37 else exacto(k)
    if resultado is None:
        return None
    objetivo, (c, ps, qs) = resultado
    a = tuple(range(1, k+1))
    if objetivo != por_bloques(a):
        try:
            a = encajar(tuple(incidencias(c, ps, qs)), tope, iter(range(limite)))
        except StopIteration:
            return None
        if a is None:
            return None
    verificar_testigo(a, objetivo)
    return a
