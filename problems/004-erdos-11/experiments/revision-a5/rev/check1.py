import sys; sys.path.insert(0,'.')
sys.path.insert(0,'/Users/diek/Documents/projects/marotodiego.com/math-lab/problems/004-erdos-11/experiments')
from core import *
from contraste37 import LISTAS as L37
from contraste43 import LISTAS as L43
L = {**L37, **L43}
F = Fvec(90)
print('F1..5', F[1:6])
import pickle; pickle.dump(F, open('F.pkl','wb'))
for k,a in sorted(L.items()):
    assert len(set(a))==k and min(a)>0
    diffs={y-x for x in a for y in a if y>x}
    h=hist(a); hc=hist(range(1,k+1))
    c,cc=cost(h,F),cost(hc,F)
    J=max(j for j,x in enumerate(h) if x)
    print(k, 'span',max(a)-min(a),'maxdiff',max(diffs),'red %.4f%%'%(100*(1-c/cc)), 'h=',h[:J+1])
