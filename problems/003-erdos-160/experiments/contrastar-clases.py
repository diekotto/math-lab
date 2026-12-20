"""Contraste por soportes y por extremos del ensayo con listas casi válidas."""

import gzip
import json
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

from dobles import compilar, ejecutar

base = Path(__file__).parent


def plantillas(palabras, n, k):
    ancho = n if k == 2 else n-26
    resultado = set()
    for w in palabras:
        assert len(w) == ancho
        soportes = [sum(1 << i for i in range(ancho) if w[i] == c) for c in '0123456']
        assert all(soportes)
        otros = {x: int(f'{x:0{ancho}b}'[::-1], 2) for x in soportes}
        for t in combinations(soportes, k):
            resultado.add(min(tuple(sorted(t)), tuple(sorted(otros[x] for x in t))))
    lado = '.'*((n-ancho)//2)
    for t in sorted(resultado):
        v = ['.']*ancho
        for c, m in zip('654', t):
            while m:
                v[(m & -m).bit_length()-1] = c
                m &= m-1
        yield lado+''.join(v)+lado


def probar(exe, palabras, n, k, esperadas):
    datos = list(plantillas(palabras, n, k))
    assert len(datos) == esperadas
    salida = ejecutar(exe, '7', entrada=''.join(v+'\n' for v in datos))
    if n == 78:
        assert salida and all(not fallos(w) for w in salida.split())
    else:
        if salida:
            print(salida)
        assert not salida


def fallos(w):
    return sum(len(set(w[i:i+4*d:d])) < 3
               for d in range(1, (len(w)-1)//3+1) for i in range(len(w)-3*d))


def revisar():
    control = json.loads((base/'casos.json').read_text())['publicada']
    with gzip.open(base/'casi79.txt.gz', 'rt') as f:
        origen = {w: fallos(w) for w in f.read().split()}
    assert len(origen) == 32856 and all(1 <= b <= 3 for b in origen.values())
    with TemporaryDirectory() as carpeta:
        for n in (78, 79):
            exe = compilar(carpeta, 'auditar', f'-DENUMERAR={n}', '-DPLANTILLAS')
            if n == 78:
                probar(exe, [control], 78, 2, 21)
                probar(exe, [control[13:65]], 78, 3, 35)
            else:
                probar(exe, {w[13:66] for w in origen}, 79, 3, 490559)
                probar(exe, [w for w, b in origen.items() if b <= 2], 79, 2, 15053)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    revisar()
