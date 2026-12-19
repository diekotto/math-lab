"""Short-vector check for optimal odd extensions of a fixed separated facet."""

from collections import Counter
from itertools import combinations, product

from levels import degrees, invert
from pairs import BITS, witnesses

# Bit x switches vertex x in the canonical signing of Q9.
SPINS = {
    3: 0x7d8f8c02c8c2fddf05d33c2f1fa87778f3c2823420206336c8402056df480ec83288dbdffccb970dd30f3dbd7026fd3325f3f860d9dff177c8dfaf3dcf378620,
    5: 0xfa7803c728374371138e3f280fdf62fc05132cd353d3d304788ca832c8368220d33d9d8fdd533087bd2302b7020273358770ec73300707fdd0063cda067f7fe8,
    7: 0x2c20352337233cbd0797020288da732cda48dbdf0f3122fc8f888c3e1ff872e8c272bfc83503dddf03ac28bcd3ccf0420c8ad20c52873397623c02d7c0d7db40,
    9: 0x3d88dd0f37717cc3001779c3fd7830778c07bd9bd8cef82c65d32cf2733753e03406df028307079507d340d7158e2c02223fd28cf052dbcc0f0d42dfc3772270,
}


def example(distance):
    s = SPINS[distance]
    return {(x, x+i) for i in BITS for x in range(512) if not x & i
            and ((s >> x) ^ (s >> (x+i)) ^ (x & (i-1)).bit_count()) & 1 == 0}


def check(g):
    if len(g) != 1530:
        raise ValueError(len(g))
    for i, j in combinations(BITS, 2):
        for v in range(512):
            if not v & (i | j):
                q = ((v, v+i), (v, v+j), (v+i, v+i+j), (v+j, v+i+j))
                if sum(edge in g for edge in q) not in (1, 3):
                    raise ValueError(q)


def multiply(adj, u):
    v = Counter()
    for x, value in u.items():
        for y, sign in adj[x].items():
            v[y] += sign * value
    return {x: a for x, a in v.items() if a}


def lifts(adj, anchor):
    # The anchor must be in the modular support, hence next to a column centre.
    for x in adj[anchor]:
        col = {v: s * adj[x][anchor] for v, s in adj[x].items()}
        for z in range(512):
            if (z ^ anchor).bit_count() % 2 == 0 and z not in col:
                for a in (-3, 3):
                    yield col | {z: a}
        for i, j in combinations(BITS, 2):
            y = x ^ i ^ j
            if y < x and y in adj[anchor]:
                continue
            for r, s in product((-1, 1), repeat=2):
                vec = multiply(adj, {x: r, y: s})
                if vec.get(anchor, 0) % 3 != 1:
                    continue
                base = {v: (a+1) % 3 - 1 for v, a in vec.items()}
                for z, a in base.items():
                    if z != anchor:
                        yield base | {z: -2*a}


def extensions(face, anchor):
    # Gauge to positive bridges. The opposite signing is then the negative of A.
    d = degrees(face)
    adj = [{v ^ 256: 1} for v in range(512)]
    for v in range(256):
        for i in BITS[:-1]:
            z = v ^ i
            adj[v][z] = 1 if tuple(sorted((v, z))) in face else -1
            adj[v+256][z+256] = -adj[v][z]
    found = set()
    trials = 0
    for u in lifts(adj, anchor):
        trials += 1
        v = multiply(adj, u)
        if any(a % 3 for a in v.values()):
            raise ValueError("Invalid lift")
        y = u | {x: -a//3 for x, a in v.items()}
        if any(abs(a) > 3 or (x < 256 and 6-d[x]-a not in (0, 1))
               for x, a in y.items()):
            continue
        if any(y.get(x) != 1 for x in d if d[x] == 4):
            continue
        p = frozenset(x for x in d if 6-d[x]-y.get(x, 0))
        if p in found:
            continue
        if any(y.get(x+256, 0) * (1 if x in p else -1) > 1 for x in d):
            continue
        g = face | {(x, x+256) for x in p}
        for x in range(256):
            for i in BITS[:-1]:
                if not x & i and (((x, x+i) in face) ^ ((x in p) == (x+i in p))):
                    g.add((x+256, x+i+256))
        check(g)
        found.add(p)
    return found, trials


def arithmetic():
    profile = []
    for a, b, c in product(range(3), range(4), range(7)):
        if 6*a+3*b+c == 6:
            profile.append(6+3*a+3*b+2*c)
    if sorted(profile) != [9, 12, 15, 18]:
        raise ValueError(profile)
    for t, r in zip(range(8, 19, 2), (1, 2, 3, 4, 5, 6), strict=True):
        e = 3*t//2-3
        bound = 15*t//2-39-t*t//4
        if not (2**(2*(e+2*r+2)) > t**t and bound > 2*r):
            raise ValueError((t, r))
        for k in range(5, t//2):
            s = t-2-2*k
            cap = (0, 1, 3, 6)[s//2]
            for j in range(1, cap-s//2+1):
                if j < k-4 or bound > (k*k-14)*j:
                    continue
                if (t, k) != (18, 5):
                    raise ValueError((t, k))
                if bound+4+2*(3+j) <= 11*j and j != 3:
                    raise ValueError(j)
    for d, e in product(range(2, 9), repeat=2):
        a, b = d-1 if d > 2 else 0, e-1 if e > 2 else 0
        if a+b > (d-1)*(e-1) or d*a < 6*(d-2):
            raise ValueError((d, e))


def low_vertices():
    for cycles, g in witnesses():
        count = Counter()
        for x, d in degrees(g).items():
            if d != 5:
                continue
            h = invert(g, x)
            for y, d2 in degrees(h).items():
                if d2 != 5:
                    continue
                k = invert(h, y)
                if len(k) != 1530:
                    raise ValueError("Double switch")
                count[tuple(sorted((x, y)))] += 1
        leaves = [v for v, d in degrees(g).items() if d == 5]
        pairs = sum((x ^ y).bit_count() == 1 for x, y in combinations(leaves, 2))
        if len(count) != 133+pairs or sum(count.values()) != 224:
            raise ValueError(count)
        print(cycles, len(count), "distinct pairs of switches")


if __name__ == "__main__":
    arithmetic()
    low_vertices()
    for dist in SPINS:
        G = example(dist)
        check(G)
        D = degrees(G)
        a, b = [v for v in D if D[v] == 9]
        if (a ^ b).bit_count() != dist or Counter(D.values()) != {5: 18, 6: 492, 9: 2}:
            raise ValueError(dist)
        if Counter(x ^ y for x, y in G) != {i: 170 for i in BITS}:
            raise ValueError("Direction counts")
        facets = [sum((x & i) == j and (y & i) == j for x, y in G)
                  for i in BITS for j in (0, i)]
        if facets.count(682) != 9-dist:
            raise ValueError(facets)
        if dist == 9:
            print(dist, "antipodal example")
            continue
        face = {(x, y) for x, y in G if y < 256}
        if len(face) != 682 or min(a, b) < 256:
            raise ValueError("Wrong facet")
        bridges = frozenset(x for x, y in G if (x ^ y) == 256)
        expected = {bridges}
        for x, y in G:
            if D[x] == D[y] == 5:
                other = invert(invert(G, x), y)
                check(other)
                if Counter(degrees(other).values()) != {5: 22, 6: 482, 7: 6, 8: 2}:
                    raise ValueError(Counter(degrees(other).values()))
                expected.add(bridges ^ {x-256, y-256})
        for v in (a-256, b-256):
            result, n = extensions(face, v)
            if result != expected or len(result) != (4 if dist == 3 else 1):
                raise ValueError((dist, result ^ expected))
            print(dist, v, n, "lifts", len(result), "extensions")
