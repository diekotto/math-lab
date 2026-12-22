"""Contraste independiente del ejemplo de 121 marcas (rigidez §4, ventana, cortes).

Usa solo la lista D de experiments/singer.py. Cuenta las ternas por diferencias en
lugar de sumas, comprueba la estructura de Singer (duplicación x -> 2x-s, marcas
x_j prescritas) y el criterio de paridad del último corte.
Ejecutar: python3 -B ejemplo121.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from singer import D, L, V  # noqa: E402

S_DESPL, T = 1598, 32  # r=2: q=2^7, T=2^5, s=((2^r-1)v-1)/(T-1)


def main():
    assert ((4 - 1) * V - 1) // (T - 1) == S_DESPL and L == V - S_DESPL + 2
    Dset = set(D)
    assert len({(a - b) % V for a in D for b in D if a != b}) == V - 1
    assert {(2 * x - S_DESPL) % V for x in D} == Dset  # duplicación
    xs = [(T ** j - 1) // (T - 1) for j in range(4)]
    assert all(x in Dset for x in xs)  # 0, 1, 33, 1057
    A = [x for x in D if x <= L]
    m = len(A)
    per = lambda x: x % V in Dset
    r1 = next(h for h in range(1, V) if per(L + h))
    l1 = next(h for h in range(1, V) if per(-h))
    d = L - A[-3]
    e = next(j for j in range(4, L, 2) if (L - j) in Dset)
    print("m", m, "r1", r1, "l1", l1, "d", d, "e", e)
    assert (r1, l1, d, e) == (64, 98, 75, 198) and e == 2 * l1 + 2
    assert r1 > A[2] - 3 and l1 > d - 3  # cortes extremos bloqueados (cortes §3)
    # Ternas por diferencias: para x ajeno, cuenta a en A con a-x diferencia de A.
    difs = {}
    for b in A:
        for c in A:
            if b != c:
                difs[c - b] = (b, c)
    for radio in (457, 458):
        lo, hi = -radio, L + radio
        peor = min((sum((a - x) in difs for a in A), x)
                   for x in range(lo, hi + 1) if not per(x))
        periodicas = [x for x in range(lo, hi + 1) if per(x)]
        ventana = max(sum(y <= z <= y + L - 3 for z in periodicas) for y in periodicas)
        print("radio", radio, "mínimo de ternas", peor, "máximo periódico", ventana)
        assert peor == (45, 111)
        assert ventana == (119 if radio == 457 else 120)
    B = [x for x in A if x >= 516] + [14981, 15272, 15346, 15375]
    sumas = {x + y for i, x in enumerate(B) for y in B[i:]}
    assert len(B) == 120 and len(sumas) == 120 * 121 // 2
    assert B[-1] - B[0] == 14859 <= L - 3 and len(set(A) - set(B)) == 5
    print("testigo de 120 marcas con 5 bajas: correcto")


if __name__ == "__main__":
    main()
