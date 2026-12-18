"""Contrasta grados, cortes y listas de retiradas de rigidez-1532.md."""

from collections import Counter
from itertools import combinations, product
from pathlib import Path

from contraste_dos_mitades import cota_bipartita
from mitades import comprobar
from verificar_desplazamientos import leer_original


BITS = [1 << i for i in range(9)]


def arista(x, y):
    return min(x, y), max(x, y)


def listas(grafo):
    resultado = {}
    for i, j in combinations(BITS, 2):
        for x in range(512):
            if x & (i | j):
                continue
            q = {(x, x+i), (x, x+j), (x+i, x+i+j), (x+j, x+i+j)}
            if len(q & grafo) == 3:
                e, = q - grafo
                resultado.setdefault(e, []).append(q & grafo)
    return resultado


def contraste(grafo):
    if set(comprobar(grafo, 1532)) != {1, 3}:
        raise ValueError("El testigo no es impar")
    d = Counter(x for e in grafo for x in e)
    if Counter(d.values()) != {5: 14, 6: 494, 7: 2, 8: 2}:
        raise ValueError("Grados inesperados")
    centro = tuple(sorted(x for x in d if d[x] == 8))
    if centro not in grafo:
        raise ValueError("Falta la arista central")
    eje = centro[0] ^ centro[1]
    cortes = Counter(x ^ y for x, y in grafo)
    if cortes[eje] != 168:
        raise ValueError("Corte central incorrecto")
    for x in centro:
        if Counter(d[x ^ i] for i in BITS if i != eje) != {5: 7, 7: 1}:
            raise ValueError("Entorno del centro incorrecto")
    for i in BITS:
        if i != eje and cortes[i] != 170 + 2*sum(d[x ^ i] == 7 for x in centro):
            raise ValueError("Corte transversal incorrecto")

    bloques = listas(grafo)
    if len(bloques) != 772:
        raise ValueError("Alguna arista ausente carece de bloqueos")
    tipo_uno = set()
    for e, grupos in bloques.items():
        x, y = e
        c = sum(arista(x, x ^ i) not in grafo and arista(y, y ^ i) not in grafo
                for i in BITS if i != x ^ y)
        if len(grupos) != d[x] + d[y] - 8 + c:
            raise ValueError(f"Número de bloqueos incorrecto en {e}")
        if d[x] == d[y] == 5:
            tipo_uno.add(e)

    # Dos retiradas solo se pueden elegir juntas si proceden de cuadrados distintos.
    compartidas = {}
    for e, grupos in bloques.items():
        for g in set.union(*grupos):
            compartidas.setdefault(g, []).append(e)
    for g, candidatas in compartidas.items():
        for e, f in combinations(candidatas, 2):
            if e in tipo_uno and f in tipo_uno and g != centro:
                raise ValueError("Los pares de tipo I comparten otra retirada")
            if set(e) & set(f):
                if not set(e) & set(f) & set(g):
                    raise ValueError("Retirada común fuera del vértice")
                continue
            otros = []
            for h in (e, f):
                otros.append(set.union(*(q for q in bloques[h] if g not in q)))
            for k in set.intersection(*otros):
                if {g[0]^g[1], k[0]^k[1]} != {e[0]^e[1], f[0]^f[1]} or g[0]^g[1] == k[0]^k[1]:
                    raise ValueError("Direcciones compartidas incorrectas")
                if any(all(not {g,k} & q for q in (r,s)) and r & s
                       for r,s in product(bloques[e], bloques[f])):
                    raise ValueError("Tres retiradas comunes para aristas disjuntas")
    print("Centro", centro, "cortes", sorted(cortes.values()), "bloqueos", dict(sorted(
        Counter(map(len, bloques.values())).items())))


if __name__ == "__main__":
    if [cota_bipartita(n) for n in range(2, 13, 2)] != [1, 3, 6, 9, 12, 16]:
        raise ValueError("Cotas bipartitas incorrectas")
    contraste(leer_original())
    otro = Path(__file__).with_name("testigo_dieciseis.txt")
    contraste({tuple(map(int, linea.split())) for linea in otro.read_text().splitlines()})
