A=[3,5,6,15,17,19,20,21,22,24,25,28,29,30,31,32,33,34,36,44,47,56,58,60,67]
Ap=[1,2,4,6,8,12,14,20,21,28,29,30,31,34,35,36,37,38,39,40,43,45,47,53,63]
B=[1,3,5,8,10,12,16,19,20,24,27,32,34,35,38,41,42,43,44,46,48,49,51,53,57,60]
Bp=[1,3,4,6,8,14,15,16,17,18,19,20,23,25,28,29,30,31,32,33,34,40,42,44,45,47]
def hist(L):
    h=[0]*30
    r=[(pow(2,a,9),pow(2,a,25),pow(2,a,49)) for a in L]
    for x in range(9):
        for y in range(25):
            for z in range(49):
                h[sum(1 for (u,v,w) in r if u==x or v==y or w==z)]+=1
    while h and h[-1]==0: h.pop()
    return h
for n,L in [("A",A),("A'",Ap),("B",B),("B'",Bp)]:
    print(n,len(L),len(set(L)),max(L)-min(L),hist(L))
from itertools import combinations
for n,L in [("A'",Ap),("B'",Bp)]:
    print(n,"Q-pairs",[(x,y) for x,y in combinations(L,2) if (y-x)%21==0])
    print(n,"P-pairs",[(x,y) for x,y in combinations(L,2) if (y-x)%20==0])
    print(n,"cells",{c:[a for a in L if a%6==c] for c in range(6)})
