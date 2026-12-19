"""Reconstruye cuatro caras de 682, sus referencias impares y los cortes comunes."""

from collections import Counter
from itertools import combinations

from contraste_cuadrados_impares import cuadrados
from desplazamientos import puentes_optimos
from mitades import emparejar


E = int("73c23c08bd20538702c4eb710f8d0217248f8d1ff026ddc84dd33d70dbcc70c2", 16)
K = int("f542c876f33782208ed8df0f20fdfd73222c68f8f8ed3573c3fdfd733784dcc2", 16)
BITS = tuple(1 << i for i in range(8))
CUBO = {(x, x+i) for x in range(256) for i in BITS if not x & i}


def impar(s):
    return {(x, y) for x, y in CUBO
            if ((s >> x) + (s >> y) + (x % (x ^ y)).bit_count()) % 2 == 0}


def comprobar(grafo, m, pares, comunes):
    if len(grafo) != m or not grafo <= CUBO:
        raise ValueError("Aristas inválidas")
    tipos = Counter()
    cortes = set(BITS)
    for q in cuadrados(8):
        lados = grafo.intersection(q)
        if len(lados) == 4:
            raise ValueError(q)
        if len(lados) == 2:
            tipos["O" if len(set().union(*lados)) == 4 else "P"] += 1
        else:
            tipos[str(len(lados))] += 1
        if len(lados) % 2 == 0:
            cortes &= {x ^ y for x, y in q}
    if tipos.total() != 1792 or (tipos["P"], tipos["O"], tipos["0"]) != (*pares, 0) or cortes != comunes:
        raise ValueError((tipos, cortes))
    vecinos = [set() for _ in range(256)]
    for x, y in grafo:
        vecinos[x].add(y)
        vecinos[y].add(x)
    if any(len(a & b) > 1 for a, b in combinations(vecinos, 2)):
        raise ValueError("Dos vértices tienen dos vecinos comunes")
    return tipos


def casos():
    e = impar(E)
    comprobar(e, 682, (0, 0), set(BITS))
    for quitar, pares, cortes in [((163, 167), (11, 1), {4}),
                                  ((163, 227), (12, 0), set()),
                                  ((167, 231), (11, 1), set())]:
        yield e ^ {(227, 231), quitar}, pares, cortes
    k = impar(K)
    comprobar(k, 682, (0, 0), set(BITS))
    h = k ^ {(x, x+i) for x in (0, 1) for i in BITS[1:]}
    comprobar(h, 680, (0, 0), set(BITS))
    yield h | {(0, 2), (1, 5)}, (14, 0), set()


def probar_pareja(grafo, referencia):
    d = Counter(x for e in referencia for x in e)
    p = {x for x in range(256) if d[x] <= 5}
    otra = {e for e in CUBO if (e in referencia) ^ ((e[0] in p) == (e[1] in p))}
    comprobar(otra, 680, (0, 0), set(BITS))
    comunes = grafo & otra
    pares = emparejar(comunes)
    puentes = puentes_optimos(comunes, pares)
    if len({v for e in pares for v in e}) != 2*len(pares) or not pares <= comunes:
        raise ValueError("Emparejamiento inválido")
    if len(puentes)+len(pares) != 256 or any(x in puentes and y in puentes for x, y in comunes):
        raise ValueError("Los puentes no alcanzan la cota del emparejamiento")
    return len(grafo)+len(otra)+len(puentes)


if __name__ == "__main__":
    for g, pares, cortes in casos():
        tipos = comprobar(g, 682, pares, cortes)
        total = probar_pareja(g, impar(K if pares == (14, 0) else E))
        print(len(g), tipos, "cortes", sorted(cortes), "total", total)
