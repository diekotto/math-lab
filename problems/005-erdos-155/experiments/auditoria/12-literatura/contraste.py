"""Contraste de las cifras externas que usa la partida 005 (bloque de literatura).

Uso, desde cualquier carpeta:
    python3 -B experiments/auditoria/12-literatura/contraste.py [rulers-all-00]

El argumento opcional es el archivo descomprimido de
https://cube20.org/golomb/rulers-all-00.zip (Rokicki y Dogon). Si se da,
se comprueba que experiments/reglas.txt copia exactamente sus filas.

Las constantes externas se copiaron a mano el 22 de diciembre de 2026 de:
- OEIS A003022 (https://oeis.org/A003022/list), longitudes óptimas hasta 28 marcas.
- Shearer, Electron. J. Combin. 6 (1999) R31, tabla 1, columna I=2, J=10..20.
- Leaps in Bounds (29 y 30 marcas) y Few Shots P014 (587 para 29).
No importa nada de los programas auditados. Solo biblioteca estándar.
"""

from itertools import combinations
from math import asinh, ceil, exp, floor, isqrt, log, sqrt
from pathlib import Path
import sys

AQUI = Path(__file__).resolve().parent
REGLAS = AQUI.parent.parent / "reglas.txt"

# a(m) = longitud óptima de una regla de m marcas, m = 2..28 (OEIS A003022).
A003022 = [1, 3, 6, 11, 17, 25, 34, 44, 55, 72, 85, 106, 127, 151, 177,
           199, 216, 246, 283, 333, 356, 372, 425, 480, 492, 553, 585]
G = {m: a for m, a in zip(range(2, 29), A003022)}
G[1] = 0


def es_sidon(t):
    d = [y - x for x, y in combinations(t, 2)]
    return len(set(d)) == len(d) and min(d) > 0


def F(n):
    # F(N) >= m si y solo si N >= J_m = G(m) + 1. Válido mientras F(N) <= 28.
    return max(m for m in G if G[m] + 1 <= n)


fallos = []

# 1. Fallos de paso tres por debajo de 585 a partir de A003022.
# F(N+3) solo se conoce si N+3 <= G(29), y G(29) >= 587, así que N+3 <= 587.
for n in range(1, 585):
    if F(n + 3) >= F(n) + 2:
        fallos.append(n)
print("1. Fallos con 1 <= N <= 584 según A003022:", fallos)
assert fallos == [1]
# En N = 585: F(585) = 27 y F(588) >= 29 si y solo si G(29) <= 587.
# Con G(29) >= 587 (Few Shots, usando G(28) = 585 y huecos extremos distintos),
# el fallo en 585 equivale a G(29) = 587.
assert F(585) == 27 and F(586) == 28
print("   F(585) = 27, F(586) = 28; fallo en 585 <=> G(29) = 587")

# 2. Reglas de experiments/reglas.txt.
filas = [l for l in REGLAS.read_text().splitlines() if l.strip()]
cotas_sup = {}
for fila in filas:
    cab, marcas = fila.split(":")
    m, largo = map(int, cab.split())
    t = list(map(int, marcas.split()))
    assert len(t) == m and t[0] == 0 and t[-1] == largo and es_sidon(t), fila[:20]
    cotas_sup[m] = largo
assert cotas_sup[28] == G[28]
print("2. reglas.txt:", len(filas), "reglas de Sidon con el tamaño y la longitud declarados;",
      "la de 28 marcas mide", cotas_sup[28], "= A003022(28)")
if len(sys.argv) > 1:
    archivo = {}
    for l in Path(sys.argv[1]).read_text().splitlines():
        if ":" in l:
            archivo.setdefault(int(l.split()[0]), set()).add(l.strip())
    for fila in filas:
        assert fila.strip() in archivo[int(fila.split()[0])], fila[:20]
    print("   Todas las filas coinciden literalmente con rulers-all-00")
    # La regla óptima de 28 de distributed.net (23-11-2022) es la reflejada.
    dnet = [0, 3, 15, 41, 66, 95, 97, 106, 142, 152, 220, 221, 225, 242, 295, 330,
            338, 354, 382, 388, 402, 415, 486, 504, 523, 546, 553, 585]
    r28 = list(map(int, filas[0].split(":")[1].split()))
    assert sorted(585 - x for x in r28) == dnet
    print("   La regla de 28 es la reflejada de la anunciada por distributed.net")

# 3. Ventanas sin fallos de proofs/intervalos.md con las cotas de reglas.txt
# (superiores) y la tabla de pesos (inferiores), incluida G(56) >= 2421.
T_D = {30: (6841482, 10864, 630), 31: (434337, 642, 677), 32: (935271, 1290, 726),
       33: (21020502, 27116, 776), 34: (15849646, 19162, 828), 35: (6333027, 7190, 881),
       37: (7830427, 7882, 994), 38: (317837, 302, 1053), 39: (37792829, 33950, 1114),
       40: (85380076, 72620, 1176), 42: (6220185, 4762, 1307), 43: (194969433, 141882, 1375),
       44: (149851961, 103786, 1444), 45: (71776549, 47368, 1516), 48: (232399155, 133530, 1741),
       49: (152577075, 83878, 1820), 50: (142628393, 75090, 1900), 51: (1404536733, 708782, 1982),
       56: (3572963610, 1476502, 2420)}
cotas_inf = {}
for m, (t, d, g) in T_D.items():
    assert -(-t // d) == g, m
    cotas_inf[m] = g
cotas_inf[56] = 2421
cotas_inf[29] = 587
for m in cotas_inf:
    if m in cotas_sup:
        assert cotas_inf[m] <= cotas_sup[m], m
valores = set()
for m in range(30, 57):
    if m - 2 in cotas_sup and m in cotas_inf:
        valores |= set(range(cotas_sup[m - 2] + 1, cotas_inf[m] - 3 + 1))
ventanas = sum(1 for n in valores if n - 1 not in valores)
print("3. Ventanas certificadas:", ventanas, "con", len(valores), "valores; desde", min(valores))
# Cifras externas a 22-12-2026: G(29) in [587, 623], G(30) in [631, 680].
assert cotas_sup[29] == 623 and cotas_sup[30] == 680 and cotas_inf[30] == 630

# 4. Tabla 1 de Shearer (I=2) frente a la columna «General» de triangulos.md.
shearer = [132, 161, 194, 229, 268, 311, 356, 405, 457, 512, 571]
general = [132, 162, 194, 230, 269, 311, 357, 406, 458, 513, 572]
mejoras = [j for j, s, g in zip(range(10, 21), shearer, general) if g > s]
print("4. Entradas de Shearer (I=2) mejoradas:", len(mejoras), "J =", mejoras)
assert len(mejoras) == 8

# 5. Constante c_* del teorema 1 del manuscrito de separación.
v = asinh(1 / sqrt(2))
gamma_e = 0.57721566490153286
c = 3.5 + 2 * log(2) - 4 * v - exp(-4 * v) + 4 * (gamma_e - 1.25 + log(2))
print("5. c_* =", round(c, 9))
assert abs(c - 2.262033) < 1e-6

# 6. Ejemplo N = 2^30 de sidon.tex: sumandos 1/5 frente a 4/9.
N = 2 ** 30
base = sqrt(N) + 2 * sqrt(2) / 3 * N ** 0.25
print("6. N = 2^30:", floor(base + 1 / 5), floor(base + 4 / 9))
assert (floor(base + 1 / 5), floor(base + 4 / 9)) == (32938, 32939) and isqrt(N) ** 2 == N
print("Todo coincide.")
