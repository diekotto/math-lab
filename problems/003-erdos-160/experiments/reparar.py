from itertools import combinations
from sys import argv
from time import process_time

from modelo import leer, modelo, variable
from plantillas import interiores


def reparar(fijos, conflictos):
    inicio = process_time()
    with modelo(79, 7) as solver:
        for nombre, lista in interiores():
            assert len(lista) == 77
            pendientes = []
            total = 0
            for grupo in combinations('0123456', fijos):
                # Fijar solo las posiciones originales del grupo, sin prohibir
                # que las demás usen también estos colores.
                supuestos = [variable(i, int(c), 7) for i, c in enumerate(lista, 1)
                             if c in grupo]
                solver.conf_budget(conflictos)
                ok = solver.solve_limited(assumptions=supuestos)
                if ok:
                    print(nombre, grupo, leer(solver, 79, 7))
                    return
                if ok is None:
                    pendientes.append(''.join(grupo))
                total += 1
            print(nombre, total - len(pendientes), 'excluidos, pendientes', pendientes,
                  'CPU acumulada', round(process_time() - inicio, 3), flush=True)


if __name__ == '__main__':
    reparar(int(argv[1]), int(argv[2]))
