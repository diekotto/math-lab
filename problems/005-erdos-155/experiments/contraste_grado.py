"""Contrasta ventanas y cotas racionales por recurrencias binarias, sin tablas."""

from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Ejecutar sin -O.")

Q=1024
q=Q**7
v=q*q-1
b=506429853138554644683879171814107960444440
L=1371845682851769869231844106059875344170879
y=49728185546980417808853315837197433304370
r=108386337694979345473896088211399752466994

def bits(x):
    while x:
        yield (x & -x).bit_length()-1
        x &= x-1

def product(x,z,stride=1):
    out=0
    for j in bits(z):
        out ^= x << (j*stride)
    return out

def mul(x,z):
    a=product(x,z)
    while a>v:
        a=(a&v) ^ product(a>>140,0x113)
    return a

def power(x,n):
    t=1
    for digit in bin(n)[2:]:
        t=mul(t,t)
        if digit=='1': t=mul(t,x)
    return t

factors=[]
m=v
p=3
while p*p<=m:
    while m%p==0:
        factors.append(p)
        m//=p
    p+=2
factors.append(m)
print(factors)
assert power(b,v)==1 and all(power(b,v//p)!=1 for p in factors)
assert mul(y,b)==y^r and power(b,L-2)==y
assert power(y,Q)==y^1 and power(r,q)==r
u=mul(y,y)^y
def f(x): return x^mul(power(u,v-1),mul(x,x)^x)
assert f(power(r,Q))==r and f(f(f(r)))^f(f(r))==r

# Relación polinómica entre 1, b, ..., b^140 sobre F_2.
base={}
a=1
for i in range(141):
    z,c=a,1<<i
    while z and z.bit_length() in base:
        s,t=base[z.bit_length()]
        z,c=z^s,c^t
    if not z: break
    base[z.bit_length()]=z,c
    a=mul(a,b)
assert i==140 and z==0
D=sum(1<<(140-j) for j in bits(c))
N=3*Q**2+1
mask=(1<<N)-1
R=1
for i in range(N.bit_length()):
    R=product(R,D,1<<i)&mask
assert product(R,D)&mask==1
print('Polinomio mínimo',hex(c))

# Cada bit de la traza produce una serie de denominador D.
def trace(x): return power(x,q)^x

def scan(s):
    first=mul(s,power(b,v-Q**2))
    t=first
    init=[]
    for i in range(140):
        init.append(trace(t))
        t=mul(t,b)
    ok=mask
    for j in range(32):
        seed=sum(((a>>j)&1)<<i for i,a in enumerate(init))
        numerator=product(seed,D)&v
        seq=product(R,numerator)&mask
        ok &= seq if j==0 else ~seq
        if ok.bit_count()<=128: break
    print('Bits y supervivientes',j+1,ok.bit_count())
    return [i-Q**2 for i in bits(ok) if trace(mul(first,power(b,i)))==1]

A=scan(y)
B=scan(mul(y,y))
print(A,B)
assert A==[0,1,Q**2] and B==[1-Q,0,2,2*Q**2]
# ln(v)<140. Solo racionales.
eps=F(2*141,2**35)
assert eps<F(1,10**8)
lo=F(L+1,v)-eps
hi=F(L+1,v)+eps
assert lo>F(984,1000) and hi<F(985,1000) and lo*q>10**21
assert L<F(1018,1000)*(lo*q)**2
assert q*(F(1,10000)-eps)>3
discrepancia=F(1,q)+F(4,v)+100**2*(F(4*2**35+1,q)+F(1,q-1))
assert discrepancia<F(2,10**6)
bajas=F(984,1000)**2/8-F(1,1000)-F(1,10**7)
assert bajas>F(3,25)
p=1032973*2**50+1
assert pow(3,(p-1)//2,p)==p-1 and p<2**100
assert hi*q<p-1 and p*(p-1)<L-3
print('Cotas de m/q, L/m² y bajas/q',float(lo),float(hi),float(L/(lo*q)**2),float(bajas))
