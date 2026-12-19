"""Orbital checks for involutions with a fixed point and for a seven-cycle."""

from collections import Counter


def check(perm):
    vertices = range(512)
    directions = [1 << i for i in range(9)]
    edges = {(x, x+i) for x in vertices for i in directions if not x & i}

    def move(x):
        return sum(1 << perm[i] for i in range(9) if x >> i & 1)

    size = Counter()
    fixed = set()
    while edges:
        edge = next(iter(edges))
        orbit = set()
        while edge not in orbit:
            orbit.add(edge)
            edge = tuple(sorted(map(move, edge)))
        edges.difference_update(orbit)
        size[len(orbit)] += 1
        if len(orbit) == 1:
            fixed.add(edge)
    points = {x for x in vertices if move(x) == x}
    return points, fixed, size


if __name__ == "__main__":
    for q in range(1, 5):
        perm = [i ^ 1 if i < 2*q else i for i in range(9)]
        points, fixed, counts = check(perm)
        if len(points) != 2**(9-q) or len(fixed) != (9-2*q)*2**(8-q):
            raise ValueError((q, counts))
        for i in range(q):
            mask = 3 << (2*i)
            seen = {v & ~mask for v in points}
            if len(seen) != 2**(8-q):
                raise ValueError((q, i))
        print("Swaps", q, len(points), counts)
    points, fixed, counts = check([1, 2, 3, 4, 5, 6, 0, 7, 8])
    if counts != {1: 8, 7: 328} or len(points) != 8:
        raise ValueError(counts)
    layers = [{(a | b) ^ (1 << i) for b in (0, 128, 256, 384) for i in range(7)}
              for a in (0, 127)]
    if not all(len(s) == 28 and s.isdisjoint(points) for s in layers) or layers[0] & layers[1]:
        raise ValueError(layers)
    for m in (1533, 1534):
        possible = [(a, b) for a in range(4) for b in range(4) if (m-a-b) % 7 == 0]
        if any(a+b != m-1533 for a, b in possible):
            raise ValueError((m, possible))
        print("Seven-cycle", m, possible)
    for b in (1, 2):
        zeros = 2-b
        fixed_norm = 36*zeros + (8-zeros)
        rest = 6 - (6*zeros - (8-zeros))
        norm = fixed_norm + 2*14*b - rest
        if norm != (64 if b == 1 else 50) or 72-3*((norm-18)//2) >= b*19:
            raise ValueError((b, norm))
