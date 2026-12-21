"""Reproducir las listas I a R y comprobar sus variantes de un fallo."""

import sys
from itertools import product
from tempfile import TemporaryDirectory

from dobles import base, compilar, ejecutar
from seis import canon
from variantes import capas, caminos
from vecinas import distancia, errores

i, j, k, ele, eme, ene, o, p, q, r = (base/'saltos.txt').read_text().split()


def sustituir(w, puntos, cifras):
    lista = list(w)
    for k, c in zip(puntos, cifras, strict=True):
        lista[k-1] = c
    return ''.join(lista)


def variantes():
    unas = {sustituir(i, (3, 9), v) for v in ('23', '52', '53')}
    otras = {sustituir(j, (5, 12, 72), v+x) for v in ('10', '15', '65') for x in '034'}
    assert i in unas and j in otras and len(set(map(canon, unas | otras))) == 12
    return unas, otras


def repuestas():
    unas = {sustituir(ele, (1, 4), v) for v in product('05', '24')}
    otras = {sustituir(eme, [78], v) for v in '13'}
    assert ele in unas and eme in otras
    return unas, otras


def paso13():
    return {sustituir(ene, (7, 73, 63), v+x) for v in ('05', '40', '45') for x in '03'}


def desde80():
    unas = {sustituir(o, (2, 7, 34), x+v) for x in '01' for v in ('21', '26', '36')}
    otras = {sustituir(p, [78], x) for x in '14'}
    return unas, otras


def paso19():
    return {r, sustituir(r, [78], '3')}


def catalogo():
    previas = (base/'variantes79.txt').read_text().split()
    formas = set(previas).union(*variantes(), {k, q}, *repuestas(), paso13(), *desde80(), paso19())
    return set(map(canon, formas))


def reproducir():
    with TemporaryDirectory() as carpeta:
        exe = compilar(carpeta, 'buscar', '-DCOBERTURA=79', '-DIMPULSO', '-DFOCO=5')

        def buscar(semilla):
            s, k, w = ejecutar(exe, semilla, '1', '18200', '0', '17', '0', '0', '2', '5').split()
            assert s == semilla and int(k) == len(errores(w))
            return w

        assert buscar('6496998892583089315') == i
        inicio = buscar('15299064888196106308')
        assert len(errores(inicio)) == 3 and '54'+inicio[:-2] == j
        _, n, v = ejecutar(exe, '10947106114684859856', '1', '18065', '0', '17', 'marca', '9', '2', '5').split()
        assert v[8] == '7' and v.count('7') == 1 and int(n) == len(errores(v)) == 1
        assert canon(sustituir(v, (78, 3, 9), '302')) == eme
        _, n, v = ejecutar(exe, '10932362657837208600', '1', '23150', '0', '17', 'sin', '4', '2', '5').split()
        assert int(n) == sum(4 not in range(a, a+4*d, d) for a, d, _ in errores(v)) == 2
        puntos = (7, 9, 15, 19, 43, 51, 63, 64, 65, 66, 67, 76, 77)
        assert canon(sustituir('140'+v[:-3], puntos, '1542311423006')) == ene
        exe = compilar(carpeta, 'buscar', '-DCOBERTURA=79', '-DIMPULSO', '-DFOCO=5', '-DALTERNATIVAS=2')
        v = buscar('4056691803051417797')
        assert len(errores(v)) == 3
        w = '0'+v[::-1].translate(str.maketrans('0123456', '1654203'))[:-1]
        for punto, cifra in zip((2, 20, 8), '152', strict=True):
            assert len(errores(w)) == 2
            w = sustituir(w, [punto], [cifra])
        assert w == k == canon(w)
        _, n, v = ejecutar(exe, '13601070391193063243', '1', '19300', '0', '17', 'marca', '4', '2', '5').split()
        assert v[3] == '7' and v.count('7') == 1 and int(n) == len(errores(v)) == 2
        assert canon(sustituir(v, (2, 4), '66')[1:]+'3') == ele
        exe = compilar(carpeta, 'buscar', '-DCOBERTURA=80', '-DIMPULSO', '-DFOCO=5')
        entradas = []
        for semilla, a, b, objetivo in [('1075712642545426946', 2, 3, 1), ('7061814252879154932', 3, 78, 2)]:
            s, n, v = ejecutar(exe, semilla, '1', '21800', '0', '17', 'sin', f'{a},{b}', '2', '5').split()
            assert s == semilla and len(v) == 80
            assert int(n) == sum(not {a, b}.intersection(range(i, i+4*d, d)) for i, d, _ in errores(v)) == objetivo
            entradas.append(v[3:] if b == 3 else v[3:77])
        exe = compilar(carpeta, 'recortes')
        salida = ejecutar(exe, '79', '7', '48', '1', entrada='\n'.join(entradas)+'\n')
        unas, otras = desde80()
        assert set(salida.splitlines()) == {'1 '+w for w in unas | otras if w in otras or w[33] == '6'}
        exe = compilar(carpeta, 'buscar', '-DCOBERTURA=79', '-DIMPULSO', '-DFOCO=5', '-DINTERVALO_GLOBAL=16')
        _, n, v = ejecutar(exe, '12174487450359556396', '1', '19500', '0', '17', '0', '0', '2', '5').split()
        assert int(n) == len(errores(v)) == 3
        assert canon(canon(v)[1:]+'3') == q
        exe = compilar(carpeta, 'buscar', '-DCOBERTURA=79', '-DIMPULSO', '-DFOCO=5', '-DDESVIO=4')
        _, n, v = ejecutar(exe, '13864877323147165950', '1', '19500', '0', '17', '0', '0', '2', '5').split()
        assert int(n) == 1 and canon(v) == r
        print('I a R reproducidas')


def comprobar(formas, fallo):
    aristas = set()
    for w in formas:
        assert len(w) == 79 and set(w) == set('0123456') and errores(w) == [fallo]
        for v in (w, w[::-1]):
            for x in '0123456':
                assert len(errores(v+x)) > 1 and len(errores(v[1:]+x)) > 1
        for k, x in product(range(79), '0123456'):
            if w[k] == x:
                continue
            u = w[:k]+x+w[k+1:]
            if len(errores(u)) <= 1:
                assert u in formas
                aristas.add(tuple(sorted((u, w))))
    print(fallo, len(formas), len(aristas))
    return len(aristas)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    una, otra = variantes()
    cuatro, dos = repuestas()
    grupo_o, grupo_p = desde80()
    if len(sys.argv) == 1:
        reproducir()
        assert comprobar(una, (12, 4, '0100')) == 2
        assert comprobar(otra, (8, 11, '0110')) == 15
        assert comprobar({k}, (10, 10, '0010')) == 0
        assert comprobar(cuatro, (14, 15, '0010')) == 4
        assert comprobar(dos, (17, 7, '0110')) == 1
        assert comprobar(paso13(), (3, 13, '0001')) == 7
        assert comprobar(grupo_o, (5, 6, '0100')) == 7
        assert comprobar(grupo_p, (14, 20, '0100')) == 1
        assert comprobar({q}, (28, 12, '0010')) == 0
        assert comprobar(paso19(), (12, 19, '0000')) == 1
        assert len(catalogo()) == 84
    elif sys.argv[1] in ('cpp', 'js'):
        recorrer = capas if sys.argv[1] == 'cpp' else caminos
        registros = list(recorrer([canon(i), canon(j)]))
        assert len(registros) == 2
        for (origen, cambio, hist, formas), grupo in zip(registros, (una, otra), strict=True):
            assert hist[0] == 0 and sorted(map(canon, formas)) == sorted(map(canon, grupo))
            print(origen, cambio, hist)
    else:
        distancia(set(map(canon, una | otra)), sys.argv[1])
