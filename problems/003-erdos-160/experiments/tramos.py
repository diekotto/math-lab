"""Reconstruir las particiones de 75 y probar su cierre y ampliaciones."""

import sys
from gzip import open as descomprimir
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

from dobles import compilar, ejecutar
from seis import ampliar, canon, valida


def leer(nombre):
    with descomprimir(Path(__file__).with_name(nombre+'.txt.gz'), 'rt') as f:
        return f.read().split()


def resolver(exe, n, patrones):
    datos = ''.join(w+'\n' for w in sorted(patrones))
    salida = ejecutar(exe, str(n), '7', entrada=datos).splitlines()
    formas = set(map(canon, salida))
    print(len(salida), 'salidas,', len(formas), 'clases', flush=True)
    return formas


def origen(dir, exe):
    centros = leer('centros22')
    assert len(set(centros)) == 3175
    assert all(len(w) == 22 and w == canon(w) and valida(w) for w in centros)
    tramos = resolver(exe, 70, ('.'*24+w+'.'*24 for w in centros))
    assert len(tramos) == 732830
    tres = compilar(dir, 'desigualdades', '-DGRADO', '-DENUMERAR', '-DTRES_CLASES')
    return resolver(tres, 75, tramos)


def patrones(entrada, n):
    formas = set()
    for w in entrada:
        for elegidos in combinations('0123456', 3):
            nombres = {}
            v = ''.join(nombres.setdefault(c, str(len(nombres))) if c in elegidos else '.'
                        for c in w)
            for i in range(76-n):
                formas.add('.'*i+v+'.'*(75-n-i))
    return formas


def cierre(exe, inicial, n):
    conocidas = set(inicial)
    ultimas = inicial
    tramos = set()
    obtenidas = set()
    while ultimas:
        nuevos = {canon(w[i:i+n]) for w in ultimas for i in range(76-n)} - tramos
        if not nuevos:
            break
        tramos.update(nuevos)
        print(len(nuevos), 'tramos nuevos', flush=True)
        salidas = resolver(exe, 75, patrones(nuevos, n))
        obtenidas.update(salidas)
        ultimas = salidas - conocidas
        conocidas.update(ultimas)
        print(len(ultimas), 'clases nuevas', flush=True)
    assert conocidas == obtenidas
    return conocidas


def comprobar(n):
    palabras = leer('tramos75')
    assert len(set(palabras)) == len(palabras) == 1141
    assert all(len(w) == 75 and w == canon(w) and valida(w) for w in palabras)
    inicial = {w for i, w in enumerate(palabras, 1) if i not in (296, 297, 509, 510)}
    with TemporaryDirectory() as carpeta:
        exe = compilar(carpeta, 'desigualdades', '-DGRADO', '-DENUMERAR')
        grupo = origen(carpeta, exe) if n == 70 else cierre(exe, inicial, n)
    assert grupo == (inicial if n >= 65 else set(palabras))
    for m, cantidad in enumerate([181, 17, 4, 0], 76):
        grupo = ampliar(grupo, 7)
        print(m, len(grupo))
        if m == 79 and grupo:
            print(*grupo)
        assert len(grupo) == cantidad
        assert all(len(w) == m and valida(w) for w in grupo)


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2 or sys.argv[1] not in ('70', '65', '59', '53'):
        raise SystemExit('Uso con aserciones habilitadas: tramos.py 70|65|59|53')
    comprobar(int(sys.argv[1]))
