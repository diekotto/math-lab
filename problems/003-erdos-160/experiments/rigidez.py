"""Fijar dos clases salvo dos posiciones en [79] sin el 4."""

from itertools import combinations
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from dobles import base, compilar, ejecutar
from seis import normal
from vecinas import errores


def plantillas(w):
    for a, b in combinations('0123456', 2):
        fijos = [i for i, c in enumerate(w) if c in (a, b)]
        for i, j in combinations(fijos, 2):
            v = ['.'] * 79
            v[3] = '-'
            for k in fijos:
                if k not in (i, j):
                    v[k] = '0' if w[k] == a else '1'
            yield ''.join(v)


def comprobar(programa):
    w, = [v for v in (base/'grados.txt').read_text().split() if len(v) == 79 and v[3] == '.']
    assert set(w) == set('.0123456') and w.count('.') == 1 and w[2] == w[4] == w[5]
    assert all(4 in range(a, a+4*d, d) for a, d, _ in errores(w))
    lista = list(plantillas(w))
    assert len(set(lista)) == len(lista) == 4988
    entrada = '\n'.join(lista)+'\n'
    with TemporaryDirectory() as carpeta:
        if programa == 'desigualdades':
            exe = compilar(carpeta, programa, '-DGRADO', '-DENUMERAR', '-DOMITIR=4')
            salida = ejecutar(exe, '79', '7', entrada=entrada.replace('-', '0'))
        else:
            assert programa == 'independiente'
            exe = compilar(carpeta, programa, '-DENUMERAR')
            ruta = Path(carpeta)/'plantillas'
            ruta.write_text(entrada)
            salida = ejecutar(exe, ruta)
    for t, v in zip(lista, salida.splitlines(), strict=True):
        assert len(v) == 79 and v[3] == ('0' if programa == 'desigualdades' else '-')
        assert all(x in '.-' or x == y for x, y in zip(t, v))
        assert normal(v[:3]+'.'+v[4:]) == normal(w)
    print(programa, len(lista), 'plantillas con una única partición')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('Uso con aserciones habilitadas: python3 rigidez.py desigualdades|independiente')
    comprobar(sys.argv[1])
