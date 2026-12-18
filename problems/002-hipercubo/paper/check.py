"""Independent check of the edge lists and the hexadecimal example in nine-cube.tex."""

import re
from collections import Counter
from itertools import combinations
from pathlib import Path


PAPER = Path(__file__).parent
DATA = PAPER.parent / "experiments" / "bil812"


def example():
    halves = re.findall(r"^([0-9a-f]{64})", (PAPER / "nine-cube.tex").read_text(), re.M)
    if len(halves) != 2:
        raise ValueError("Expected two lines for the 512-bit example")
    spin = int("".join(halves), 16)
    for x in range(512):
        for i in range(9):
            y = x ^ (1 << i)
            if x < y and ((spin >> x) + (spin >> y) + (x % (1 << i)).bit_count()) % 2 == 0:
                yield x, y


def check(edges, profile, cycles):
    neighbours = [set() for _ in range(512)]
    directions = Counter()
    for x, y in edges:
        if not (0 <= x < y < 512 and (x ^ y).bit_count() == 1 and y not in neighbours[x]):
            raise ValueError((x, y))
        neighbours[x].add(y)
        neighbours[y].add(x)
        directions[x ^ y] += 1
    if sum(directions.values()) != 1532 or sorted(directions.values()) != profile:
        raise ValueError(directions)

    for x in range(512):
        for a, b in combinations((1 << i for i in range(9) if not x >> i & 1), 2):
            z = x + a + b
            count = sum((x in neighbours[v]) + (z in neighbours[v]) for v in (x+a, x+b))
            if count not in (1, 3):
                raise ValueError((x, z, count))

    # From the least vertex of a cycle, its two neighbours determine two
    # length-two paths ending at the opposite vertex. Count them by intersection.
    total = 0
    for x in range(512):
        for a, b in combinations((y for y in neighbours[x] if y > x), 2):
            for c in neighbours[a]:
                if c <= x:
                    continue
                for d in neighbours[b]:
                    if d > x:
                        total += sum(z > x for z in neighbours[c] & neighbours[d])
    if total != cycles:
        raise ValueError((total, cycles))
    print(sorted(directions.values()), total, "six-cycles")


if __name__ == "__main__":
    first = [168] + [170]*7 + [174]
    second = [168] + [170]*6 + [172]*2
    for name, profile, cycles in (("edges_q9_1532.txt", first, 7736),
                                  ("q9b_spin_6.txt", second, 7708)):
        check((map(int, row.split()) for row in (DATA / name).read_text().splitlines()),
              profile, cycles)
    check(example(), second, 7726)
