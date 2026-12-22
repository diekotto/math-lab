"""Cotas racionales por pesos de listas y por costes de diferencias."""

from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Ejecutar sin -O.")


def cotas(n, pesos, salida):
    k = len(pesos)-1
    s = comb(n, 2)
    marcas, listas, minimo = map(int, salida.split())
    assert k == 70 and n == marcas and listas == comb(k+n-1, n-1)
    assert min(pesos) >= 0 and minimo > 0
    dual = Fraction(2*sum(pesos)-pesos[0]-pesos[-1], 2*k*minimo)
    d = sum(max(0, a-2*b+c) for a, b, c in zip(pesos, pesos[1:], pesos[2:]))
    correccion = (Fraction(pesos[0]-pesos[-1], 2)-Fraction(k*d, 8*s))*s/minimo
    assert correccion == (Fraction(6734800, 9999997) if n == 6 else Fraction(32117925, 39999992))
    cargas = [0]*(k+1)
    masa = 0
    for fila in Path(__file__).with_name(f"malla-{n}.txt").read_text().splitlines():
        p, *a = map(int, fila.split())
        assert len(a) == n and p > 0 and a == sorted(a) and a[0] == 0 and a[-1] <= k
        masa += p
        for x, y in combinations(a, 2):
            cargas[y-x] += p
    escala = max(2*cargas[0], max(cargas))
    assert all(c < escala for c in cargas[1:n])
    primal = Fraction(masa, escala*(k+1))
    inferior, superior = 1-s*dual, 1-s*primal
    print(n, listas, minimo, masa, escala, inferior, superior)
    assert 0 < inferior <= superior < 1
    lo, hi = (22364, 29395) if n == 6 else (63112, 69957)
    assert Fraction(lo, 10**6) < inferior and superior < Fraction(hi, 10**6)


if __name__ == "__main__":
    with TemporaryDirectory() as carpeta:
        programa = Path(carpeta)/"malla"
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Werror",
                        "-pedantic", Path(__file__).with_suffix(".cpp"), "-o", programa],
                       check=True, timeout=60)
        datos = Path(__file__).with_name("malla-dual.txt").read_text()
        control = subprocess.run([programa], input=datos, stdout=subprocess.PIPE,
                                 check=True, text=True, timeout=120)
        for n, fila, linea in zip((6, 7), datos.splitlines(), control.stdout.splitlines(),
                                  strict=True):
            cotas(n, list(map(int, fila.split())), linea)
