"""Cortes y cotas de cardinalidad para todas las reglas de longitudes hasta 14."""

from fractions import Fraction as Q
from itertools import combinations

from tramos import sidon


def diameter(blocks):
    sizes = [len(block) for block in blocks]
    lengths = [block[-1] - block[0] for block in blocks]
    n, p = sum(sizes), len(sizes)
    a = p - Q(1, 9)
    excess = n * (n + a) - sum(lengths)
    if n <= p or max(excess, 0)**2 >= 4 * n**3 * a:
        raise ArithmeticError(blocks)
    if p <= 2:
        size(Q(n, p), Q(max(lengths), p))


def size(d, Y):
    if d <= 1:
        if Y < Q(1, 2):
            raise ArithmeticError(d, Y)
        return
    b = Q(8, 9) * (d - Q(2, 9))
    if max(d**2 + b - Y, 0)**2 >= 4 * d**2 * b:
        raise ArithmeticError(d, Y)


def check():
    cuts = shared = bounds = 0
    F = [0]
    for M in range(1, 15):
        F.append(0)
        for marks in sidon(M):
            n = len(marks)
            F[M] = max(F[M], n)
            for p in range(1, n):
                for indices in combinations(range(1, n), p - 1):
                    edges = (0, *indices, n)
                    diameter([marks[i:j] for i, j in zip(edges, edges[1:])])
                    cuts += 1
            for i in range(1, n - 1):
                diameter([marks[:i + 1], marks[i:]])
                shared += 1
        if M >= 2:
            size(F[M], M - 1)
            bounds += 1
        for h in range(2, (M + 1) // 2 + 1):
            size(F[M] - F[M - h], Q(h - 1, 2))
            bounds += 1
    print(f"{cuts} cortes, {shared} con marca compartida, {bounds} máximos e incrementos")


if __name__ == "__main__":
    check()
