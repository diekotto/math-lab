"""Preparar las 32 867 particiones y controlar el primer paso sin la tabla de costes."""

import json
import sys
from itertools import combinations
from tempfile import TemporaryDirectory

from dobles import base, compilar, ejecutar
from seis import canon
from tramos import leer

filas = [(i, i+d, i+2*d, i+3*d) for d in range(1, 27) for i in range(79-3*d)]
tocan = [[f for f in filas if i in f] for i in range(79)]


def inicios():
    ejemplos = json.loads((base/'casos.json').read_text())
    w = leer('casi79') + (base/'finalistas.txt').read_text().split()
    w += [v for v in ejemplos.values() if len(v) == 79]
    formas = sorted(set(map(canon, w)))
    assert len(formas) == 32867
    return formas


def malas(w, candidatas):
    for f in candidatas:
        a, b, c, d = f
        if len({w[a], w[b], w[c], w[d]}) < 3:
            yield f


def coste(w, lista, causas=False):
    if not causas:
        return sum(1 for _ in lista)
    errores = set()
    for f in lista:
        for t in combinations(f, 3):
            if len({w[i] for i in t}) == 1:
                errores.add(t)
        a, b, c, d = f
        for x, y, z in [(b, c, d), (c, b, d), (d, b, c)]:
            if w[a] == w[x] and w[y] == w[z]:
                errores.add((a, x, y, z))
    return len(errores)


def vecinos(w, modo, k):
    causas = modo == 'causas'
    origen = set(malas(w, filas))
    altas, fuera = set(), []
    for u in (w, w[::-1]):
        for x in '0123456':
            v = u[1:]+x
            if coste(v, malas(v, filas), causas) <= k:
                altas.add(canon(v))
    for i in range(79):
        revisar = origen.union(tocan[i])
        for x in '0123456':
            v = w[:i]+x+w[i+1:]
            if coste(v, malas(v, revisar), causas) <= k:
                altas.add(canon(v))
            else:
                fuera.append((i, x))
    if modo in ('permuta', 'dos'):
        for (i, x), (j, y) in combinations(fuera, 2):
            if i == j or (modo == 'permuta' and (x, y) != (w[j], w[i])):
                continue
            v = w[:i]+x+w[i+1:j]+y+w[j+1:]
            malas_v = set(malas(v, tocan[i])) | set(malas(v, tocan[j]))
            if len(malas_v | {f for f in origen if i not in f and j not in f}) <= k:
                altas.add(canon(v))
    return altas-{w}


def control():
    formas = inicios()
    una = (base/'variantes79.txt').read_text().split()[0]
    casos = [(formas[0], 3), (formas[121], 3), (formas[-1], 4), (una, 2)]
    u = formas[121]
    v = u[:65]+'2'+u[66:77]+'6'+u[78:]
    assert v in vecinos(u, 'dos', 3) - vecinos(u, 'permuta', 3)
    with TemporaryDirectory() as carpeta:
        exe = compilar(carpeta, 'desplazar', '-DPRIMER_PASO')
        for w, k in casos:
            for modo in ('uno', 'permuta', 'dos', 'causas'):
                salida = ejecutar(exe, modo, str(k), '0', entrada=w+'\n').splitlines()
                esperado = vecinos(w, modo, k)
                assert len(salida) == len(esperado) and set(salida) == esperado
                print(k, modo, len(salida))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    if sys.argv[1:] == ['control']:
        control()
    elif sys.argv[1:] == ['causas']:
        # Una fila monocroma ya infringe siete condiciones distintas.
        listas = [w for w in inicios() if all(
            len({w[i] for i in f}) > 1 for f in malas(w, filas))]
        assert len(listas) == 31251
        print(*listas, sep='\n')
    else:
        assert len(sys.argv) == 1
        print(*inicios(), sep='\n')
