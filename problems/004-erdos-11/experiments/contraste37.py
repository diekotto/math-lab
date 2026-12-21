"""Contraste con permutaciones de A4 y base fija 140. No usa el generador ni los ciclos."""
from criba7 import por_residuos
from global_check import layouts, minimum, optimize, profiles, scores

LISTAS = {
    27: (1, 2, 13, 14, 16, 18, 19, 20, 23, 26, 27, 29, 31, 38, 41, 43, 45,
         53, 57, 59, 60, 70, 72, 75, 82, 84, 88),
    28: (2, 5, 8, 20, 31, 33, 34, 35, 37, 39, 40, 41, 43, 53, 56, 59, 66,
         67, 69, 70, 72, 74, 75, 76, 78, 81, 82, 84),
    29: (4, 6, 8, 12, 13, 15, 16, 18, 19, 21, 22, 23, 28, 30, 31, 34, 41,
         44, 45, 53, 62, 63, 67, 74, 77, 80, 85, 87, 89),
    30: tuple(range(1, 31)),
    31: (1, 6, 7, 8, 10, 15, 17, 30, 32, 33, 34, 37, 39, 41, 42, 43, 44,
         45, 46, 47, 49, 51, 54, 56, 58, 60, 78, 80, 82, 83, 89),
    32: (5, 6, 9, 12, 13, 15, 17, 20, 22, 24, 28, 29, 30, 31, 34, 35, 36,
         37, 38, 39, 40, 41, 44, 45, 50, 53, 56, 58, 61, 63, 67, 74),
    33: (3, 6, 9, 12, 16, 18, 20, 21, 25, 28, 30, 31, 32, 34, 35, 38, 47,
         49, 50, 53, 56, 57, 59, 60, 64, 65, 67, 68, 71, 73, 75, 79, 82),
    34: (1, 6, 10, 12, 13, 15, 17, 19, 22, 24, 25, 28, 34, 35, 36, 37, 38,
         39, 40, 41, 49, 50, 51, 53, 56, 58, 60, 62, 63, 65, 68, 74, 87, 89),
    35: (3, 6, 9, 11, 12, 15, 18, 20, 34, 36, 37, 40, 42, 44, 50, 51, 55,
         56, 58, 59, 61, 64, 65, 67, 68, 70, 73, 74, 77, 81, 83, 85, 87, 88, 89),
    36: tuple(range(1, 37)),
    37: (2, 4, 7, 20, 24, 36, 38, 46, 50, 51, 52, 53, 54, 55, 57, 58, 59,
         60, 61, 63, 65, 66, 68, 69, 71, 72, 73, 74, 75, 76, 77, 79, 81, 82, 83, 85, 89),
}


def filtrar(c, opciones, opuestas, capacidad, grado, maximo):
    def coste(linea):
        n = 0
        for b in linea:
            for i in range(6):
                a = grado-c[i]-sum(b)+b[i]
                if a > 2:
                    continue
                for indices in opuestas:
                    libres = sum(c[j]-b[j] for j in indices if j != i)
                    if libres > capacidad*a:
                        return maximo+1
                    n += max(0, libres-capacidad*(a-1))
        return n

    costes = [[coste(linea) for linea in grupo] for grupo in opciones]
    reserva = sum(min(v) for v in costes)
    return [[linea for linea, n in zip(grupo, v) if n+reserva-min(v) <= maximo]
            for grupo, v in zip(opciones, costes)]


def comprobar(a):
    k = len(a)
    assert 27 <= k <= 37 and max(a)-min(a) <= 109
    h = por_residuos(a)
    grado = 9 if k <= 29 else 10 if k <= 33 else 11
    assert k-grado >= 17 and not any(h[grado+1:])
    objetivo = scores(h[:grado+2])
    maximo = objetivo[0]//140**grado
    assert maximo < 140
    union = grado-1-int(maximo < k-grado+1 or k-grado >= 21)
    rf = [range(3), range(3, 6)]
    rc = [(0, 3), (1, 4), (2, 5)]
    valores = []
    for c in layouts(k, union-1):
        filas = [profiles(c, l, 10, s, union) for l, s in zip(rf, (15, 10))]
        columnas = [profiles(c, l, 7, s, union) for l, s in zip(rc, (35, 7, 7))]
        if not all(filas+columnas):
            continue
        filas = filtrar(c, filas, rc, 7, grado, maximo)
        columnas = filtrar(c, columnas, rf, 10, grado, maximo)
        if all(filas+columnas):
            valores.append(optimize(c, filas, columnas, grado+1))
    assert minimum(valores) == objetivo
    return len(valores), maximo, objetivo[0]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    for k, lista in LISTAS.items():
        assert len(lista) == k
        print(k, *comprobar(lista), flush=True)
