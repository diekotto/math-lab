"""Check the signed square count, including an example with 320 even squares."""

from collections import Counter
from itertools import combinations

from pairs import BITS, witnesses

SPIN = int(
    "2cf8bf318f3dd6a7072c2cf89145fd73ba91d3072cf840ced307d307072c2cf8"
    "8f3d2cf819547562d307d307cd7f2cf82cf8d30770c2d3072cf8456ed3072cf8", 16)


def examples():
    odd, change = set(), set()
    for x in range(512):
        for i in BITS:
            if x & i:
                continue
            y = x + i
            if ((x % i).bit_count() ^ (SPIN >> x) ^ (SPIN >> y)) & 1 == 0:
                odd.add((x, y))
            if (i < 16 and ((x >> 4) ^ 2).bit_count() <= 1
                    and ((0x5C3A >> (x % 16)) ^ (0x5C3A >> (y % 16))) & 1):
                change.add((x, y))
    if len(odd) != 1528 or len(change) != 96 or len(odd & change) != 48:
        raise ValueError("Unexpected switch")
    return odd, odd ^ change


def check(graph):
    c = [0] * 512
    even = Counter()
    for i, j in combinations(BITS, 2):
        for x in range(512):
            if x & (i | j):
                continue
            square = [x, x+i, x+i+j, x+j]
            z = [tuple(sorted((v, square[k-1]))) in graph for k, v in enumerate(square)]
            if all(z):
                raise ValueError(("Complete square", square))
            if sum(z) % 2:
                continue
            empty = not any(z)
            opposite = z[0] == z[2] and not empty
            even["Z" if empty else "O" if opposite else "P"] += 1
            for k, v in enumerate(square):
                middle = z[k] != z[(k+1) % 4]
                c[v] += 1 if empty or (not opposite and middle) else -1
    d = Counter(x for edge in graph for x in edge)
    y = [6-d[x] for x in range(512)]
    for x in range(512):
        total = sum(y[x ^ i] * (1 if tuple(sorted((x, x ^ i))) in graph else -1)
                    for i in BITS)
        if c[x] != -3*y[x]-total:
            raise ValueError(("Contribution", x))
    for p in (0, 1):
        a = sum(y[x]**2 for x in range(512) if x.bit_count() % 2 != p)
        if sum(c[x] for x in range(512) if x.bit_count() % 2 == p) != 2*a-6*(1536-len(graph)):
            raise ValueError(("Parity", p))
    return even, sum(map(abs, c))


def neighbours():
    tests = 0
    for n in range(1, 6):
        part = [x for x in range(1 << n) if x.bit_count() % 2 == 0]
        masks = [sum(1 << j for j, x in enumerate(part) if (x ^ y).bit_count() == 1)
                 for y in range(1 << n) if y.bit_count() % 2]
        for s in range(1 << len(part)):
            t = s.bit_count()
            if sum((m & s).bit_count() == 1 for m in masks) < t*(n-t):
                raise ValueError(("Unique neighbours", n, s))
            tests += 1
    return tests


if __name__ == "__main__":
    print("Subsets", neighbours())
    odd, mixed = examples()
    if check(odd) != ({}, 0) or check(mixed) != ({"P": 320}, 0):
        raise ValueError("Unexpected example")
    print("Balanced", len(mixed), check(mixed))
    seen = set()
    for _, graph in witnesses():
        for step in (1, 2, 5, 23, 79):
            even, mass = check(set(sorted(graph)[::step]))
            seen.update(even)
            if step == 1 and (even or mass):
                raise ValueError("Unexpected odd witness")
    if seen != {"Z", "O", "P"}:
        raise ValueError(seen)
    print("Checked all three types in 30 samples")
