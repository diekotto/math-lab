import sys, random, math, pickle, time
sys.path.insert(0,'.'); sys.path.insert(0,'/Users/diek/Documents/projects/marotodiego.com/math-lab/problems/004-erdos-11/experiments')
from core import cost
F = pickle.load(open('F.pkl','rb'))
def hist_res(res):
    k=len(res)
    def blocks(mod, nexits):
        d={}
        for i,r in enumerate(res):
            d[r%mod]=d.get(r%mod,0)|(1<<i)
        L=[(m,1) for m in d.values()]
        L.append((0,nexits-len(d)))
        return L
    C=blocks(6,9); Pb=blocks(20,25); Qb=blocks(21,49)
    h=[0]*(k+1)
    for x,u in C:
        for y,v in Pb:
            xy=x|y; uv=u*v
            for z,w in Qb:
                h[(xy|z).bit_count()]+=uv*w
    return h
def L(res): return cost(hist_res(res),F)
def anneal(res, iters, T0, rng):
    res=list(res); k=len(res); cur=math.log(L(res)); best=cur; bres=res[:]
    for it in range(iters):
        T=T0*(1-it/iters)+1e-6
        new=res[:]
        mv=rng.random(); i=rng.randrange(k)
        if mv<0.3: new[i]=rng.randrange(420)
        elif mv<0.6:  # change mod-20 class, keep mod 21
            p=rng.randrange(20); q=new[i]%21
            new[i]=next(r for r in range(p,420,20) if r%21==q)
        elif mv<0.9:
            q=rng.randrange(21); p=new[i]%20
            new[i]=next(r for r in range(q,420,21) if r%20==p)
        else:
            j=rng.randrange(k); a,b=new[i],new[j]
            new[i]=next(r for r in range(a%20,420,20) if r%21==b%21)
            new[j]=next(r for r in range(b%20,420,20) if r%21==a%21)
        c=math.log(L(new))
        if c<cur or rng.random()<math.exp((cur-c)/T):
            res,cur=new,c
            if c<best: best,bres=c,res[:]
    return best,bres
if __name__=='__main__':
    from contraste37 import LISTAS as A; from contraste43 import LISTAS as B
    W={**A,**B}
    ks=[int(x) for x in sys.argv[1].split(',')]; iters=int(sys.argv[2]); seed=int(sys.argv[3])
    rng=random.Random(seed)
    for k in ks:
        w=[x%420 for x in W[k]]; lw=math.log(L(w)); t=time.time()
        out=[]
        for start in ('w','c','r'):
            s = w if start=='w' else [x%420 for x in range(1,k+1)] if start=='c' else [rng.randrange(420) for _ in range(k)]
            b,_=anneal(s,iters,0.3 if start!='w' else 0.05,rng)
            out.append(b-lw)
        print(k,'best-witness (log):',['%.3e'%x for x in out], 'ALARM' if min(out)< -1e-12 else '', '%.0fs'%(time.time()-t),flush=True)
