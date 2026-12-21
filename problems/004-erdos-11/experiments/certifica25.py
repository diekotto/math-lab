"""Recupera el certificado de 25 con el comparador general de la ruta A."""
from collections import Counter
from itertools import combinations
from math import ceil, floor

from comparador import (cocientes, comparar_modelos, fallos_modelo, intervalo,
                        momentos, verificar_testigo)
from contraste25 import por_productos, productos
from criba7 import por_residuos
from verifica import A, perfiles

R = (1, 2, *range(4, 25), 46, 63)


def certificar():
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    h, g = por_residuos(A), por_residuos(R)
    verificar_testigo(A, h)
    verificar_testigo(R, g)
    assert h[8:] == (106,) + (0,)*17 and g[8:] == (97, 1) + (0,)*16
    assert comparar_modelos(h, g) == "primera"

    u = cocientes(25)
    assert 140*u[17] < 1 and all(149*q < 1 for q in u[18:])
    m, _, superior = intervalo(h, u)
    inferior = g[8] + g[9]/u[17]
    assert m == 17 and superior < 112 and inferior > 237
    assert 100*superior < 47*inferior
    delta = tuple(100*x-46*y for x, y in zip(h, g))
    assert intervalo(delta, u)[2] < 0
    print("Cotas en milmillonésimas desde 17", [int(q*10**9) for q in u[17:]])
    print("L(A)/F17 < 112 y L(R)/F17 > 237")

    # La clasificación de seis celdas reduce los rivales restantes a esta familia.
    casos = Counter(x + (0,)*(26-len(x)) for x in perfiles())
    assert sum(casos.values()) == 1800 and len(casos) == 37 and h in casos
    minimos = tuple(map(min, zip(*(momentos(x) for x in casos))))
    assert momentos(h) == minimos
    resultados = Counter(comparar_modelos(h, x) for x in casos)
    assert resultados == {"primera": 36, "empate": 1}
    print("1800 casos, 37 histogramas", dict(resultados))
    print("Momentos mínimos hasta grado 8", minimos[:9])

    por_momentos = 0
    tabla = productos()
    limites = {x: por_productos(x, tabla) for x in casos}
    for x, y in combinations(casos, 2):
        delta = tuple(i-j for i, j in zip(x, y))
        valores = momentos(delta)
        if min(valores) < 0 < max(valores):
            _, lo, hi = intervalo(delta, u)
            assert hi < 0 or lo > 0
        else:
            por_momentos += 1
        signo = comparar_modelos(x, y)
        assert ((signo == "primera" and limites[x][1] < limites[y][0]) or
                (signo == "segunda" and limites[y][1] < limites[x][0]))
    assert por_momentos == 477
    print("666 pares confirmados por productos, 477 por momentos y 189 por cocientes")

    a, b = fallos_modelo(h)
    c, d = fallos_modelo(g)
    assert 4138617064*d < 10**10*a and 10**10*b < 4138617067*c
    print("10^44 por el fallo de A", floor(10**44*a), ceil(10**44*b))
    print("10^44 por el fallo de R", floor(10**44*c), ceil(10**44*d))
    print("10^10 por la razón de fallos A/R", floor(10**10*a/d), ceil(10**10*b/c))

    x, y = fallos_modelo(por_residuos(range(1, 26)))
    v, w = fallos_modelo(por_residuos([*range(1, 25), 27]))
    mejora = floor(10**10*(1-w/x)), ceil(10**10*(1-v/y))
    assert 293294520 <= mejora[0] <= mejora[1] <= 293294776
    print("10^10 por la reducción del cambio de 25 por 27", *mejora)


if __name__ == '__main__':
    certificar()
