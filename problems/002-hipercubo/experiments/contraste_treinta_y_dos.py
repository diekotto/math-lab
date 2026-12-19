"""Contrasta por recursión la tabla de correcciones y las parejas de seis cambios."""

from functools import cache
from itertools import combinations
from math import comb


@cache
def cota(n, s):
    if s == 0:
        return 0
    if n == 2:
        return 1 if s == 1 else None
    if s < n-1 or (n % 2 == 1 and s % 2 == 1):
        return None
    casos = []
    for c in range(2*s//n + 1):
        for a in range((s-c)//2 + 1):
            b = s-c-a
            # Las diferencias entre caras proceden de c aristas de Q_(n-1).
            if b-a > (n-2)*c:
                continue
            u, v = cota(n-1, a), cota(n-1, b)
            if u is None or v is None:
                continue
            limite = 2*u+c
            corte = u+v+c
            if corte < 2*(n-2):
                limite = min(limite, u+v+int(corte >= n-1))
            casos.append(limite)
    return max(casos, default=None)


def comprobar_tabla():
    for n, fila in [
        (6, [(7, 1)]),
        (7, [(9, 1), (12, 3)]),
        (8, [(11, 1), (14, 2), (15, 3), (18, 4), (20, 5)]),
        (9, [(30, 6)]),
    ]:
        for s, limite in fila:
            resultado = max(cota(n, i) or 0 for i in range(s+1))
            if resultado > limite:
                raise ValueError((n, s, resultado))
            print(n, s, resultado)


def emparejamientos():
    # Grafo de seis cambios sin triángulos y con al menos nueve emparejamientos.
    aristas = list(combinations(range(6), 2))
    casos = 0
    for m in range(9, 16):
        for grafo in combinations(aristas, m):
            vecinos = [set() for _ in range(6)]
            for i, j in grafo:
                vecinos[i].add(j)
                vecinos[j].add(i)
            if any(vecinos[i] & vecinos[j] for i, j in grafo):
                continue
            a = vecinos[0]
            b = set(range(6)) - a
            if len(a) != 3 or not all(vecinos[i] == b for i in a):
                raise ValueError(grafo)
            casos += 1
    if casos != 10:
        raise ValueError(casos)
    print(casos, "copias etiquetadas de K3,3")


if __name__ == "__main__":
    comprobar_tabla()
    emparejamientos()
    for g, limite in enumerate([1, 3, 6]):
        if max(t*(1+g)-comb(t, 2) for t in range(10)) != limite:
            raise ValueError(g)
