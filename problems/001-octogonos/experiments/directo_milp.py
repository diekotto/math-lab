"""Modelo directo, una variable por vértice, con SCIP y HiGHS a través de MathOpt."""
import datetime
import time

from ortools.math_opt.python import mathopt

from contraste import grafo_geometrico

CASOS = [(7, 68), (10, 138), (11, 165)]


def minimo(n, solver):
    grafo = grafo_geometrico(n)
    modelo = mathopt.Model()
    x = {v: modelo.add_binary_variable() for v in grafo}
    for vecinos in grafo.values():
        modelo.add_linear_constraint(sum(x[v] for v in vecinos) >= 1)
    modelo.minimize(sum(x.values()))
    limite = mathopt.SolveParameters(time_limit=datetime.timedelta(seconds=300))
    resultado = mathopt.solve(modelo, solver, params=limite)
    if resultado.termination.reason != mathopt.TerminationReason.OPTIMAL:
        raise RuntimeError(f"n={n}: {resultado.termination.reason.name}")
    marcas = {v for v in grafo if resultado.variable_values()[x[v]] > 0.5}
    if not all(grafo[v] & marcas for v in grafo):
        raise ValueError(f"n={n}: la solución deja vértices sin cubrir")
    # La cota es un número real. Con objetivo entero basta que supere len(marcas) - 1.
    if resultado.dual_bound() <= len(marcas) - 1 + 1e-6:
        raise ValueError(f"n={n}: cota {resultado.dual_bound()} insuficiente")
    return len(marcas)


if __name__ == "__main__":
    for solver in (mathopt.SolverType.GSCIP, mathopt.SolverType.HIGHS):
        for n, esperado in CASOS:
            inicio = time.perf_counter()
            valor = minimo(n, solver)
            print(f"{solver.name} n={n}: mínimo {valor}  ({time.perf_counter() - inicio:.0f} s)", flush=True)
            if valor != esperado:
                raise ValueError(f"{solver.name} n={n}: se esperaba {esperado}")
