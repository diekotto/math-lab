"""Enumera sumas de posiciones opuestas y comprueba la propiedad de Sidon por sumas."""

from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
from math import comb

from ausencia import comprueba, grupos, perfiles

PESOS, FILAS = zip(*grupos())


def coeficientes(fila):
    c = [0] * 29
    for i, j in fila:
        c[i] -= 1
        c[j] += 1
    assert c[10:19] == [0] * 9 and c[19:] == [-x for x in c[9::-1]]
    assert set(fila) == {(28 - j, 28 - i) for i, j in fila}
    return c[:10]


COEF = list(map(coeficientes, FILAS))


def sistemas(a, b, largo, minimos, margen):
    inicio = [x + y for x, y in zip(a, b)]
    base = [t + sum(c) * largo - sum(x * y for x, y in zip(inicio, c))
            for t, c in zip(minimos, COEF)]

    def reparte(k, libre, extras):
        if k < 10:
            for z in range(libre // PESOS[k] + 1):
                yield from reparte(k + 1, libre - z * PESOS[k], extras + (z,))
            return
        if libre % 2:
            return

        f, g, h, j, x, y = [s + z for s, z in zip(base[4:], extras)]
        if (j - h) % 2:
            return
        p7 = (j - h) // 2
        p8 = -f - 2*h - p7 - y
        p6, resto = divmod(2*g - f + p7 + 2*p8, 5)
        if resto:
            return
        p9 = p6 - p8 - h
        suma = g - 2*p6 + p7 + p8
        p4 = -suma + p7 + 2*p8 - p9 - x
        p5 = suma - p4
        assert 3*p4 - p5 - p6 == base[3] + libre // 2
        yield inicio + [p4, p5, p6, p7, p8, p9], (libre // 2,) + extras

    yield from reparte(4, margen, ())


def intervalos(t, extras, salto):
    e, f, g, h, j, x, y = extras
    return [(t[3] + 1, 57 + e), (t[3] + 58 - e, 83 + f),
            (t[3] + 84 - f, 108 + salto + g),
            (max(t[3] + 109 - g, t[1] + 129 - h) + salto,
             min(t[2] + 128 + h, 132 + j) + salto),
            (t[3] + 133 + salto - j, 157 + salto + x),
            (t[3] + 158 + salto - x, 175 + salto + y)]


def agrega(marcas, sumas, x):
    nuevas = (marcas << x) | (1 << (2*x))
    if not nuevas & sumas:
        return marcas | (1 << x), sumas | nuevas


def centro(marcas, sumas, libres, faltan):
    if faltan == 0:
        return True
    for i in range(len(libres) - faltan + 1):
        nuevo = agrega(marcas, sumas, libres[i])
        if nuevo and centro(*nuevo, libres[i+1:], faltan - 1):
            return True
    return False


def busca(largo, falta):
    cuenta = Counter()
    coste = [max(0, len(f) + 1 - falta) for f in FILAS]
    minimos = [comb(len(f) + 1, 2) + z for f, z in zip(FILAS, coste)]
    deduccion = sum(w * z for w, z in zip(PESOS, coste))
    assert 1242 * largo - 726167 - deduccion < 383 + 82
    assert falta > 175 or 84 < falta <= 108
    salto = int(falta <= 108)

    def recorre(marcas, sumas, k):
        if k == 6:
            cuenta["veinte"] += 1
            p = [i for i in range(largo + 1) if marcas >> i & 1]
            assert len(p) == 20
            libres = [i for i in range(p[9] + 1, p[10]) if agrega(marcas, sumas, i)]
            if len(libres) >= 9:
                cuenta["nueve"] += 1
                assert not centro(marcas, sumas, libres, 9), p
            return
        opciones, delta = pares[k]
        for x in opciones:
            uno = agrega(marcas, sumas, x)
            if uno:
                dos = agrega(*uno, x + delta)
                if dos:
                    recorre(*dos, k + 1)

    for a, b, margen in perfiles(largo):
        if margen < deduccion:
            continue
        cuenta["perfiles"] += 1
        puntos = a + tuple(largo - i for i in b)
        m = sum(1 << x for x in puntos)
        s = sum(1 << (x+y) for x, y in combinations_with_replacement(puntos, 2))
        assert s.bit_count() == 36

        @cache
        def filtra(lo, hi, delta):
            return [x for x in range(lo, hi + 1)
                    if (uno := agrega(m, s, x)) and agrega(*uno, x + delta)]

        for u, extras in sistemas(a, b, largo, minimos, margen - deduccion):
            cuenta["sistemas"] += 1
            pares = []
            for t, (l, h), (v, w) in zip(u[4:], intervalos(a, extras, salto),
                                          intervalos(b, extras, salto), strict=True):
                lo, hi = max(l, t-w), min(h, t-v)
                if hi < lo or not (opciones := filtra(lo, hi, largo-t)):
                    break
                pares.append((opciones, largo-t))
            else:
                cuenta["cajas"] += 1
                pares.sort(key=lambda par: len(par[0]))
                recorre(m, s, 0)
    print(largo, falta, dict(cuenta), flush=True)


if __name__ == "__main__":
    comprueba()
    busca(585, 586)
    busca(587, 105)
