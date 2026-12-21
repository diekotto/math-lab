import random, math, itertools, sys
REPO='/Users/diek/Documents/projects/marotodiego.com/math-lab/problems/004-erdos-11/experiments/'
ps=list(map(int,open(REPO+'factores-r.txt').read().split()))
def mr(n,bases):
    d,s=n-1,0
    while d%2==0: d//=2; s+=1
    for a in bases:
        a%=n
        if a==0: continue
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
small=[2,3,5,7,11,13,17,19,23,29,31,37,41]
rng=random.Random(1)
det=prob=0
for p in ps:
    assert all(p%q for q in range(2,min(p,20000)) if q<p) or p<20000
    if p<3317044064679887385961981: assert mr(p,small); det+=1
    else: assert mr(p,small+[rng.randrange(2,p-1) for _ in range(40)]); prob+=1
    r=math.isqrt(p); assert r*r!=p
print('MR determinista',det,'probable',prob)
assert all(math.gcd(a,b)==1 for a,b in itertools.combinations(ps,2))
print('coprimos dos a dos OK')
# recompute differences from lists
R=[1,2,4]+list(range(5,25))+[46,63]
R=sorted(set([1,2,4]+list(range(5,25))+[46,63]))
assert len(R)==25
def cambiar(x,y,t=False):
    a=(set(R)-{21,23})|{x,y}
    if t: a=(a-{4})|{28}
    return sorted(a)
ds=set()
for x,y in ((51,389),(57,395)):
    for t in (0,1):
        a=cambiar(x,y,t); assert len(a)==25
        ds|={y-z for z in a if z!=y}
print('diferencias',len(ds),min(ds),max(ds))
pset=set(ps); used=set()
for d in ds:
    v=2**d-1
    for q in (3,5,7):
        while v%q==0: v//=q
    for p in ps:
        if v%p==0:
            v//=p; assert v%p; used.add(p)
    assert v==1,d
print('factorizacion completa; factores usados',len(used))
# all diffs <=62 within list excluding y: d_p>109 for p>=11 is Lean Cola109
# S check
prod=105**4*math.prod(ps)
s={d for d in range(1,396) if d%6 and d%20 and d%21 and (d<=109 or prod%(2**d-1)==0)}
print('|s|',len(s))
bad=[h for h in range(1,800) if not any(abs(u-h) in s for u in s)]
print('primer h sin representacion',bad[:5])
# d_p for 3,5,7
def ordm(a,m):
    k,x=1,a%m
    while x!=1: x=x*a%m; k+=1
    return k
print([ordm(2,p*p) for p in (3,5,7,11,13,17,19,23,29,31,37,41,43,1093,3511)])
# Seccion 6: casos garantizados, prueba aleatoria
S0={u for u in range(1,110) if u%6 and u%20 and u%21}
for trial in range(200000):
    r=rng.randint(1,5); span=rng.randint(r-1,219-6*(r+1))
    lo=rng.randint(1,300)
    C=set([lo,lo+span]);
    while len(C)<r:
        C.add(rng.randint(lo,lo+span))
    if len(C)>r: continue
    ok=any(all(abs(x-c) in S0 for c in C) for x in range(max(1,max(C)-109),min(C)+110))
    assert ok,(C)
print('seccion 6 aleatoria OK')
