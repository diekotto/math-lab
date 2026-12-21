"""Independent: histograms from raw residues, F_m floats, relaxed cost."""
import math, itertools, sys
P2 = 0.45224742004106549850654336483224793417323134323989
def primes(n):
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def Fvec(K, N=10**6):
    ps = primes(N)
    q = P2 - math.fsum(1/p/p for p in ps)
    F = [q**m for m in range(K+1)]  # tail approx (Poisson-ish)
    for p in reversed(ps):
        if p < 11: break
        d = p*p
        for i in range(K,0,-1):
            F[i] = ((d-i)*F[i] + i*F[i-1])/d
    return F
def hist(a):
    k=len(a)
    res=[]
    for m in (9,25,49):
        blocks={}
        for i,x in enumerate(a):
            r=pow(2,x,m); blocks[r]=blocks.get(r,0)|(1<<i)
        res.append([blocks.get(n,0) for n in range(m)])  # each residue n of n mod m
    h=[0]*(k+1)
    for x in res[0]:
        for y in res[1]:
            xy=x|y
            for z in res[2]:
                h[(xy|z).bit_count()]+=1
    return h
def cost(h,F):
    k=len(h)-1
    return math.fsum(h[j]*F[k-j] for j in range(k+1))
