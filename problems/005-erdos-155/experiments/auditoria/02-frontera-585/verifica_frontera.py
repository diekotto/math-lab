"""Auditoría independiente de los intervalos sin fallo, la frontera de 585 y la cobertura de 587.

Solo biblioteca estándar. No reutiliza código de experiments/. Ejecutar sin -O:

    python3 -B experiments/auditoria/02-frontera-585/verifica_frontera.py
"""

from fractions import Fraction
from itertools import combinations, product
from math import comb, ceil
from pathlib import Path

if not __debug__:
    raise RuntimeError("Ejecutar sin -O.")

EXP = Path(__file__).resolve().parents[2]


def reglas():
    """Comprueba Sidon por diferencias positivas distintas, tamaño y diámetro declarados."""
    sup = {}
    for linea in (EXP / "reglas.txt").read_text().splitlines():
        cab, cuerpo = linea.split(":")
        n, largo = map(int, cab.split())
        a = sorted(map(int, cuerpo.split()))
        assert len(a) == len(set(a)) == n, linea[:20]
        assert a[0] == 0 and a[-1] == largo, linea[:20]
        difs = [y - x for x, y in combinations(a, 2)]
        assert len(set(difs)) == len(difs), f"no es Sidon: {n} marcas"
        sup[n] = largo
    return sup


def filas(ruta):
    """Devuelve {m: [(peso, conjunto de pares)]} a partir de la codificación hexadecimal."""
    salida = {}
    for linea in ruta.read_text().splitlines():
        w, cod = linea.split()
        w = int(w)
        assert w > 0 and str(w) == linea.split()[0]
        m = len(cod)
        pares = {(i, j) for i, c in enumerate(cod) for j in range(i + 1, i + 1 + int(c, 16))}
        assert all(j < m for _, j in pares)
        salida.setdefault(m, []).append((w, pares))
    return salida


def cota(m, lista):
    """Carga de cada hueco g (pares con i <= g < j). Si todas valen D, D*L >= T."""
    cargas = [sum(w for w, pares in lista for i, j in pares if i <= g < j) for g in range(m - 1)]
    d = max(cargas)
    assert min(cargas) == d, (m, cargas)
    t = sum(w * comb(len(pares) + 1, 2) for w, pares in lista)
    return t, d, ceil(Fraction(t, d))


def refuerzo56(lista):
    """Recorrido directo del argumento de las catorce distancias: no hay solución con L = 2420."""
    t, d, _ = cota(56, lista)
    holgura = d * 2420 - t
    w2, w6, w14 = (w for w, _ in lista[:3])
    p2, p6, p14 = (p for _, p in lista[:3])
    assert p2 == {(0, 1), (54, 55)}
    izq6 = {(0, 1), (0, 2), (1, 2)}
    izq14 = {(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (3, 4)}
    espejo = lambda s: s | {(55 - j, 55 - i) for i, j in s}
    assert p6 == espejo(izq6) and p14 == espejo(izq14)
    # e2 = 0 (w2 > holgura), e6 impar >= 1, y entonces e14 = 0 y e6 = 1.
    assert w2 > holgura and w6 <= holgura < 2 * w6 and holgura - w6 < w14
    soluciones = 0
    for a1, b1 in ((1, 2), (2, 1)):
        for a2, b2 in product(range(a1 + 1, 30), range(b1 + 1, 30)):
            if 2 * (a2 + b2) != 22:
                continue
            for a3, a4, b3, b4 in product(range(a2 + 1, 15), range(1, 29), range(b2 + 1, 15), range(1, 29)):
                # Las distancias (0,3) y (3,4) de la fila de catorce deben ser <= 14.
                if not (a3 < a4 <= a3 + 14 and b3 < b4 <= b3 + 14):
                    continue
                izq, der = (0, a1, a2, a3, a4), (0, b1, b2, b3, b4)
                dist = [izq[j] - izq[i] for i, j in izq14] + [der[j] - der[i] for i, j in izq14]
                if sorted(dist) == list(range(1, 15)):
                    soluciones += 1
    assert soluciones == 0
    return holgura


def intervalos(sup, inf):
    libres = []
    # N con G(m-2)+1 <= N y N+3 <= G(m): F(N) >= m-2 y F(N+3) <= m-1.
    for m in sorted(inf):
        if m - 2 in sup:
            libres.append((sup[m - 2] + 1, inf[m] - 3))
    # Fusiona tramos solapados o contiguos.
    libres.sort()
    unidos = [list(libres[0])]
    for a, b in libres[1:]:
        if a <= unidos[-1][1] + 1:
            unidos[-1][1] = max(unidos[-1][1], b)
        else:
            unidos.append([a, b])
    return [tuple(x) for x in unidos if x[0] <= x[1]]


def ausencia99(lista29):
    """Enumera todos los excesos posibles si falta una distancia <= 99 y L <= 587."""
    filas29 = sorted(lista29, key=lambda x: len(x[1]))
    tam = [len(p) for _, p in filas29]
    w = [x for x, _ in filas29]
    assert tam == [2, 6, 8, 57, 83, 108, 128, 132, 157, 175]
    t, d, _ = cota(29, filas29)
    assert (t, d) == (726167, 1242)

    def vec(pares):
        return [sum(1 for i, j in pares if i <= g < j) for g in range(28)]

    v = [vec(p) for _, p in filas29]
    # S6 par y S2 + S128 + S132 par: cada hueco cruza un número par de pares.
    assert all(x % 2 == 0 for x in v[1])
    assert all((v[0][g] + v[6][g] + v[7][g]) % 2 == 0 for g in range(28))
    c5 = (2, 1, 1, 0, 4, 4, 3, 4, 0, 1)
    assert all(sum(c * v[k][g] for k, c in enumerate(c5)) % 5 == 0 for g in range(28))
    minimo = [comb(s + 1, 2) + max(0, s + 1 - 99) for s in tam]
    holgura = 1242 * 587 - sum(a * b for a, b in zip(w, minimo))
    assert holgura == 93
    # Todas las asignaciones de excesos con suma ponderada <= 93 (L < 587 da holgura negativa).
    casos = 0

    def rec(k, resto, e):
        nonlocal casos
        if k == 10:
            s = [m + x for m, x in zip(minimo, e)]
            if s[1] % 2 == 0 and (s[0] + s[6] + s[7]) % 2 == 0 and sum(c * x for c, x in zip(c5, s)) % 5 == 0:
                casos += 1
            return
        for x in range(resto // w[k] + 1):
            rec(k + 1, resto - x * w[k], e + [x])

    rec(0, holgura, [])
    assert casos == 0
    return holgura


def perfiles587():
    """Perfiles (a1,b1) con a1<b1 en L=587 sin ausencias, recorriendo directamente las ocho marcas."""
    margen = 1242 * 587 - 726167
    cuenta = {}
    for a1 in range(1, 12):
        for b1 in range(a1 + 1, 12):
            r1 = margen - 383 * (a1 + b1 - 3)
            if r1 < 0:
                continue
            for a2, b2 in product(range(a1 + 1, 40), range(b1 + 1, 40)):
                e6 = 2 * (a2 + b2) - 21
                if e6 < 0 or 82 * e6 > r1:
                    continue
                for a3, b3 in product(range(a2 + 1, 80), range(b2 + 1, 80)):
                    e8 = a2 + a3 + b2 + b3 - 36
                    if e8 < 0 or 82 * e6 + 74 * e8 > r1:
                        continue
                    difs = [y - x for lado in ((0, a1, a2, a3), (0, b1, b2, b3)) for x, y in combinations(lado, 2)]
                    if len(set(difs)) == 12:
                        cuenta[a1, b1] = cuenta.get((a1, b1), 0) + 1
    return cuenta


def cobertura587():
    res = EXP / "resultados"
    salida = {}
    for ruta in sorted(res.glob("*-587-*.txt")):
        nombre, _, h1, h2, total = ruta.stem.rsplit("-", 4)
        lineas = ruta.read_text().splitlines()[1:]
        lotes = sorted(int(x.split()[4]) for x in lineas)
        ramas = {int(x.split()[7]) for x in lineas}
        perf = {int(x.split()[6]) for x in lineas}
        assert len(ramas) == 1 and len(perf) == 1 and len(set(lotes)) == len(lotes)
        r = ramas.pop()
        cubiertas = sum(int(x.split()[8]) for x in lineas)
        assert all(int(x.split()[8]) == len(range(int(x.split()[4]), r, int(total))) for x in lineas)
        contiguos = lotes == list(range(len(lotes)))
        veinte = sum(int(x.split()[13]) for x in lineas)
        nueve = sum(int(x.split()[14]) for x in lineas)
        salida[nombre, int(h1), int(h2)] = (len(lotes), int(total), contiguos, cubiertas, r, perf.pop(), veinte, nueve)
    return salida


if __name__ == "__main__":
    sup = reglas()
    print("reglas Sidon con diámetro declarado:", sorted(sup.items()))
    fil = filas(EXP / "pesos.txt")
    inf = {}
    for m in sorted(fil):
        t, d, g = cota(m, fil[m])
        inf[m] = g
        print(f"G({m}) >= {g}  (T={t}, D={d})")
    h = refuerzo56(fil[56])
    inf[56] = 2421
    print("refuerzo G(56) >= 2421, holgura en 2420:", h)
    libres = intervalos(sup, inf)
    total = sum(b - a + 1 for a, b in libres)
    print("tramos sin fallo:", libres, "valores:", total, "tramos:", len(libres))
    assert total == 569 and len(libres) == 18
    extra = dict(inf)
    extra.update({31: 678, 35: 882, 44: 1445})
    libres2 = intervalos(sup, extra)
    print("con 678, 882, 1445 (hipótesis de siguientes.md):", sum(b - a + 1 for a, b in libres2))
    print("ausencia hasta 99: holgura", ausencia99(filas(EXP / "pesos29.txt")[29]), "sin soluciones")
    # Frontera: F(585) = 27 si y solo si G(28) = 585; G(28) <= 585 por la regla; G(30) >= inf[30].
    assert sup[28] == 585 and inf[30] > 588 - 1
    p = perfiles587()
    print("perfiles en 587 por pareja (a1,b1):", sorted(p.items()), "total", sum(p.values()))
    for clave, v in cobertura587().items():
        print("587", clave, "lotes %d/%d contiguos=%s ramas %d/%d perfiles %d veinte %d nueve %d" % v)
