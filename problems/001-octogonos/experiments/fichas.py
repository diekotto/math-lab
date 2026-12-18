"""Todas las fichas óptimas de 5 y 7 y todas sus orientaciones sin parejas dobles."""
from collections import Counter
from itertools import product

from ortools.sat.python import cp_model

from contraste import grafo_formula


def optimas(n, objetivo):
    modelo = cp_model.CpModel()
    fichas = {(i, j, t): modelo.new_bool_var("") for i, j, t in product(range(n), range(n), range(2))}
    for i, j in product(range(n), repeat=2):
        modelo.add_at_most_one(fichas[i, j, 1], fichas[i, (j-1) % n, 0], fichas[i, (j+1) % n, 0])
        modelo.add_at_most_one(fichas[i, j, 0], fichas[(i-1) % n, j, 1], fichas[(i+1) % n, j, 1])

    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    solver.parameters.max_time_in_seconds = 30
    superior = modelo.clone()
    superior.add(sum(fichas.values()) >= objetivo + 1)
    if solver.solve(superior) != cp_model.INFEASIBLE:
        raise RuntimeError(f"n={n}: no se ha excluido una ficha más")
    modelo.add(sum(fichas.values()) == objetivo)

    class Recoger(cp_model.CpSolverSolutionCallback):
        def __init__(self):
            super().__init__()
            self.casos = []

        def on_solution_callback(self):
            self.casos.append(frozenset(v for v, x in fichas.items() if self.value(x)))

    solver.parameters.enumerate_all_solutions = True
    resultados = Recoger()
    if solver.solve(modelo, resultados) != cp_model.OPTIMAL:
        raise RuntimeError(f"n={n}: enumeración incompleta")
    if len(set(resultados.casos)) != len(resultados.casos):
        raise ValueError("Configuración repetida")
    return resultados.casos


def orientaciones(n, fichas):
    # A (0) vacía NS y B (1) vacía EO. Cada ficha obliga a apuntar hacia ella.
    fijas, libres = set(), []
    pasos = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    for i, j, t in product(range(n), range(n), range(2)):
        if (i, j, t) in fichas:
            continue
        opciones = [(i, j, t), (i, j, t+2)]
        for _, _, d in opciones:
            di, dj = pasos[d]
            if ((i+di) % n, (j+dj) % n, 1-t) in fichas:
                fijas.add((i, j, d))
        if fijas.isdisjoint(opciones):
            libres.append(opciones)
    return fijas, libres


def geometria(n, celdas):
    """Cuenta componentes y detecta si alguna contiene un ciclo que rodea el toro."""
    plano = {}
    componentes = 0
    vuelta = False
    for origen in celdas:
        if origen in plano:
            continue
        componentes += 1
        plano[origen] = origen
        pila = [origen]
        while pila:
            x, y = plano[pila.pop()]
            for dx, dy in product((-1, 0, 1), repeat=2):
                if dx == dy == 0:
                    continue
                vecina = (x+dx) % n, (y+dy) % n
                if vecina not in celdas:
                    continue
                destino = x+dx, y+dy
                if vecina not in plano:
                    plano[vecina] = destino
                    pila.append(vecina)
                elif plano[vecina] != destino:
                    vuelta = True
    return componentes, vuelta


def orbita(n, caso):
    for a, b in product(range(n), repeat=2):
        for s, t in product((-1, 1), repeat=2):
            imagen = {((s*i+a) % n, (t*j+b) % n, d) for i, j, d in caso}
            yield frozenset(imagen)
            yield frozenset((j, i, 1-d) for i, j, d in imagen)


def dibujo(n, caso):
    def letra(i, j):
        return ".ABX"[int((i, j, 0) in caso) + 2 * int((i, j, 1) in caso)]
    return "/".join("".join(letra(i, j) for j in range(n)) for i in range(n))


def analizar(n, objetivo):
    grafo = grafo_formula(n)
    casos = optimas(n, objetivo)
    representante = min(dibujo(n, caso) for caso in casos)
    if set(orbita(n, casos[0])) != set(casos):
        raise ValueError("Los óptimos ya no forman una sola órbita")
    minimo = 2*n*n - objetivo
    exceso = 3*minimo - 4*n*n
    origenes = Counter()
    destinos = Counter()
    for fichas in casos:
        fijas, libres = orientaciones(n, fichas)
        if len(libres) != exceso:
            raise ValueError("Número de parejas libres incorrecto")
        origenes[geometria(n, {(i, j) for (i, j, _), _ in libres})] += 1
        for eleccion in product(*libres):
            marcas = fijas.union(eleccion)
            if len(marcas) != minimo:
                raise ValueError("Recuento de marcas incorrecto")
            repetidas = set()
            dobles = 0
            for (i, j, _), vecinos in grafo.items():
                veces = len(vecinos & marcas)
                if veces not in (1, 2):
                    raise ValueError("Cobertura incompatible con la reducción")
                if veces == 2:
                    dobles += 1
                    repetidas.add((i, j))
            if dobles != exceso:
                raise ValueError("El exceso real no coincide con el número de parejas libres")
            destinos[geometria(n, repetidas)] += 1
    print(f"n={n}, fichas={objetivo}, mínimo={minimo}, óptimos={len(casos)}, orientaciones por óptimo={2**exceso}")
    print(f"  Representante de la única órbita: {representante}")
    for nombre, cuenta in [("Parejas libres", origenes), ("Excesos", destinos)]:
        for (componentes, vuelta), total in sorted(cuenta.items()):
            print(f"  {nombre}: {total} con {componentes} componente(s), vuelta={vuelta}")


if __name__ == "__main__":
    analizar(5, 15)
    analizar(7, 30)
