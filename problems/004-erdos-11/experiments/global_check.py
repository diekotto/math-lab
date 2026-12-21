"""Global certificate for k = 25, 26. Python 3, standard library only."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, permutations, product
from math import isqrt

A = (3, 5, 6, 15, 17, 19, 20, 21, 22, 24, 25, 28, 29,
     30, 31, 32, 33, 34, 36, 44, 47, 56, 58, 60, 67)
B = (1, 3, 5, 8, 10, 12, 16, 19, 20, 24, 27, 32, 34,
     35, 38, 41, 42, 43, 44, 46, 48, 49, 51, 53, 57, 60)


def arithmetic():
    for m, order in ((9, 6), (25, 20), (49, 21)):
        assert next(d for d in range(1, m) if pow(2, d, m) == 1) == order
    for d in range(1, 65):
        n = 2**d-1
        for p in (3, 5, 7):
            while n % p == 0:
                n //= p
        p = 11
        while p**3 <= n:
            if n % p == 0:
                n //= p
                assert n % p != 0
            p += 2
        assert n == 1 or isqrt(n)**2 != n

    primes = [p for p in range(11, 4001) if all(p % i for i in range(2, isqrt(p)+1))]
    unit = q = 10**9
    for i in range(26):
        den = (p*p*q + i*(unit-q) for p in primes)
        q = unit//4000 + sum((q*unit+d-1)//d for d in den)
        assert 0 < q < unit and (i < 16 or 140*q < unit)


def layouts(k, max_cell=6):
    for cols in combinations_with_replacement(product(range(max_cell+1), repeat=2), 3):
        if sum(map(sum, cols)) == k and cols <= tuple(sorted((b, a) for a, b in cols)):
            yield tuple(a for a, b in cols) + tuple(b for a, b in cols)


def profiles(cells, line, cap, slots, max_union=7):
    r = tuple(cells[i] if i in line else 0 for i in range(6))
    excess = max(0, sum(r)-cap)
    blocks = [b for b in product(*(range(v+1) for v in r)) if 2 <= sum(b) <= excess+1
              and all(d+sum(b)-v <= max_union for d, v in zip(cells, b))]
    blanks = ((0,)*6,)*(slots-min(cap, sum(r)))

    def fill(start, left, budget):
        if budget == 0:
            yield tuple(tuple(int(j == i) for j in range(6))
                        for i, count in enumerate(left) for _ in range(count)) + blanks
            return
        for z in range(start, len(blocks)):
            b = blocks[z]
            rest = tuple(y-x for x, y in zip(b, left))
            cost = sum(b)-1
            if cost <= budget and min(rest) >= 0:
                for tail in fill(z, rest, budget-cost):
                    yield (b,) + tail

    return list(fill(0, r, excess))


def scores(h):
    v = list(h)
    for i in range(len(v)-2, -1, -1):
        v[i] += 140*v[i+1]
    return tuple(v)


def minimum(vectors):
    return tuple(map(min, zip(*vectors)))


def bound(cells):
    rows = [profiles(cells, range(3*r, 3*r+3), 10, slots) for r, slots in enumerate((15, 10))]
    cols = [profiles(cells, (i, i+3), 7, slots) for i, slots in enumerate((35, 7, 7))]
    if not all(rows+cols):
        return None
    return optimize(cells, rows, cols, sum(cells)-16)


def optimize(cells, rows, cols, top):

    @cache
    def pair(a, b, t=0):
        # The two blocks can intersect in only one cell. Erasing it removes the overlap.
        size = sum(a)+sum(b)-t
        h = [0]*(top+1)
        h[min(top, size)] += 3
        for d, u, v in zip(cells, a, b):
            h[min(top, d+size-u-v+(t if u and v else 0))] += 1
        return scores(h)

    @cache
    def change(a, b, t):
        return tuple(v-u for u, v in zip(pair(a, b), pair(a, b, t)))

    @cache
    def correction(i, x, y):
        if not x:
            return (0,)*(top+1)
        left = [j for j, a in enumerate(x) for _ in range(a[i])]
        right = [j for j, b in enumerate(y) for _ in range(b[i])]
        assert len(left) == len(right) == cells[i]

        def delta(order):
            hits = Counter(zip(left, order))
            return tuple(map(sum, zip(*(change(x[a], y[b], t) for (a, b), t in hits.items()))))

        return minimum(delta(order) for order in permutations(right))

    def cell(i, p, q):
        result = list(correction(i, tuple(a for a in p if a[i]), tuple(b for b in q if b[i])))
        for a, n in Counter(p).items():
            for b, m in Counter(q).items():
                for j, w in enumerate(pair(a, b)):
                    result[j] += n*m*w
        return tuple(result)

    def row(r):
        grid = [[[cell(3*r+i, p, q) for p in rows[r]] for q in col] for i, col in enumerate(cols)]
        for triple in product(*grid):
            # For fixed Q profiles choose ONE P profile for the whole row.
            yield minimum(tuple(map(sum, zip(*edges))) for edges in zip(*triple))

    # Both rows use the same triple of Q profiles in the same order.
    return minimum(tuple(i+j for i, j in zip(x, y)) for x, y in zip(row(0), row(1)))


def verify(a):
    k = len(a)
    assert k == len(set(a)) and min(a) > 0 and max(a)-min(a) <= 64
    for m in (20, 21):
        assert len({x % m for x in a}) == m
    powers = [2**x for x in a]
    h = [0]*(k+1)
    for n in range(11025):
        h[sum(any((n-x) % m == 0 for m in (9, 25, 49)) for x in powers)] += 1
    assert not any(h[k-16:])
    target = scores(h[:k-15])
    # In units of F_17, all terms of lower degree pay a factor at most 1/140 per step.
    assert target[0] < (113 if k == 25 else 8)*140**(k-17)
    cases = list(layouts(k))
    bounds = [v for cells in cases if (v := bound(cells)) is not None]
    assert minimum(bounds) == target
    print(k, 'layouts', len(cases), 'feasible profiles on', len(bounds), 'layouts')
    print('histogram', h[:k-15])
    print('minimum scores', target)
    return len(cases), len(bounds)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O")
    arithmetic()
    assert verify(A) == (322, 28)
    assert verify(B) == (248, 16)
