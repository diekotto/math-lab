"""Comprueba el ejemplo de Bil812 y certifica sus nueve cortes."""

from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path


def comprobar(aristas, esperadas=1532):
    if len(aristas) != esperadas or len(set(aristas)) != esperadas:
        raise ValueError(f"Se esperaban {esperadas} aristas distintas")
    for u, v in aristas:
        if not (0 <= u < v < 512 and (u ^ v).bit_count() == 1):
            raise ValueError((u, v))

    lados = Counter()
    grafo = set(aristas)
    for i, j in combinations(range(9), 2):
        a, b = 1 << i, 1 << j
        for u in range(512):
            if u & (a | b):
                continue
            cuadrado = {(u, u+a), (u, u+b), (u+a, u+a+b), (u+b, u+a+b)}
            lados[len(cuadrado & grafo)] += 1
    if lados[4] or lados.total() != 4608:
        raise ValueError(lados)
    return lados


def emparejar(comunes):
    vecinos = defaultdict(list)
    for u, v in sorted(comunes):
        if u.bit_count() % 2:
            u, v = v, u
        vecinos[u].append(v)

    pareja = {}

    def aumentar(u, vistos):
        for v in vecinos[u]:
            if v in vistos:
                continue
            vistos.add(v)
            if v not in pareja or aumentar(pareja[v], vistos):
                pareja[v] = u
                return True
        return False

    for u in vecinos:
        aumentar(u, set())
    return {tuple(sorted(par)) for par in pareja.items()}


def corte(aristas, bit):
    mascara = 1 << bit
    baja, alta, puentes = set(), set(), set()
    for u, v in aristas:
        if (u ^ v) == mascara:
            puentes.add(u)
        elif u & mascara:
            alta.add((u ^ mascara, v ^ mascara))
        else:
            baja.add((u, v))

    comunes = baja & alta
    pares = emparejar(comunes)
    extremos = {x for par in pares for x in par}
    if not pares <= comunes or len(extremos) != 2 * len(pares):
        raise ValueError("Emparejamiento inválido")
    if any(u in puentes and v in puentes for u, v in comunes):
        raise ValueError("Cuadrado transversal")
    if len(puentes) != 256 - len(pares):
        raise ValueError(f"El corte {bit} no queda certificado")
    return len(baja), len(alta), len(comunes), len(pares), len(puentes)


if __name__ == "__main__":
    ruta = Path(__file__).parent / "bil812/edges_q9_1532.txt"
    aristas = [tuple(map(int, linea.split())) for linea in ruta.read_text().splitlines()]
    print("Cuadrados por número de lados", dict(sorted(comprobar(aristas).items())))
    print("bit baja alta comunes pares puentes")
    for bit in range(9):
        print(bit, *corte(aristas, bit))
