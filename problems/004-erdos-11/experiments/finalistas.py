"""Certificado al 7 por perfiles y ciclos. No enumera los 420 residuos por etiqueta."""
from functools import cache
from itertools import product

from comparador import _validar, cocientes, intervalo, verificar_testigo
from criba7 import por_bloques
from cruces import BASE, cruce
from global_check import layouts, profiles


def _limites(h, hasta):
    k = len(h)-1
    u = cocientes(k, 7, hasta)
    m, _, coste = intervalo(h, u)
    while m and coste*u[m] >= 1:
        coste *= u[m]
        m -= 1
    grado = k-m
    union = grado-1-int(m >= 21 or coste < m+1) if m else k
    return union, grado, int(coste)


def _cribar(celdas, lineas, otras, capacidad, grado, limite):
    """Cuántas veces hay que alcanzar el grado en la familia aún no elegida."""
    @cache
    def minimo(b):
        total = 0
        for s in range(-1, 6):
            v = tuple(0 if i == s else x-y for i, (x, y) in enumerate(zip(celdas, b)))
            faltan = grado-sum(celdas)+sum(v)
            for grupo in otras:
                z = sum(v[i] for i in grupo)
                if z > faltan*capacidad:
                    return limite+1
                total += (3 if s == -1 else 1)*max(0, z-(faltan-1)*capacidad)
        return total

    costes = [[sum(map(minimo, linea)) for linea in opciones] for opciones in lineas]
    mejor = sum(min(cs) for cs in costes)
    return [[p for p, w in zip(opciones, cs) if w+mejor-base <= limite]
            for opciones, cs, base in zip(lineas, costes, map(min, costes))]


def _cruces(celdas, filas, columnas, valor=lambda x: x):
    @cache
    def pesos(linea):
        vacio = sum(BASE**sum(b) for b in linea)
        otros = tuple(sum(BASE**(sum(b)-b[i]) for b in linea) for i in range(6))
        return vacio, otros

    @cache
    def ajuste(c, p, q):
        if not p:
            return 0
        v, t = cruce(celdas, c, p, q)
        return sum(x//BASE**n-x for a, b in zip(v, t) for x, n in zip(a, b))

    def celda(c, p, q):
        a, u = pesos(p)
        b, v = pesos(q)
        bruto = 3*a*b + sum(BASE**d*x*y for d, x, y in zip(celdas, u, v))
        return valor(bruto + ajuste(c, tuple(x for x in p if x[c]), tuple(y for y in q if y[c])))

    def fila(r):
        tabla = [[[celda(3*r+i, p, q) for p in filas[r]] for q in col]
                 for i, col in enumerate(columnas)]
        for triple in product(*tabla):
            yield {sum(xs): p for p, xs in zip(filas[r], zip(*triple))}

    # La misma elección de Q rige en las dos filas.
    yield from zip(product(*columnas), fila(0), fila(1), strict=True)


def _histograma(codigo, k):
    h = []
    for _ in range(k+1):
        codigo, digito = divmod(codigo, BASE)
        h.append(digito)
    if codigo:
        raise ValueError("Grado del histograma mayor que k")
    _validar(h, 7)
    return tuple(h)


def _elecciones(k, union, grado, limite):
    rf = [range(3*r, 3*r+3) for r in range(2)]
    rc = [(i, i+3) for i in range(3)]
    for c in layouts(k, union-1 if union < k else k):
        filas = [profiles(c, l, 10, s, union) for l, s in zip(rf, (15, 10))]
        columnas = [profiles(c, l, 7, s, union) for l, s in zip(rc, (35, 7, 7))]
        if not all(filas+columnas):
            continue
        filas = _cribar(c, filas, rc, 7, grado, limite)
        columnas = _cribar(c, columnas, rf, 10, grado, limite)
        if all(filas+columnas):
            for qs, arriba, abajo in _cruces(c, filas, columnas):
                yield c, qs, arriba, abajo


def _puntos(codigo, grado, t):
    v = []
    for _ in range(grado+1):
        codigo, digito = divmod(codigo, BASE)
        v.append(digito)
    if codigo:
        raise ValueError("Grado mayor que el certificado")
    for j in range(grado-1, -1, -1):
        v[j] += t*v[j+1]
    return v


def modelo(k, hasta=4000):
    """Devuelve la única tabla óptima y unos perfiles, o None si la prueba no decide."""
    if type(k) is not int or not 1 <= k <= 120:
        raise ValueError("La comparación al 7 exige entre 1 y 120 etiquetas")
    h = por_bloques(range(1, k+1))
    union, grado, limite = _limites(h, hasta)
    umbral = min(BASE, limite+1)*BASE**grado
    q = cocientes(k, 7, hasta)[k-grado+1]
    t = (q.denominator-1)//q.numerator

    def minimos(fila, tope):
        return map(min, zip(*(_puntos(x, grado, t) for x in fila if x < tope)))

    mejor = None
    cotas = None
    for c, qs, arriba, abajo in _elecciones(k, union, grado, limite):
        a, b = min(arriba), min(abajo)
        if a+b >= umbral:
            continue
        if mejor is None or a+b < mejor:
            mejor = a+b
            perfiles = c, (arriba[a], abajo[b]), qs
        u = minimos(arriba, umbral-b)
        v = minimos(abajo, umbral-a)
        puntos = [x+y for x, y in zip(u, v, strict=True)]
        cotas = puntos if cotas is None else list(map(min, cotas, puntos))

    if mejor is None:
        raise ValueError("Ningún candidato. Revisar la poda")
    if _puntos(mejor, grado, t) != cotas:
        return None
    return _histograma(mejor, k), perfiles


def certificar(a, hasta=4000):
    """Solo True certifica la lista en la criba infinita."""
    a = tuple(a)
    h = por_bloques(a)
    verificar_testigo(a, h)
    resultado = modelo(len(a), hasta)
    return resultado is not None and resultado[0] == h
