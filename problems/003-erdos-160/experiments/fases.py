"""Fijar un residuo módulo dos o tres a partir de listas conocidas."""

import json
import sys
from pathlib import Path


def normalizar(w):
    nombres = {}
    return ''.join(nombres.setdefault(x, str(len(nombres))) if x != '.' else '.' for x in w)


def valida(w):
    return all(len(set(w[i:i+4*d:d])) >= 3 for d in range(1, (len(w)-1)//3+1)
               for i in range(len(w)-3*d))


def generar(palabras, salto, margen):
    plantillas = set()
    for w in palabras:
        assert len(w) == 79 and set(w) <= set('0123456')
        for r in range(salto):
            indices = range(r, 79, salto)
            tramo = indices[margen:len(indices)-margen]
            if not valida(''.join(w[i] for i in tramo)):
                continue
            p = ''.join(x if i in tramo else '.' for i, x in enumerate(w))
            plantillas.add(min(normalizar(p), normalizar(p[::-1])))
    return sorted(plantillas)


def entradas():
    base = Path(__file__).parent
    palabras = (base/'finalistas.txt').read_text().splitlines()
    palabras += [r.split()[1] for r in (base/'incidencias.txt').read_text().splitlines()]
    palabras += [w for w in json.loads((base/'casos.json').read_text()).values() if len(w) == 79]
    return palabras


if __name__ == '__main__':
    salto, margen = map(int, sys.argv[1:])
    assert salto in (2, 3) and 0 <= margen <= 10
    for plantilla in generar(entradas(), salto, margen):
        print(plantilla)
