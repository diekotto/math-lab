"""Count how many single missing edges can become admissible after three deletions."""

from collections import Counter, defaultdict
from itertools import combinations, product

from levels import degrees, invert
from pairs import BITS, witnesses
from third import example


def references():
    for _, g in witnesses():
        seen = set()
        for x, d in degrees(g).items():
            if d != 5:
                continue
            h = invert(g, x)
            yield h
            for y, t in degrees(h).items():
                if t == 5 and (y, x) not in seen:
                    seen.add((x, y))
                    yield invert(h, y)
    for k in (3, 5, 7, 9):
        g = example(k)
        yield g
        if k == 3:
            d = degrees(g)
            for x, y in g:
                if d[x] == d[y] == 5:
                    yield invert(invert(g, x), y)


def edge(x, y):
    return min(x, y), max(x, y)


def enabled(g):
    # Enumerate a hitting set for the completed squares of each individual addition.
    out = defaultdict(set)
    d = degrees(g)
    for x, a in d.items():
        if a > 5:
            continue
        for i in BITS:
            y = x ^ i
            e = edge(x, y)
            if (a, x) > (d[y], y) or a+d[y] > 11 or e in g:
                continue
            blocks = []
            for j in BITS:
                if j == i:
                    continue
                q = (edge(x, x ^ j), edge(y, y ^ j), edge(x ^ j, y ^ j))
                if all(f in g for f in q):
                    blocks.append(q)
            if len(blocks) <= 3:
                for choice in product(*blocks):
                    out[frozenset(choice)].add(e)
    # A minimal deletion set is the union of the choices for the additions it enables.
    small = [s for s in out if len(s) < 3]
    candidates = set(out)
    for k in (2, 3):
        for parts in combinations(small, k):
            s = frozenset().union(*parts)
            if len(s) <= 3:
                candidates.add(s)
    best = 0
    for s in candidates:
        additions = set(out.get(s, ()))
        for t in small:
            if t <= s:
                additions.update(out[t])
        best = max(best, len(additions))
    return best


if __name__ == "__main__":
    counts = Counter()
    for graph in references():
        n = enabled(graph)
        if n >= 1536-len(graph):
            raise ValueError((len(graph), n))
        counts[len(graph), n] += 1
    expected = {(1530, 1): 94, (1530, 2): 664, (1530, 3): 87,
                (1531, 1): 42, (1531, 2): 42}
    if counts != expected:
        raise ValueError(counts)
    print(sorted(counts.items()))
