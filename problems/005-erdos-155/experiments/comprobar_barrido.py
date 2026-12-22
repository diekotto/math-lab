"""Verifica los perfiles, el reparto de lotes y el acuerdo entre los dos árboles."""

from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import sys

from ausencia import comprueba

if not __debug__:
    raise RuntimeError("Ejecutar sin -O.")

RAIZ = Path(__file__).parent


def perfiles(largo):
    def diferencias(t):
        return {y-x for x, y in combinations(t, 2)}

    margen = 1242*largo - 726167
    listas = [(0, a, b, c) for a, b, c in combinations(range(1, 65), 3)
              if a <= 9 and b <= 28 and b+c <= 75 and len(diferencias((0, a, b, c))) == 6]
    salida = Counter()
    por_segunda = {b: [] for b in range(1, 29)}
    for t in listas:
        por_segunda[t[2]].append((t, diferencias(t)))
    for a in listas:
        ini = diferencias(a)
        for i in range(max(1, 11-a[2]), 29-a[2]):
            u = i + a[2]
            base = 82*(2*u-21)
            if base > margen:
                break
            for b, dif in por_segunda[i]:
                if a[1] >= b[1]:
                    continue
                v = u + a[3] + b[3]
                if v >= 36 and base + 383*(a[1]+b[1]-3) + 74*(v-36) <= margen and ini.isdisjoint(dif):
                    salida[a[1], b[1]] += 1
    return salida


def resumen(nombre, largo, perfiles):
    firma = sha256((RAIZ / (nombre+".cpp")).read_bytes()).hexdigest()
    grupos = {}
    cuentas = []
    for ruta in sorted((RAIZ/"resultados").glob(f"{nombre}-{largo}-*.txt")):
        cabecera, *filas = ruta.read_text().splitlines()
        assert cabecera == f"# {nombre}.cpp {firma}"
        _, n, a, b, total = ruta.stem.split("-")
        n, a, b, total = map(int, (n, a, b, total))
        assert n == largo and total > 0 and len(filas) == total, ruta
        assert (a, b) not in grupos
        for lote, fila in enumerate(filas):
            r = tuple(map(int, fila.split()))
            assert len(r) == 16 and min(r) >= 0
            assert r[:6] == (n, n+1, a, b, lote, total)
            assert r[8] == len(range(lote, r[7], total))
            assert r[6:8] == grupos.setdefault((a, b), r[6:8])
            assert r[12] >= r[13] >= r[14]
            cuentas.append(r)
    if (0, 0) in grupos:
        assert len(grupos) == 1 and grupos[0, 0][0] == sum(perfiles.values())
    else:
        assert {k: v[0] for k, v in grupos.items()} == dict(perfiles), grupos
    suma = sum(r[8] for r in cuentas)
    assert suma == sum(v[1] for v in grupos.values())
    return suma, *(sum(r[i] for r in cuentas) for i in (12, 13, 14)), sum(r[15] for r in cuentas) % 2**64


def cotejar(largo):
    cuenta = perfiles(largo)
    print(largo, sum(cuenta.values()), sorted(cuenta.items()), flush=True)
    a = resumen("barrido", largo, cuenta)
    b = resumen("contraste_barrido", largo, cuenta)
    assert a == b, (a, b)
    print(largo, *a, flush=True)


if __name__ == "__main__":
    comprueba()
    for arg in sys.argv[1:] or ("585", "586", "587"):
        cotejar(int(arg))
