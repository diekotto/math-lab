from fractions import Fraction
from math import comb, factorial, isqrt, prod
import random

def isprime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))

def construir(k, a):  # a: dict r->int, 2<=r<=k
    S = sum(2**r*abs(x) for r, x in a.items())
    l = 64*(k+1)*S+1
    while not (isprime(l) and l % (8*factorial(k)) == 1): l += 1
    raices = {}
    for r in range(2, k+1):
        p = 3
        while not (isprime(p) and p*p > k and (p*p - r) % l == 0): p += 2
        raices[r] = p
    Y = max(max(raices.values()), 3)
    pass
    ps = [p for p in range(3, Y+1) if isprime(p)]
    V = prod(p*p for p in ps)
    U = prod(p*p for p in ps if p*p <= k)
    P = {r: prod(p*p-r for p in ps if p*p > k) for r in range(2, k+1)}
    b = {0: 0, 1: 0}
    for r in range(2, k+1):
        assert P[r] % l == 0
        b[r] = (-1)**(r+1)*a.get(r, 0)*P[r]//l
    # z por supervivientes
    z = [sum((-1)**(r-j)*comb(r, j)*b[r] for r in range(j, k+1)) for j in range(k+1)]
    assert sum(z) == 0 and sum(j*x for j, x in enumerate(z)) == 0
    assert max(abs(x) for x in z)*64*(k+1) < V and (V//(32*(k+1)))*64*(k+1) >= V
    R = V//(32*(k+1))
    s = [R]*(k+1)
    masa = V-(k+1)*R
    sigma = k*prod(p*p-1 for p in ps) - R*k*(k+1)//2
    assert 0 <= sigma <= k*masa
    x, c = divmod(sigma, k)
    s[k] += x
    if c: s[c] += 1
    s[0] += masa - x - (1 if c else 0)
    t = [u+w for u, w in zip(s, z)]
    for h in (s, t):
        assert min(h) >= 0 and sum(h) == V and sum(j*u for j, u in enumerate(h)) == k*prod(p*p-1 for p in ps)
    for r in range(2, k+1):
        m = lambda h: sum(u*comb(j, r) for j, u in enumerate(h))
        dv = Fraction(m(t)-m(s), U*P[r])
        assert (-1)**(r+1)*dv == Fraction(a.get(r, 0), U*l), r
    return l, Y

random.seed(5)
for _ in range(20):
    k = random.randint(2, 5)
    a = {r: random.randint(-3, 3) for r in range(2, k+1)}
    if not any(a.values()): continue
    print(k, a, construir(k, a))
