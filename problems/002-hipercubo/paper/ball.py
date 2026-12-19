"""Cross-check ball.cpp with the columns ordered by Hamming weight."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product

BITS = [1 << i for i in range(7)]


@lru_cache(None)
def split(groups):
    # Within each class of indistinguishable directions, use low bits first.
    prefixes = [[0] + [g % (2*i) for i in BITS if g & i] for g in groups]
    return [(sum(parts), tuple(t for g, s in zip(groups, parts) for t in (s, g ^ s) if t))
            for parts in product(*prefixes)]


def positions(points=(), groups=(127,), union=0):
    if len(points) == 5:
        if union != 127:
            return
        v = Counter([0, *BITS, *points, *points])
        for x in points:
            if v[x] == 2 and not any(x ^ i in v for i in BITS):
                return
        yield v
        return
    for x, blocks in split(groups):
        if len(points) == 4 and union | x != 127:
            continue
        if points and (x.bit_count(), x) < (points[-1].bit_count(), points[-1]):
            continue
        yield from positions(points + (x,), blocks, union | x)


def options():
    # Keep either orientation of each diagonal. Compute q directly.
    cols = defaultdict(set)
    for a, b, c, d in product(range(-3, 4), repeat=4):
        v = a*a + b*b + c*c + d*d
        if v > 11 or (c+d) % 2:
            continue
        for f in (5, 3):
            q = a*(f-a)+b*(f-2-b)
            t = c*(f-c)+d*(f-2-d)
            if 3*(c+d)-t <= 4:
                cols[v].add((a+b, c+d, q, t))
    return cols


CHOICES = options()


@lru_cache(None)
def labels(v, incoming, outgoing):
    return tuple((a, b, q, t) for a, b, q, t in CHOICES[v]
                 if abs(6*(a+b)-q-t-v) <= incoming and abs(q+t-v) <= outgoing)


@lru_cache(1024)
def side(domains):
    if not domains:
        return {(0, 0, 0, 0): [()]}
    result = defaultdict(list)
    for (a, b, q, t), paths in side(domains[:-1]).items():
        for i, j, s, w in domains[-1]:
            if 3*(b+j)-t-w <= 4:
                result[a+i, b+j, q+s, t+w].extend(p+((i+j, s+w),) for p in paths)
    return result


def assignments(v, mass):
    sites = [[], []]
    names = [[], []]
    for x, n in v.items():
        limit = sum(n if x ^ i in v else min(n, mass[x ^ i]-n) for i in BITS)
        choices = labels(n, mass[x], limit)
        if not choices:
            return
        p = x.bit_count() % 2
        sites[p].append(choices)
        names[p].append(x)
    even = side(tuple(sites[0]))
    for (a, b, q, t), left in even.items():
        if q != t or 3*b-t != 4:
            continue
        odd = side(tuple(sites[1]))
        s = 3*(3-a)-4
        for e, o in product(left, odd.get((3-b, 3-a, s, s), ())):
            yield dict(zip(names[0]+names[1], e+o))


def possible(v, mass, marks):
    # Bound one horizontal sign sum using all other terms at its destination.
    steps = {}
    for x, n in v.items():
        for i in BITS:
            y = x ^ i
            h, q = marks.get(y, (0, 0))
            target = v[y] + q - 6*h
            cap = mass[y]-n
            steps[x, i] = max(-n, target-cap), min(n, target+cap)
        if not sum(steps[x, i][0] for i in BITS) <= marks[x][1]-n <= sum(
                steps[x, i][1] for i in BITS):
            return False
    cost = 0
    for i in BITS:
        far = [x for x in v if x & i]
        y = sum(marks[x][0] for x in far)
        cost += abs(3-y)
        left, right = (sum(steps[x, i][j] for x in far) for j in (0, 1))
        z = sum(v[x] for x in far)
        if not any((f+z-3*y-1) % 6 == 0 for f in range(left, right+1)):
            return False
    return cost <= 12


def check():
    count = balanced = 0
    for v in positions():
        count += 1
        mass = Counter()
        for x, n in v.items():
            for i in BITS:
                mass[x ^ i] += n
        for marks in assignments(v, mass):
            balanced += 1
            if possible(v, mass, marks):
                raise ValueError((v, marks))
    if (count, balanced) != (5377, 54131):
        raise ValueError((count, balanced))
    print(count, "positions,", balanced, "balanced profiles, no survivors")


if __name__ == "__main__":
    check()
