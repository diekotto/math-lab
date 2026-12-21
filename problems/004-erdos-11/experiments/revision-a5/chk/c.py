from lib import factorint, primerange, n_order
from math import gcd, comb
# 1) R_m(n) mod p^2 identity / criterion p^2|R_m(n)
def dp(p): return n_order(2,p*p)
P=list(primerange(3,60)); D={p:dp(p) for p in P}
bad=0
for m in range(1,13):
  b=2**m-1
  for n in range(1,60):
    R=(2**(m*n)-1)//b
    for p in P:
      lhs = R%(p*p)==0
      rhs = (n%(p*p)==0) if b%p==0 else (n % (D[p]//gcd(D[p],m))==0)
      if lhs!=rhs: bad+=1
print("Rm criterion mismatches:",bad)
# 2) E_m = primes in B_m (restricted to p<60, ell<200)
mis=0
for m in range(1,40):
  Bm={D[p]//gcd(D[p],m) for p in P if m%D[p]}
  for l in primerange(2,400):
    inE=any((m*l)%D[p]==0 and m%D[p] for p in P)
    if inE!=(l in Bm): mis+=1
print("E_m vs prime elements of B_m mismatches:",mis)
# 3) forcing multiple: ord_p(2)=q^v
ok=True
for q,v in [(2,1),(2,2),(2,3),(3,1),(3,2),(5,1),(7,1),(2,4)]:
  num=(2**(q**v)-1)//(2**(q**(v-1))-1)
  for p in factorint(num):
    if n_order(2,p)!=q**v: ok=False;print("fail",q,v,p)
print("forcing ord ok:",ok)
# 4) balanced pairs t_{k,m}
from itertools import product
def minpairs(k,m):
  a,b=divmod(k,m); return m*comb(a,2)+a*b
def brute(k,m):
  best=10**9
  for c in product(range(m),repeat=k):
    s=[c.count(i) for i in range(m)]; best=min(best,sum(comb(x,2) for x in s))
  return best
print("t_km ok:",all(minpairs(k,m)==brute(k,m) for k in range(1,8) for m in range(1,4)))
# 5) non-Wieferich d_p = p*t_p check, Wieferich 1093,3511
for p in [1093,3511,5,7,11]:
  print(p, n_order(2,p*p)==n_order(2,p), n_order(2,p*p)//n_order(2,p))
