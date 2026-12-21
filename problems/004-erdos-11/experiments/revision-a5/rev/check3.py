import math
def primes(n):
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(range(i*i, n+1, i)))
    return [i for i in range(3, n+1) if s[i]]
P = primes(2*10**6)
for r in (25, 100, 400):
    Q = [p for p in P if p*p > r]
    lo, hi = 1.0, 1e9
    for _ in range(100):
        mid = (lo*hi)**.5
        if sum(mid*mid/(p*p+mid*mid) for p in Q) < r: lo = mid
        else: hi = mid
    t = lo
    e = [1.0]+[0.0]*r
    for p in Q:
        v = t*t/(p*p)
        for j in range(r, 0, -1):
            e[j] += v*e[j-1]
    logE = math.log(e[r]) - 2*r*math.log(t)
    lhs = -(math.lgamma(r+1) + logE)
    rhs = r*(math.log(r) + 2*math.log(math.log(r)) + math.log(4/math.pi**2) - 1)
    print(r, round(lhs,1), round(rhs,1), "diff/r", round((lhs-rhs)/r,3), "t/(r log r)", round(t/(r*math.log(r)),3), "2/pi=0.637")
