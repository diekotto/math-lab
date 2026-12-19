"""Cross-check the layer identities for all square locations in twelve odd graphs."""

from collections import Counter
from itertools import combinations, product

from levels import degrees, invert
from pairs import BITS, witnesses


def check_layers(graph):
    d = degrees(graph)
    norm = 6*(1536-len(graph))
    v = [6-d[x] for x in range(512)]
    m = {x: {i: 1 if tuple(sorted((x, x ^ i))) in graph else -1 for i in BITS}
         for x in range(512)}
    counts = Counter()
    for a, b in combinations(BITS, 2):
        outside = [i for i in BITS if i not in (a, b)]
        for base in range(512):
            if base & (a | b):
                continue
            central = [base, base+a, base+b, base+a+b]
            c = sum(v[x]**2 for x in central)
            r = sum(v[x ^ i]**2 for x in central for i in outside)
            w = norm-c-r
            size = extra = first = 0
            for x in central:
                def layer(i):
                    return m[x][i]*v[x ^ i]

                h = m[x][a]*v[x ^ a] + m[x][b]*v[x ^ b]
                if sum(map(layer, outside)) != -3*v[x]-h:
                    raise ValueError(("central", x))
                first += abs(v[x]-2*h)
                for i in outside:
                    z = layer(i)
                    y = sum(m[x][j]*m[x ^ j][i]*v[x ^ i ^ j] for j in (a, b))
                    size += (3*z-y+v[x])**2
                    extra += (z-y)**2
            if (size != 2*r+3*extra-7*c or size > 7*w or extra < first
                    or (extra-3*r) % 4):
                raise ValueError(("energy", central, c, r, w))
            profile = sorted(d[x] for x in central)
            if len(graph) == 1532 and profile[-1] <= 7:
                if w < 12 or (w == 12 and profile.count(6) != 2):
                    raise ValueError(("optimum", central, profile, w))
            if len(graph) == 1531 and profile[0] >= 5 and profile[-1] <= 6 and w < 12:
                raise ValueError(("second level", central, profile, w))
            counts[w] += 1
    if counts.total() != 4608:
        raise ValueError(counts)
    return counts.total()


def lattice():
    for a in (1, -1):
        for z in product(range(-2, 3), repeat=4):
            size = sum(map(abs, z))
            if size not in (1, 2):
                continue
            e = [a, -a, -a, -a]
            out = [3*z[i]-e[i]*z[(i+1) % 4]-e[i-1]*z[i-1] for i in range(4)]
            if sum(map(abs, out)) < 4+size:
                raise ValueError((z, out))


if __name__ == "__main__":
    lattice()
    for cycles, h in witnesses():
        low = next(x for x, d in sorted(degrees(h).items()) if d == 5)
        print(cycles, check_layers(h), check_layers(invert(h, low)))
