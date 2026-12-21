import random, sys
sys.path.insert(0, sys.argv[1])
from check1 import fail_all, primes, order
from fractions import Fraction as Fr
from math import lcm, isqrt, floor
from itertools import product

P = [3, 5, 7]; ds = [order(p) for p in P]; M = lcm(*ds)
def uncovered(cls):
    return [x for x in range(M) if all((x - c) % d for c, d in zip(cls, ds))]
gam = min(len(uncovered(c)) for c in product(*[range(d) for d in ds]))
gamma = Fr(gam, M); print("gamma_P", gamma)
def mP(A):
    return min(sum(all((a - c) % d for c, d in zip(cls, ds)) for a in A) for cls in product(*[range(d) for d in ds]))
def parts_of(A, Y):
    k = len(A); out = []
    for p in primes(3, Y):
        d = order(p); bl = {}
        for i, a in enumerate(A):
            bl[a % d] = bl.get(a % d, 0) | (1 << i)
        out.append((p, list(bl.values())))
    return out
def I(r, k, Q):
    return fail_all(r, [(p, [1 << u for u in range(r)]) for p in Q])[0] if r else Fr(1)
random.seed(2)
Y = 29
for k in [4, 5, 6, 7, 8]:
    Q = [p for p in primes(3, Y) if p not in P and p*p > k]
    rp = floor(k*gamma)
    B = sum(-(-k // order(p)) for p in primes(3, Y) if p not in P and order(p) < k)
    rm = max(0, mP(range(1, k+1)) - B)
    fC = fail_all(k, parts_of(list(range(1, k+1)), Y))[0]
    assert fC <= I(rm, k, Q), k
    for _ in range(15):
        A = random.sample(range(1, 400), k)
        assert mP(A) <= rp
        fA = fail_all(k, parts_of(A, Y))[0]
        assert fA >= I(rp, k, Q) / 11025, (k, A)
    print(k, rp, rm, float(fC), float(I(rm, k, Q)), float(I(rp, k, Q)/11025))
print("section 1 ok")
