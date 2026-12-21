import sys
from fractions import Fraction
sys.path.insert(0, sys.argv[1])
from comparador import _extender, _cola, _primos
from separacion import aproximaciones, Q
f = aproximaciones()
N = int(sys.argv[2])
cuadrados = [p*p for p in _primos(N) if p > 7]
mal = 0
for k in list(range(1, 30)) + [60, 100, 120, 121]:
    pesos = _extender([1] + [0]*k, cuadrados)   # k etiquetas, ninguna eliminada antes de 11
    lim = _cola(k, N)
    tot = sum(pesos)
    lo = sum(x*l[0] for x, l in zip(reversed(pesos), lim)) / tot
    hi = sum(x*l[1] for x, l in zip(reversed(pesos), lim)) / tot
    val = Fraction(f[k], Q)
    ok = lo - Fraction(2, Q) <= val <= hi + Fraction(2, Q)
    mal += not ok
    print(k, ok, float(val), float((hi-lo)/val))
print("fuera:", mal)
