"""Auditoría independiente de las comprobaciones baratas del bloque de separaciones.

Uso, desde cualquier carpeta:
    python3 -B experiments/auditoria/01-separaciones/comprobaciones.py

No importa nada de los programas auditados. Solo lee el archivo de
certificados triangulos.txt para comprobarlo por otra vía.
"""

from fractions import Fraction
from itertools import combinations
from math import ceil, comb
from pathlib import Path
import random

AQUI = Path(__file__).resolve().parent
CERTIFICADOS = AQUI.parent.parent / "triangulos.txt"


def es_sidon(t):
    d = [y - x for x, y in combinations(sorted(t), 2)]
    return len(set(d)) == len(d) and min(d) > 0


def diferencias(t):
    return {y - x for x, y in combinations(t, 2)}


# 1. Reglas testigo citadas en las pruebas.
TESTIGOS = [
    (0, 1, 3), (0, 1, 4, 6), (0, 1, 4, 10, 12), (0, 1, 4, 10, 12, 17),
    (0, 1, 4, 10, 18, 23, 25), (0, 1, 4, 9, 15, 22, 32, 34),
    (0, 1, 5, 12, 25, 27, 35, 41, 44),
    (0, 1, 6, 10, 23, 26, 34, 41, 53, 55),
    (0, 1, 4, 13, 28, 33, 47, 54, 64, 70, 72),
    (0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85),
    (0, 2, 5, 25, 37, 43, 59, 70, 85, 89, 98, 99, 106),
    (0, 2, 14, 21, 29, 32, 45, 49, 54, 55),
    (0, 3, 14, 16, 20, 41, 48, 53, 63, 71, 72),
    (0, 4, 6, 20, 35, 52, 59, 77, 78, 86, 89, 99, 122, 127),
    (0, 3, 11, 13, 28, 44, 76, 83, 112, 113, 118, 132, 136, 158, 170, 179),
    (0, 24, 30, 43, 55, 71, 75, 89, 104, 125, 127, 162, 167, 189, 206, 215,
     272, 275, 282, 283),
    (0, 1, 6, 19, 22, 26, 34, 36), (-2, 0, 1, 6, 15, 19, 26),
]
# Longitudes óptimas publicadas (OEIS A003022), para contrastar testigos.
OPTIMOS = {1: 0, 2: 1, 3: 3, 4: 6, 5: 11, 6: 17, 7: 25, 8: 34, 9: 44, 10: 55,
           11: 72, 12: 85, 13: 106, 14: 127, 15: 151, 16: 177, 17: 199,
           18: 216, 19: 246, 20: 283}


def testigos():
    for t in TESTIGOS:
        assert es_sidon(t), t
    print("1. testigos de Sidon:", len(TESTIGOS), "correctos")
    for t in TESTIGOS[:16]:
        n = len(t)
        print(f"   {n} marcas, diámetro {t[-1]-t[0]}, óptimo publicado {OPTIMOS[n]}")


# 2. Cotas inferiores de diámetro por rangos 1 y 2, y por rangos 1 a 4.
def cota_r2(j):
    return ceil(Fraction((2 * j - 3) * (2 * j - 2), 2 * 3) + 1)


def cota_r4(j):
    return ceil(Fraction((4 * j - 10) * (4 * j - 9), 20))


def cotas():
    r2 = {j: cota_r2(j) for j in range(8, 16)}
    print("2. cota rangos 1-2:", r2)
    assert r2[9] == 41 and r2[10] == 52 and r2[11] == 65 and r2[12] == 78
    assert r2[13] == 93 and r2[14] == 110 and r2[15] == 127
    # Fallos con índice final j exigen G_j - G_{j-1} = 2.
    sup = {8: 34, 9: 44, 10: 55, 11: 72, 12: 85, 13: 106, 14: 127, 16: 179, 20: 283}
    for j in range(9, 15):
        assert max(r2[j], comb(j, 2)) - sup[j - 1] > 2, j
    print("   índices finales 9 a 14 imposibles: correcto")
    # Tabla de índices pequeños de triangulos.md.
    tabla = {}
    for t in range(6, 11):
        fila = {"N1=1": cota_r4(2 * t + 9) - 3}
        for a, b in ((13, 14), (15, 16), (17, 20)):
            if a <= 2 * t:
                fila[f"{a}-{b}"] = cota_r4(a + 2 * t - 2) - sup[b]
        tabla[t] = fila
    print("   tabla índices pequeños:", tabla)
    return tabla


# 3. Cuatro puntas: enumeración propia por fuerza bruta acotada.
def puntas():
    """Mínimos de R y R+T con las restricciones citadas en triangulos.md."""
    res = {}
    for separado in (False, True):
        tope = 84 if separado else 77
        min_r = None
        iguales = []
        # R = 4d + 2S y R + T >= R + 39; basta R <= tope - 39.
        for d in range(1, 12):
            for g0 in range(1, 15):
                for g1 in range(g0 + 1, 15):
                    for g2 in range(1, 15):
                        for g3 in range(g2 + 1, 15):
                            g = (g0, g1, g2, g3)
                            if len(set(g)) < 4:
                                continue
                            if separado != ({g0, g2} == {1, 2}):
                                continue
                            r = 4 * d + 2 * sum(g)
                            if r > tope - 39:
                                continue
                            ocho = {0, g0, g1, g0 + g1, d, d + g2, d + g3, d + g2 + g3}
                            if len(ocho) < 8:
                                continue
                            min_r = r if min_r is None else min(min_r, r)
                            # Terceras marcas: z_i = g_i + h_i, h_i >= 1.
                            presupuesto = tope - r - sum(g)  # suma de h_i
                            for h in hs(presupuesto):
                                z = tuple(x + y for x, y in zip(g, h))
                                doce = set(g) | set(h) | set(z)
                                if len(doce) < 12:
                                    continue
                                cr = {u + x + y for i, u in ((0, 0), (2, d))
                                      for x in (0, g[i], z[i]) for y in (0, g[i + 1], z[i + 1])}
                                if len(cr) < 18:
                                    continue
                                iguales.append((r + sum(z), d, g, z))
        res[separado] = (min_r, sorted(iguales))
    return res


def hs(presupuesto, prefijo=()):
    if len(prefijo) == 4:
        yield prefijo
        return
    for x in range(1, presupuesto - (3 - len(prefijo)) + 1):
        yield from hs(presupuesto - x, prefijo + (x,))


# 4. Certificados: identidad comprobada evaluando en reglas aleatorias.
def excesos(reglas, filas, D):
    """Evalúa directamente cada término a partir de las posiciones."""
    largo, corto = reglas
    d = D - (corto[-1] - corto[0])
    e2 = d - 1 + (D - (largo[-1] - largo[0]))  # en reglas reales el segundo término es 0
    cr = 0
    for t in reglas:
        for i in (0, 1):
            for j in (len(t) - 2, len(t) - 1):
                cr += D - (t[j] - t[i])
    e8 = cr - 28
    cortas = 0
    for t in reglas:
        for grupo in (t[:3], t[-3:]):
            cortas += sum(y - x for x, y in combinations(grupo, 2))
    e12 = cortas - 78
    es = []
    for w, cifras in filas:
        suma, k = 0, 0
        for t in reglas:
            for i, c in enumerate(cifras):
                for j in range(i + 1, i + c + 1):
                    suma += t[j] - t[i]
                    k += 1
        es.append((w, suma - comb(k + 1, 2)))
    return e2, e8, e12, es


def certificados(semilla=1):
    azar = random.Random(semilla)
    salida = {}
    for linea in CERTIFICADOS.read_text().splitlines():
        p, q, r, *resto = linea.split()
        p, q, r = int(p), int(q), int(r)
        assert p >= 0 and r >= 0 and q >= 2 * r
        filas = []
        for f in resto:
            w, c = f.split(":")
            filas.append((int(w), [int(x) for x in c]))
            assert int(w) > 0
        n = len(filas[0][1])
        for _, c in filas:
            assert len(c) == n and all(i + x < n for i, x in enumerate(c))
        # Ajuste de f y B por dos evaluaciones y comprobación en 60 más.
        valores = []
        for _ in range(62):
            reglas = [sorted(azar.sample(range(10**6), n)) for _ in range(2)]
            D = reglas[0][-1] - reglas[0][0]
            e2, e8, e12, es = excesos(reglas, filas, D)
            lhs = p * e2 + q * e8 + r * e12 + sum(w * e for w, e in es)
            valores.append((D, lhs))
        (D1, l1), (D2, l2) = valores[:2]
        f = Fraction(l1 - l2, D1 - D2)
        B = f * D1 - l1
        assert all(lhs == f * D - B for D, lhs in valores), n
        assert f == 2 * p + 8 * q
        base = ceil(B / f)
        general = ceil((B + 4 * q + 12 * r) / f)
        separado = ceil((B + p + 8 * q + 18 * r) / f)
        salida[n] = (int(f), int(B), base, general, separado)
    return salida


# 5. Prolongaciones de las puntas forzadas (anteriores.md).
def anteriores(limite=300):
    a = (0, 1, 5, 32, 52, 70, 100, 111, 114, 124)
    b = (0, 2, 8, 17, 42, 63, 75, 91, 98, 120)
    assert es_sidon(a) and es_sidon(b)
    fijas = diferencias(a) | diferencias(b)
    assert len(fijas) == 90 and set(range(1, 19)) <= fijas

    def colas(t, k):
        out = []

        def rec(cola, usadas):
            if len(cola) == k:
                out.append((cola, usadas))
                return
            ult = (t + cola)[-1]
            for x in range(ult + 1, limite + 1):
                nuevas = {x - y for y in t + cola}
                if nuevas & usadas:
                    continue
                rec(cola + (x,), usadas | nuevas)

        rec((), set(fijas))
        return [(c, u - fijas) for c, u in out]

    resultado = {}
    for k, umbral in ((1, 227), (2, 258)):
        izq, der = colas(a, k), colas(b, k)
        print(f"   {k} marca(s): colas izquierdas con máximo < {umbral}:",
              [c for c, _ in izq if c[-1] < umbral][:20])
        print(f"   {k} marca(s): colas derechas con máximo < {umbral}:",
              [c for c, _ in der if c[-1] < umbral][:20])
        mejor = None
        pares = []
        for x, u in izq:
            for y, v in der:
                if u & v:
                    continue
                aa, bb = a + x, b + y
                s = len(a) - 1 + k
                c = max(aa[i] + bb[s - i] for i in range(s + 1))
                pares.append((c, max(aa[-1], bb[-1]), x, y))
        pares.sort()
        resultado[k] = pares[:3], sum(1 for p in pares if p[0] == pares[0][0])
    return resultado


# 6. Obstrucción de un traslado (cambio.md), por otra vía.
def cambio():
    """Reglas con extremos 0,1,...,L-2,L; ¿alguna baja doble más un alta da
    m-1 marcas de Sidon con diámetro <= L-3? Recorre todas las bajas dobles
    y todas las altas en [-L, 2L], sin usar el análisis de casos."""
    reglas = []

    def rec(t, L, m):
        if len(t) == m - 2:
            r = t + (L - 2, L)
            if es_sidon(r):
                reglas.append(r)
            return
        for x in range(t[-1] + 1, L - 2):
            if es_sidon(t + (x,)):
                rec(t + (x,), L, m)

    for L in range(6, 37):
        for m in range(4, 10):
            if comb(m, 2) <= L:
                rec((0, 1), L, m)
    resisten = []
    for a in reglas:
        L = a[-1]
        ok = False
        for quita in combinations(range(len(a)), 2):
            b = [x for i, x in enumerate(a) if i not in quita]
            for x in range(-L, 2 * L + 1):
                if x in b:
                    continue
                c = sorted(b + [x])
                if c[-1] - c[0] <= L - 3 and es_sidon(c):
                    ok = True
                    break
            if ok:
                break
        if not ok:
            resisten.append(a)
    A = (0, 1, 6, 19, 22, 26, 34, 36)
    filas = {}
    for quita in ((0, 36), (0, 1), (34, 36)):
        b = [x for x in A if x not in quita]
        filas[quita] = [x for x in range(b[-1] - 33, b[0] + 34)
                        if x not in b and es_sidon(b + [x])]
    return len(reglas), resisten, filas


if __name__ == "__main__":
    n, resisten, filas = cambio()
    print("6. cambio: reglas", n, "; resisten", resisten, "; supervivientes", filas)
    testigos()
    cotas()
    for sep, (mr, ig) in puntas().items():
        print(f"3. puntas separado={sep}: min R={mr}; mínimos de R+T:",
              ig[:5], "total", len(ig))
    for n, fila in certificados().items():
        print("4. certificado n =", n, "(f, B, base, general, separado) =", fila)
    for k, (mejores, cuantos) in anteriores().items():
        print(f"5. prolongación con {k} marca(s): tres mejores (C, max, colas) =",
              mejores, "; parejas con el mínimo:", cuantos)
