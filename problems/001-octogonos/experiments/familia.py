"""Modelo directo para tableros mayores, con límite de tiempo. Uso: familia.py SOLVER n [n ...]"""
import datetime
import json
import sys
import time

from ortools.math_opt.python import mathopt

from contraste import grafo_geometrico

LIMITE = 600


def resolver(n, solver):
    grafo = grafo_geometrico(n)
    modelo = mathopt.Model()
    x = {v: modelo.add_binary_variable() for v in grafo}
    for vecinos in grafo.values():
        modelo.add_linear_constraint(sum(x[v] for v in vecinos) >= 1)
    modelo.minimize(sum(x.values()))
    parametros = mathopt.SolveParameters(time_limit=datetime.timedelta(seconds=LIMITE))
    inicio = time.perf_counter()
    resultado = mathopt.solve(modelo, solver, params=parametros)
    salida = {
        "n": n,
        "solver": solver.name,
        "estado": resultado.termination.reason.name,
        "cota_inferior": resultado.dual_bound(),
        "segundos": round(time.perf_counter() - inicio),
    }
    if resultado.has_primal_feasible_solution():
        marcas = sorted(v for v in grafo if resultado.variable_values()[x[v]] > 0.5)
        if not all(grafo[v] & set(marcas) for v in grafo):
            raise ValueError(f"n={n}: la solución deja vértices sin cubrir")
        salida["marcas"] = len(marcas)
        salida["testigo"] = marcas
    return salida


if __name__ == "__main__":
    solver = getattr(mathopt.SolverType, sys.argv[1])
    for n in map(int, sys.argv[2:]):
        print(json.dumps(resolver(n, solver)), flush=True)
