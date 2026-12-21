def hist(L):
    h=[0]*(len(L)+1)
    r=[(pow(2,a,9),pow(2,a,25),pow(2,a,49)) for a in L]
    for x in range(9):
        for y in range(25):
            for z in range(49):
                h[sum(1 for (u,v,w) in r if u==x or v==y or w==z)]+=1
    return h
print(hist([1,3,2,82]), hist([385,351,212,178]))
B=[385,351,212,178]; c2=(1,3,0,2); c3=(1,0,2,4)
for m,code in ((4,c2),(3,c3)):pass
print([b%4 for b in B],[b%3 for b in B],[b%5 for b in B],[b%7 for b in B],[b%420 for b in B])
def ordm(m):
    t=1
    while pow(2,t,m)!=1: t+=1
    return t
print(ordm(121), ordm(529), 85681-420, (85681-420)%253, pow(2,253,529))
