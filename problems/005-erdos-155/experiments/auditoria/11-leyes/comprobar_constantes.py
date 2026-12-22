"""Auditoría del bloque «leyes de listas y programa de pares» (partida 005).

Comprueba con aritmética exacta o de alta precisión las constantes decisivas de
proofs/ley.md, akwei.md, nucleos.md, ponderacion.md, ocupacion.md y matrices.md.
No demuestra nada asintótico: solo contrasta desarrollos, identidades y ejemplos.

Uso: python3 comprobar_constantes.py
Solo biblioteca estándar. Termina con código 1 si algún control falla.
"""

from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import product
import math
import random
import sys

getcontext().prec = 80
FALLOS = []


def control(nombre, ok, detalle=""):
    print(f"[{'ok' if ok else 'FALLO'}] {nombre}" + (f" · {detalle}" if detalle else ""))
    if not ok:
        FALLOS.append(nombre)


D = Decimal
C = 2 * D(2).sqrt() / 3  # c = 2*sqrt(2)/3
C2 = C * C               # 8/9


def biseccion(fun, a, b, pasos=400):
    fa = fun(a)
    for _ in range(pasos):
        m = (a + b) / 2
        fm = fun(m)
        if (fm > 0) == (fa > 0):
            a, fa = m, fm
        else:
            b = m
    return (a + b) / 2


def cuarta(y):
    return y.sqrt().sqrt()


# 1. Ejemplo N=3 de akwei.md: momentos admisibles que ninguna ley de conjuntos tiene.
def ejemplo_n3():
    p = [Fraction(1, 2)] * 3
    G = [[Fraction(1, 2) if i == j else Fraction(1, 8) for j in range(3)] for i in range(3)]
    cov = [[G[i][j] - p[i] * p[j] for j in range(3)] for i in range(3)]
    esperado = [[Fraction(3 * (i == j) - 1, 8) for j in range(3)] for i in range(3)]
    control("N=3: Γ-pp^T = (3I-J)/8", cov == esperado)
    # (3I-J)/8 tiene valores propios 0, 3/8, 3/8: x^T(3I-J)x = 3|x|^2-(Σx)^2 >= 0 por Cauchy.
    uno = [1, 1, 1]
    var = sum(cov[i][j] * uno[i] * uno[j] for i in range(3) for j in range(3))
    control("N=3: varianza de |A| = 0 con media 3/2", var == 0 and sum(p) == Fraction(3, 2))
    dif = {d: sum(G[i][i + d] for i in range(3 - d)) for d in (1, 2)}
    sumas = {}
    for s in range(5):
        tot = sum(G[i][s - i] for i in range(3) if 0 <= s - i < 3 and i < s - i)
        if s % 2 == 0 and s // 2 < 3:
            tot += p[s // 2]
        sumas[s] = tot
    control("N=3: diferencias <= 1/4 y sumas <= 5/8",
            max(dif.values()) == Fraction(1, 4) and max(sumas.values()) == Fraction(5, 8),
            f"diferencias {dict((k, str(v)) for k, v in dif.items())}, sumas máx {max(sumas.values())}")
    sa = all(p[i] + p[j] - 1 <= G[i][j] <= min(p[i], p[j]) for i in range(3) for j in range(3) if i != j)
    control("N=3: Sherali–Adams", sa)


# 2. Inversiones de las cotas en N o Y.
def inversiones():
    for Y in (D(10) ** 16, D(10) ** 24, D(10) ** 32):
        y4 = cuarta(Y)
        base = Y.sqrt() + C * y4
        # akwei.md §2: P - c sqrt(P) = sqrt(Y)  =>  P = sqrt(Y) + c Y^{1/4} + 4/9 + O(Y^{-1/4})
        P = biseccion(lambda P: P - C * P.sqrt() - Y.sqrt(), Y.sqrt(), 2 * Y.sqrt())
        r1 = P - base
        # matrices.md: Y = P^2 - 2cP^{3/2} + (16/9)P  =>  resto -> 0
        P2 = biseccion(lambda P: P * P - 2 * C * P * P.sqrt() + D(16) / 9 * P - Y, Y.sqrt(), 2 * Y.sqrt())
        r2 = P2 - base
        # ocupacion.md §5: V(x) = x^2 - 2cx^{3/2} + (17/9)x + K' sqrt(x) = Y  =>  resto -> -1/18
        Kp = D(50)
        x = biseccion(lambda x: x * x - 2 * C * x * x.sqrt() + D(17) / 9 * x + Kp * x.sqrt() - Y,
                      Y.sqrt(), 2 * Y.sqrt())
        r3 = x - base
        print(f"    Y=1e{int(Y.log10())}: akwei {float(r1):+.12f} (4/9={4/9:.12f}); "
              f"16/9 {float(r2):+.3e}; 17/9 {float(r3):+.12f} (-1/18={-1/18:.12f})")
    control("akwei.md §2: sumando 4/9", abs(float(r1) - 4 / 9) < 1e-6)
    control("matrices.md: término lineal 16/9 da resto -> 0", abs(float(r2)) < 1e-6)
    control("ocupacion.md §5: término lineal 17/9 da -1/18", abs(float(r3) + 1 / 18) < 1e-6)


# 3. Desarrollos en n.
def desarrollos():
    for n in (D(10) ** 12, D(10) ** 20):
        t = n.sqrt()
        # ley.md §4: Y = n^2 - 2cn^{3/2} + C'n  =>  sqrt(Y) + cY^{1/4} = n + C'/2 - c^2 + O(n^{-1/2})
        Cp = D(7)
        Y = n * n - 2 * C * n * t + Cp * n
        e = Y.sqrt() + C * cuarta(Y) - n - (Cp / 2 - C2)
        # nucleos.md: n((sqrt n - c)^2 + 1 + B/sqrt n) = n^2 - 2cn^{3/2} + (17/9)n + B sqrt n
        B = D(3)
        e2 = n * ((t - C) ** 2 + 1 + B / t) - (n * n - 2 * C * n * t + D(17) / 9 * n + B * t)
        # ponderacion.md: n((t-c)^2 + 1 - 2c/t + Dc/n) = ... + (17/9)n - 2c sqrt n + Dc
        Dc = D(5)
        e3 = n * ((t - C) ** 2 + 1 - 2 * C / t + Dc / n) - (
            n * n - 2 * C * n * t + D(17) / 9 * n - 2 * C * t + Dc)
        # ley.md §4: 1 - binom(n,2)/C_n con C_n = n^2 - 2cn^{3/2} + O(n)
        Cn = n * n - 2 * C * n * t + D(17) / 9 * n
        e4 = (1 - n * (n - 1) / 2 / Cn) - (D(1) / 2 - C / t)
        print(f"    n=1e{int(n.log10())}: ley {float(e):+.2e}  nucleos {float(e2):+.2e}  "
              f"ponderacion {float(e3):+.2e}  fracción·n {float(e4 * n):+.4f}")
    control("ley.md §4: n + C'/2 - c^2", abs(float(e)) < 1e-6)
    control("nucleos.md: c^2 + 1 = 17/9", abs(float(e2)) < 1e-12 and abs(float(C2) - 8 / 9) < 1e-15)
    control("ponderacion.md: -2c sqrt(n) + D", abs(float(e3)) < 1e-12)
    control("ley.md §4: fracción no cubierta 1/2 - c/sqrt(n) + O(1/n)", abs(float(e4 * n)) < 2)


# 4. Identidad de masa de la medida de referencia y Taylor de ponderacion.md.
def masa_y_taylor():
    n = D(10) ** 10
    S = n - D(12345)
    W = (2 * S).sqrt()
    lam = n / (S + 2 * W / 3)
    M = lam * lam * S
    control("shearer: λ²S = n²/(√S+c)² con W=√(2S)", abs(M - n * n / (S.sqrt() + C) ** 2) < D(10) ** -40)
    # O(1/n): error·n debe estabilizarse al crecer n (no tender a infinito).
    escalas = []
    for e in (10, 14, 20):
        n = D(10) ** e
        t = n.sqrt()
        fila = []
        for Delta in (D(-3), D(-1), D(1) / 2, D(2)):
            S = (t - C) ** 2 + Delta
            M = n * n / (S.sqrt() + C) ** 2
            fila.append(float((M - (n - (1 + C / t) * Delta)) * n))
        escalas.append(fila)
    estable = all(abs(a - b) < 1e-2 for a, b in zip(escalas[1], escalas[2]))
    control("ponderacion.md: M = n - (1+c/t)Δ + O(1/n)", estable,
            "error·n en n=1e20 para Δ=-3,-1,1/2,2: " + ", ".join(f"{v:.4f}" for v in escalas[2]))


# 5. Redondeo con desplazamiento común (akwei.md §1, ocupacion.md §1, limite.md §2).
def redondeo():
    peor = Fraction(0)
    q = 48  # θ y x en una malla fina de medida exacta por tramos
    for a in range(0, 6 * q, 7):
        t = Fraction(a, q)
        for x in (Fraction(0), Fraction(5, 17), Fraction(2, 3)):
            # medida exacta de θ∈[0,1) con floor(x+t+θ)-floor(x+θ)=d: puntos de corte en {−x}, {−x−t}
            cortes = sorted({Fraction(0), Fraction(1), (-x) % 1, (-x - t) % 1})
            medida = {}
            for i in range(len(cortes) - 1):
                th = (cortes[i] + cortes[i + 1]) / 2
                d = math.floor(x + t + th) - math.floor(x + th)
                medida[d] = medida.get(d, 0) + cortes[i + 1] - cortes[i]
            for d, m in medida.items():
                peor = max(peor, abs(m - max(Fraction(0), 1 - abs(t - d))))
    control("redondeo común: P(d) = (1-|t-d|)_+", peor == 0)


# 6. Desigualdad (2) de ocupacion.md con enumeración exacta.
def covarianza(casos=3000, semilla=20261222):
    rnd = random.Random(semilla)
    peor = None
    for _ in range(casos):
        k = rnd.randint(1, 4)
        t = []
        for _ in range(k):
            ti = Fraction(rnd.randint(0, 6), 96)
            tj = Fraction(rnd.randint(0, 6), 96)
            t.append((ti, tj))
        ui = sum(a for a, _ in t)
        uj = sum(b for _, b in t)
        if ui > Fraction(1, 4) or uj > Fraction(1, 4):
            continue
        vi = 1 - math.prod((1 - a for a, _ in t), start=Fraction(1))
        vj = 1 - math.prod((1 - b for _, b in t), start=Fraction(1))
        bi = (ui - vi) / (1 - vi)
        bj = (uj - vj) / (1 - vj)
        # cada marca cae en i, en j o fuera; enumeración exacta
        p_ninguna = math.prod((1 - a - b for a, b in t), start=Fraction(1))
        p_no_i = math.prod((1 - a for a, _ in t), start=Fraction(1)) * (1 - bi)
        p_no_j = math.prod((1 - b for _, b in t), start=Fraction(1)) * (1 - bj)
        p_no_ij = p_ninguna * (1 - bi) * (1 - bj)
        p_ij = 1 - p_no_i - p_no_j + p_no_ij
        assert 1 - p_no_i == ui and 1 - p_no_j == uj
        Dij = sum(a * b for a, b in t)
        cota = ui * uj - (1 - 2 * (ui + uj)) * Dij
        holgura = cota - p_ij
        peor = holgura if peor is None or holgura < peor else peor
    control("ocupacion.md (2): Pr(i,j∈A) <= u_i u_j - (1-2(u_i+u_j)) D_ij", peor >= 0,
            f"holgura mínima {float(peor):.3e}")


# 7. Datos publicados de Akwei (limit_vector_smoothing.pdf, 16 nov 2026, tabla 5): ĥ2(N) exacto por SDP.
def tabla_akwei():
    tabla = {20: 6.4291, 32: 7.9189, 40: 8.7405, 50: 9.6469, 64: 10.7568, 80: 11.8671,
             100: 13.0938, 120: 14.1959, 140: 15.2037, 160: 16.1372, 180: 17.0104}
    c = 2 * math.sqrt(2) / 3
    print("    N    ĥ2(N) - (√Y + cY^{1/4}),  Y=N-1")
    previo = None
    creciente = True
    for N, v in tabla.items():
        Y = N - 1
        exceso = v - (math.sqrt(Y) + c * Y ** 0.25)
        print(f"    {N:4d}  {exceso:+.4f}")
        if previo is not None and exceso < previo:
            creciente = False
        previo = exceso
    # No es un fallo: matrices.md solo afirma <1/5 desde Y>=2^22 y o(1) asintótico.
    print(f"    (aviso) exceso creciente en todo el rango: {creciente}; último {previo:+.4f} < 1/5")


# 8. Fracciones de efectiva.md §4–5 que matrices.md §3 hereda.
def efectiva():
    a, dl, c = Fraction(7, 4), Fraction(1, 8), Fraction(1, 4)
    b = 2 + dl / 2
    I1 = b ** 4 / (12 * a * a)
    I2 = b ** 7 / (63 * a ** 4)
    resto = (Fraction(1177, 2000) - I1 / 8) ** 2 - I2 * (1 + (2 + dl) / 64)
    control("efectiva.md: I1/8 = 395307/6422528", I1 / 8 == Fraction(395307, 6422528))
    control("efectiva.md: residuo = 253954587732967/4511594708992000000 > 0",
            resto == Fraction(253954587732967, 4511594708992000000))
    final = Fraction(4, 9) - c - a / 3 + Fraction(1, 20000) + Fraction(1177, 2000)
    control("efectiva.md: margen final 61/180000", Fraction(1, 5) - final == Fraction(61, 180000))


if __name__ == "__main__":
    efectiva()
    ejemplo_n3()
    inversiones()
    desarrollos()
    masa_y_taylor()
    redondeo()
    covarianza()
    tabla_akwei()
    if FALLOS:
        print("Fallos:", ", ".join(FALLOS))
        sys.exit(1)
    print("Todos los controles pasan.")
