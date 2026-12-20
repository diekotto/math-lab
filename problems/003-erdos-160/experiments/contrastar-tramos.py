"""Contraste por extremos del cierre de 75 al conservar tres colores de 53."""

import sys
from gzip import open as descomprimir
from itertools import combinations
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory

from dobles import compilar


def particion(w):
    return tuple(sorted(sum(1 << j for j, x in enumerate(w) if x == c) for c in set(w)))


def clave(w):
    return min(particion(w), particion(w[::-1]))


def plantillas(catalogo):
    # Cada entero indica las posiciones de un color. No usamos sus nombres.
    trios = set()
    for w in catalogo:
        for i in range(23):
            v = w[i:i+53]
            soportes = particion(v)
            assert len(soportes) == 7
            espejo = {x: int(f'{x:053b}'[::-1], 2) for x in soportes}
            for t in combinations(soportes, 3):
                trios.add(min(t, tuple(sorted(espejo[x] for x in t))))
    print(len(trios), 'ternas', flush=True)
    formas = set()
    for t in trios:
        molde = ''.join(next((c for c, m in zip('456', t) if m >> j & 1), '.')
                        for j in range(53))
        for i in range(23):
            formas.add('.'*i+molde+'.'*(22-i))
    return formas


def ampliar(palabras):
    nuevas = {}
    for w in palabras:
        for c in '0123456':
            for izquierda, v in enumerate((w+c, c+w)):
                if all(len({v[i] for i in f}) >= 3 for f in bordes(len(v), izquierda)):
                    nuevas[clave(v)] = v
    return nuevas.values()


def bordes(n, izquierda):
    for j in range(3, n, 3):
        yield (0, j//3, 2*j//3, j) if izquierda else (n-1-j, n-1-2*j//3, n-1-j//3, n-1)


def revisar(recortes):
    with descomprimir(Path(__file__).with_name('tramos75.txt.gz'), 'rt') as f:
        palabras = f.read().split()
    if recortes:
        previas = set(map(clave, palabras))
        palabras = Path(__file__).with_name('recortes75.txt').read_text().split()
        assert previas.isdisjoint(map(clave, palabras))
    catalogo = set(map(clave, palabras))
    assert len(palabras) == len(catalogo) == (68 if recortes else 1141)
    for w in palabras:
        assert len(w) == 75 and set(w) == set('0123456')
        assert all(len({w[a], w[(2*a+b)//3], w[(a+2*b)//3], w[b]}) >= 3
                   for a in range(75) for b in range(a+3, 75, 3))
    with TemporaryDirectory() as carpeta:
        exe = compilar(carpeta, 'auditar', '-DENUMERAR=75', '-DPLANTILLAS')
        entradas = plantillas(palabras)
        print(len(entradas), 'plantillas', flush=True)
        datos = ''.join(w+'\n' for w in sorted(entradas))
        del entradas
        salida = check_output([exe, '7'], input=datos, text=True).splitlines()
    unicas = set(salida)
    assert all(len(w) == 75 and set(w) == set('0123456') for w in unicas)
    assert set(map(clave, unicas)) == catalogo
    print(len(salida), 'salidas,', len(catalogo), 'particiones')
    cantidades = [0]*4 if recortes else [181, 17, 4, 0]
    for n, esperado in enumerate(cantidades, 76):
        palabras = ampliar(palabras)
        print(n, len(palabras))
        if n == 79 and palabras:
            print(*palabras)
        assert len(palabras) == esperado


if __name__ == '__main__':
    if not __debug__ or sys.argv[1:] not in ([], ['recortes']):
        raise SystemExit('Ejecutar con aserciones. Se admite la opción recortes.')
    revisar(len(sys.argv) == 2)
