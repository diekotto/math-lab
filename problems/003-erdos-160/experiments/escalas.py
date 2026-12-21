"""Prescripciones de cuatro colores en progresiones de longitud 19."""

from collections import Counter
import gzip
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

from interiores77 import base, canon, comprobar
from dobles import compilar


def palabras(w=''):
    if len(w) == 19:
        yield w
        return
    for c in '0123'[:len(set(w))+1]:
        t = w+c
        if all(len(set(t[-1::-d][:4])) >= 3 for d in range(1, len(w)//3+1)):
            yield from palabras(t)


def plantillas(n, d, patrones):
    fijas = set()
    brutas = 0
    filas = [(a, (2*a+b)//3, (a+2*b)//3, b) for a in range(n) for b in range(a+3, n, 3)]
    for i in range(n-18*d):
        ubicacion = {i+j*d: j for j in range(19)}
        cortes = [[ubicacion[x] for x in f if x in ubicacion] for f in filas]
        ternas = [t for t in cortes if len(t) == 3]
        for w in patrones:
            if any(w[a] == w[b] == w[c] for a, b, c in ternas):
                continue
            t = ['.']*n
            t[i:i+19*d:d] = w
            fijas.add(canon(''.join(t)))
            brutas += 1
    print(n, d, brutas, len(fijas), file=sys.stderr)
    return sorted(fijas)


def contrastar(programa, patrones, esperadas, carpeta):
    for n, d, cantidad in [(67, 1, 147), (68, 1, 150), (58, 2, 90), (59, 2, 89),
                           (70, 3, 989), (71, 3, 862), (73, 4, 216)]:
        moldes = plantillas(n, d, patrones)
        assert len(moldes) == cantidad
        entrada = ''.join(t+'\n' for t in moldes)
        if programa == 'desigualdades':
            exe = compilar(carpeta, programa, '-DENUMERAR', '-DGRADO')
            r = run([exe, str(n), '7'], input=entrada, text=True, capture_output=True, check=True)
        else:
            exe = compilar(carpeta, programa, '-DENUMERAR', f'-DLONGITUD={n}')
            archivo = Path(carpeta)/'plantillas'
            archivo.write_text(entrada)
            r = run([exe, archivo], text=True, capture_output=True, check=True)
        assert r.stderr.startswith(f'{cantidad} plantillas, ')
        clases = Counter()
        for w in r.stdout.split():
            assert len(w) == n
            comprobar(w)
            inicios = [i for i in range(n-18*d) if len(set(w[i:i+19*d:d])) <= 4]
            assert len(inicios) == 1
            j, = inicios
            marca = ''.join(c if i in range(j, j+19*d, d) else '.' for i, c in enumerate(w))
            assert canon(marca) in moldes
            clases[canon(w)] += 1
        assert clases == Counter(w for w in esperadas if len(w) == n)
        print(n, d, r.stderr.strip(), len(clases), 'clases', flush=True)


def verificar79(patrones, archivo):
    moldes = [t for d in range(1, 5) for t in plantillas(79, d, patrones)]
    assert len(set(moldes)) == len(moldes) == 1768
    filas = [(i, i+d, i+2*d, i+3*d) for d in range(1, 27) for i in range(79-3*d)]
    assert len(filas) == 1001
    with gzip.open(archivo, 'rt') as f:
        for t, w in zip(moldes, f.read().split(), strict=True):
            assert len(w) == 79 and set(w) == set('01234567')
            assert all(a in ('.', b) for a, b in zip(t, w))
            assert all(len({w[a], w[b], w[c], w[e]}) >= 3 for a, b, c, e in filas)
    print(len(moldes), 'extensiones con ocho colores verificadas')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    patrones = list(palabras())
    assert len(set(patrones)) == len(patrones) == 431
    if len(sys.argv) == 1:
        verificar79(patrones, base/'escalas79.txt.gz')
    elif len(sys.argv) == 2 and sys.argv[1] in ('desigualdades', 'independiente'):
        esperadas = (base/'escalas.txt').read_text().split()
        assert len(set(esperadas)) == 39 and Counter(map(len, esperadas)) == {67: 18, 58: 17, 70: 4}
        with TemporaryDirectory() as carpeta:
            contrastar(sys.argv[1], patrones, esperadas, carpeta)
    else:
        raise SystemExit('Uso: escalas.py [desigualdades | independiente]')
