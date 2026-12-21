"""Certificado de 26 y recuento directo de los finalistas de proofs/optimo26.md."""
from collections import Counter
from itertools import combinations, permutations, product
from math import ceil, floor

from comparador import (cocientes, comparar_modelos, fallos_modelo, intervalo,
                        momentos, verificar_testigo)
from contraste import razon
from contraste25 import por_productos, productos
from criba7 import por_bloques, por_residuos

B = (1, 3, 5, 8, 10, 12, 16, 19, 20, 24, 27, 32, 34,
     35, 38, 41, 42, 43, 44, 46, 48, 49, 51, 53, 57, 60)
I = tuple(range(1, 27))


def columnas(t, primera):
    # 0..4 arriba, 5..8 abajo. Los t primeros de abajo aparecen en P.
    usados = set(range(5, 5+t))
    for pares in combinations(combinations(range(9), 2), 2):
        vertices = set().union(*pares)
        if len(vertices) != 4 or not usados <= vertices:
            continue
        if any(a >= 5 and not {a, b} <= usados for a, b in pares):
            continue
        # Renombrar por orden de aparición las etiquetas inferiores libres.
        libres = [b for a, b in pares if b >= 5+t]
        if libres != list(range(5+t, 5+t+len(libres))):
            continue
        if primera:
            def imagen(perm):
                f = perm + tuple(range(4, 9))
                return tuple(sorted(tuple(sorted((f[a], f[b]))) for a, b in pares))
            if pares != min(map(imagen, permutations(range(4)))):
                continue
        yield pares


def bloques(pares, total):
    usados = set().union(*pares)
    assert len(usados) == 2*len(pares)
    return pares + [{i} for i in range(26) if i not in usados] + [set()]*(total-26+len(pares))


def parametros(t, celdas, p, q):
    # Datos para contrastar cada histograma con el polinomio de la sección 6 en Lean.
    x, y, z, w, v, u = celdas
    bx, by = (sum(a <= c for a in q) for c in (x, y))
    e = sum(a <= w or a <= v for a in q)
    enlaces = len((x | y) & set.union(*p) & set.union(*q))
    s = sum(1 for c in (z, w, v, u) for a in p for b in q if a & b and not c & (a | b))
    return bx+by, e, enlaces, s, t*bx+(2-t)*by


def perfiles():
    # Celdas X,Y,Z,W,V,U. Las dos parejas inferiores de P parten de U.
    limites = (0, 5, 10, 14, 18, 22, 26)
    celdas = [list(range(i, j)) for i, j in zip(limites, limites[1:])]
    x, y, _, w, v, u = celdas
    filas = list(map(set, celdas)) + [set()]*3
    for t in (1, 2):
        p = [{x[i], y[i]} for i in range(4)]
        p.extend([{u[0], w[0]}, {u[1], w[1] if t == 2 else v[0]}])
        for izq, der in product(columnas(t, True), columnas(2-t, False)):
            q = [{u[0], u[1]}]
            for col, pares in ((x+w, izq), (y+v, der)):
                q.extend({col[a], col[b]} for a, b in pares)
            h = [0]*27
            for a, b, c in product(filas, bloques(p, 25), bloques(q, 49)):
                h[len(a | b | c)] += 1
            yield t, parametros(t, filas[:6], p, q), tuple(h)


def certificar():
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    h, g = por_residuos(B), por_residuos(I)
    for lista, fila in ((B, h), (I, g)):
        assert len(lista) == 26 and por_bloques(lista) == fila
        verificar_testigo(lista, fila)
    assert h[7:] == (1106, 216, 6) + (0,)*17 and g[9:] == (14,) + (0,)*17
    print("Histogramas de B e I", h[:10], g[:10])

    u = cocientes(26)
    assert 140*u[17] < 1 and all(149*q < 1 for q in u[18:])
    razon(26)
    indice, _, superior = intervalo(h, u)
    assert indice == 17 and superior < 8
    assert 216*149**2 + 1106*149 + sum(h[:7]) < 224*149**2
    assert 224 < 149 + 2*18*(1+2) - 4*7
    print("Cotas en milmillonésimas desde 17", [int(q*10**9) for q in u[17:]])

    tipos, casos = Counter(), Counter()
    for t, (b, e, enlaces, s, z), fila in perfiles():
        assert fila[9:] == (6,) + (0,)*17
        assert enlaces <= 4+b-e and s <= 8+3*enlaces+2*b and z <= b+e
        assert (fila == h) == (b == e == 0 and enlaces == 4)
        tipos[t] += 1
        casos[fila] += 1
    assert tipos == {1: 300, 2: 385} and len(casos) == 47 and casos[h] == 18
    assert sum(x[8] == 216 for x in casos) == 3
    assert momentos(h) == tuple(map(min, zip(*(momentos(x) for x in casos))))
    assert Counter(comparar_modelos(h, x) for x in casos) == {"primera": 46, "empate": 1}
    print(sum(tipos.values()), "casos,", len(casos), "histogramas")
    print("Momentos mínimos hasta grado 9", momentos(h)[:10])

    tabla = productos(26)
    _, b = por_productos(h, tabla)
    for fila in (*casos, g):
        lo, hi = fallos_modelo(fila)
        x, y = por_productos(fila, tabla)
        assert 0 < lo <= x <= y <= hi < 1
        assert fila == h or b < x
    for nombre, metodo in (("Propagación", fallos_modelo),
                           ("Productos", lambda f: por_productos(f, tabla))):
        a, b = metodo(h)
        c, d = metodo(g)
        mejora = floor(10**10*(1-b/c)), ceil(10**10*(1-a/d))
        assert 5277413243 <= mejora[0] <= mejora[1] <= 5277413247
        print(nombre, "10^46 por los fallos de B e I", (floor(10**46*a), ceil(10**46*b)),
              (floor(10**46*c), ceil(10**46*d)))
        print("10^10 por la reducción frente a I", *mejora)


if __name__ == '__main__':
    certificar()
