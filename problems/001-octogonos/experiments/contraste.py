"""Referencia independiente de reproducir.py: otra construcción del grafo, fuerza bruta y modelo sin atajos."""
import itertools

from ortools.sat.python import cp_model

CONOCIDOS = [2, 8, 12, 24, 35, 48, 68, 92, 108, 138]


def grafo_geometrico(n):
    # Centros cada 3 unidades en un toro de periodo 3n. Los lados de un cuadrado
    # miden sqrt(2) y los enlaces entre cuadrados miden 1.
    periodo = 3 * n
    desplazamiento = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    posicion = {
        (i, j, d): ((3 * j + desplazamiento[d][0]) % periodo, (3 * i + desplazamiento[d][1]) % periodo)
        for i in range(n) for j in range(n) for d in range(4)
    }

    def distancia2(a, b):
        dx = min((a[0] - b[0]) % periodo, (b[0] - a[0]) % periodo)
        dy = min((a[1] - b[1]) % periodo, (b[1] - a[1]) % periodo)
        return dx * dx + dy * dy

    return {
        v: {w for w in posicion if w != v and distancia2(posicion[v], posicion[w]) in (1, 2)}
        for v in posicion
    }


def grafo_formula(n):
    pasos = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    return {
        (i, j, d): {
            (i, j, (d - 1) % 4),
            (i, j, (d + 1) % 4),
            ((i + pasos[d][0]) % n, (j + pasos[d][1]) % n, (d + 2) % 4),
        }
        for i in range(n) for j in range(n) for d in range(4)
    }


def minimo_fuerza_bruta(grafo):
    vertices = sorted(grafo)
    indice = {v: k for k, v in enumerate(vertices)}
    vecinos = [sum(1 << indice[w] for w in grafo[v]) for v in vertices]
    for k in range(1, len(vertices) + 1):
        for eleccion in itertools.combinations(range(len(vertices)), k):
            marcas = sum(1 << x for x in eleccion)
            if all(marcas & mascara for mascara in vecinos):
                return k


def minimo_sin_atajos(grafo):
    modelo = cp_model.CpModel()
    x = {v: modelo.new_bool_var("") for v in grafo}
    for v in grafo:
        modelo.add(sum(x[w] for w in grafo[v]) >= 1)
    modelo.minimize(sum(x.values()))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 60
    estado = solver.solve(modelo)
    if estado != cp_model.OPTIMAL:
        raise RuntimeError(solver.status_name(estado))
    marcas = {v for v in grafo if solver.value(x[v])}
    if not all(grafo[v] & marcas for v in grafo):
        raise ValueError("la solución del solver deja vértices sin cubrir")
    return len(marcas)


if __name__ == "__main__":
    for n, esperado in enumerate(CONOCIDOS, 1):
        grafo = grafo_geometrico(n)
        if grafo != grafo_formula(n):
            raise ValueError(f"n={n}: las dos construcciones del grafo difieren")
        if {len(vecinos) for vecinos in grafo.values()} != {3}:
            raise ValueError(f"n={n}: hay vértices de grado distinto de tres")
        minimo = minimo_sin_atajos(grafo)
        bruta = minimo_fuerza_bruta(grafo) if n <= 2 else None
        print(f"n={n}  sin atajos={minimo}  fuerza bruta={bruta}  OEIS={esperado}")
        if minimo != esperado or bruta not in (None, esperado):
            raise ValueError(f"n={n}: no coincide con la ficha")
