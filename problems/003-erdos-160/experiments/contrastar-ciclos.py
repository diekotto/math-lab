"""Contraste SAT en dos copias, sin generar las progresiones módulo p."""

from itertools import combinations
from math import gcd

from pysat.card import CardEnc
from pysat.solvers import Solver

from ciclos import indices, orbitas
from modelo import leer, modelo, variable


def sin_otras_clases(p, raices):
    with Solver(name='cadical300') as s:
        s.add_clause([1])
        for a in range(2*p):
            for d in range(1, (2*p-1-a)//3+1):
                for I in combinations(range(4), 3):
                    s.add_clause([-1-(a+d*i) % p for i in I])
        for m in raices:
            for a in indices(m):
                for u in range(1, p):
                    if gcd(p, u) == 1:
                        B = {(x-a)*u % p for x in indices(m)}
                        s.add_clause([-1-j if j in B else 1+j for j in range(p)])
        s.append_formula(CardEnc.atleast(list(range(1, p+1)), (p+6)//7))
        assert not s.solve(), (p, s.get_model())


def normalizar(w, color=None):
    mapa = {}
    return tuple(6 if x == color else mapa.setdefault(x, len(mapa)) for x in w)


def conocidas(p):
    ejemplos = {
        21: ['001202311456524663435', '001210314452326634565',
             '001213415336552660442', '001220332443554665116'],
        23: ['00120123451561425266343'],
    }
    return {normalizar(w[(a+i*d) % p] for i in range(p)) for w in ejemplos.get(p, [])
            for a in range(p) for d in range(1, p) if gcd(p, d) == 1}


def sin_otras_listas(p, m, palabras):
    with modelo(2*p, 7) as s:
        for i in range(p):
            s.add_clause([(1 if m >> i & 1 else -1)*variable(i, 6, 7)])
            for j in range(7):
                s.add_clause([-variable(i, j, 7), variable(i+p, j, 7)])
            # Orden de aparición de los seis colores restantes.
            for j in range(1, 6):
                s.add_clause([-variable(i, j, 7)]+[variable(z, j-1, 7) for z in range(i)])
        for w in palabras:
            c = w[0]
            if sum(1 << i for i in range(p) if w[i] == c) == m:
                v = normalizar(w, c)
                s.add_clause([-variable(i, x, 7) for i, x in enumerate(v)])
        assert not s.solve(), (p, leer(s, 2*p, 7))


def verificar(p):
    palabras = conocidas(p)
    assert len(palabras) == {21: 222, 23: 506}.get(p, 0)
    for w in palabras:
        assert set(w) == set(range(7))
        for d in range(1, (2*p-1)//3+1):
            for i in range(2*p-3*d):
                assert len(set((w+w)[i:i+4*d:d])) >= 3
    raices = [a for a, _ in orbitas(p, (p+6)//7)]
    sin_otras_clases(p, raices)
    for m in raices:
        assert m & 1
        sin_otras_listas(p, m, palabras)
    print(p, len(raices), len(palabras), flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con las aserciones habilitadas')
    for p in range(21, 80, 2):
        verificar(p)
