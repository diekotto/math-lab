"""Integer wedge test for three directions meeting only odd squares in Q9."""

from itertools import combinations, combinations_with_replacement, product

CUBE = range(8)
STAR = (0, 1, 2, 4)
PARITY = [v.bit_count() % 2 for v in CUBE]
SPINS = [(1,) + s for s in product((-1, 1), repeat=7)]


def linear(x):
    return [3*x[v] + sum((-1)**((v % i).bit_count()) * x[v ^ i] for i in (1, 2, 4))
            for v in CUBE]


def wedge(a, b, pairs):
    # Linear packing preserves every zero sum. The entries in a test sum have
    # absolute value at most 36, so no nonzero sum can pack to zero either.
    return sum((a[i]*b[j] - b[i]*a[j]) << (7*k) for k, (i, j) in enumerate(pairs))


def values(support, side, pairs):
    for w in product((-1, 1), repeat=len(support)):
        for s in SPINS:
            y = [0]*8
            for i, t in zip(support, w):
                y[i] = t*s[i]
            if side:
                a = [(-1)**PARITY[i]*y[i] for i in CUBE]
                b = linear([(-1)**PARITY[i]*s[i] for i in CUBE])
            else:
                a, b = linear(y), s
            yield w, wedge(a, b, pairs)


def check(end):
    pairs = list(combinations([i for i in CUBE if i != end], 2))
    centre = set(values(STAR, 0, pairs))
    targets = {-v for _, v in centre}
    for side, support in [(0, CUBE), (1, CUBE), (1, [i for i in CUBE if i != end])]:
        if any(v in targets for _, v in values(support, side, pairs)):
            raise ValueError(("Extra column", end, side, support))

    # Relax the spins of both corrections independently, even within a column.
    options = {None: {0}}
    for side, i in product((0, 1), CUBE):
        for (t,), v in values([i], side, pairs):
            options.setdefault((side, i, t), set()).add(2*v)

    def even(c):
        return 2*c[2] if c and c[0] == PARITY[c[1]] else 0

    by_sign = {c: {-v for w, v in centre if w[0] == c} for c in (-1, 1)}
    survived = set()
    for a, b in combinations_with_replacement(options, 2):
        c = 3-even(a)-even(b)
        if end == 0 and abs(c) != 1:
            continue
        needed = targets if end == 7 else by_sign[c]
        if any(u+v in needed for u in options[a] for v in options[b]):
            survived.add(frozenset((a, b)))
    return survived


if __name__ == "__main__":
    pairs = list(combinations(range(1, 7), 2))
    if any(v == 0 for _, v in values(STAR, 0, pairs)):
        raise ValueError("Both endpoints")
    plus = (0, 0, 1)
    expected = {frozenset((plus, a)) for a in
                [None, plus, *((0, i, t) for i in STAR[1:] for t in (-1, 1)),
                 (1, 0, 1), (1, 0, -1)]}
    expected.add(frozenset(((0, 7, 1), (1, 7, 1))))
    for end in (0, 7):
        result = check(end)
        if result != (expected if end == 0 else set()):
            raise ValueError((end, result ^ (expected if end == 0 else set())))
        print("Endpoint", end, "correction pairs", len(result))
