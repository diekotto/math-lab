from itertools import combinations, product

from pysat.solvers import Solver


def variable(i, c, k):
    return 1 + k * i + c


def clausulas(n, k):
    for i in range(n):
        colores = [variable(i, c, k) for c in range(k)]
        yield colores
        for x, y in combinations(colores, 2):
            yield [-x, -y]

    # Un indicador por posición y pareja. Si el color está en la pareja,
    # tiene que activarse. Prohibimos cuatro indicadores activos en progresión.
    for j, (x, y) in enumerate(combinations(range(k), 2)):
        base = n * (k + j) + 1
        for i in range(n):
            yield [-variable(i, x, k), base + i]
            yield [-variable(i, y, k), base + i]
        for d in range(1, (n - 1) // 3 + 1):
            for a in range(n - 3 * d):
                yield [-(base + a + t * d) for t in range(4)]


def modelo(n, k):
    assert k >= 2
    return Solver(name='cadical300', bootstrap_with=clausulas(n, k))


def leer(solver, n, k):
    positivos = {x for x in solver.get_model() if x > 0}
    return ''.join(str(c) for i in range(n) for c in range(k)
                   if variable(i, c, k) in positivos)


if __name__ == '__main__':
    for n, k in [(3, 2), (4, 2), (8, 3), (6, 4)]:
        filas = [f for f in combinations(range(n), 4)
                 if f[1] - f[0] == f[2] - f[1] == f[3] - f[2]]
        with modelo(n, k) as solver:
            for w in product(range(k), repeat=n):
                ok = all(len({w[i] for i in f}) >= 3 for f in filas)
                supuestos = [variable(i, c, k) for i, c in enumerate(w)]
                assert solver.solve(assumptions=supuestos) == ok
            print(n, k, k**n, 'listas comprobadas')
    for n, k in [(12, 3), (22, 4)]:
        with modelo(n, k) as solver:
            assert solver.solve()
            print(n, k, leer(solver, n, k))
        with modelo(n + 1, k) as solver:
            assert not solver.solve()
            print(n + 1, k, 'imposible según el solver')
