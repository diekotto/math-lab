"""Comprobar el patrón de 28 y todos los traslados entre dos progresiones."""

from pathlib import Path
import gzip

from seis import valida

patron = '0112032344013412401123203440'


def progresiones(n, m):
    for d in range(1, (n-1)//(m-1)+1 if m > 1 else 2):
        for i in range(n-(m-1)*d):
            yield i, d


def comprobar():
    assert len(patron) == 28 and set(patron) == set('01234') and valida(patron)
    assert all(len(set(patron[i:i+3*h:h])) > 1 for i, h in progresiones(28, 3))
    casos = set()
    with gzip.open(Path(__file__).with_suffix('.txt.gz'), 'rt') as datos:
        for linea in datos:
            *p, w = linea.split()
            h, i, d, j, m = map(int, p)
            assert i >= 0 and j >= 0 and h > 0 and d > 0 and (i < h or j < d)
            assert m == 1+min((27-i)//h, (78-j)//d)
            assert len(w) == 79 and set(w) <= set('01234567') and valida(w)
            assert w[j:j+m*d:d] == patron[i:i+m*h:h]
            casos.add((h, i, d, j, m))
    assert len(casos) == 5533
    usados = set()
    total = cinco = 0
    for m in range(1, 29):
        for i, h in progresiones(28, m):
            colores = len(set(patron[i:i+m*h:h]))
            for j, d in progresiones(79, m):
                total += 1
                if colores < 5:
                    continue  # Criterio de extensión con cuatro colores.
                cinco += 1
                izq = min(i//h, j//d)
                largo = izq+1+min((27-i)//h, (78-j)//d)
                assert izq+m <= largo
                usados.add((h, i-izq*h, d, j-izq*d, largo))
    assert casos == usados and (total, cinco) == (1760092, 93519)
    print(total, cinco, len(casos))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones')
    comprobar()
