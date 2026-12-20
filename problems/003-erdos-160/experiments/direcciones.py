"""Pruebas pequeñas de la codificación de grafos por direcciones y etiquetas."""

from itertools import combinations, permutations, product
from random import Random

from realizar import filas, valida


def rutas(perm, b):
    # Una etapa solo modifica una cifra. Reservamos una subred por emparejamiento.
    if len(next(iter(perm))) == 1:
        return {a: [a, z] for a, z in perm.items()}
    puertos = {}
    for a, z in perm.items():
        puertos.setdefault(a[1:], []).append((a, z))
    caminos = {}
    for i in range(b):
        duenos = {}

        def aumentar(u, vistos):
            for a, z in puertos[u]:
                v = z[1:]
                if v in vistos:
                    continue
                vistos.add(v)
                if v not in duenos or aumentar(duenos[v][0][1:], vistos):
                    duenos[v] = (a, z)
                    return True
            return False

        for u in puertos:
            if not aumentar(u, set()):
                raise ValueError('Falta un emparejamiento perfecto')
        pares = {a[1:]: (a, z) for a, z in duenos.values()}
        subred = rutas({u: z[1:] for u, (a, z) in pares.items()}, b)
        for u, (a, z) in pares.items():
            puertos[u].remove((a, z))
            caminos[a] = [a]+[(i,)+p for p in subred[u]]+[z]
    return caminos


def comprobar_rutas(perm, b, d):
    caminos = rutas(perm, b)
    for a, z in perm.items():
        r = caminos[a]
        assert len(r) == 2*d and (r[0], r[-1]) == (a, z)
        for i, (p, q) in enumerate(zip(r, r[1:])):
            assert all(p[j] == q[j] for j in range(d) if j != min(i, 2*d-2-i))
    assert all(set(capa) == set(perm) for capa in zip(*caminos.values()))
    return caminos


def cablear(pares, b, d):
    direcciones = list(product(range(b), repeat=d))
    redes = []
    for u, v in pares:
        for red in redes:
            if u not in red and v not in red.values():
                break
        else:
            red = {}
            redes.append(red)
        red[u] = v

    aristas = []
    for canal, red in enumerate(redes, 1):
        perm = {direcciones[i]: direcciones[j] for i, j in red.items()}
        origen = sorted(set(direcciones)-perm.keys())
        destino = sorted(set(direcciones)-set(perm.values()))
        caminos = comprobar_rutas(perm | dict(zip(origen, destino)), b, d)
        for a, z in perm.items():
            p = (0, 0, 0, a)
            for i, w in enumerate(caminos[a][1:], 1):
                q = (canal, i, 0, w)
                x, y = ((canal, i, j, p[-1]) for j in (1, 2))
                aristas.extend([(p, x), (p, y), (x, y), (q, x), (q, y)])
                p = q
            aristas.append((p, (0, 0, 0, z)))
    return aristas


def representar(aristas, b, pieza, x, y):
    vertices = {p for e in aristas for p in e}
    moviles = {p[:-1]: set() for p in vertices}
    for p, q in aristas:
        for i, (a, c) in enumerate(zip(p[-1], q[-1])):
            if a != c:
                moviles[p[:-1]].add(i)
                moviles[q[:-1]].add(i)
    assert max(map(len, moviles.values())) <= 2

    def etiqueta(p):
        s = p[:-1]
        a = p[-1]
        return s, sum(c*c for c in a), tuple(a[i] for i in sorted(moviles[s]))

    tipos = sorted(set(map(etiqueta, vertices)))
    aristas = [tuple(sorted(e, key=etiqueta)) for e in aristas]
    m = max(pieza)-min(pieza)
    alto = 8*m*len(tipos)**5+1
    bajo = 8*m*b
    peso = {t: sum((i*alto)**j for j in range(6)) for i, t in enumerate(tipos, 1)}

    def numero(p):
        w = peso[etiqueta(p)]
        for c in p[-1]:
            w = bajo*w+c
        return w

    copias = []
    s = {(y-x)*numero(p) for p in vertices}
    for p, q in aristas:
        copias.append({t: (y-t)*numero(p)+(t-x)*numero(q) for t in pieza})
        s.update(copias[-1].values())
    assert len(s) == len(vertices)+len(aristas)*(len(pieza)-2)
    fs = filas(set(pieza))
    esperadas = {tuple(sorted(c[t] for t in f)) for c in copias for f in fs}
    assert len(esperadas) == len(aristas)*len(fs)
    assert filas(s) == esperadas
    assert set().union(*esperadas) == s
    if y-x == 11:
        testigo = {}
        for c in copias:
            for t, color in enumerate('001200312230'):
                assert testigo.setdefault(c[t], color) == color
        assert valida(testigo, esperadas)
    print(len(vertices), 'vértices,', len(tipos), 'etiquetas,', len(s), 'puntos,',
          len(esperadas), 'filas')


def main():
    azar = Random(57163)
    for b, d in [(2, 1), (2, 2), (2, 3), (3, 2), (4, 3)]:
        v = list(product(range(b), repeat=d))
        casos = permutations(v) if len(v) <= 8 else (azar.sample(v, len(v)) for _ in range(200))
        total = 0
        for perm in casos:
            comprobar_rutas(dict(zip(v, perm)), b, d)
            total += 1
        print(b, d, total, 'permutaciones', flush=True)
    for aristas, b in [(cablear(combinations(range(4), 2), 2, 2), 2),
                       (cablear([(i, i+4) for i in range(4)], 2, 3), 2),
                       (cablear([(0, 8), (2, 3), (1, 4), (5, 6)], 3, 2), 3)]:
        representar(aristas, b, range(12), 0, 11)
        representar(aristas, b, range(-3, 4), 0, 1)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    main()
