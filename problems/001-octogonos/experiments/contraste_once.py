"""Contraste con CP-SAT y los vecinos geométricos del toro."""
from ortools.sat.python import cp_model

from contraste import grafo_geometrico
from once import N, admite_cierre, construccion, perfiles


class Perfiles(cp_model.CpSolverSolutionCallback):
    def __init__(self, a, b):
        super().__init__()
        self.filas = a, b
        self.casos = set()

    def on_solution_callback(self):
        self.casos.add(tuple(tuple(self.value(x) for x in fila) for fila in self.filas))


def perfiles_cp():
    modelo = cp_model.CpModel()
    a = [modelo.new_int_var(0, N, "") for _ in range(N)]
    b = [modelo.new_int_var(0, N, "") for _ in range(N)]
    modelo.add(sum(a) + sum(b) == 78)
    modelo.add(sum(b) <= 39)
    for i in range(N):
        modelo.add(b[i] >= b[0])
        modelo.add(2*a[i] + b[i] <= N)
        modelo.add(b[i-1] + a[i] + b[(i+1) % N] <= N)

    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    solver.parameters.max_time_in_seconds = 10
    solver.parameters.enumerate_all_solutions = True
    resultados = Perfiles(a, b)
    if solver.solve(modelo, resultados) != cp_model.OPTIMAL:
        raise RuntimeError("Enumeración incompleta")
    return resultados.casos


def modelo_base(grafo):
    modelo = cp_model.CpModel()
    x = {v: modelo.new_bool_var("") for v in grafo}
    for vecinos in grafo.values():
        modelo.add(sum(x[v] for v in vecinos) >= 1)
    a = [[modelo.new_bool_var("") for _ in range(N)] for _ in range(N)]
    b = [[modelo.new_bool_var("") for _ in range(N)] for _ in range(N)]
    for i in range(N):
        for j in range(N):
            modelo.add(a[i][j] + x[i, j, 0] + x[i, j, 2] == 1)
            modelo.add(b[i][j] + x[i, j, 1] + x[i, j, 3] == 1)
    return modelo, a, b


def resolver(base, filas_a, filas_b):
    original, a, b = base
    modelo = original.clone()
    for i in range(N):
        modelo.add(sum(a[i]) == filas_a[i])
        modelo.add(sum(b[i]) == filas_b[i])
        # Una desigualdad de fila saturada obliga a la igualdad en cada columna.
        for j in range(N):
            if 2*filas_a[i] + filas_b[i] == N:
                modelo.add(a[i][j-1] + b[i][j] + a[i][(j+1) % N] == 1)
            if filas_b[i-1] + filas_a[i] + filas_b[(i+1) % N] == N:
                modelo.add(b[i-1][j] + a[i][j] + b[(i+1) % N][j] == 1)
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    solver.parameters.max_time_in_seconds = 2
    return solver.solve(modelo)


if __name__ == "__main__":
    grafo = grafo_geometrico(N)
    marcas = construccion()
    if len(marcas) != 165 or not marcas <= grafo.keys() or not all(marcas & v for v in grafo.values()):
        raise ValueError("Falló la construcción en el grafo geométrico")

    base = modelo_base(grafo)
    control = (4,) * N, (3,) * N
    if not admite_cierre(*control) or resolver(base, *control) != cp_model.OPTIMAL:
        raise ValueError("Se ha rechazado el perfil de la construcción de 165")

    casos = perfiles_cp()
    if casos != set(perfiles()) or len(casos) != 247:
        raise ValueError("Revisar la enumeración de perfiles")
    for a, b in casos:
        estado = resolver(base, a, b)
        if estado != cp_model.INFEASIBLE:
            raise RuntimeError(f"Perfil sin excluir: {a}, {b}, estado {estado}")
    print("165 verificado. CP-SAT descarta los mismos 247 perfiles de 164.")
