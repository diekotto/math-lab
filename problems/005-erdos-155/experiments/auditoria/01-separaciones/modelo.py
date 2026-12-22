"""Auditoría independiente del modelo de recortes para dos a cinco fallos.

Lee las parejas que produce pares.cpp (en la carpeta de datos indicada) y
calcula sin usar los programas auditados:
  * el menor máximo de las dos listas para 4, 6 y 8 marcas,
  * los conjuntos de separaciones compatibles con el modelo para 2, 3 y 4 fallos,
  * la clasificación de la igualdad para cinco fallos.

Modelo (consecuencia de los recortes, ver informe): el fallo i-ésimo de una
lista N_1<...<N_t aporta una pareja de 2i marcas con a_1=1, b_1=2,
diferencias internas distintas en conjunto y
    C_1 <= 2,  C_{2s} <= N_i - N_{i-s},  C_{2s+1} <= N_i - N_{i-s} + 2,
donde C_k = max_{x+y=k} (a_x + b_y).

Uso:
    python3 -B experiments/auditoria/01-separaciones/modelo.py PARES CARPETA_DATOS
PARES es el ejecutable compilado de pares.cpp. CARPETA_DATOS contiene
p8.txt (salida de «pares 8 caja 73») y p10.txt (salida de
«pares 10 recortes 124 73 71 37 35 14 12 2 0», o la unión de sus partes). Para 4 y 6 marcas se llama
a PARES en modo «primera» con los topes de cada reparto.
"""

from itertools import combinations
from pathlib import Path
import subprocess
import sys


def leer(ruta):
    pares = []
    for linea in Path(ruta).read_text().split("\n"):
        if not linea.strip():
            continue
        v = tuple(map(int, linea.split()))
        n = len(v) // 2
        a, b = v[:n], v[n:]
        d = [y - x for t in (a, b) for x, y in combinations(t, 2)]
        assert a[:2] == (0, 1) and b[:2] == (0, 2)
        assert min(d) > 0 and len(set(d)) == len(d)
        pares.append((a, b))
    return pares


def perfil(a, b):
    n = len(a)
    return tuple(max(a[i] + b[k - i] for i in range(k + 1)) for k in range(1, n))


def topes(seps):
    """seps = (N_2-N_1, ..., N_i-N_{i-1}); devuelve los topes de C_1..C_{2i-1}."""
    t = [2]
    acum = 0
    for s in reversed(seps):
        acum += s
        t += [acum, acum + 2]
    return tuple(t)


def cabe(c, tope):
    return all(x <= y for x, y in zip(c, tope))


def minimales(perfiles):
    """Perfiles no dominados (basta comprobar contra ellos)."""
    unicos = sorted(set(perfiles))
    res = []
    for c in unicos:
        if not any(cabe(o, c) and o != c for o in unicos):
            res.append(c)
    return res


def ejecutar(pares, *args):
    r = subprocess.run([pares, *map(str, args)], check=True, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return [tuple(map(int, l.split())) for l in r.stdout.splitlines() if l.strip()]


def main(pares, carpeta):
    carpeta = Path(carpeta)
    p = {n: leer(carpeta / f"p{n}.txt") for n in (8, 10)}
    for n, T in ((4, 14), (6, 37)):
        filas = ejecutar(pares, n, "caja", T)
        print(f"{n} marcas en caja {T}: {len(filas)} parejas;"
              f" menor máximo {min(max(f[n-1], f[-1]) for f in filas)}")
        if n == 6:
            p[6] = [(f[:6], f[6:]) for f in filas]
    print(f"8 marcas en caja 73: {len(p[8])} parejas; menor máximo",
          min(max(a[-1], b[-1]) for a, b in p[8]))
    # Tres fallos de amplitud 35: C_5 <= 37 obliga a C_3 >= 17.
    c35 = [perfil(a, b) for a, b in p[6] if perfil(a, b)[4] <= 37]
    print("6 marcas con C_5 <= 37:", len(c35), "; menor C_3:", min(c[2] for c in c35))

    m8 = minimales(perfil(a, b) for a, b in p[8])
    cache = {}

    def admite(n, seps):
        if n == 8:
            # Con tope final <= 73 toda pareja está en la caja 73.
            assert topes(seps)[-1] <= 73
            return any(cabe(c, topes(seps)) for c in m8)
        clave = (n, seps)
        if clave not in cache:
            cache[clave] = bool(ejecutar(pares, n, "primera", *topes(seps)))
        return cache[clave]

    # Con caja 73 se cubre todo perfil cuyo tope final sea <= 73.
    S2 = {(x,) for x in range(1, 72) if admite(4, (x,))}
    # Los topes crecen con x: basta saber el menor x admitido.
    S3 = {(x, y) for x in range(1, 72) for y in range(1, 72 - x)
          if (x,) in S2 and admite(6, (x, y))}
    S4 = {(x, y, z) for (x, y) in S3 for z in range(1, 72 - x - y)
          if admite(8, (x, y, z))}
    print("dos fallos: menor separación", min(s[0] for s in S2))
    print("tres fallos: menor amplitud", min(sum(s) for s in S3),
          "; con amplitud 35, menor segunda separación",
          min(s[1] for s in S3 if sum(s) == 35))
    amp4 = min(sum(s) for s in S4)
    igual4 = sorted(s for s in S4 if sum(s) == amp4)
    formula = sorted((x, y, 71 - x - y) for x in range(12, 23) for y in range(1, 60)
                     if 35 + (x >= 21) <= x + y <= 50 - (x >= 21))
    print("cuatro fallos: menor amplitud", amp4, "; repartos", len(igual4),
          "; coinciden con la fórmula:", igual4 == formula)

    # Cinco fallos. Topes H(124) válidos con las separaciones 12, 35 y 71
    # si la amplitud es <= 122; toda pareja de un contraejemplo está en p10.
    off = (0, 73, 71, 37, 35, 14, 12, 2, 0)
    c10 = [perfil(a, b) for a, b in p[10]]
    dmin = sorted(max(x + y for x, y in zip(c, off)) for c in c10)
    print("10 marcas con topes H(124):", len(c10), "parejas; menores D:", dmin)
    unica = [(a, b) for a, b in p[10] if max(x + y for x, y in zip(perfil(a, b), off)) == 124]
    print("pareja con D = 124:", unica)

    def consistente_sub(seps):
        """Condiciones necesarias de toda sublista consecutiva con amplitud <= 71."""
        for i in range(len(seps)):
            for j in range(i + 1, len(seps) + 1):
                sub = seps[i:j]
                if sum(sub) > 71:
                    continue
                k = len(sub)
                if k == 1 and sub not in S2:
                    return False
                if k == 2 and sub not in S3:
                    return False
                if k == 3 and sub not in S4:
                    return False
                if k >= 4:
                    return False
        return True

    necesarios = []
    for x, u, v in combinations(range(1, 122), 3):
        seps = (x, u - x, v - u, 122 - v)
        if not consistente_sub(seps):
            continue
        # Con 5 fallos de amplitud <= 71 no hay modelo (4 ya exige 71).
        if not any(cabe(c, topes(seps)) for c in c10):
            continue
        necesarios.append((x, u, v))
    formula5 = sorted((x, u, v) for x in (12, 13) for u in range(35, 55)
                      for v in range(71 + (u >= 51), 93))
    print("cinco fallos de amplitud 122: repartos necesarios", len(necesarios),
          "; coinciden con la fórmula:", sorted(necesarios) == formula5)
    # Suficiencia con perfiles concretos (comprobados aquí desde las listas).
    testigos = {
        4: [((0, 1, 6, 14), (0, 2, 9, 12))],
        6: [((0, 1, 5, 11, 23, 37), (0, 2, 9, 17, 30, 33)),
            ((0, 1, 10, 16, 34, 38), (0, 2, 5, 13, 25, 32))],
        8: [((0, 1, 6, 23, 37, 41, 67, 70), (0, 2, 11, 21, 45, 53, 60, 73)),
            ((0, 1, 9, 16, 26, 47, 60, 71), (0, 2, 6, 20, 39, 42, 69, 74)),
            ((0, 1, 11, 18, 39, 51, 55, 64), (0, 2, 5, 24, 32, 47, 67, 73))],
    }
    for n, lista in testigos.items():
        for a, b in lista:
            d = [y - x for t in (a, b) for x, y in combinations(t, 2)]
            assert len(set(d)) == len(d) and a[1] == 1 and b[1] == 2
    pt = {n: [perfil(a, b) for a, b in v] for n, v in testigos.items()}

    def realizable(seps):
        if not any(cabe(c, topes(seps[:1])) for c in pt[4]):
            return False
        if not any(cabe(c, topes(seps[:2])) for c in pt[6]):
            return False
        if len(seps) >= 3 and not any(cabe(c, topes(seps[:3])) for c in pt[8]):
            return False
        if len(seps) >= 4 and not any(cabe(c, topes(seps)) for c in c10):
            return False
        return True

    print("cuatro fallos: todos los repartos realizables con testigos:",
          all(realizable(s) for s in igual4))
    print("cinco fallos: todos los repartos realizables con testigos:",
          all(realizable((x, u - x, v - u, 122 - v)) for x, u, v in necesarios))
    # Ejemplo del límite del modelo para tres fallos (16, 19).
    print("límite del modelo (16,19) admitido:", (16, 19) in S3)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
