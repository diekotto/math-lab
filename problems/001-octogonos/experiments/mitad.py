"""Tableros pares: resolver una clase de color y duplicar. Uso: mitad.py SOLVER n [n ...]"""
import datetime
import json
import sys
import time

from ortools.math_opt.python import mathopt

from contraste import grafo_geometrico

LIMITE = 600


def color(v):
    return sum(v) % 2


def resolver(n, solver):
    grafo = grafo_geometrico(n)
    if n % 2 or any(color(v) == color(w) for v in grafo for w in grafo[v]):
        raise ValueError(f"n={n}: el grafo no es bipartito con este coloreado")
    # Las marcas de color 0 solo cubren vértices de color 1, y al revés.
    modelo = mathopt.Model()
    x = {v: modelo.add_binary_variable() for v in grafo if color(v) == 0}
    for v, vecinos in grafo.items():
        if color(v) == 1:
            modelo.add_linear_constraint(sum(x[w] for w in vecinos) >= 1)
    modelo.minimize(sum(x.values()))
    parametros = mathopt.SolveParameters(time_limit=datetime.timedelta(seconds=LIMITE))
    inicio = time.perf_counter()
    resultado = mathopt.solve(modelo, solver, params=parametros)
    salida = {
        "n": n,
        "solver": solver.name,
        "estado": resultado.termination.reason.name,
        "cota_inferior_mitad": resultado.dual_bound(),
        "segundos": round(time.perf_counter() - inicio),
    }
    if resultado.has_primal_feasible_solution():
        mitad = {v for v in x if resultado.variable_values()[x[v]] > 0.5}
        # Bajar una fila es un automorfismo que intercambia los dos colores.
        marcas = sorted(mitad | {((i + 1) % n, j, d) for i, j, d in mitad})
        if len(marcas) != 2 * len(mitad) or not all(grafo[v] & set(marcas) for v in grafo):
            raise ValueError(f"n={n}: la solución duplicada deja vértices sin cubrir")
        salida["marcas"] = len(marcas)
        salida["testigo"] = marcas
    return salida


if __name__ == "__main__":
    solver = getattr(mathopt.SolverType, sys.argv[1])
    for n in map(int, sys.argv[2:]):
        print(json.dumps(resolver(n, solver)), flush=True)
