"""Prueba finita de a(11), sin dependencias externas."""
from functools import cache
from itertools import combinations

N = 11
COLUMNAS = frozenset(range(N))


def construccion():
    banda = "NE E O SO S N NE E O SO S".split()
    return {(i, j, "NESO".index(letra))
            for i in range(N) for j in range(N)
            for letra in banda[(i + j) % N]}


def verificar(marcas):
    pasos = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    cubiertos = set()
    for i, j, d in marcas:
        if i not in COLUMNAS or j not in COLUMNAS or d not in range(4):
            raise ValueError(f"Vértice fuera del tablero: {(i, j, d)}")
        di, dj = pasos[d]
        cubiertos.add((i, j, (d + 1) % 4))
        cubiertos.add((i, j, (d - 1) % 4))
        cubiertos.add(((i + di) % N, (j + dj) % N, (d + 2) % 4))
    if len(marcas) != 165 or len(cubiertos) != 4 * N * N:
        raise ValueError("Construcción inválida")


def perfiles():
    # b comienza en una fila mínima. Las dos últimas extensiones cierran el toro.
    def completar(b, a, holgura):
        p, q = b[-2:]
        opciones = range(b[0], N - p + 1) if len(b) < N else [b[len(b) - N]]
        for r in opciones:
            for k in range(min((N - q) // 2, N - p - r) + 1):
                resto = holgura - (N - 2*k - q) - (N - p - k - r)
                if resto < 0:
                    continue
                if len(b) == N + 1:
                    if resto == 0 and sum(b[:-1]) <= 39:
                        yield (k,) + a, b[:-1]
                else:
                    yield from completar(b + (r,), a + (k,), resto)

    for x in range(39 // N + 1):
        for y in range(x, N + 1):
            yield from completar((x, y), (), 2*N*N - 3*78)


def subconjuntos(columnas, k):
    return map(frozenset, combinations(columnas, k))


def lados(fila):
    return {(j + paso) % N for j in fila for paso in (-1, 1)}


@cache
def filas_a(k):
    return [fila for fila in subconjuntos(COLUMNAS, k) if len(lados(fila)) == 2*k]


@cache
def siguientes(p, q, k, cantidad):
    # p y q son los conjuntos B de las filas anterior y actual.
    return {r for fila in filas_a(k) if not (fila & p or lados(fila) & q)
            for r in subconjuntos(COLUMNAS - p - fila, cantidad)}


def admite_cierre(a, b):
    inicio = a.index(max(a))

    def recorrer(p, q, paso):
        if paso == N:
            return (p, q) == inicial
        i = (inicio + paso) % N
        return any(recorrer(q, r, paso + 1)
                   for r in siguientes(p, q, a[i], b[(i + 1) % N]))

    for fila in filas_a(a[inicio]):
        for p in subconjuntos(COLUMNAS - fila, b[inicio - 1]):
            for q in subconjuntos(COLUMNAS - lados(fila), b[inicio]):
                inicial = p, q
                if recorrer(p, q, 0):
                    return True
    return False


if __name__ == "__main__":
    verificar(construccion())
    print("165 marcas cubren los 484 vértices")
    casos = set(perfiles())
    if len(casos) != 247:
        raise ValueError("Revisar el número de perfiles")
    for a, b in casos:
        if admite_cierre(a, b):
            raise ValueError(f"Perfil compatible con 164 marcas: {a}, {b}")
    print(f"{len(casos)} perfiles excluidos. Mínimo: 165")
