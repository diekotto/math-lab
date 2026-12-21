"""Comprobar el certificado por parejas iguales dentro de cada progresión."""

import sys
from collections import Counter
from itertools import combinations
from pathlib import Path


def conflictos(fila, w):
    pares = [t for t in combinations(fila, 2) if w[t[0]] == w[t[1]]]
    for e, f in combinations(pares, 2):
        u = frozenset(e+f)
        yield u if len(u) == 3 else (e, f)


def regla(x):
    if isinstance(x, tuple):
        (a, b), (c, d) = x
    else:
        a, b, d = sorted(x)
        c = b
    return a+1, b+1, c+1, d+1


def clave(x):
    a, b, c, d = regla(x)
    return 80*(80*(80*a+b)+c)+d


def tabla(lineas):
    return '['+',\n   '.join(lineas)+']'


def comprobar(archivo):
    filas = [tuple(range(a, a+4*d, d)) for d in range(1, 27) for a in range(79-3*d)]
    universo = {x for f in filas for x in conflictos(f, '0'*79)}
    assert len(filas) == 1001 and len(universo) == 6266
    carga, fijas, suma = Counter(), {}, 0
    pesos = []
    lineas = archivo.read_text().splitlines()
    for linea in lineas:
        p, w = linea.split()
        assert len(w) == 79 and set(w) <= set('0123456') and int(p) > 0
        ids = []
        for v in (w, w[::-1]):
            fallos = {x for f in filas for x in conflictos(f, v)}
            assert fallos and fallos <= universo, v
            if len(fallos) == 1:
                x, = fallos
                fijas.setdefault(x, v)
            ids.append(sorted(map(clave, fallos)))
            for x in fallos:
                carga[x] += int(p)
            suma += int(p)
        pesos.append(f'⟨{p}, {int(w)}, {ids[0]}, {ids[1]}⟩')
    limite = max(carga.values())
    print(len(lineas), suma, limite, (suma-1)//limite, len(fijas))
    assert suma > 2635*limite and len(fijas) == 50
    assert sum(isinstance(x, tuple) for x in fijas) == 8
    familias = {x: set() for x in fijas}
    for f in filas:
        for x in conflictos(f, '0'*79):
            if x in familias:
                familias[x].add(f)
    assert Counter(map(len, familias.values())) == {1: 34, 2: 16}
    assert len(set.union(*(s for s in familias.values() if len(s) == 1))) == 32
    assert len(set.union(*familias.values())) == 62
    # Lean elige la primera condición compatible con cada familia de filas.
    orden = sorted(fijas, key=lambda x: (len(familias[x]), regla(x)))
    casos = [f'({regla(x)}, {int(fijas[x])})' for x in orden]
    return tabla(pesos), tabla(casos)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    datos, fijas = comprobar(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('causas.txt'))
    if len(sys.argv) == 1:
        lean = Path(__file__).resolve().parents[1]/'lean/Erdos160/Condiciones.lean'
        texto = lean.read_text()
        assert texto.split('def datos : List Par :=', 1)[1].split('theorem validos', 1)[0].strip() == datos
        assert texto.split('def ejemplos : List (Regla × Nat) :=', 1)[1].split('theorem unicas', 1)[0].strip() == fijas
