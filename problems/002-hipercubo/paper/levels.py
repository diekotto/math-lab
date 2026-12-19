"""Arithmetic of the support bound and inverse switches on six odd-square graphs."""

from collections import Counter
from itertools import combinations
from math import comb

from pairs import BITS, witnesses


def support_bound():
    cost = [min(comb(t, 2) + p*(t-p) - t + int((2*p-t) % 3 != 0)
                for p in range(t+1)) for t in range(8)]
    if cost != [0, 0, 0, 0, 3, 6, 9, 15]:
        raise ValueError(cost)
    cases = []
    for b in range(3, 8):
        if 9*b - 3*comb(b, 2) > 15:
            continue
        if 9*b - 3*(b*(b+2)//4) <= 15:
            raise ValueError(("triangle bound", b))
        for r in range(4, b+1):
            pairs = comb(b, 2) - (b-r)*(r-3)
            if 9*b - 3*pairs + cost[r] <= 15:
                cases.append((b, r))
    if cases != [(7, 4), (7, 7)]:
        raise ValueError(cases)
    return cases


def degrees(graph):
    return Counter(v for edge in graph for v in edge)


def invert(graph, v):
    return graph ^ {tuple(sorted((v, v ^ b))) for b in BITS}


def check(graph, original):
    d = degrees(graph)
    if len(graph) != 1531 or len(d) != 512:
        raise ValueError("Wrong size")
    low = [x for x in d if d[x] < 5]
    if len(low) != 1 or d[low[0]] != 4 or invert(graph, low[0]) != original:
        raise ValueError(("No unique inverse", low))
    y = [6-d[x] for x in range(512)]
    for x in range(512):
        if sum((1 if tuple(sorted((x, x ^ b))) in graph else -1)*y[x ^ b]
               for b in BITS) != -3*y[x]:
            raise ValueError(("Wrong signed row", x))
        for a, b in combinations((i for i in BITS if not i & x), 2):
            q = ((x, x+a), (x, x+b), (x+a, x+a+b), (x+b, x+a+b))
            if sum(e in graph for e in q) not in (1, 3):
                raise ValueError(("Not odd", q))
    sizes = []
    for p in (0, 1):
        row = [v for i, v in enumerate(y) if i.bit_count() % 2 == p]
        if sum(row) != 5 or sum(v*v for v in row) != 15:
            raise ValueError("Wrong parity class")
        sizes.append(sum(v % 3 != 0 for v in row))
    if sorted(sizes) != [9, 15]:
        raise ValueError(sizes)


if __name__ == "__main__":
    print("Remaining cases (b, r)", support_bound())
    for cycles, graph in witnesses():
        leaves = [v for v, d in degrees(graph).items() if d == 5]
        if len(leaves) != 14:
            raise ValueError(leaves)
        for v in leaves:
            check(invert(graph, v), graph)
        print(cycles, len(leaves), "inverse switches verified")
