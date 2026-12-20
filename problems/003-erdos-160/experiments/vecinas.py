"""Vecinos, filas fallidas y reparaciones de las 48 listas guardadas."""

import json
import sys
from collections import Counter
from tempfile import TemporaryDirectory

from dobles import base, compilar, ejecutar
from seis import canon, normal


def errores(w):
    return [(i+1, d, normal(w[i:i+4*d:d]))
            for d in range(1, (len(w)-1)//3+1) for i in range(len(w)-3*d)
            if len(set(w[i:i+4*d:d])) < 3]


def vecinas(formas):
    claves = Counter()
    aristas = set()
    siguientes = set()
    for w in formas:
        assert len(w) == 79 and w == canon(w) and len(errores(w)) == 1
        claves[min(errores(w)[0], errores(w[::-1])[0])] += 1
        for v in (w, w[::-1]):
            for x in '0123456':
                if len(errores(v+x)) <= 1:
                    siguientes.add(canon(v+x))
                if len(errores(v[1:]+x)) <= 1:
                    assert canon(v[1:]+x) in formas
        for i in range(79):
            for x in '0123456':
                if x == w[i]:
                    continue
                v = w[:i]+x+w[i+1:]
                if len(errores(v)) <= 1:
                    u = canon(v)
                    assert u in formas and u != w
                    aristas.add(tuple(sorted((w, u))))
    assert len(aristas) == 64 and len(siguientes) == 1
    w, = siguientes
    assert len(errores(w)) == 1 and canon(w[:-1]) in formas and canon(w[1:]) in formas
    assert all(len(errores(v+x)) > 1 for v in (w, w[::-1]) for x in '0123456')
    print(w)
    for k in sorted(claves):
        print(k, claves[k])
    pendientes = set(formas)
    grupos = []
    while pendientes:
        grupo = {pendientes.pop()}
        while True:
            vecinos = {v for a in aristas if grupo.intersection(a) for v in a}
            if vecinos <= grupo:
                break
            grupo.update(vecinos)
        pendientes -= grupo
        grupos.append(len(grupo))
    print(sorted(grupos))


def distancia(otras, programa):
    assert programa in ('distancia', 'contrastar-distancia')
    nodos = 0
    with TemporaryDirectory() as carpeta:
        exe = compilar(carpeta, programa)
        for w in sorted(otras):
            r = ejecutar(exe, '17', w)
            if not r.startswith('Sin solución a distancia <= 17,'):
                raise SystemExit(r)
            nodos += int(r.split()[-2])
            print(w, r, flush=True)
    print(len(otras), nodos)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    datos = (base/'variantes79.txt').read_text().split()
    conocidas = json.loads((base/'casos.json').read_text())
    iniciales = {canon(w) for w in conocidas.values() if len(w) == 79}
    assert len(datos) == len(set(datos)) == 48 and iniciales <= set(datos)
    if len(sys.argv) == 1:
        vecinas(set(datos))
    else:
        distancia(set(datos)-iniciales, sys.argv[1])
