"""Reconstruye 82 caras de 682, sus extensiones de 1532 y los nuevos cortes."""

from collections import Counter
from itertools import product
from pathlib import Path

from contraste_caras import CUBO
from cruzar_682 import aristas, caras, etiqueta, mascaras, normalizar
from intercambios_681 import CUADRADOS, ensamblar, verificar_vecinos
from mitades import comprobar
from otras_mitades import cara


EJES = {n: sorted(e for e in CUBO if e[1] < 1 << n) for n in (7, 8)}


def leer(mascara, n):
    valor = int(mascara, 16)
    if not 0 <= valor < 1 << len(EJES[n]):
        raise ValueError(f"Máscara fuera de Q{n}")
    return {e for i, e in enumerate(EJES[n]) if valor >> i & 1}


def unir(a, b, puentes, n):
    t = 1 << n
    return a | {(x + t, y + t) for x, y in b} | {(x, x + t) for x in puentes}


def levantar():
    for fila in Path(__file__).with_name("levantar_682.txt").read_text().splitlines():
        baja, alta, puente, cambio = fila.split()
        a, b = leer(baja, 7), leer(alta, 7)
        bits = int(puente, 16)
        if not 0 <= bits < 1 << 128:
            raise ValueError("Puentes fuera de Q7")
        p = {x for x in range(128) if bits >> x & 1}
        h = unir(a, b, p, 7)
        if len(a) != 304 or len(h) != 682 or any(q <= h for q in CUADRADOS):
            raise ValueError("Construcción inválida en ocho dimensiones")
        m = etiqueta(h)
        if cambio == "-":
            yield m, None
            continue
        f = aristas(m)
        s = {x for x, v in enumerate(m) if v.bit_count() <= 5}
        opuesta = {(x, y) for x, y in CUBO if ((x, y) in f) ^ ((x in s) == (y in s))}
        opuesta ^= leer(cambio, 8)
        g = unir(f, opuesta, s, 8)
        comprobar(g)
        verificar_vecinos(g)
        _, maximos, _ = ensamblar(f, opuesta)
        if len(maximos) != len(s):
            raise ValueError("Hay margen para ganar puentes")
        yield m, g


def representante(m):
    # Solo se usan orígenes donde los ocho ejes se distinguen sin desempates.
    etiquetas = []
    for o, v in enumerate(m):
        if v.bit_count() in (5, 6):
            continue
        perfiles = [[0] * 81 for _ in range(8)]
        for x, w in enumerate(m):
            j = 9 * (x ^ o).bit_count() + w.bit_count()
            for i in range(8):
                perfiles[i][j] += (w >> i) & 1
        if len(set(map(tuple, perfiles))) != 8:
            continue
        ejes = sorted(range(8), key=perfiles.__getitem__)
        p = [sum(((x >> i) & 1) << j for j, i in enumerate(ejes)) for x in range(256)]
        u = bytearray(256)
        for x, w in enumerate(m):
            u[p[x ^ o]] = p[w]
        etiquetas.append(bytes(u))
    if not etiquetas:
        raise ValueError("No hay origen que distinga los ocho ejes")
    return min(etiquetas)


def ampliar():
    primeras = set(caras())
    nuevas, grafos = set(), set()
    resultados = Counter()
    for m, g in levantar():
        nuevas.add(m)
        if g is not None:
            v = mascaras(g, 9)
            resultados[len(g)] += 1
            grafos.add(normalizar(v, [i for i, w in enumerate(v) if w.bit_count() == 8]))
    conjunto = primeras | nuevas
    for v in grafos:
        g = aristas(v)
        for i, lado in product(range(9), range(2)):
            h = cara(g, i, lado)
            if len(h) == 682:
                conjunto.add(etiqueta(h))
    n = len({representante(m) for m in conjunto})
    print(len(nuevas), "caras levantadas, extensiones por tamaño", dict(resultados))
    print(len(grafos), "listas normalizadas,", len(conjunto - primeras - nuevas), "caras adicionales")
    print(len(conjunto), "caras en", n, "órbitas")
    if (len(nuevas), resultados[1532], len(grafos), len(conjunto), n) != (82, 57, 54, 1052, 1052):
        raise ValueError("Recuento inesperado")
    return sorted(conjunto)


if __name__ == "__main__":
    ampliar()
