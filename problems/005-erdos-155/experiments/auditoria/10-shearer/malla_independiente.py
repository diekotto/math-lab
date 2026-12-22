"""Contraste independiente de los certificados de proofs/malla.md (seis y siete marcas).

Uso, desde cualquier directorio:  python3 -B experiments/auditoria/10-shearer/malla_independiente.py
Lee los datos de experiments/ sin modificarlos y compila minimo_malla.cpp en una carpeta temporal.
"""

from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parent.parent
K = 70


def cargas(n):
    """Pesos enteros por lista y cargas C_j de cada distancia j."""
    c = [0] * (K + 1)
    masa = 0
    for fila in (DATOS / f"malla-{n}.txt").read_text().split("\n"):
        if not fila.strip():
            continue
        p, *a = map(int, fila.split())
        assert len(a) == n and p > 0 and a == sorted(a) and a[0] == 0 and a[-1] <= K
        masa += p
        for x, y in combinations(a, 2):
            c[y - x] += p
    return masa, c


def suma_q(w, U):
    """Suma exacta de q(d/U), d=1..U, con q la interpolación lineal de w en j/70."""
    total = Fraction(0)
    for d in range(1, U + 1):
        t = Fraction(K * d, U)
        j = int(t)
        f = t - j
        total += w[j] if f == 0 else (1 - f) * w[j] + f * w[j + 1]
    return total


def comprobar(n, w, minimo):
    s = comb(n, 2)
    m = minimo
    # Cota superior de alpha_n por el dual: sum b_j w_j / (K m), b_0=b_K=1/2.
    alfa_sup = Fraction(2 * sum(w) - w[0] - w[K], 2 * K * m)
    inferior = 1 - s * alfa_sup
    # Cota inferior de alpha_n por el primal: P/((K+1) L) con 2C_0<=L y C_j<=L.
    P, c = cargas(n)
    L = max(2 * c[0], max(c))
    alfa_inf = Fraction(P, (K + 1) * L)
    superior = 1 - s * alfa_inf
    holgura = min(Fraction(L - c[j], (n - j) * L) for j in range(1, n))
    print(f"n={n}: m={m} P={P} L={L} C_0..C_{n-1}={c[:n]}")
    print(f"  inferior={inferior} ~ {float(inferior):.9f}  superior={superior} ~ {float(superior):.9f}")
    print(f"  peso máximo admisible para la lista 0..n-1 (en unidades de L): {holgura} ~ {float(holgura):.6f}")
    # Corrección para diámetro finito: comparar la fórmula cerrada con la suma exacta.
    E = w[0] - w[K]
    Dp = sum(max(0, w[j + 1] - 2 * w[j] + w[j - 1]) for j in range(1, K))
    integral = Fraction(2 * sum(w) - w[0] - w[K], 2 * K)
    corr = (Fraction(E, 2) - Fraction(K * Dp, 8 * s)) * s / m
    print(f"  (E,D)=({E},{Dp})  correccion*U={corr}")
    peor = None
    for U in list(range(s, 400)) + [997, 1000, 4096, 9999]:
        exacta = suma_q(w, U)
        r = [Fraction(j * U, K) - (j * U) // K for j in range(1, K)]
        formula = U * integral - Fraction(E, 2) + Fraction(K, 2 * U) * sum(
            (w[j + 1] - 2 * w[j] + w[j - 1]) * r[j - 1] * (1 - r[j - 1]) for j in range(1, K))
        assert exacta == formula, U
        lam = 1 - s * exacta / (m * U)  # cota inferior directa de lambda_n(U)
        assert lam >= inferior + corr / U, U
        margen = lam - inferior - corr / U
        peor = margen if peor is None else min(peor, margen)
    print(f"  formula exacta y lambda_n(U) >= inferior + corr/U en todos los U probados (margen mínimo {float(peor):.3e})")
    return inferior, superior


def main():
    filas = (DATOS / "malla-dual.txt").read_text().split("\n")
    pesos = [list(map(int, f.split())) for f in filas if f.strip()]
    assert [len(p) for p in pesos] == [K + 1, K + 1] and all(x >= 0 for p in pesos for x in p)
    with TemporaryDirectory() as carpeta:
        exe = Path(carpeta) / "minimo"
        subprocess.run(["c++", "-std=c++20", "-O2", str(AQUI / "minimo_malla.cpp"), "-o", str(exe)],
                       check=True, timeout=120)
        entrada = "".join(f"{n} {' '.join(map(str, w))}\n" for n, w in zip((6, 7), pesos))
        salida = subprocess.run([exe], input=entrada, capture_output=True, text=True,
                                check=True, timeout=1500).stdout.split("\n")
    for n, w, linea in zip((6, 7), pesos, salida):
        datos = list(map(int, linea.split()))
        assert datos[0] == n and datos[1] == comb(K + n - 1, n - 1)
        minimo, testigo = datos[2], datos[3:]
        assert sum(w[y - x] for x, y in combinations(testigo, 2)) == minimo
        print(f"n={n}: {datos[1]} listas, mínimo {minimo} en {testigo}")
        comprobar(n, w, minimo)


if __name__ == "__main__":
    main()
