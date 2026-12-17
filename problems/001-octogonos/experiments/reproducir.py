from ortools.sat.python import cp_model


def comprobar(n, esperado):
    modelo = cp_model.CpModel()
    pasos = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    marcas = {
        (i, j, d): modelo.new_bool_var(f"v_{i}_{j}_{d}")
        for i in range(n) for j in range(n) for d in range(4)
    }
    # Para n par los dos colores se optimizan por separado y son copias por traslación.
    copias = 2 if n % 2 == 0 else 1
    for i, j, d in marcas:
        if copias == 2 and (i + j + d) % 2 == 0:
            continue
        di, dj = pasos[d]
        modelo.add(
            marcas[i, j, (d - 1) % 4]
            + marcas[i, j, (d + 1) % 4]
            + marcas[(i + di) % n, (j + dj) % n, (d + 2) % 4] >= 1
        )

    # Por traslación y giro podemos llevar una marca al norte del primer cuadrado.
    modelo.add(marcas[0, 0, 0] == 1)
    modelo.minimize(copias * sum(marcas.values()))
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    solver.parameters.linearization_level = 2
    solver.parameters.max_time_in_seconds = 5
    estado = solver.solve(modelo)
    if estado not in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        raise RuntimeError(f"n={n}: {solver.status_name(estado)}")
    inferior = int(solver.best_objective_bound)
    superior = int(solver.objective_value)
    print(f"n={n}  [{inferior}, {superior}]  OEIS={esperado}  {solver.status_name(estado)}")
    if not inferior <= esperado <= superior:
        raise ValueError(f"n={n}: las cotas contradicen la ficha")
    return estado == cp_model.OPTIMAL


if __name__ == "__main__":
    conocidos = [2, 8, 12, 24, 35, 48, 68, 92, 108, 138]
    resultados = [comprobar(n, valor) for n, valor in enumerate(conocidos, 1)]
    if not all(resultados):
        raise SystemExit("Quedan óptimos pendientes de verificar")
