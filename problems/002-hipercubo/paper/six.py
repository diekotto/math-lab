"""Projection and interval checks for six horizontally odd directions."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product

from ball import split
from six_local import PROFILE

BITS = (1, 2, 4, 8, 16, 32)
POINTS = range(64)
NEIGHBOURS = [{x ^ i for i in BITS} for x in POINTS]


def check_kernel():
    # The first half of a vector of even parity determines the other half.
    generators = [sum(1 << y for y in NEIGHBOURS[x ^ 32])
                  for x in range(32) if x.bit_count() % 2 == 0]
    words = [0]
    for g in generators:
        words += [x ^ g for x in words]
    even = [x for x in POINTS if x.bit_count() % 2 == 0]
    stars = [sum(1 << y for y in NEIGHBOURS[x]) for x in POINTS if x not in even]
    eight = {a ^ b for a, b in combinations(stars, 2) if (a ^ b).bit_count() == 8}
    for a, b, c, d, e, f in permutations(BITS):
        if not (a < b and c < d and e < f and a < c < e):
            continue
        block = {i ^ j ^ k for i, j, k in product((0, a+b), (0, c+d), (0, e+f))}
        for x in even:
            eight.add(sum(1 << (x ^ y) for y in block))
    small = {x for x in words if 0 < x.bit_count() <= 12}
    counts = Counter(x.bit_count() for x in small)
    if (counts != {6: 32, 8: 300, 10: 1952, 12: 6976}
            or set(stars) != {x for x in small if x.bit_count() == 6}
            or eight != {x for x in small if x.bit_count() == 8}
            or any((x % (1 << 32)).bit_count() % 2 == 0
                   for x in small if x.bit_count() in (6, 10))):
        raise ValueError(counts)
    return counts


def six_pairs(xs=(0,), groups=(63,), union=0):
    if len(xs) == 6:
        if union == 63:
            yield Counter(xs + xs)
        return
    for x, blocks in split(groups):
        if len(xs) == 5 and union | x != 63:
            continue
        if (x.bit_count(), x) >= (xs[-1].bit_count(), xs[-1]):
            yield from six_pairs(xs + (x,), blocks, union | x)


def norms():
    yield from six_pairs()
    for points in (NEIGHBOURS[1] ^ NEIGHBOURS[2],
                   {x for x in POINTS if all((x >> j & 3) in (0, 3) for j in (0, 2, 4))}):
        for x, y in combinations_with_replacement(POINTS, 2):
            yield Counter([*points, x, x, y, y])
    for z in (1, 7, 31):
        yield Counter(NEIGHBOURS[0] | NEIGHBOURS[z])


def cuts(v, limits, h=None):
    rows = []
    for i in BITS:
        far = [x for x in v if x & i]
        nf = sum(v[x] for x in far)
        high = sum(limits[x, i] for x in far)
        low = sum(limits[x, i] for x in v if not x & i)
        allowed = []
        for y in (range(0, 5) if h is None else [sum(h[x] for x in far)]):
            for p in (170, 172):
                f = 3*p-512+3*y-nf
                if (abs(y-2) <= p-170 and (y-nf) % 2 == 0 and
                        abs(f) <= high and abs(6*p-1024-f) <= low):
                    allowed.append((p, f))
        if not allowed:
            return []
        rows.append(allowed)
    return rows


def profiles(v):
    mass = Counter()
    for x, n in v.items():
        for t in NEIGHBOURS[x]:
            mass[t] += n
    limits = {(x, i): n if x ^ i in v else min(n, mass[x ^ i]-n)
              for x, n in v.items() for i in BITS}
    if not cuts(v, limits):
        return
    choices = []
    for x, n in v.items():
        bound = sum(limits[x, i] for i in BITS)
        labels = []
        for pos in range(n+1):
            neg, h = n-pos, 2*pos-n
            for j in range(-3*neg, 3*pos-neg+1):
                if 2*abs(j) <= mass[x] and abs(6*h-2*n-2*j) <= bound:
                    labels.append((h, j))
        if not labels:
            return
        choices.append(labels)
    for option in product(*choices):
        h = dict(zip(v, (w[0] for w in option)))
        j = dict(zip(v, (w[1] for w in option)))
        if sum(h.values()) != 4 or sum(j.values()) not in (0, 6, 12):
            continue
        if sum((-1)**x.bit_count()*(v[x]+2*j[x]-3*h[x]) for x in v):
            continue
        for split_counts in product(*cuts(v, limits, h)):
            if split_counts and 3*sum(p-170 for p, _ in split_counts)+sum(j.values()) == 12:
                yield h, j, split_counts


def propagate(v, h, j, counts):
    bounds = {(x, i): (-v[x], v[x]) for x in v for i in BITS}
    equations = []
    for x in v:
        equations.append(([(x, i) for i in BITS], 6*h[x]-2*v[x]-2*j[x]))
    for t in POINTS:
        equations.append(([(x, x ^ t) for x in NEIGHBOURS[t] if x in v], -2*j.get(t, 0)))
    for i, (p, far) in zip(BITS, counts):
        equations.append(([(x, i) for x in v if x & i], far))
        equations.append(([(x, i) for x in v if not x & i], 6*p-1024-far))
    changed = True
    while changed:
        changed = False
        for terms, target in equations:
            low = sum(bounds[x][0] for x in terms)
            high = sum(bounds[x][1] for x in terms)
            if not low <= target <= high:
                return None
            for x in terms:
                a, b = bounds[x]
                tightened = max(a, target-high+b), min(b, target-low+a)
                if (a, b) != tightened:
                    bounds[x] = tightened
                    changed = True
    return bounds


def orbit():
    for order in permutations(BITS):
        for t in PROFILE:
            image = []
            for x, (weight, *flow) in PROFILE.items():
                y = sum(i for i, k in zip(BITS, order) if (x ^ t) & k)
                image.append((y, 2*weight, *(2*flow[BITS.index(k)] for k in order)))
            yield tuple(sorted(image))


def check():
    print("Small supports in one parity", sorted(check_kernel().items()))
    images = set(orbit())
    total = before = after = 0
    for v in norms():
        total += 1
        for h, j, counts in profiles(v):
            before += 1
            bounds = propagate(v, h, j, counts)
            if bounds is None:
                continue
            after += 1
            shape = tuple((x, h[x], *(bounds[x, i][0] for i in BITS)) for x in sorted(v))
            if (set(v.values()) != {2} or any(a != b for a, b in bounds.values())
                    or shape not in images):
                raise ValueError((v, bounds))
    if (total, before, after) != (50313, 3617, 40):
        raise ValueError((total, before, after))
    print(total, "norms,", before, "profiles,", after, "survivors, one orbit")


if __name__ == "__main__":
    check()
