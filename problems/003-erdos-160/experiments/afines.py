"""Sin argumentos escribe las instancias. Con dos archivos contrasta las salidas."""

import sys
from collections import Counter
from itertools import product
from pathlib import Path


def controles():
    for n, q, a, b in [(7, 2, 6, 6), (10, 2, 9, 9), (8, 2, 3, 2), (10, 2, 1, 5),
                       (7, 3, 2, 3), (12, 3, 1, 4), (13, 3, 3, 2)]:
        for p in range(1+7//q):
            yield n, q, a, b, p, n


def grandes():
    # Un centro por pareja t y 78-t. En las involuciones se elige el menor b.
    for t in range(40):
        for p in range(3):
            yield 79, 3, 23, (-22*t) % 79, p, 79
    for b in range(79):
        if b <= (77-b) % 79:
            for p in range(4):
                yield 79, 2, 78, b, p, 79
    # Posiciones 1 a 78 como residuos no nulos, numeradas desde cero.
    for p in range(3):
        yield 78, 3, 23, 22, p, 79


def cobertura():
    casos = list(grandes())
    assert len(set(casos)) == len(casos) == 283
    vistos = set()
    for n, q, a, b, p, mod in casos:
        if n != 79:
            continue
        for c in {b, (a-1-b) % mod}:
            inversa = pow(a, -1, mod)
            vistos.add((q, a, c, p))
            vistos.add((q, inversa, -inversa*c % mod, p))
    assert vistos == {(q, a, b, p) for q in (2, 3) for a in range(2, 79)
                      if pow(a, q, 79) == 1 for b in range(79) for p in range(1+7//q)}


def fuerza_bruta(n, q, a, b, p, mod):
    imagen = list(range(7))
    for j in range(p):
        c = 1+j*q
        imagen[c:c+q] = list(range(c+1, c+q)) + [c]
    grupos = []
    for i in range(n):
        if any(i in g for g in grupos):
            continue
        g = [i]
        while (a*g[-1]+b) % mod != i:
            g.append((a*g[-1]+b) % mod)
        grupos.append(g)
    fijos = [j for j in range(7) if imagen[j] == j]
    opciones = [fijos if len(g) == 1 else range(7) for g in grupos]
    w = [0]*n
    for colores in product(*opciones):
        for x, g in zip(colores, grupos):
            for i in g:
                w[i] = x
                x = imagen[x]
        if all(len(set(w[i:i+4*d:d])) >= 3 for d in range(1, n//3+1) for i in range(n-3*d)):
            yield ''.join(map(str, w))


def formas(palabras):
    def normalizar(w):
        colores = list(dict.fromkeys(w))
        return tuple(colores.index(x) for x in w)
    return {normalizar(w) for w in palabras}


def contrastar(ruta):
    salida = iter(Path(ruta).read_text().splitlines())
    nodos = Counter()
    for caso in [*controles(), *grandes()]:
        n, q, a, b, p, mod = caso
        listas = []
        linea = next(salida)
        while linea.isdigit():
            if n >= 78:
                raise SystemExit(f'Candidata para {caso} pendiente de verificar {linea}')
            listas.append(linea)
            linea = next(salida)
        prefijo = ' '.join(map(str, caso)) + f' total {len(listas)} nodos '
        assert linea.startswith(prefijo), (caso, linea)
        cantidad = int(linea[len(prefijo):])
        assert cantidad > 0
        if n < 78:
            esperadas = set(fuerza_bruta(*caso))
            assert len(listas) == len(set(listas)) and set(listas) <= esperadas
            assert formas(listas) == formas(esperadas), caso
        else:
            nodos[n, q] += cantidad
    assert next(salida, None) is None
    print(ruta, dict(nodos))


if __name__ == '__main__':
    cobertura()
    if len(sys.argv) == 1:
        for instancia in [*controles(), *grandes()]:
            print(*instancia)
    else:
        assert len(sys.argv) == 3
        for archivo in sys.argv[1:]:
            contrastar(archivo)
