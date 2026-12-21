import sys, random, math, time
from search import L, anneal
sys.path.insert(0,'/Users/diek/Documents/projects/marotodiego.com/math-lab/problems/004-erdos-11/experiments')
from contraste37 import LISTAS as A; from contraste43 import LISTAS as B
W={**A,**B, 60: tuple(range(1,61)), 84: tuple(range(1,85))}
ks=[int(x) for x in sys.argv[1].split(',')]; iters=int(sys.argv[2]); seed=int(sys.argv[3])
rng=random.Random(seed)
for k in ks:
    w=[x%420 for x in W[k]]; lw=math.log(L(w)); t=time.time(); out=[]
    for start in ('w','r','r','c'):
        s = w if start=='w' else [x%420 for x in range(1,k+1)] if start=='c' else [rng.randrange(420) for _ in range(k)]
        b,_=anneal(s,iters,0.3 if start!='w' else 0.03,rng); out.append(b-lw)
    print(k,['%.3e'%x for x in out],'ALARM' if min(out)<-1e-12 else '','%.0fs'%(time.time()-t),flush=True)
