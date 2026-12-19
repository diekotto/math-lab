"""Local verification for 682-edge facets with at most twenty even squares."""

from collections import Counter
from itertools import combinations, permutations, product


def edges(n):
    return [(x, x | 1 << i) for x in range(1 << n) for i in range(n) if not x >> i & 1]


def squares(n):
    for x in range(1 << n):
        for i, j in combinations((1 << h for h in range(n) if not x >> h & 1), 2):
            yield {(x, x+i), (x, x+j), (x+i, x+i+j), (x+j, x+i+j)}


def odd(s, n):
    return {(x, y) for x, y in edges(n)
            if ((s >> x) ^ (s >> y) ^ (x % (x ^ y)).bit_count()) & 1 == 0}


def patterns():
    maps = []
    for p in permutations(range(4)):
        perm = [sum((x >> i & 1) << p[i] for i in range(4)) for x in range(16)]
        maps.extend([[v ^ a for v in perm] for a in range(16)])
    covered = set()
    qs = list(squares(4))
    for f in combinations(edges(4), 4):
        if sum(len(q.intersection(f)) % 2 for q in qs) + 16 > 20:
            continue
        for r in range(3):
            for removed in combinations(f, r):
                pattern = frozenset((e, e in removed) for e in f)
                if pattern in covered:
                    continue
                for m in maps:
                    covered.add(frozenset((tuple(sorted((m[x], m[y]))), v)
                                          for (x, y), v in pattern))
                yield set(f)-set(removed), set(removed)
    if len(covered) != 5720:
        raise ValueError(len(covered))


def adjacent(x, y):
    return (x ^ y).bit_count() == 1


def candidates(p, r):
    # Ambient degrees at the endpoints of additions.
    w = sorted(set().union(*p))
    loss = len(p) - len(r)
    cap = {e: sum(e in q and not q.isdisjoint(r) for q in squares(4)) for e in p}
    t = Counter(x for e in p for x in e)
    pairs = sum(k*(k-1)//2 for k in t.values())
    for values in product(range(4-loss//2, 6), repeat=len(w)):
        d = dict(zip(w, values))
        if any(sum((5-d[x])*(6-d[x])//2 for x in w if x.bit_count() % 2 == i)
               > 1+3*loss//2 for i in (0, 1)):
            continue
        slack = [7+cap[x, y]-d[x]-d[y] for x, y in p]
        if min(slack) < 0 or sum(slack) < pairs:
            continue
        yield d


def compatible(p, r, h, d, n):
    outside = {x: a-sum(x in e for e in h) for x, a in d.items()}
    if min(outside.values()) < 0 or any(outside[x]+outside[y] > 8-n for x, y in p):
        return False

    loss = len(p) - len(r)
    for k in range(2, len(d)+1):
        for s in combinations(d, k):
            twice = sum(2 if (x, y) in h else -2 for x, y in combinations(s, 2)
                        if adjacent(x, y))
            if sum(8-2*d[x] for x in s) + twice > loss:
                return False
    for x in d:
        if 8-2*d[x] != loss:
            continue
        t = sum(x in e for e in p)
        low = any(d[y] == 3 and adjacent(x, y) and tuple(sorted((x, y))) not in h for y in d)
        if t >= 3 or (t == 2 and low):
            return False
    return True


def verify():
    counts = Counter()
    for p, r in patterns():
        counts["patterns"] += 1
        ds = list(candidates(p, r))
        if not ds:
            continue
        # The representative need not use the first n bits. Compress it.
        bits = [1 << i for i in range(4) if len({x >> i & 1 for e in p | r for x in e}) > 1]
        n = len(bits)

        def pack(x):
            return sum(1 << i for i, b in enumerate(bits) if x & b)

        p, r = ({(pack(x), pack(y)) for x, y in a} for a in (p, r))
        ds = [{pack(x): v for x, v in d.items()} for d in ds]
        qs = list(squares(n))
        for s in range(0, 1 << (1 << n), 2):
            h = odd(s, n)
            if p & h or not r <= h or any(q <= (h-r) | p for q in qs):
                continue
            for d in ds:
                if not compatible(p, r, h, d, n):
                    continue
                common = set.intersection(*(set(e) for e in p | r))
                if common and len(p) == 2 and d[next(iter(common))] == 4 and sorted(d.values()) == [4, 4, 5]:
                    counts["star"] += 1
                elif (p == {(0, 2), (4, 5)} and r == {(0, 1), (4, 6)}
                      and d == {0: 5, 2: 4, 4: 5, 5: 4}):
                    counts["cube"] += 1
                else:
                    raise ValueError((p, r, h, d))
    if counts != {"patterns": 28, "star": 128, "cube": 1}:
        raise ValueError(counts)
    print(counts)


def example():
    s = 0x020727d18c2ccc028f3df7a8df408c168e0cc7d3fd70dc42cfd870c2793d35c2
    h = odd(s, 8)
    g = h ^ {(0, 1), (4, 6), (0, 2), (4, 5)}
    if len(h) != 682 or len(g) != 682 or any(len(q & h) % 2 != 1 for q in squares(8)):
        raise ValueError("Reference")
    if Counter(Counter(x for e in g for x in e).values()) != {5: 172, 6: 84}:
        raise ValueError("Degrees")
    sizes = Counter(len(q & g) for q in squares(8))
    opposite = sum(len(q & g) == 2 and len(set().union(*(q & g))) == 4 for q in squares(8))
    if sizes != {3: 1481, 1: 291, 2: 20} or opposite != 2:
        raise ValueError((sizes, opposite))
    print("Example", sizes, "opposite", opposite)


if __name__ == "__main__":
    verify()
    example()
