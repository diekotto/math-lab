"""Cuatro comprobaciones pequeñas sobre el modelo de fichas A y B.

1. El modelo reproduce a(3)…a(12).                3. Exceso mínimo dentro de k filas consecutivas.
2. Patrones perfectos: cuántos hay y qué forma.   4. Relajación con fichas enteras en 5 y 7.
"""
from ortools.sat.python import cp_model

from contraste import grafo_formula

CONOCIDOS = {3: 12, 4: 24, 5: 35, 6: 48, 7: 68, 8: 92, 9: 108, 10: 138, 11: 165, 12: 192}


def modelo_fichas(n, igualdad=False, cota=None):
    """Variables A y B con las dos restricciones por celda. Devuelve también los huecos si hay cota entera."""
    m = cp_model.CpModel()
    nueva = (lambda: m.new_int_var(-cota, cota, "")) if cota else (lambda: m.new_bool_var(""))
    A = {(i, j): nueva() for i in range(n) for j in range(n)}
    B = {(i, j): nueva() for i in range(n) for j in range(n)}
    huecos = []
    for i in range(n):
        for j in range(n):
            for suma in (A[i, (j - 1) % n] + A[i, (j + 1) % n] + B[i, j],
                         B[(i - 1) % n, j] + B[(i + 1) % n, j] + A[i, j]):
                if cota:
                    huecos.append(m.new_bool_var(""))
                    m.add(suma + huecos[-1] == 1)
                elif igualdad:
                    m.add(suma == 1)
                else:
                    m.add(suma <= 1)
    return m, A, B, huecos


def optimo(m, segundos=120):
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = segundos
    if solver.solve(m) != cp_model.OPTIMAL:
        raise RuntimeError("Sin óptimo en el tiempo fijado")
    return round(solver.objective_value)


def minimo_por_fichas(n):
    m, A, B, _ = modelo_fichas(n)
    m.maximize(sum(A.values()) + sum(B.values()))
    return 2 * n * n - optimo(m)


def patrones_perfectos(n):
    """Número de patrones sin huecos y cuántos tienen todas las A en diagonales rectas."""
    m, A, _, _ = modelo_fichas(n, igualdad=True)

    class Contar(cp_model.CpSolverSolutionCallback):
        total = rectos = 0

        def on_solution_callback(self):
            a = {c for c, var in A.items() if self.value(var)}
            Contar.total += 1
            Contar.rectos += all(
                ({((i + 1) % n, (j + 1) % n), ((i - 1) % n, (j - 1) % n)} <= a)
                != ({((i + 1) % n, (j - 1) % n), ((i - 1) % n, (j + 1) % n)} <= a)
                for i, j in a)

    solver = cp_model.CpSolver()
    solver.parameters.enumerate_all_solutions = True
    solver.parameters.num_workers = 1
    if solver.solve(m, Contar()) not in (cp_model.OPTIMAL, cp_model.INFEASIBLE):
        raise RuntimeError("Enumeración incompleta")
    return Contar.total, Contar.rectos


def exceso_en_filas(n, k):
    """Menor exceso de cobertura sobre los vértices de k filas seguidas, entre todos los dominantes totales."""
    grafo = grafo_formula(n)
    m = cp_model.CpModel()
    x = {v: m.new_bool_var("") for v in grafo}
    for v in grafo:
        m.add(sum(x[w] for w in grafo[v]) >= 1)
    m.minimize(sum(sum(x[w] for w in grafo[v]) - 1 for v in grafo if v[0] < k))
    return optimo(m)


def huecos_con_signo(n, cota=4):
    m, _, _, huecos = modelo_fichas(n, cota=cota)
    m.minimize(sum(huecos))
    return optimo(m)


if __name__ == "__main__":
    for n, esperado in CONOCIDOS.items():
        if minimo_por_fichas(n) != esperado:
            raise ValueError(f"n={n}: el modelo de fichas no da {esperado}")
    print("El modelo de fichas reproduce a(3)…a(12)", flush=True)

    for n, esperado in {3: 6, 4: 0, 5: 0, 6: 36, 7: 0, 9: 6, 12: 36}.items():
        total, rectos = patrones_perfectos(n)
        if total != esperado or rectos != total:
            raise ValueError(f"n={n}: {total} patrones perfectos, {rectos} rectos")
    print("Patrones perfectos: 6 para 3 y 9, 36 para 6 y 12, ninguno para 4, 5 y 7. Todos en diagonales rectas", flush=True)

    for n, esperado in {5: [0, 0, 1, 1, 5], 7: [0, 0, 1, 2, 2, 2, 8]}.items():
        valores = [exceso_en_filas(n, k) for k in range(1, n + 1)]
        if valores != esperado:
            raise ValueError(f"n={n}: excesos por filas {valores}")
        print(f"n={n}: exceso mínimo en 1…{n} filas consecutivas {valores}", flush=True)

    for n in (5, 7):
        if huecos_con_signo(n) != 5:
            raise ValueError(f"n={n}: la relajación entera no da 5")
    print("Fichas enteras entre −4 y 4: mínimo de 5 huecos en 5 y en 7")
