def primerange(a,b):
  return [n for n in range(max(2,a),b) if all(n%d for d in range(2,int(n**.5)+1))]
def n_order(a,m):
  k,x=1,a%m
  while x!=1: x=x*a%m; k+=1
  return k
def factorint(n):
  f={};d=2
  while d*d<=n:
    while n%d==0: f[d]=f.get(d,0)+1; n//=d
    d+=1
  if n>1: f[n]=1
  return f
