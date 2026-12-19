"""Reconstruye 1530 y 1532 y verifica el certificado local en 78 vértices pares."""

from collections import Counter, defaultdict
from itertools import combinations, islice
from pathlib import Path

from cruzar_682 import aristas, ciclo, mascaras, semillas
from intercambios_681 import verificar_vecinos
from levantar_682 import levantar
from mitades import comprobar, corte
from otras_mitades import cara


PARES = {x for x in range(512) if x.bit_count() % 2 == 0}
LIBRES = {x for x in PARES if any((x ^ a).bit_count() <= 2 for a in (0, 264, 270))}
FIJOS = PARES - LIBRES


def reconstruir():
    semilla = next(islice(semillas(), 2, None))
    etiqueta = next(islice(ciclo(semilla), 3, None))
    ejes = (3, 2, 4, 7, 0, 8, 6, 5, 1)
    p = [264 ^ sum(((x >> i) & 1) << j for i, j in enumerate(ejes)) for x in range(512)]
    h = {tuple(sorted((p[x], p[y]))) for x, y in aristas(etiqueta)}
    bajas = {(0, 32), (0, 64), (0, 128), (8, 12), (392, 396)}
    altas = {(0, 1), (0, 2), (0, 4), (0, 8), (0, 256), (264, 268), (392, 394)}
    g = (h - altas) | bajas
    m, _ = next(levantar())
    puentes = {x for x, v in enumerate(m) if v.bit_count() <= 5} ^ {0, 1, 2, 4, 32, 64, 128}
    if cara(g, 8, 0) != aristas(m) or puentes != {x for x, y in g if y - x == 256}:
        raise ValueError("No corresponde a la cara de 206 y sus puentes")
    for grafo, n in [(g, 1530), (h, 1532)]:
        lados = comprobar(grafo, n)
        verificar_vecinos(grafo)
        a, b, _, _, s = corte(grafo, 8)
        print(f"{a} + {b} + {s} = {n}, {lados[2]} cuadrados de dos lados")
    inicio, fin = mascaras(g, 9), mascaras(h, 9)
    if any(inicio[x] != fin[x] for x in FIJOS):
        raise ValueError("Han cambiado aristas fijas")
    return inicio


def verificar(filas):
    inicio = reconstruir()
    opciones = {x: (inicio[x], inicio[x]) for x in FIJOS}
    pesos = defaultdict(list)
    total = 0
    for fila in filas:
        tipo, *datos = fila.split()
        a, b, p = map(int, datos)
        if tipo == "F" and a in LIBRES and a not in opciones and 0 <= b < 512 and 0 <= p < 512:
            opciones[a] = (b, p)
            continue
        if tipo == "P" and a in LIBRES and b in LIBRES and (a ^ b).bit_count() == 2:
            pesos[a].append((a ^ b, p))
            pesos[b].append((a ^ b, p))
        elif tipo == "C" and 0 <= a < 512 and 0 <= b < 512 and b.bit_count() == 3 and not a & b:
            for x in LIBRES:
                if x & ~b == a:
                    pesos[x].append((b, p))
        else:
            raise ValueError(f"Fila inválida {fila}")
        if p <= 0:
            raise ValueError("Peso no positivo")
        total += p

    if opciones.keys() != PARES or sum(m.bit_count() for par in opciones.values() for m in par) != 3066:
        raise ValueError("Punto fraccionario incompleto o de valor distinto de 1533")
    for x, y in combinations(PARES, 2):
        t = x ^ y
        if t.bit_count() == 2 and sum(m & t == t for m in opciones[x] + opciones[y]) > 2:
            raise ValueError(f"Exceso en el cuadrado de {x} y {y}")
    triples = [t for t in range(512) if t.bit_count() == 3]
    cubos = Counter((x & ~t, t) for x in PARES for m in opciones[x] for t in triples if m & t == t)
    fallos = sum(n > 2 for n in cubos.values())
    if fallos != 17:
        raise ValueError("Recuento inesperado de cubos")
    print("Valor fraccionario 1533,", fallos, "cubos incompatibles")

    fijas = sum(inicio[x].bit_count() for x in FIJOS)
    maximos = 0
    for x in LIBRES:
        vetos = [x ^ y for y in FIJOS if (x ^ y).bit_count() == 2 and inicio[y] & (x ^ y) == x ^ y]
        maximos += max(48 * m.bit_count() - sum(p for t, p in pesos[x] if m & t == t)
                       for m in range(512) if all(m & t != t for t in vetos))
    if 48 * fijas + maximos + total != 48 * 1532:
        raise ValueError("La cota local no certifica 1532")
    print(f"Máximo en {len(LIBRES)} estrellas libres = {fijas} + ({maximos} + {total}) / 48 = 1532")


if __name__ == "__main__":
    verificar(Path(__file__).with_suffix(".txt").read_text().splitlines())
