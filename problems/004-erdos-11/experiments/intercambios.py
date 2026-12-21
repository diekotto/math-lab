"""Cuántas sustituciones necesita R para mejorar y para alcanzar el óptimo."""
from collections import Counter
from itertools import combinations
from math import prod
from pathlib import Path

from certifica25 import A, R
from comparador import cocientes, intervalo, verificar_testigo
from criba7 import por_bloques

MASA = 11025
TODOS = (1 << MASA)-1
FACTORES = Path(__file__).with_name("factores-r.txt")
PARES = ((51, 389), (57, 395), (89, 345), (95, 351), (105, 383), (143, 357),
         (177, 269), (215, 225), (231, 263))


def cambiar(x, y, tercero=False):
    a = (set(R)-{21, 23}) | {x, y}
    if tercero:
        a = (a-{4}) | {28}
    return tuple(sorted(a))


def mascaras():
    """Un bit por resultado, con las salidas vacías adicionales al final de cada primo."""
    filas = [[0]*d for d in (6, 20, 21)]
    for n in range(MASA):
        for f, r in zip(filas, (n % 9, n//9 % 25, n//225)):
            if r < len(f):
                f[r] |= 1 << n
    return tuple(filas[0][x % 6] | filas[1][x % 20] | filas[2][x % 21] for x in range(420))


def agregar(v, b):
    return [v[0] & ~b] + [(actual & ~b) | (previo & b)
                          for previo, actual in zip(v, v[1:]+[0])]


def compiten(v, b):
    """Descarta una decena, dos nueves o un nueve acompañado de 104 ochos."""
    if v[9] & b:
        return False
    pasan = (v[8] & b).bit_count()
    nueves = v[9].bit_count()+pasan
    return nueves == 0 or (nueves == 1 and
                           v[8].bit_count()-pasan+(v[7] & b).bit_count() < 104)


def enumerar():
    ms = mascaras()
    for i, j in combinations(R, 2):
        v = [TODOS]
        for x in R:
            if x != i and x != j:
                v = agregar(v, ms[x])
        # En R hay un solo nueve y ninguna decena. Quitar etiquetas nunca añade golpes.
        candidatos = [x for x, b in enumerate(ms) if compiten(v, b)]
        for t, x in enumerate(candidatos):
            u = agregar(v, ms[x])
            for y in candidatos[t:]:
                if compiten(u, ms[y]):
                    h = tuple(z.bit_count() for z in agregar(u, ms[y]))
                    yield (i, j, x, y), h


def certificado():
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    r, a = por_bloques(R), por_bloques(A)
    verificar_testigo(R, r)
    verificar_testigo(A, a)
    assert r[7:] == (812, 97, 1)+(0,)*16
    u = cocientes(25)
    assert 140*u[17] < 1 and 2*u[16] < 1
    assert 97+812*u[17]+MASA*u[17]**2 < 104
    mejores = set()
    conteo = Counter()
    firmas = {}
    meta = por_bloques(cambiar(57, 395))
    for datos, h in enumerar():
        if h not in firmas:
            if h == r:
                firmas[h] = "igual"
            elif h == meta:
                assert intervalo([x-y for x, y in zip(h, r)], u)[2] < 0
                firmas[h] = "mejor"
            else:
                assert intervalo([x-y for x, y in zip(h, r)], u)[1] > 0
                firmas[h] = "peor"
        conteo[firmas[h]] += 1
        if h == meta:
            mejores.add(datos)
    assert mejores == {(21, 23, x, y) for x, y in PARES}
    assert all(x not in R and y not in R for x, y in PARES)
    assert intervalo([x-y for x, y in zip(meta, a)], u)[1] > 0
    return len(firmas), conteo


def meseta():
    """Cambios de un residuo sin perder frente a R en cada uno de los seis estados."""
    ms = mascaras()
    r = por_bloques(R)
    u = cocientes(25)
    opciones = {4, 46, 172, 298}
    fijos = set(R)-{4, 46}
    salidas = 0
    for par in combinations(sorted(opciones), 2):
        a = fijos | set(par)
        assert por_bloques(a) == r
        empates = set()
        for x in a:
            v = [TODOS]
            for z in a-{x}:
                v = agregar(v, ms[z])
            for y, m in enumerate(ms):
                if x == y or not compiten(v, m):
                    continue
                h = tuple(z.bit_count() for z in agregar(v, m))
                if h == r:
                    empates.add((x, y))
                else:
                    assert intervalo([i-j for i, j in zip(h, r)], u)[1] > 0
        assert empates == {(x, y) for x in par for y in opciones-a}
        salidas += len(empates)
    return salidas


def divisibilidad():
    ps = tuple(map(int, FACTORES.read_text().split()))
    if len(set(ps)) != len(ps) or min(ps) < 11:
        raise ValueError("Factores repetidos o pequeños")
    comun = 105**4*prod(ps)
    grandes = set()
    for x, y in PARES[:2]:
        for tercero in (False, True):
            a = cambiar(x, y, tercero)
            objetivo = A if tercero else cambiar(57, 395)
            if len(a) != 25 or por_bloques(a) != por_bloques(objetivo):
                raise ValueError("Histograma inesperado")
            verificar_testigo(a[:-1], por_bloques(a[:-1]))
            grandes.update(y-z for z in a[:-1])
    if not all(comun % (2**d-1) == 0 for d in grandes):
        raise ValueError("Falta algún divisor")
    return ps, grandes


if __name__ == "__main__":
    from flint import fmpz

    print(certificado())
    print(meseta(), "cambios de residuo que conservan el histograma de R")
    ps, grandes = divisibilidad()
    if not all(fmpz(p).is_prime() for p in ps):
        raise ValueError("Factor sin prueba de primalidad")
    print(len(ps), "primos comprobados para", len(grandes), "diferencias grandes")
