"""Marcar un solo color y comprobar las 12 enumeraciones de longitud 77."""

from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

from otros77 import anteriores, listas, nuevas
from interiores77 import ampliar, base, canon, comprobar, paleta


def marca(w, color):
    return ''.join('E' if c == color else 'F' for c in w)


catalogo = anteriores + listas + nuevas + (base/'decima77.txt').read_text().split()
grupos = [[2, 3], [22, 24], list(range(26, 50)), list(range(26, 50))]
marcas = (
    (1, 2, 5, 6, 17, 36, 38, 44, 45, 57, 61, 68, 72, 73),
    (1, 4, 6, 15, 19, 31, 38, 40, 48, 59, 66, 67, 74, 77),
    (4, 6, 13, 21, 34, 39, 40, 61, 62, 68, 69),
    (4, 7, 12, 24, 25, 29, 32, 47, 53, 55, 60, 66),
)


def plantilla(puntos):
    return ''.join('E' if i in puntos else 'F' for i in range(1, 78))


def superconjuntos():
    filas = [set(range(i, i+4*d, d)) for d in range(1, 26) for i in range(1, 78-3*d)]
    assert len(filas) == 950

    def viable(s):
        return all(len(f & s) < 3 for f in filas)

    for t in marcas:
        s = set(t)
        assert viable(s)
        libres = [i for i in range(1, 78) if i not in s and viable(s | {i})]
        for k in range(1, len(libres)+1):
            for extra in combinations(libres, k):
                if viable(s.union(extra)):
                    yield plantilla(s.union(extra))


def contrastar(archivos):
    assert len(catalogo) == len(set(catalogo)) == 49
    for salida, indices in zip(archivos, ((0, 1), (2, 3), ())):
        esperado = Counter((plantilla(marcas[i]), catalogo[j-1]) for i in indices for j in grupos[i])
        hallado = Counter()
        for w in Path(salida).read_text().split():
            assert len(w) == 77 and set(w) == set(paleta)
            comprobar(w)
            hallado[marca(w, '0'), canon(w)] += 1
        assert hallado == esperado
        assert not ampliar({w for t, w in hallado})
        print(salida, len(hallado), 'resultados, ninguno llega a 78')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    extras = list(superconjuntos())
    assert len(set(extras)) == len(extras) == 8
    if len(sys.argv) == 1:
        print(*map(plantilla, marcas), *extras, sep='\n')
    elif len(sys.argv) == 4:
        contrastar(sys.argv[1:])
    else:
        raise SystemExit('Uso: uno77.py [salida14 salida24 salidaExtras]')
