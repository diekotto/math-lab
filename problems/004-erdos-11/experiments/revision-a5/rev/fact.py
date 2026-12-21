import random, math
def is_prime(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def rho(n):
    if n%2==0: return 2
    while True:
        c=random.randrange(1,n);f=lambda x:(x*x+c)%n
        x=y=random.randrange(2,n);d=1
        while d==1:
            x=f(x);y=f(f(y));d=math.gcd(abs(x-y),n)
        if d!=n: return d
def factor(n,out):
    if n==1: return
    if is_prime(n): out[n]=out.get(n,0)+1; return
    for p in range(2,1000):
        if n%p==0:
            factor(p,out); factor(n//p,out); return
    d=rho(n); factor(d,out); factor(n//d,out)
bad=[]
for d in range(1,65):
    f={}; factor(2**d-1,f)
    sq=[p for p,e in f.items() if e>=2]
    if any(p>=11 for p in sq): bad.append((d,[p for p in sq if p>=11]))
print("d<=64 with p>=11, p^2|2^d-1:",bad)
# M_25
M=1
for q in [2,3,5,7,11,13,17,19,23]: M*=q**((25-2)//(q-1))
print(M, M%31)
p=715827883; print(is_prime(p), p==(2**31+1)//3, [t for t in range(1,63) if pow(2,t,p)==1][:1], pow(2,62,p*p)!=1)
