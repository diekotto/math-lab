"""Auditoría de proofs/grande.md: recomprueba con racionales las constantes de las secciones 2, 3 y 5.

No usa los programas del repositorio. Solo depende de los datos publicados (L, q, v)
y de cotas analíticas citadas en la prueba. Ejecutar: python3 -B constantes_grande.py
"""

from fractions import Fraction as F
from math import log

Q = 2**10
q = Q**7
v = q * q - 1
L = 1371845682851769869231844106059875344170879
raiz_q = 2**35  # sqrt(q) exacta

# ln v < 140 ln 2 < 98, luego 1 + ln v < 99.
assert v < 2**140 and log(2) < 0.7
cota_log = 99
# Error de recuento en un intervalo: |hat D|^2 < 2q y sum 1/(2 min(i, v-i)) <= 1 + ln v.
# La prueba usa 2 sqrt(q) (1 + ln v), mayor que sqrt(2q)(1 + ln v).
eps = F(2 * raiz_q * cota_log, q)
assert eps < F(1, 10**8), eps
pos = F(L + 1, v)  # posiciones de [0, L] relativas al periodo
assert F(984, 1000) < pos < F(985, 1000)
m_min, m_max = (pos - eps) * q, (pos + eps) * q
assert m_min > 10**21 and m_max < q
assert F(984, 1000) * q < m_min and m_max < F(985, 1000) * q
assert L < F(1018, 1000) * m_min**2
# Un tramo de v/10000 posiciones contiene al menos cuatro marcas.
assert q * (F(1, 10000) - eps) - 1 > 3

# Ecuación (2): error de la suma doble.
suma_fourier = 100  # 2 + ln v < 100
error = F(1, q) + F(4, v) + suma_fourier**2 * (F(4 * raiz_q + 1, q) + F(1, q - 1))
assert error < F(2, 10**6), float(error)

# Sección 3: cota final en rho = 0 (la expresión crece con rho).
lam = F(L, v)
assert lam > F(984, 1000)
bajas = F(984, 1000)**2 / 8 - F(1, 1000) - F(1, 10**7)
assert bajas > F(3, 25)
# Derivada en rho de rho + (lam - 2 rho)^2 / 8 es 1 - (lam - 2 rho)/2 > 0.
assert 1 - lam / 2 > 0
# Pérdida relativa a m: 3q/25 > 12 % de m.
assert F(3, 25) * q > F(12, 100) * m_max


def perdida_franjas(h, t, franjas=1000):
    """Área exacta de {u, w en [0,h], t <= u+w <= t+h} menos la suma por franjas
    del intervalo común de w. Devuelve (área, área por franjas)."""

    def seccion(u):
        return max(F(0), t - u), min(h, t + h - u)

    def area_exacta():
        # Integración exacta por tramos lineales en los puntos de ruptura.
        cortes = sorted({F(0), h} | {x for x in (t, t - h, t + h, t + 0) if 0 < x < h})
        total = F(0)
        for a, b in zip(cortes, cortes[1:]):
            for x0, x1 in ((a, b),):
                lo0, hi0 = seccion(x0)
                lo1, hi1 = seccion(x1)
                l0, l1 = max(F(0), hi0 - lo0), max(F(0), hi1 - lo1)
                total += (x1 - x0) * (l0 + l1) / 2
        return total

    eta = h / franjas
    suma = F(0)
    for i in range(franjas):
        u0, u1 = i * eta, (i + 1) * eta
        lo = max(seccion(u0)[0], seccion(u1)[0])
        hi = min(seccion(u0)[1], seccion(u1)[1])
        suma += eta * max(F(0), hi - lo)
    return area_exacta(), suma


peor = F(0)
for h in (F(1, 2), F(984, 1000)):
    for k in range(-8, 9):
        # t recorre posiciones dentro y fuera de [0, h], fuera a distancia < h.
        t = h * F(k, 8) + F(1, 997)
        if not (-h < t < 2 * h):
            continue
        area, suma = perdida_franjas(h, t)
        rho = max(F(0), -t, t - h)
        assert area >= (h - rho)**2 / 2 - F(1, 10**12), (h, t)
        peor = max(peor, (area - suma) / h**2)
assert peor <= F(2, 1000)

# Sección 5: primo de Proth y regla de Ruzsa más corta.
p = 1032973 * 2**50 + 1
assert 1032973 < 2**50 and pow(3, (p - 1) // 2, p) == p - 1
assert m_max < p - 1 and p * (p - 1) < L - 3

print("m/q en", float(pos - eps), float(pos + eps))
print("m >", float(m_min), " L/m^2 <", float(L / m_min**2))
print("error de (2):", float(error), " bajas/q >=", float(bajas))
print("peor pérdida por franjas / h^2:", float(peor))
print("Proth p =", p)
