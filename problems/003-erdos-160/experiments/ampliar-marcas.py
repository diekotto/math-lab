"""Ampliar todas las prescripciones que fuerzan las 21 parejas hasta que no quepan más marcas."""

from itertools import combinations_with_replacement
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory

from complementos import canon, colocar, compatible, comprobar, filas, libres
from parejas import compilar


def orientar(w):
    v = w.translate(str.maketrans('56', '65'))
    return (w, v, w[::-1], v[::-1])


def unico(casos):
    for w, v in combinations_with_replacement(casos, 2):
        for t in orientar(v):
            if libres(w) == libres(t) or any(x != y and '.' not in (x, y) for x, y in zip(w, t)):
                continue
            assert not compatible(''.join(y if x == '.' else x for x, y in zip(w, t)))


def ampliar(w, vistas, maximales):
    n = len(w)
    # Los siete libres nunca son simétricos. Esto fija el sentido para todas las ampliaciones.
    assert libres(w) != libres(w[::-1])
    if sorted(libres(w)) > sorted(libres(w[::-1])):
        w = w[::-1]
    x, y, u = [sum(1 << i for i, t in enumerate(w) if c == t) for c in '56x']
    incidentes = [[] for _ in w]
    for f in filas(n):
        mascara = sum(1 << i for i in f)
        for i in f:
            incidentes[i].append(mascara ^ (1 << i))

    def cabe(i, a, b):
        return all((f & a).bit_count() < 2 and f & (a|b) != f for f in incidentes[i])

    opciones = [(i, o) for i in range(n) if w[i] == '.' for o in range(2)
                if (cabe(i, y, x) if o else cabe(i, x, y))]

    def buscar(inicio, a, b):
        vistas.add((u << (2*n)) | (min(a, b) << n) | max(a, b))
        terminal = True
        for i, o in opciones:
            if (a|b) >> i & 1 or not (cabe(i, b, a) if o else cabe(i, a, b)):
                continue
            terminal = False
            if i >= inicio:
                buscar(i+1, a if o else a|(1 << i), b|(1 << i) if o else b)
        if terminal:
            z = ''.join('5' if a >> j & 1 else '6' if b >> j & 1 else 'x' if u >> j & 1 else '.'
                        for j in range(n))
            maximales.add(canon(z))
    buscar(0, x, y)


def verificar(programa, n, maximales):
    l = sorted(maximales)
    entrada = ''.join(w.replace('x', '.')+'\n' for w in l)
    salida = check_output([programa, str(n), '9'], input=entrada, text=True).splitlines()
    assert len(l) == len(salida)
    for w, z in zip(l, salida):
        assert len(z) == n and set(z) == set('012345678')
        assert all((c if c in '56' else '.') == (t if t in '56' else '.') for c, t in zip(w, z))
        assert all(len(set(z[i:i+4*d:d])) >= 3 for d in range(1, n//3+1) for i in range(n-3*d))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    datos = comprobar()
    total = maximos = 0
    with TemporaryDirectory() as nombre:
        programa = compilar(Path(nombre), 'desigualdades', '-DTEST', '-DGRADO', '-DNUEVE')
        contraste = compilar(Path(nombre), 'contrastar-marcas')
        for n in range(63, 80):
            casos = sorted(colocar(datos, n))
            unico(casos)
            vistas, maximales = set(), set()
            for w in casos:
                ampliar(w, vistas, maximales)
            entrada = ''.join(w+'\n' for w in casos)
            salida = check_output([contraste], input=entrada, text=True).splitlines()
            assert int(salida[0]) == len(vistas) and salida[1:] == sorted(maximales)
            verificar(programa, n, maximales)
            total += len(vistas)
            maximos += len(maximales)
            print(n, len(casos), len(vistas), len(maximales),
                  max(w.count('5')+w.count('6') for w in maximales), flush=True)
    assert (total, maximos) == (1417018, 43933)
    print(total, 'prescripciones,', maximos, 'maximales con nueve colores')
