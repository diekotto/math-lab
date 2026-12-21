import sys, random, math, time
from search import hist_res
k=int(sys.argv[1]); iters=int(sys.argv[2]); rng=random.Random(int(sys.argv[3]))
z=k//6
ws=[('sq',lambda j:j*j),('cube',lambda j:j**3)]+[('pl%d'%u,(lambda u: lambda j:max(0,j-u))(u)) for u in range(z, z+12, 2)]
def C(res,w):
    h=hist_res(res); return sum(h[j]*w(j) for j in range(len(h)))
cons=[x%420 for x in range(1,k+1)]
def move(res):
    new=res[:]; i=rng.randrange(k); r=new[i]
    if rng.random()<0.5:
        p=rng.choice([c for c in range(20) if c%2==r%2]); new[i]=next(x for x in range(p,420,20) if x%21==r%21)
    else:
        q=rng.choice([c for c in range(21) if c%3==r%3]); new[i]=next(x for x in range(q,420,21) if x%20==r%20)
    return new
def randstart():
    res=[]
    for cell in range(6):
        for _ in range(z):
            res.append(rng.choice([x for x in range(420) if x%6==cell]))
    return res
t=time.time()
for name,w in ws:
    c0=C(cons,w); worst=0
    for start in (cons, randstart()):
        cur=start[:]; cc=C(cur,w); best=cc
        for it in range(iters):
            new=move(cur); cn=C(new,w)
            T=max(1e-9,0.02*(1-it/iters))*c0
            if cn<=cc or rng.random()<math.exp((cc-cn)/T): cur,cc=new,cn
            best=min(best,cc)
        worst=min(worst,best-c0)
    print(k,name,'best-cons',worst,'ALARM' if worst<0 else '',flush=True)
print('%.0fs'%(time.time()-t))
