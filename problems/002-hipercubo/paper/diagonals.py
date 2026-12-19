"""Checks for two vertical directions and seven horizontal directions."""

from collections import Counter
from itertools import combinations, product

from pairs import BITS


def small_components():
    # Allow every pair of columns at distance two to have common neighbours.
    # A connected set of up to three distinct columns is a point, edge or path.
    cases = 0
    for positions in ((0,), (0, 0), (0, 1), (0, 0, 1), (0, 1, 1), (0, 1, 2)):
        size = len(positions)
        for w in product((-1, 0, 1), repeat=size):
            for r in product((0, 2), repeat=size):
                cases += 1
                load = [3*x-1+y for x, y in zip(w, r)]
                mass = Counter()
                for x, v in zip(positions, w):
                    mass[x] += v
                for x in mass:
                    required = abs(sum(v for p, v in zip(positions, load) if p == x))
                    if required > sum(abs(p-x) == 1 for p in positions):
                        break
                else:
                    if size == 1 or (size == 2 and sum(w) != 0) or abs(sum(w)) == 3:
                        raise ValueError((positions, w, r))
                    if sum(w) == 1:
                        if sorted(t for t in mass.values() if t) != [1]:
                            raise ValueError((positions, w, r))
                        if sum(r) and not sum((-1)**p*v for p, v in zip(positions, r)):
                            raise ValueError((positions, w, r))
    return cases


def projections():
    balls = [{x, *(x ^ (1 << i) for i in range(7))} for x in range(128)]
    for s in balls:
        if sum(x.bit_count() % 2 for x in s) % 2 == 0:
            raise ValueError(s)
    types = Counter()
    for x, y in combinations(range(128), 2):
        s = balls[x] ^ balls[y]
        if len(s) != 12:
            continue
        varying = x ^ y
        types[varying.bit_count()] += 1
        radius = Counter(((v ^ x) & ~varying).bit_count() for v in s)
        if varying.bit_count() == 1:
            if radius != {1: 12}:
                raise ValueError(s)
        elif radius != {0: 2, 1: 10} or any((v ^ x).bit_count() % 2 == 0
                                            for v in s - {x, y}):
            raise ValueError(s)
    return sorted(types.items())


def columns():
    # Horizontal signs alternate between neighbouring rows. The vertical
    # square varies by column, switching one vertex of its canonical signing.
    def sign(x, i):
        a = (-1)**((x & (i-1)).bit_count())
        if i >= 4:
            return a
        t = ((x >> 2) * 13 + (x >> 5)) % 4
        return -a if t in (x % 4, (x ^ i) % 4) else a

    p = Counter()
    for i, j in combinations(BITS, 2):
        for x in range(512):
            if x & (i | j):
                continue
            a, b = sign(x, i), sign(x ^ j, i)
            c, d = sign(x, j), sign(x ^ i, j)
            if a*b*c*d == 1:
                if not i < 4 <= j or a == b or c == d:
                    raise ValueError((x, i, j))
                p[i, j] += 1
    y = [(3-sum(sign(x, i) for i in BITS))//2 for x in range(512)]
    project = []
    for x in range(0, 512, 4):
        col = range(x, x+4)
        weight = [3+sign(v, 1)+sign(v, 2) for v in col]
        demand = sum(k*y[v] for k, v in zip(weight, col))
        incoming = sum(sign(v, i)*y[v ^ i] for v in col for i in BITS[2:])
        if demand != -incoming:
            raise ValueError((x, demand, incoming))
        project.append(((y[x]+y[x+3]) % 2, (y[x+1]+y[x+2]) % 2))
    for x in range(128):
        for j in (0, 1):
            if (project[x][j] + sum(project[x ^ (1 << i)][j] for i in range(7))) % 2:
                raise ValueError((x, j))
    for i in BITS[2:]:
        half = [x for x in range(512) if x & i]
        count = sum(sign(x, i) == 1 for x in half)
        flow = sum(sign(x, i)*y[x] for x in half)
        if flow != 3*count-512+sum((3-y[x])*y[x] for x in half):
            raise ValueError((i, count, flow))
    for parity in (0, 1):
        bases = [4*x for x in range(128) if x.bit_count() % 2 == parity]
        low = 0
        q = [0]*4
        local = [-48]*4
        for x in bases:
            low += sum(sign(x+z, i) for z in range(4) for i in (1, 2)) == -4
            for z in range(4):
                t = x+z
                f = 3-sign(t, 1)-sign(t, 2)
                q[z] += (f-y[t])*y[t]//2
                local[z] += (f*f-1)//8
        if q != local or q[0]+q[3] != 3*low-32 or q[1]+q[2] != 3*low-32:
            raise ValueError((parity, q, low))
    if not p:
        raise ValueError("The test case has no even squares")
    return sum(p.values())


if __name__ == "__main__":
    print(small_components(), "local profiles")
    print(projections(), "pairs of balls")
    print(columns(), "even squares in the example")
