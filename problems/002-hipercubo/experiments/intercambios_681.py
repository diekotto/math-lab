"""Construye caras maximales de 681 y las une con caras de 682 en el corte central."""

from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path

from contraste_cuadrados_impares import cuadrados, leer
from desplazamientos import certificado, puentes_optimos
from mitades import comprobar, emparejar
from otras_mitades import cara
from testigos_directos import dos_cortes_de_172


CUADRADOS = tuple(map(frozenset, cuadrados(8)))


def variantes(inicial):
    pendientes = [frozenset(inicial)]
    vistos = set(pendientes)
    for g in pendientes:
        grados = Counter(v for e in g for v in e)
        for x in sorted(v for v in grados if grados[v] == 4):
            h = g ^ {tuple(sorted((x, x ^ (1 << i)))) for i in range(8)}
            if h not in vistos:
                pendientes.append(h)
                vistos.add(h)
    return pendientes


def bloqueos(g):
    por_arista = defaultdict(list)
    for q in CUADRADOS:
        faltan = q - g
        if not faltan:
            raise ValueError(f"Cuadrado completo {q}")
        if len(faltan) == 1:
            por_arista[next(iter(faltan))].append(q & g)
    return por_arista


def intercambios(g):
    for e, grupos in sorted(bloqueos(g).items()):
        if len(grupos) == 2:
            for a, b in product(*map(sorted, grupos)):
                h = (g - {a, b}) | {e}
                if len(h) != 681:
                    raise ValueError("Tamaño incorrecto tras el intercambio")
                if len(bloqueos(h)) == 1024 - len(h):
                    yield h


def ensamblar(a, b):
    comunes = a & b
    pares = emparejar(comunes)
    p = puentes_optimos(comunes, pares)
    if not pares <= comunes or len({v for e in pares for v in e}) != 2 * len(pares):
        raise ValueError("Emparejamiento inválido")
    if len(pares) + len(p) != 256 or any(x in p and y in p for x, y in comunes):
        raise ValueError("Los puentes no alcanzan la cota del emparejamiento")
    grafo = a | {(x + 256, y + 256) for x, y in b} | {(x, x + 256) for x in p}
    return grafo, p, pares


def verificar_vecinos(grafo):
    vecinos = [set() for _ in range(512)]
    for x, y in grafo:
        vecinos[x].add(y)
        vecinos[y].add(x)
    if any(len(x & y) > 1 for x, y in combinations(vecinos, 2)):
        raise ValueError("Dos vértices tienen dos vecinos comunes")


def parejas():
    ruta = Path(__file__).parent / "bil812/q9b_spin_6.txt"
    for inicial, bit in [(set(leer(ruta)), 1), (dos_cortes_de_172(), 0)]:
        comprobar(inicial)
        familias = [variantes(cara(inicial, bit, lado)) for lado in (0, 1)]
        for lado in (0, 1):
            for g in familias[lado]:
                for b in intercambios(g):
                    if sum(len(q & b) % 2 == 0 for q in CUADRADOS) >= 17:
                        for a in familias[1 - lado]:
                            yield a, b


if __name__ == "__main__":
    caras = set()
    resultados = Counter()
    maximo_pares = 0
    mejor = None
    for a, b in parejas():
        caras.add(b)
        grafo, p, pares = ensamblar(a, b)
        lados = comprobar(grafo, 682 + 681 + len(p))
        maximo_pares = max(maximo_pares, lados[0] + lados[2])
        if len(p) >= max(resultados, default=0):
            verificar_vecinos(grafo)
        if len(p) > max(resultados, default=0):
            mejor = certificado(0, p, pares)
        resultados[len(p)] += 1
    print(len(caras), "caras de 681 y", resultados.total(), "parejas")
    print("Parejas por número de puentes", dict(sorted(resultados.items())))
    print("Máximo de cuadrados pares en los grafos reconstruidos", maximo_pares)
    print("Primer máximo con desplazamiento cero, puentes y emparejamiento")
    print(mejor)
