"""Audit the local star counts and the degree-nine waste estimate."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb

from balance import examples
from pairs import BITS, witnesses

BALL = int(
    "1f1b0f3c9df1f57f3c66c78f8f8f97ef9b8fbe7b7b1cfe776f8ff1cf6ef6bf8bb77f3e1ebedc3f9d8e7f", 16)


def ball():
    edges = [(x, x+i) for x in range(512) if x.bit_count() < 3 for i in BITS if not x & i]
    return {e for j, e in enumerate(edges) if (BALL >> j) & 1}


def chart(graph, test=False):
    active = [set() for _ in range(512)]
    for x, y in graph:
        active[x].add(x ^ y)
        active[y].add(x ^ y)
    d = list(map(len, active))
    if test and (d[0] != 7 or any(d[x] != 6 for x in range(1, 512) if x.bit_count() <= 2)):
        raise ValueError("Radius two")
    saturated = {x for x in range(512)
                 if d[x] == 7 and all(d[x ^ i] >= 6 for i in active[x])}
    counts = Counter()
    for x in range(512):
        if 2*sum(6-d[x ^ i] for i in active[x]) < d[x]*(d[x]-7):
            raise ValueError(("Neighbours", x))
        missing = set(BITS) - active[x]
        z = o = 0
        pairs = []
        for i, j in combinations(BITS, 2):
            a, b = i in active[x], j in active[x]
            c, f = i in active[x ^ j], j in active[x ^ i]
            if a and b and c and f:
                raise ValueError(("Square", x, i, j))
            z += not (a or b or c or f)
            o += a == c and b == f and a != b
            if c and f:
                pairs.append((i, j))
        if test and x.bit_count() <= 1 and (o or z):
            raise ValueError(("Unexpected empty or opposite square", x))
        if len(pairs) != sum(d[x ^ i] for i in missing) - comb(len(missing), 2) + z-o:
            raise ValueError(("Pair count", x))
        if comb(d[x], 3) + sum(d[x ^ i ^ j]-2 for i, j in pairs) > 84:
            raise ValueError(("Triple count", x))
        for i in missing:
            if x ^ i not in saturated:
                continue
            b = [(j, k) for j, k in pairs if i not in (j, k)]
            if len(pairs)-len(b) != 7:
                raise ValueError(("Saturation", x, i))
            cost = 4*(o+sum(max(0, 6-d[x ^ j]) for j in missing-{i}))
            cost += sum(max(0, 6-d[x ^ j ^ k]) for j, k in b)
            if cost < [0, 0, 4, 5, 4, 3, 1, 0, 0][d[x]]:
                raise ValueError(("Cost", x, i))
            counts[d[x]] += 1
    return counts


def surplus():
    # r=4 at the first corner, r<=3 elsewhere. A distant side can receive
    # at most one reduced share, and a side at the first corner none.
    for t in product((1, 2), repeat=4):
        if t[0] != t[3]:
            continue
        required = sum(t)-min(t)-1
        prices = sorted(Fraction(4, 9*v) if i in (1, 2) and k == 0 else Fraction(1, 2*v)
                        for i, v in enumerate(t) for k in range(7))
        received = Fraction(1, 3*t[0]) + sum(prices[:required])
        if received < 1+(Fraction(1, 18) if t[0] == 1 else Fraction(1, 6)):
            raise ValueError(("Price", t, received))


if __name__ == "__main__":
    surplus()
    counts = chart(ball(), True)
    if counts != {6: 2}:
        raise ValueError(counts)
    print("Radius two", len(ball()), counts)
    for graph in list(examples()) + [g for _, g in witnesses()]:
        counts.update(chart(graph))
    print("Checked nine graphs", counts)
