import sys, random, itertools
from math import gcd
sys.path.insert(0, '/Users/diek/Documents/projects/marotodiego.com/math-lab/problems/004-erdos-11/experiments')
from signos import orientar

def primes(n): return [q for q in range(2,n) if all(q%t for t in range(2,int(q**.5)+1))]
def Mk(k):
    M=1
    for q in primes(k): M*=q**((k-2)//(q-1))
    return M
def v3(x):
    t=0
    while x%3==0: x//=3; t+=1
    return t

def nodes_of(a):
    # ternary tree from list a: node = (depth, residue mod 3^depth) with >=2 labels; children by next digit
    k=len(a); out=[]
    def rec(labels, depth, res):
        if len(labels)<2: return
        ch={}
        for i in labels: ch.setdefault((a[i]//3**depth)%3, []).append(i)
        out.append(((depth,res), sorted(ch.items())))
        for dgt, ls in ch.items(): rec(ls, depth+1, res+dgt*3**depth)
    rec(list(range(k)),0,0)
    return out

def acyclic(k, arcs):
    indeg=[0]*k; adj=[[] for _ in range(k)]
    for x,y in arcs: adj[x].append(y); indeg[y]+=1
    st=[i for i in range(k) if indeg[i]==0]; c=0
    while st:
        x=st.pop(); c+=1
        for y in adj[x]:
            indeg[y]-=1
            if indeg[y]==0: st.append(y)
    return c==k

def brute(a, m):
    k=len(a); M=Mk(k)
    nd=nodes_of(a)
    pairs=[]
    for i,j in itertools.combinations(range(k),2):
        g=gcd(M, a[j]-a[i])
        if g%m: continue
        pairs.append((i,j,v3(g),g//3**v3(g)))
    # per node, choice = injection children->digits
    choices=[list(itertools.permutations(range(3), len(ch))) for _,ch in nd]
    for combo in itertools.product(*choices):
        # build new ternary code: digit at depth for each label
        code=[0]*k
        for (node,ch),perm in zip(nd,combo):
            depth,_=node
            for (dg,ls),nd_ in zip(ch,perm):
                for i in ls: code[i]+=nd_*3**depth
        arcs=[]
        for i,j,t,u in pairs:
            dif=(code[j]-code[i])
            assert dif % 3**t==0 and (dif//3**t)%3!=0
            q=(dif//3**t)*pow(u,-1,3)%3
            arcs.append((i,j) if q==1 else (j,i))
        if acyclic(k,arcs): return True
    return False

random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
n=0
for trial in range(int(sys.argv[2]) if len(sys.argv)>2 else 300):
    k=random.randint(4,8)
    a=tuple(sorted(random.sample(range(1,40),k)))
    try:
        for m in (1,2,4,8,3,6):
            r=orientar(a,m)
            b=brute(a,m)
            assert (r is not None)==b, (a,m,r,b)
            n+=1
    except ValueError:
        pass
print("ok",n)
a=(1,8,9,10,11,12,13,14,16,23)
print("diez m=2 brute:", brute(a,2), "orientar:", orientar(a,2))
print("consec m=2 brute:", brute(tuple(range(1,11)),2))
