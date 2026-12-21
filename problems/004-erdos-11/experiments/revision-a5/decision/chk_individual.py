import sys, random
from math import gcd, isqrt
sys.path.insert(0, sys.argv[1])
from comparador import _individual

def mr(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53):
        if n % p == 0: return n == p
    d, s = n-1, 0
    while d % 2 == 0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71):
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def rho(n):
    if n % 2 == 0: return 2
    while True:
        y, c, m = random.randrange(1,n), random.randrange(1,n), 128
        g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r): y = (y*y+c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r-k)):
                    y = (y*y+c) % n; q = q*abs(x-y) % n
                g = gcd(q, n); k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys*ys+c) % n; g = gcd(abs(x-ys), n)
        if g != n: return g

def factor(n, out):
    if n == 1: return
    for p in range(2, 2000):
        while n % p == 0: out[p] = out.get(p,0)+1; n//=p
    stack=[n]
    while stack:
        m = stack.pop()
        if m == 1: continue
        if mr(m): out[m]=out.get(m,0)+1; continue
        r = isqrt(m)
        if r*r == m: stack += [r,r]; continue
        g = rho(m); stack += [g, m//g]

bad = 0
for d in range(1, 129):
    f = {}
    factor(2**d-1, f)
    assert eval('*'.join(f'{p}**{e}' for p,e in f.items()) or '1') == 2**d-1
    for Y in (1,2,3,5,7,8,10,11,12,13,17,23,31,43,127,128,200):
        truth = not any(e>=2 and p>Y for p,e in f.items())
        lim = d <= 128 if d%2==0 else d <= 87
        got = _individual(d, Y)
        if got and not truth: print("UNSOUND", d, Y); bad += 1
        if lim and got != truth: print("MISMATCH", d, Y, got, truth); bad += 1
print("done, problems:", bad)
