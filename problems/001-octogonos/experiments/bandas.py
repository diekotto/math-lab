"""Cotas superiores con soluciones periódicas: cada fila es la anterior desplazada s columnas."""
from ortools.sat.python import cp_model

from contraste import grafo_geometrico


def mejor_banda(n, s):
    grafo = grafo_geometrico(n)
    modelo = cp_model.CpModel()
    banda = [[modelo.new_bool_var("") for _ in range(4)] for _ in range(n)]

    def x(v):
        i, j, d = v
        return banda[(j - s * i) % n][d]

    for vecinos in grafo.values():
        modelo.add(sum(x(v) for v in vecinos) >= 1)
    modelo.minimize(sum(map(sum, banda)))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 60
    if solver.solve(modelo) != cp_model.OPTIMAL:
        raise RuntimeError(f"n={n}, s={s}: sin óptimo en 60 s")
    marcas = {v for v in grafo if solver.value(x(v))}
    if not all(grafo[v] & marcas for v in grafo):
        raise ValueError(f"n={n}, s={s}: la banda deja vértices sin cubrir")
    return len(marcas)


if __name__ == "__main__":
    for n in range(2, 24):
        valores = {s: mejor_banda(n, s) for s in range(n)}
        mejor = min(valores.values())
        print(f"n={n}: mejor banda {mejor} con s en {[s for s, v in valores.items() if v == mejor]}", flush=True)
