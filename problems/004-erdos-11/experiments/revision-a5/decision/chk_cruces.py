import sys, random
from collections import Counter
from itertools import permutations, product
sys.path.insert(0, sys.argv[1])
from comparador import histograma
from cruces import optimizar_cruces
from separacion import pesos7

f = pesos7()
def coste(h):
    return sum(n*p for n, p in zip(reversed(h), f))

def perfiles(a):
    return [Counter((x % 6, x % m) for x in a) for m in (20, 21)]

random.seed(int(sys.argv[2]))
casos = 0
for _ in range(int(sys.argv[3])):
    k = random.randint(2, 8)
    k = random.randint(3, 10); base = random.sample([1+6*i for i in range(70)] + [2+6*i for i in range(70)], random.randint(2,6)); a = set()
    while len(a) < k: a.add(random.choice(base) + random.choice([0,60,42,120,84,420,180,126,840]) + 420*random.randint(0,3))
    a = sorted(a)
    celdas = [[x for x in a if x % 6 == r] for r in range(6)]
    inicial = sum(celdas, [])
    hs = set()
    n = 1
    for c in celdas:
        for i in range(2, len(c)+1): n *= i
    if n > 20000: continue
    for ordenes in product(*(permutations(c) for c in celdas)):
        orden = sum(ordenes, ())
        b = [(x+20*((x-y) % 21)) % 420+420*(i+1) for i, (x, y) in enumerate(zip(inicial, orden))]
        assert perfiles(a) == perfiles(b)
        hs.add(histograma(b, 7))
    lexmin = min(hs, key=lambda h: h[::-1])
    cmin = min(coste(h) for h in hs)
    ganadores = {h for h in hs if coste(h) == cmin}
    assert ganadores == {lexmin}, (a, ganadores, lexmin)
    o = optimizar_cruces(a)
    assert perfiles(o) == perfiles(a) and len(set(o)) == k
    assert histograma(o, 7) == lexmin, (a, o)
    casos += len(hs) > 1
print("ok", casos)
