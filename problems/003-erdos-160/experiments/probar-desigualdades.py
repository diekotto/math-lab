"""Contrasta cada respuesta con las progresiones generadas por extremos."""

import json
from itertools import product
from random import Random
from tempfile import TemporaryDirectory

from dobles import base, compilar, ejecutar


def valido(w):
    return all(len({w[a], w[(2*a+b)//3], w[(a+2*b)//3], w[b]}) >= 3
               for a in range(len(w)) for b in range(a+3, len(w), 3))


def rellenar(w, cifras):
    libres = iter(cifras)
    return ''.join(next(libres) if x == '.' else x for x in w)


def probar(binario):
    azar = Random(1709)
    datos = json.loads((base/'casos.json').read_text())
    for n, k, m in [(7, 3, 0), (8, 4, 0), (11, 3, 260), (12, 4, 180), (79, 7, 30), (78, 7, 30)]:
        letras = '0123456'[:k]
        casos = []
        if not m:
            casos = [''.join(w) for w in product(letras+'.', repeat=n)]
        for i in range(m):
            if n > 15:
                w = datos['publicada'] if n == 78 else datos['casi']
            else:
                w = ''.join(azar.choices(letras, k=n))
            libres = set(azar.sample(range(n), i % (6 if n > 15 else 7)))
            casos.append(''.join('.' if j in libres else x for j, x in enumerate(w)))
        salida = ejecutar(binario, str(n), str(k), entrada='\n'.join(casos)+'\n').splitlines()
        assert len(salida) == len(casos)
        for w, v in zip(casos, salida):
            if v == '-':
                assert not any(valido(rellenar(w, f)) for f in product(letras, repeat=w.count('.')))
            else:
                assert len(v) == n and set(v) <= set(letras) and valido(v)
                assert all(x == '.' or x == y for x, y in zip(w, v))
        print(n, k, len(casos), flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con las aserciones habilitadas')
    with TemporaryDirectory() as carpeta:
        probar(compilar(carpeta, 'desigualdades', '-DTEST', '-O1', '-g',
                        '-fsanitize=address,undefined', '-fno-sanitize-recover=all'))
