"""Checks for the distance bound and the counting argument on the correction."""

from collections import Counter
from itertools import combinations
from math import comb

from levels import degrees, invert
from pairs import BITS, witnesses


def check_leaves():
    total = 0
    for _, graph in witnesses():
        for z, k in degrees(graph).items():
            if k != 5:
                continue
            g = invert(graph, z)
            d = degrees(g)
            neighbours = Counter()
            for a, b in g:
                if d[a] == d[b] == 5:
                    raise ValueError((a, b))
                if d[a] == 5:
                    neighbours[b] += 1
                if d[b] == 5:
                    neighbours[a] += 1
            if any(d[v] == 6 and n > 1 for v, n in neighbours.items()):
                raise ValueError(z)
            total += 1
    print(total, "graphs with 1531 edges")


def geometry():
    # A vertex of J is an ambient edge. Record the square of each possible link.
    sq = {(x, x+i): {} for x in range(512) for i in BITS if not i & x}
    for i, j in combinations(BITS, 2):
        for x in range(512):
            if x & (i | j):
                continue
            q = ((x, x+i), (x, x+j), (x+i, x+i+j), (x+j, x+i+j))
            for e in q:
                for f in q:
                    if e != f:
                        sq[e][f] = q
    a = (0, 1)
    for b in sq:
        if b == a:
            continue
        common = [e for e in sq[a].keys() & sq[b].keys() if sq[a][e] != sq[b][e]]
        for k in (1, 3):
            if k == 1 and b not in sq[a]:
                continue
            for edges in combinations(common, k):
                if max(Counter(v for f in (a, b, *edges) for v in f).values()) > 2:
                    continue
                if k == 1:
                    if sq[a][b] not in (sq[a][edges[0]], sq[b][edges[0]]):
                        raise ValueError(("triangle", b, edges))
                elif all(len({sq[f][e] for e in edges}) == k for f in (a, b)):
                    raise ValueError(("codegree", b, edges))
    print(len(sq)-1, "second edges checked with a fixed first edge")


def small_table():
    cap = {}
    for n in range(4, 11):
        for e in range(n*n//4+1):
            d, r = divmod(2*e, n)
            pairs = (n-r)*comb(d, 2)+r*comb(d+1, 2)
            if pairs <= 2*(comb(n, 2)-e):
                cap[n] = e
    if tuple(cap.values()) != (4, 5, 8, 10, 13, 15, 18):
        raise ValueError(cap)
    cap[8] = 12  # The degree sequence 4,4,3,3,3,3,3,3 is excluded in the proof.
    for f in (8, 9, 10):
        target = 4*f-19
        if cap[f] >= target:
            raise ValueError(f)
        for p in (3, 4):
            n = f-p
            for u in range(n+1):
                best = cap[n]
                if u == n:
                    best = min(best, n//2)
                if u == n-1:
                    best = min(best, u)
                if comb(p, 2)+u+best >= target:
                    raise ValueError((p, n, u))
            for q in range(3, p+1):
                rest = n-q
                free = comb(p, 2)+comb(q, 2)+min(4, comb(rest, 2))
                one = free+q+rest
                two = free+2+2*rest
                far = free+2*rest
                print(f, p, q, one, two, far, target)
                if far >= target or (one >= target and rest and (rest > 1 or one != target)):
                    raise ValueError("Distance one or at least three")
                if two >= target and rest and two != target:
                    raise ValueError("Distance two")


if __name__ == "__main__":
    check_leaves()
    geometry()
    small_table()
