from itertools import product
from math import factorial, isqrt

for d in (2, 3):
    b = 32*9*d**4
    q = next(q for q in range(b+1, 2*b) if (q-1) % d == 0
             and all(q % t for t in range(2, isqrt(q)+1)))
    f = [pow(i, (q-1)//d, q) for i in range(q)]
    clases = set(f[1:])
    assert len(clases) == d
    for a, b, c in product(clases, repeat=3):
        x = f.index(a)
        assert any(f[y] == b and f[(y-x) % q] == c for y in range(1, q))
    print(d, q, d**3)
for d, q in product(range(2, 6), (2, 3, 5, 7, 11)):
    ex, v = factorial(d), 2
    while ex % q == 0:
        ex //= q
        v += 1
    n = q**(v+2)
    assert {pow(a, factorial(d), n) for a in range(1, n, q*q)} == set(range(1, n, q**v))
print("20 comprobaciones de potencias")
