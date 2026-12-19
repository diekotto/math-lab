"""Audit projections in inactive directions and small binary supports in Q8."""

from collections import Counter
from itertools import combinations, product

from pairs import BITS, witnesses


def small_words():
    # A parity class of Q8 is indexed by Q7, with the last bit forced.
    points = [x for x in range(128) if x.bit_count() % 2 == 0]
    masks = {x: sum(1 << (x ^ (1 << i)) for i in range(7)) for x in points}
    coordinate = [sum(1 << x for x in range(128) if x >> i & 1) for i in range(7)]
    cases = 0
    types = set()
    for b in range(1, 7):
        # Move one point to 0 and the second to the lowest bits of its weight.
        for anchor in ([(0,)] if b == 1 else [(0, 3), (0, 15), (0, 63)]):
            base = masks[0] ^ (0 if b == 1 else masks[anchor[1]])
            for tail in combinations([x for x in points if x not in anchor], b-len(anchor)):
                cases += 1
                other = base
                for x in tail:
                    other ^= masks[x]
                size = b + other.bit_count()
                if size > 14:
                    continue
                here = sum(1 << x for x in anchor + tail)
                counts = [(here & mask).bit_count() + (other & mask).bit_count()
                          for mask in coordinate] + [b]
                shape = tuple(sorted(min(s, size-s) for s in counts))
                types.add((size, shape))
    if types != {(8, (1,)*8), (12, (2,)*6+(6, 6))}:
        raise ValueError(types)
    return cases, sorted(types)


def paired():
    # Vertices of a square are in order 00, 01, 10, 11.
    rows = set()
    for a, b, c, d in product(range(-3, 4), repeat=4):
        if len({v % 2 for v in (a, b, c, d)}) != 1:
            continue
        cost = a*a + b*b + c*c + d*d
        if not 0 < cost <= 14:
            continue
        total = (a+b+c+d)//2
        if total in (0, 1):
            rows.add((total, cost, min(0, a+b, c+d), min(0, a+c, b+d)))
    tests = 0
    for length in (2, 3):
        for cols in product(rows, repeat=length):
            if sum(c[0] for c in cols) != 2 or sum(c[1] for c in cols) > 14:
                continue
            tests += 1
            if all(sum(c[i] for c in cols) <= -2 for i in (2, 3)):
                raise ValueError(cols)
    return tests


def bridge(graph, i):
    degree = Counter(x for edge in graph for x in edge)
    y = [6-degree[x] for x in range(512)]
    base = {x for x in range(512) if not x & i}
    present = {x for x in base if (x, x+i) in graph}
    for x in base:
        s = 0
        for j in BITS:
            if i == j:
                continue
            z = x ^ j
            lower = tuple(sorted((x, z))) in graph
            upper = tuple(sorted((x+i, z+i))) in graph
            if (lower + upper + (x in present) + (z in present)) % 2 != 1:
                raise ValueError(("Even square", i, x, j))
            s += z in present
        if (s+y[x]+y[x+i]) % 2:
            raise ValueError(("Binary projection", x, i))
    missing = sum(y[x]+y[x+i] for x in base-present)
    if missing != 512+(1536-len(graph))-3*len(present):
        raise ValueError(("Missing", i, missing))


if __name__ == "__main__":
    print("Small supports", small_words())
    print("Paired profiles", paired())
    count = 0
    for _, graph in witnesses():
        for i in BITS:
            bridge(graph, i)
            # Reverse a parallel edge in each facet, keeping all mixed squares odd.
            j = 1 if i != 1 else 2
            bridge(graph ^ {(0, j), (i, i+j)}, i)
            count += 2
    print("Projections", count)
