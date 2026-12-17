"""Mide cuánto de la exclusión requeriría comprobar el cierre en Lean."""
from collections import Counter

from once import COLUMNAS, N, admite_cierre, filas_a, lados, perfiles, siguientes, subconjuntos


def representante(a, b):
    return min((x[i:] + x[:i], y[i:] + y[:i])
               for x, y in ((a, b), (a[::-1], b[::-1])) for i in range(N))


def primer_fallo(a, b, inicio):
    estados = {(p, q) for fila in filas_a(a[inicio])
               for p in subconjuntos(COLUMNAS - fila, b[inicio - 1])
               for q in subconjuntos(COLUMNAS - lados(fila), b[inicio])}
    for paso in range(1, N + 1):
        i = (inicio + paso - 1) % N
        estados = {(q, r) for p, q in estados
                   for r in siguientes(p, q, a[i], b[(i + 1) % N])}
        if not estados:
            return paso
    return None


def tramo(a, b):
    fallos = (primer_fallo(a, b, i) for i in range(N) if a[i] == max(a))
    return min((paso for paso in fallos if paso is not None), default=None)


if __name__ == "__main__":
    control = (4,) * N, (3,) * N
    if tramo(*control) is not None or not admite_cierre(*control):
        raise ValueError("Se ha rechazado el perfil de 165")

    casos = set(perfiles())
    clases = {representante(a, b) for a, b in casos}
    recuento = Counter()
    for a, b in sorted(clases):
        fallo = tramo(a, b)
        recuento[fallo] += 1
        if fallo is None and admite_cierre(a, b):
            raise ValueError(f"Hay cierre para {a}, {b}")
    print(f"{len(casos)} perfiles, {len(clases)} clases. Control de 165 aceptado.")
    print(f"Primer fallo por pasos (None si se comprobó el cierre): {dict(recuento)}")
