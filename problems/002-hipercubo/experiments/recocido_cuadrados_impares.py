"""Intento de refutar la cota 1532 con cuadrados impares mediante recocido. No usa la lista de Bil812."""

import sys
from math import exp
from random import Random

N = 9
VERTICES = 1 << N


def signo(v, bit):
    # Signos de Marinari, Parisi y Ritort (4). Todo cuadrado tiene producto -1.
    return -1 if (v & ((1 << bit) - 1)).bit_count() % 2 else 1


def recocido(semilla, barridos):
    azar = Random(semilla)
    x = [azar.choice((-1, 1)) for _ in range(VERTICES)]
    vecinos = [[(v ^ (1 << b), signo(v & ~(1 << b), b)) for b in range(N)] for v in range(VERTICES)]
    # campo[v] es el grado elegido menos el no elegido.
    campo = [sum(s*x[v]*x[w] for w, s in vecinos[v]) for v in range(VERTICES)]
    elegidas = (N*VERTICES//2 + sum(campo)//2)//2
    mejor = elegidas
    for paso in range(barridos):
        t = 1.0 * 0.1**(paso/(barridos-1))
        for _ in range(VERTICES):
            v = azar.randrange(VERTICES)
            if campo[v] <= 0 or azar.random() < exp(-campo[v]/t):
                elegidas -= campo[v]
                x[v] = -x[v]
                campo[v] = -campo[v]
                for w, s in vecinos[v]:
                    campo[w] += 2*s*x[v]*x[w]
                mejor = max(mejor, elegidas)
    assert elegidas == (N*VERTICES//2 + sum(campo)//2)//2
    return mejor


if __name__ == "__main__":
    semillas, barridos = int(sys.argv[1]), int(sys.argv[2])
    resultados = [recocido(semilla, barridos) for semilla in range(semillas)]
    print(f"{semillas} semillas, {barridos} barridos. Mejores valores {sorted(set(resultados))}, "
          f"veces que se alcanza el máximo {resultados.count(max(resultados))}")
    assert max(resultados) <= 1532
