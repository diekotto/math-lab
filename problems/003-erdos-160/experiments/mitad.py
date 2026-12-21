"""Generar mitades sin repetir y contrastar el recuento en casos pequeños."""

from collections import Counter
from itertools import product
from pathlib import Path
from subprocess import check_output
import sys

from interiores77 import canon, paleta


def probar(binario, n, k):
    referencia = Counter()
    for cifras in product(paleta[:k], repeat=n):
        w = ''.join(cifras)
        fallos = sum(len(set(w[i:i+4*d:d])) < 3
                     for d in range(1, (n-1)//3+1) for i in range(n-3*d))
        if fallos <= 3:
            referencia[fallos, w] += 1
    for p in (0, 1):
        filas = []
        for cifras in product(paleta[:k], repeat=len(range(p, n, 2))):
            v = ['.']*n
            v[p::2] = cifras
            filas.append(''.join(v))
        for r in range(4):
            salida = check_output([binario, str(k), str(r)], text=True, input='\n'.join(filas)+'\n')
            pares = Counter((int(a), w) for a, w in map(str.split, salida.splitlines()))
            assert pares == Counter({a: b for a, b in referencia.items() if a[0] <= r})
    print(n, k, len(referencia), 'listas comprobadas')


def preparar(carpeta, archivos):
    mitades = {n: set() for n in (38, 39, 40)}
    for ruta in archivos:
        for w in Path(ruta).read_text().split():
            assert 75 <= len(w) <= 79 and set(w) <= set(paleta)
            for n, patrones in mitades.items():
                for i in range(len(w)-2*n+2):
                    patrones.add(canon(w[i:i+2*n:2]))
    for n, patrones in mitades.items():
        print(n, len(patrones))
    for k in (77, 78, 79):
        with (Path(carpeta)/f'medias{k}').open('w') as f:
            for n in sorted({k//2, (k+1)//2}):
                for s in sorted(mitades[n]):
                    u = '.'.join(s)
                    if n*2 < k:
                        u = '.'+u+'.'
                    elif n*2 == k:
                        u += '.'
                    assert len(u) == k
                    print(u, file=f)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    if len(sys.argv) == 2:
        for n, k in [(6, 3), (8, 3), (9, 3), (7, 4), (6, 7)]:
            probar(sys.argv[1], n, k)
    elif len(sys.argv) > 2:
        preparar(sys.argv[1], sys.argv[2:])
    else:
        raise SystemExit('Uso: mitad.py binario | carpeta archivos...')
