"""Contrastar los recortes por fuerza bruta y con los catálogos conocidos."""

import sys
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

from dobles import base, compilar, ejecutar
from saltos import j, variantes
from seis import ampliar, canon, catalogo
from vecinas import errores


def obtener(exe, entradas, n, k, m, limite):
    datos = '\n'.join(entradas)+'\n'
    salida = ejecutar(exe, *map(str, (n, k, m, limite)), entrada=datos)
    formas = set()
    for linea in salida.splitlines():
        f, w = linea.split()
        assert len(w) == n and set(w) <= set('0123456'[:k])
        assert int(f) == len(errores(w)) <= limite
        assert w == canon(w) and w not in formas
        formas.add(w)
    return formas


def control(exe):
    entradas = ['112200112', '002102201', '012102120', '012022210']
    for m in (4, 6, 9):
        def tramos(w):
            return {canon(w[i:i+m]) for i in range(len(w)-m+1)}

        vistos = set.union(*map(tramos, entradas))
        todas = {canon(''.join(u)) for u in product('012', repeat=9)}
        candidatas = {w for w in todas if tramos(w) & vistos}
        for limite in (0, 1):
            esperadas = {w for w in candidatas if len(errores(w)) <= limite}
            assert obtener(exe, entradas, 9, 3, m, limite) == esperadas
    previo = j[2:]+'13'
    assert len(errores(previo)) == 3
    rescatadas = obtener(exe, [previo], 79, 7, 62, 1)
    assert canon(j) in rescatadas <= set(map(canon, variantes()[1]))
    assert len(rescatadas) == 7


def comparar(exe, ruta, n, m, limite):
    entradas = Path(ruta).read_text().split()
    assert len(entradas) == {53: 12200, 79: 18200}[n]
    assert all(len(w) == n for w in entradas)
    formas = obtener(exe, entradas, n, 6 if n == 53 else 7, m, limite)
    if n == 53:
        assert formas == set(map(canon, catalogo()))
    else:
        conocidas = set((base/'variantes79.txt').read_text().split())
        conocidas.update(map(canon, set.union(*variantes())))
        assert formas <= conocidas and len(formas) == (24 if limite else 0)


def recuperar(carpeta, exe):
    from tramos import cierre, leer

    buscador = compilar(carpeta, 'buscar', '-DCOBERTURA=79', '-DIMPULSO', '-DFOCO=5')
    inicios = []
    for semilla in ('4686866156755958981', '3486998609965252829'):
        s, f, w = ejecutar(buscador, semilla, '1', '18200', '0', '17', '0', '0', '2', '5').split()
        assert semilla == s and int(f) == len(errores(w)) == 3
        inicios.append(w)
    primeras = obtener(exe, inicios, 75, 7, 46, 0)
    assert len(primeras) == 31
    completar = compilar(carpeta, 'desigualdades', '-DGRADO', '-DENUMERAR')
    otras = cierre(completar, primeras, 53)
    assert sorted(otras) == (base/'recortes75.txt').read_text().split()
    todas = otras | set(leer('tramos75'))
    assert len(otras) == 68 and len(todas) == 1209 and not ampliar(otras, 7)
    tramos = {canon(w[i:i+53]) for w in todas for i in range(23)}
    assert len(tramos) == 5349 and all(len(set(v)) == 7 for v in tramos)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    with TemporaryDirectory() as carpeta:
        exe = compilar(carpeta, 'recortes')
        if len(sys.argv) == 1:
            control(exe)
        elif sys.argv[1:] == ['75']:
            recuperar(carpeta, exe)
        else:
            ruta, m = sys.argv[1:]
            comparar(exe, ruta, *{'36': (53, 36, 0), '40': (79, 40, 0), '46': (79, 46, 1)}[m])
