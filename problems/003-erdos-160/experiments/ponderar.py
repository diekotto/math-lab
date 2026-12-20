"""Seleccionar pesos con SciPy. Cada línea de entrada termina en una palabra de 79 cifras."""

import sys
from math import floor

from scipy.optimize import linprog
from scipy.sparse import coo_matrix


def candidatos(lineas):
    # La fila reflejada empieza en 80-a-3d. Una fila fija recibe dos copias.
    filas = [(a, d) for d in range(1, 27) for a in range(1, 80-3*d)]
    orbitas = {r: j for j, r in enumerate((a, d) for a, d in filas if 2*a+3*d <= 80)}
    columnas = {}
    for linea in lineas:
        w = linea.split()[-1]
        assert len(w) == 79 and set(w) <= set('0123456')
        claves = []
        for a, d in filas:
            i = a-1
            if len({w[i], w[i+d], w[i+2*d], w[i+3*d]}) < 3:
                b = 80-a-3*d
                j = orbitas[min(a, b), d]
                claves.append(j)
                if a == b:
                    claves.append(j)
        if not claves:
            raise SystemExit('SOLUCION ' + w)
        columnas.setdefault(tuple(sorted(claves)), w)
    return columnas, len(orbitas)


def ponderar(lineas):
    columnas, n = candidatos(lineas)
    indices = [(i, j) for j, claves in enumerate(columnas) for i in claves]
    matriz = coo_matrix(([1]*len(indices), tuple(zip(*indices))), shape=(n, len(columnas)))
    res = linprog([-2]*len(columnas), A_ub=matriz.tocsc(), b_ub=[1]*n, method='highs-ds')
    if not res.success:
        raise RuntimeError(res.message)
    for x, w in zip(res.x, columnas.values()):
        peso = floor(x * 1_000_000_000)
        if peso > 0:
            print(peso, w)


if __name__ == '__main__':
    ponderar(sys.stdin)
