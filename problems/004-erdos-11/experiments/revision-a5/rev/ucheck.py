import pickle,sys
from fractions import Fraction
sys.path.insert(0,'.')
from core import primes, hist
F=pickle.load(open('F.pkl','rb'))
ps=[p for p in primes(4000) if p>=11]
U=10**9; q=U; u=[1]
for i in range(90):
    q=min(U,(U+3999)//4000+sum((U*q+d-1)//d for d in (p*p*q+i*(U-q) for p in ps)))
    u.append(q)
mono=all(u[i+1]<=u[i] for i in range(89))
print('monotone',mono)
for i in (1,2,6,17,27,30,43,44,61):
    print(i,'u=%.6e'%(u[i]/U),'true ratio=%.6e'%(F[i]/F[i-1]), 'ok' if F[i]/F[i-1]<=u[i]/U else 'VIOLATION')
print('140u17',140*u[17]<U,'200u27',200*u[27]<U,'200u30',200*u[30]<U,'300u43',300*u[43]<U,'400u61',400*u[61]<U)
print('max_i ratio/u', max(F[i]/F[i-1]/(u[i]/U) for i in range(1,86)))
for k in (60,84):
    h=hist(range(1,k+1)); J=max(j for j,x in enumerate(h) if x); print(k,h[:J+1])
print([(i,u[i],u[i+1]) for i in range(89) if u[i+1]>u[i]])
