"""Controles de la reducción a conjuntos de enteros. Python 3.10+."""

from itertools import combinations, product


def filas(s):
    return {(a, a+d, a+2*d, b) for a, b in combinations(sorted(s), 2)
            if (b-a) % 3 == 0 and (d := (b-a)//3) and a+d in s and a+2*d in s}


def valida(c, fs):
    return all(len({c[i] for i in f}) >= 3 for f in fs)


def palabras(n):
    def numero(w):
        return 1+sum(x*7**i for i, x in enumerate(w))

    s = {numero(w) for w in product(range(3), repeat=n)}
    esperadas = set()
    for w in product(range(4), repeat=n):
        letras = [x for x in w if x != 1]
        if 3 not in w or letras != sorted(letras, key=(2, 3, 0).index):
            continue
        s.add(numero(w))
        esperadas.add(tuple(numero(t if x == 3 else x for x in w) for t in range(4)))
    assert filas(s) == esperadas
    print(n, 'cifras', len(s), 'puntos', len(esperadas), 'privadas')


def proyectar(puntos, n):
    # Agrupar las formas lineales por su última coordenada no nula.
    condiciones = [set() for _ in range(n)]
    for p, q in combinations(puntos, 2):
        for r in puntos:
            # r=p incluye la diferencia q-p.
            v = tuple(a+b-2*c for a, b, c in zip(p, q, r))
            if any(v):
                condiciones[max(i for i, x in enumerate(v) if x)].add(v)
    w = []
    for i, grupo in enumerate(condiciones):
        evitar = set()
        for v in grupo:
            b = -sum(x*y for x, y in zip(v, w))
            if b % v[i] == 0:
                evitar.add(b//v[i])
        w.append(next(t for t in range(1, len(grupo)+2) if t not in evitar))
    imagen = {p: 1+sum(x*y for x, y in zip(p, w)) for p in puntos}
    assert len(set(imagen.values())) == len(puntos)
    return imagen


def grafos():
    fs = filas(set(range(12)))
    plantillas = [c for c in product(range(3), repeat=12) if valida(c, fs)]
    assert len(plantillas) == 6 and {(c[0], c[-1]) for c in plantillas} == {
        (i, j) for i in range(3) for j in range(3) if i != j}
    cuatro = tuple(map(int, '001200312230'))
    assert cuatro[0] == cuatro[-1] and valida(cuatro, fs)
    n = 4
    vertices = [tuple(11*(j == i) for j in range(n)) for i in range(n)]
    copias = {(i, j): [tuple((11-t)*(l == i)+t*(l == j) for l in range(n)) for t in range(12)]
              for i, j in combinations(range(n), 2)}
    imagen = proyectar({p for copia in copias.values() for p in copia}, n)
    assert [imagen[v] for v in vertices] == [12, 23, 265, 2806]
    assert len(imagen) == 64 and len(filas(set(imagen.values()))) == 108
    assert tuple(map(int, '001210210122')) in plantillas
    total = 0
    for mascara in range(1, 1 << len(copias)):
        aristas = {a: [imagen[p] for p in copias[a]] for i, a in enumerate(copias) if mascara >> i & 1}
        s = {imagen[v] for v in vertices} | {t for copia in aristas.values() for t in copia}
        progresiones = filas(s)
        assert progresiones == {tuple(sorted(copia[i] for i in f)) for copia in aristas.values() for f in fs}
        c = dict.fromkeys(s, 0)
        for copia in aristas.values():
            c.update(zip(copia, cuatro))
        assert valida(c, progresiones)
        for colores in product(range(3), repeat=n):
            opciones = {a: [w for w in plantillas if (w[0], w[-1]) == (colores[i], colores[j])]
                        for a in aristas for i, j in [a]}
            assert all(opciones.values()) == all(colores[i] != colores[j] for i, j in aristas)
            if all(opciones.values()):
                c = {imagen[v]: x for v, x in zip(vertices, colores)}
                for a, copia in aristas.items():
                    c.update(zip(copia, opciones[a][0]))
                assert valida(c, progresiones)
                total += 1
    assert total == 1554
    print('K4 y sus 62 subgrafos no vacíos', len(imagen), 'puntos', max(imagen.values()),
          'máximo', len(progresiones), 'filas en K4', total, 'coloraciones de tres')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Hay que ejecutar las comprobaciones sin -O')
    for n in range(1, 7):
        palabras(n)
    grafos()
