"""Auditoría de once.py: el método de parejas vacías en tamaños con valor conocido y tres controles."""
import time

from ortools.sat.python import cp_model

import once
from contraste import CONOCIDOS, grafo_geometrico

# n = 8 queda fuera: 129 046 perfiles para 91 marcas, sin terminar en 150 s. n = 9 no aporta, holgura cero.
TAMANOS = [2, 3, 4, 5, 6, 7, 10]


def perfiles(n, marcas):
    # Recursión de once.perfiles con el tamaño y el número de marcas como parámetros.
    vacias = 2*n*n - marcas
    tope_b = vacias // 2

    def completar(b, a, holgura):
        p, q = b[-2:]
        opciones = range(b[0], n - p + 1) if len(b) < n else [b[len(b) - n]]
        for r in opciones:
            for k in range(min((n - q) // 2, n - p - r) + 1):
                resto = holgura - (n - 2*k - q) - (n - p - k - r)
                if resto < 0:
                    continue
                if len(b) == n + 1:
                    if resto == 0 and sum(b[:-1]) <= tope_b:
                        yield (k,) + a, b[:-1]
                else:
                    yield from completar(b + (r,), a + (k,), resto)

    for x in range(tope_b // n + 1):
        for y in range(x, n + 1):
            yield from completar((x, y), (), 2*n*n - 3*vacias)


def admite(n, marcas):
    # once.py fija el tamaño en variables de módulo.
    once.N = n
    once.COLUMNAS = frozenset(range(n))
    once.filas_a.cache_clear()
    once.siguientes.cache_clear()
    return any(once.admite_cierre(a, b) for a, b in set(perfiles(n, marcas)))


def minimo(n, sin_dobles):
    grafo = grafo_geometrico(n)
    modelo = cp_model.CpModel()
    x = {v: modelo.new_bool_var("") for v in grafo}
    for vecinos in grafo.values():
        modelo.add(sum(x[v] for v in vecinos) >= 1)
    if sin_dobles:
        for i in range(n):
            for j in range(n):
                modelo.add(x[i, j, 0] + x[i, j, 2] <= 1)
                modelo.add(x[i, j, 1] + x[i, j, 3] <= 1)
    modelo.minimize(sum(x.values()))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 300
    if solver.solve(modelo) != cp_model.OPTIMAL:
        raise RuntimeError(f"n={n}: sin óptimo en 300 s")
    return round(solver.objective_value)


if __name__ == "__main__":
    if set(perfiles(11, 164)) != set(once.perfiles()):
        raise ValueError("La recursión parametrizada no reproduce los perfiles de once.py")
    print("Perfiles de n=11 con 164 marcas: idénticos a once.py")

    for n in TAMANOS:
        valor = CONOCIDOS[n - 1]
        inicio = time.perf_counter()
        if not admite(n, valor) or admite(n, valor - 1):
            raise ValueError(f"n={n}: el método no reproduce a(n)={valor}")
        print(f"n={n}: admite {valor} y excluye {valor - 1}  ({time.perf_counter() - inicio:.0f} s)", flush=True)

    for n in range(2, 11):
        if minimo(n, sin_dobles=True) != CONOCIDOS[n - 1]:
            raise ValueError(f"n={n}: prohibir parejas dobles cambia el mínimo")
    print("n=2…10: prohibir parejas dobles no cambia el mínimo")

    inicio = time.perf_counter()
    directo = minimo(11, sin_dobles=False)
    print(f"n=11, modelo directo sin reducción: mínimo {directo}  ({time.perf_counter() - inicio:.0f} s)")
    if directo != 165:
        raise ValueError("El modelo directo contradice la prueba")
