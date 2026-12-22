"""Auditoría de proofs/rotaciones.md, sección 2: criterio (4) por fuerza bruta.

Modelo de (5): en los índices 0, 1, 2 el residuo e_s de z_s y la longitud l_s de su racha.
nu(M) = -c1 + sum_{e_s=0} l_s c_s,  nu(M') = A - c0 - c2 + sum_{e_s=1} l_s c_s.
Un vector c sobrevive si en todas las cadenas el mínimo de nu(M), nu(M'), 0 se repite.
Se usan seis bits (índices -3..2) con la racha que termina en 0 determinada, coeficientes
en [-6, 6] y A de 1 a 6. Ejecutar: python3 -B rotaciones_contraste.py
"""

from itertools import product


def valoraciones(bits, c, A):
    # bits[k] es el residuo del índice k-3.
    largos = []
    for s in range(3, 6):
        k = s
        while k > 0 and bits[k - 1] == bits[s]:
            k -= 1
        largos.append(s - k + 1)
    nu = -c[1] + sum(l * x for b, l, x in zip(bits[3:], largos, c) if b == 0)
    nu2 = A - c[0] - c[2] + sum(l * x for b, l, x in zip(bits[3:], largos, c) if b == 1)
    return nu, nu2


cadenas = [b for b in product((0, 1), repeat=6) if len(set(b[:4])) > 1]
for A in range(1, 7):
    esperado = {(0, 0, 0), (A, 0, 0), (0, 0, A)}
    if A % 2 == 0:
        esperado.add((A // 2, -A // 2, 0))
    sobreviven = set()
    for c in product(range(-6, 7), repeat=3):
        if all([x, y, 0].count(min(x, y, 0)) >= 2 for x, y in (valoraciones(b, c, A) for b in cadenas)):
            sobreviven.add(c)
    assert sobreviven <= esperado, (A, sobreviven - esperado)
    print(A, sorted(sobreviven), "== (4)" if sobreviven == esperado else "subconjunto de (4)")
