"""Clasificar los conjuntos de puntos libres con cada pareja forzada por dos marcas."""

from ast import literal_eval
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
from subprocess import check_output
import sys
from tempfile import TemporaryDirectory

from parejas import compilar

base = Path(__file__).parent


def canon(w):
    v = w.translate(str.maketrans('56', '65'))
    return min(w, v, w[::-1], v[::-1])


@lru_cache(None)
def filas(n):
    return [(a, (2*a+b)//3, (a+2*b)//3, b) for a in range(n) for b in range(a+3, n, 3)]


def compatible(w):
    for a, b, c, d in filas(len(w)):
        s = w[a]+w[b]+w[c]+w[d]
        if ('.' not in s and 'x' not in s) or s.count('5') >= 3 or s.count('6') >= 3:
            return False
    return True


def libres(w):
    return frozenset(i for i, c in enumerate(w) if c == 'x')


def minimo(w):
    # Cada pareja debe tener testigo. Una marca es necesaria si está en todos
    # los testigos de alguna pareja.
    u = libres(w)
    marcas = {i for i, c in enumerate(w) if c in '56'}
    comunes = {p: None for p in combinations(sorted(u), 2)}
    for f in filas(len(w)):
        par = [i for i in f if i in u]
        if len(par) != 2:
            continue
        i, j = par
        a, b = [v for v in f if v not in u]
        if w[a] == w[b] and a in marcas:
            prev = comunes[i, j]
            comunes[i, j] = {a, b} if prev is None else prev & {a, b}
    assert None not in comunes.values()
    return marcas == set().union(*comunes.values())


def enumerar(ejecutable, n, k):
    resultado = set()
    for w in check_output([ejecutable, str(n), str(k)], text=True).splitlines():
        assert len(w) == n and w.count('x') == k and set(w) <= set('.x56')
        v = canon(w.strip('.'))
        assert compatible(v)
        if minimo(v):
            resultado.add(v)
    return resultado


def colocar(patrones, n):
    return {canon(v) for w in patrones for i in range(n-len(w)+1)
            if compatible(v := '.'*i+w+'.'*(n-len(w)-i))}


def directo(n, k):
    fs = [set(range(i, i+4*d, d)) for d in range(1, n//3+1) for i in range(n-3*d)]
    res = set()
    for u in combinations(range(n), k):
        pares = list(map(set, combinations(u, 2)))
        def cubre(a, b):
            return all(any(p <= f and (f-p <= a or f-p <= b) for f in fs) for p in pares)
        fuera = sorted(set(range(n))-set(u))
        for s in product('.56', repeat=n-k):
            a = {i for i, c in zip(fuera, s) if c == '5'}
            b = {i for i, c in zip(fuera, s) if c == '6'}
            if not cubre(a, b):
                continue
            if any(len(f & a)>2 or len(f & b)>2 or f <= a|b for f in fs):
                continue
            if any(cubre(a-{i}, b-{i}) for i in a|b):
                continue
            res.add(canon(''.join('x' if i in u else '5' if i in a else '6' if i in b else '.'
                                  for i in range(n))))
    return res


def dieciocho(datos):
    fuente = (base.parent/'lean/Erdos160/Dieciocho.lean').read_text()

    def leer(nombre):
        return literal_eval(fuente.split('def '+nombre+' : ')[1].split(':=', 1)[1].split('\n\n')[0].strip())

    m, u, fs = dict(leer('marcas')), leer('puntos'), leer('filas')
    assert len(m) == 18 and len(set(u)) == 7 and len(fs) == 21
    assert {(i, j) for i, j, *_ in fs} == set(combinations(u, 2))
    for i, j, color, a, d in fs:
        f = set(range(a, a+4*d, d))
        assert 1 <= a and a+3*d <= 69 and {i, j} <= f and all(m[t] == color for t in f-{i, j})
    for t in u:
        assert {z for i, j, z, _, _ in fs if t in (i, j)} == {5, 6}
    p = '...'+''.join('x' if i in u else str(m.get(i, '.')) for i in range(1, 70))+'...'
    assert datos[p] == str(leer('nueve'))
    borrados = dict(leer('borrados'))
    assert set(borrados) == {i+3 for i in m}
    for j, v in borrados.items():
        s = str(v).zfill(75)
        assert len(s) == 75 and set(s) <= set('01234567')
        assert all((s[i+2] != str(c)) == (i+3 == j) for i, c in m.items())
        assert all(len({s[i] for i in f}) >= 3 for f in filas(75))


def comprobar():
    datos = {}
    for linea in (base/'complementos.txt').read_text().splitlines():
        w, z = linea.split()
        assert w not in datos and len(w) == len(z) and set(w) <= set('.x56')
        assert set(z) == set('012345678') and all(x in 'x.' or x == y for x, y in zip(w, z))
        assert all(len(set(z[i:i+4*d:d])) >= 3 for d in range(1, len(z)//3+1)
                   for i in range(len(z)-3*d))
        datos[w] = z
    dieciocho(datos)
    patrones = {canon(v.strip('.')) for v in datos}
    assert len(patrones) == 24 and min(map(len, patrones)) == 63
    for v in patrones:
        assert v.count('x') == 7 and v.strip('.') == v and compatible(v) and minimo(v)
        for i in libres(v):
            for c in '56':
                assert not compatible(v[:i]+c+v[i+1:])
    maximos = set()
    for n in range(63, 80):
        casos = colocar(patrones, n)
        maximos.update(w for w in casos if n == 79 or not compatible('.'+w) and not compatible(w+'.'))
        hist = Counter(w.count('5')+w.count('6') for w in casos)
        grupos = {libres(v) for w in casos for v in (w, w[::-1])}
        candidatos = {a|b for a, b in combinations(grupos, 2) if len(a & b) == 6}
        maximo = max((sum(u <= v for u in grupos) for v in candidatos), default=0)
        assert maximo < 8
        print(n, len(casos), [hist[i] for i in range(18, 25)], len(grupos), len(candidatos), maximo)
    assert maximos == set(datos) and len(maximos) == 62
    return patrones


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    datos = comprobar()
    with TemporaryDirectory() as nombre:
        modo = sys.argv[1:]
        if not modo:
            programas = [compilar(Path(nombre), v) for v in ['complementos', 'componentes']]
            for n, k in [(7, 2), (8, 3), (9, 3), (10, 3), (11, 4)]:
                ref = directo(n, k)
                for programa in programas:
                    assert colocar(enumerar(programa, n, k), n) == ref
                print(n, k, len(ref), 'coinciden')
        else:
            assert modo in [['complementos'], ['componentes']]
            assert enumerar(compilar(Path(nombre), modo[0]), 79, 7) == set(datos)
            print('Catálogo completo por', modo[0])
