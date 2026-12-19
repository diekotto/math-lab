"""Genera caras de 682 por cambios de corte e intercambios, y contrasta sus cruces."""

from collections import Counter
from itertools import product
import subprocess
import sys

from intercambios_681 import bloqueos, ensamblar, verificar_vecinos
from mitades import comprobar, emparejar
from otras_mitades import cara
from verificar_desplazamientos import leer_original


BASES = (
    (int("d042bdcd8231d957cb7822ac1d5070c2cf68e6fbd9078f3d22fc70c28f3d70c2"
         "daf033240cd870c2f7238f3d70c270c2cc8b8f3d70c270c28f3d70c270c21954", 16), (0, 0x724E, 0xFCC0, 0xB2B2)),
    (int("079dbc2d83d1d957780a028c3d7070c2da3cf7abc8578f3d138c70c28f3d70c2"
         "2f9302043df870c2e6238f3d70c270c2ecfb8f3d70c270c28f3d70c270c21954", 16), (0x724E,)),
)


def semillas():
    yield leer_original()
    for signos, cambios in BASES:
        for cambio in cambios:
            g = set()
            for v, i in product(range(512), range(9)):
                w = v ^ (1 << i)
                if v > w:
                    continue
                par = (signos >> v) ^ (signos >> w) ^ (v % (1 << i)).bit_count()
                if i < 4 and (v >> 4).bit_count() <= 1:
                    par ^= (cambio >> (v % 16)) ^ (cambio >> (w % 16))
                if par % 2 == 0:
                    g.add((v, w))
            yield g


def mascaras(g, n):
    m = [0] * (1 << n)
    for x, y in g:
        m[x] |= x ^ y
        m[y] |= x ^ y
    return m


def aristas(m):
    n = len(m).bit_length() - 1
    return {(x, x + (1 << i)) for x, v in enumerate(m)
            for i in range(n) if (v & ~x) >> i & 1}


def normalizar(m, origenes):
    n = len(m).bit_length() - 1

    def desde(o):
        cuentas = [[0] * (2 * n + 2) for _ in range(n)]
        for x, v in enumerate(m):
            r = (x ^ o).bit_count()
            especial = v.bit_count() != 6 if n == 9 else v.bit_count() == 5
            while v:
                bit = v & -v
                c = cuentas[bit.bit_length() - 1]
                c[r] += 1
                c[r + n + 1] += especial
                v ^= bit
        p = [0] * len(m)
        for j, i in enumerate(sorted(range(n), key=cuentas.__getitem__)):
            for x in range(1 << j):
                p[x | (1 << j)] = p[x] | (1 << i)
        inversa = [0] * len(m)
        for x, y in enumerate(p):
            inversa[y] = x
        return tuple(inversa[m[v ^ o]] for v in p)

    return min(map(desde, origenes))


def pasos(g):
    m = mascaras(g, 9)
    anterior, centro = [x for x, v in enumerate(m) if v.bit_count() == 8]
    inicio = m.copy()
    for _ in range(240):
        yield tuple(m), (anterior, centro)
        siguiente = centro ^ (511 ^ m[centro])
        hojas = [centro ^ (1 << i) for i in range(9)
                 if centro ^ (1 << i) not in (anterior, siguiente)]
        if len(hojas) != 7 or m[siguiente].bit_count() != 7 or any(m[v].bit_count() != 5 for v in hojas):
            raise ValueError("Estrella inesperada")
        for v in [centro, *hojas]:
            m[v] ^= 511
            for i in range(9):
                m[v ^ (1 << i)] ^= 1 << i
        anterior, centro = centro, siguiente
        if m == inicio:
            return
    raise ValueError("Ciclo sin cerrar")


def ciclo(g):
    for m, centros in pasos(g):
        yield normalizar(m, centros)


def etiqueta(h):
    m = mascaras(h, 8)
    origenes = [x for x, v in enumerate(m) if v.bit_count() not in (5, 6)]
    return bytes(normalizar(m, origenes or [0]))


def caras():
    grafos = {m for g in semillas() for m in ciclo(g)}
    iniciales = set()
    for m in grafos:
        g = aristas(m)
        comprobar(g)
        for i, lado in product(range(9), range(2)):
            h = cara(g, i, lado)
            if len(h) == 682:
                iniciales.add(etiqueta(h))
    todas = iniciales.copy()
    for m in iniciales:
        h = aristas(m)
        for e, grupos in bloqueos(h).items():
            if len(grupos) == 1:
                for f in grupos[0]:
                    todas.add(etiqueta(h ^ {e, f}))
    print(len(grafos), "grafos,", len(iniciales), "caras iniciales,", len(todas), "con intercambios", flush=True)
    return sorted(todas)


def contrastar(banco, linea):
    i, j, h, m, t, ejes = linea.split()
    if sorted(ejes) != list("01234567"):
        raise ValueError(f"Permutación inválida en {linea}")
    p = [sum(((v >> k) & 1) << int(e) for k, e in enumerate(ejes)) ^ int(t) for v in range(256)]
    a = aristas(banco[int(i)])
    b = {tuple(sorted((p[x], p[y]))) for x, y in aristas(banco[int(j)])}
    altos_a = {x for x, v in enumerate(banco[int(i)]) if v.bit_count() >= 6}
    altos_b = {p[x] for x, v in enumerate(banco[int(j)]) if v.bit_count() >= 6}
    grafo, puentes, pares = ensamblar(a, b)
    if len(altos_a ^ altos_b) != int(h) or len(pares) != int(m):
        raise ValueError(f"Resultado incoherente en {linea}")
    comprobar(grafo, 1364 + len(puentes))
    verificar_vecinos(grafo)
    if len(pares) == 88 and any(len(emparejar((a & b) - {e})) < 88 for e in pares):
        raise ValueError(f"Arista imprescindible en {linea}")
    return grafo


if __name__ == "__main__":
    banco = caras()
    datos = [str(len(banco)), *(" ".join(map(str, m)) for m in banco)]
    salida = subprocess.run([sys.argv[1]], input="\n".join(datos), text=True, stdout=subprocess.PIPE,
                            check=True, timeout=60)
    recuento = Counter()
    for linea in salida.stdout.splitlines():
        g = contrastar(banco, linea)
        recuento[len(g)] += 1
        print(linea)
        if len(g) >= 1533:
            for x, y in sorted(g):
                print(x, y)
            break
    if not recuento:
        raise ValueError("No se ha recuperado ningún control de 1532")
    print("Colocaciones verificadas por tamaño", dict(recuento))
