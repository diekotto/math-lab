import sys, random
sys.path.insert(0, sys.argv[1])
from decision import etapa, modelos
from comparador import histograma
from separacion import pesos7
f = pesos7()
coste = lambda h: sum(n*p for n, p in zip(reversed(h), f))
for k in (2, 3):
    hs = set(modelos(k, 7))
    random.seed(k)
    for _ in range(3000):
        a = random.sample(range(1, 5000), k)
        assert histograma(a, 7) in hs
    a = etapa(k, 7, 30, 4000)
    best = min(coste(h) for h in hs)
    win = {h for h in hs if coste(h) == best}
    print(k, a, len(hs), win == {histograma(a, 7)})
