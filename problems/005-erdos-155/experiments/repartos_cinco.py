"""Control de los perfiles con C_9 hasta 125 y los repartos de amplitud 122."""

from itertools import combinations
from sys import stdin

from repartos import admite, validar

if not __debug__:
    raise RuntimeError("Ejecutar sin -O.")


def verificar():
    listas = [tuple(map(int, linea.split())) for linea in stdin]
    assert len(set(listas)) == len(listas) in (3, 15)
    perfiles = {n: [] for n in (4, 6, 8, 10)}
    for fila in listas:
        n = len(fila)//2
        perfiles[n].append(validar(fila[:n], fila[n:]))
    esperados = [0, 0, 0, 3] if len(listas) == 3 else [2, 7, 3, 3]
    assert [len(perfiles[n]) for n in perfiles] == esperados
    incrementos = (0, 73, 71, 37, 35, 14, 12, 2, 0)
    minimos = sorted((max(x+y for x, y in zip(c, incrementos)), c) for c in perfiles[10])
    assert [d for d, _ in minimos] == [124, 125, 125]
    assert minimos[0][1] == (2, 8, 32, 52, 70, 100, 111, 114, 124)
    dos = validar((0, 1, 6, 14), (0, 2, 9, 12))
    tres = validar((0, 1, 5, 11, 23, 37), (0, 2, 9, 17, 30, 33))
    cuatro_a = validar((0, 1, 6, 23, 37, 41, 67, 70), (0, 2, 11, 21, 45, 53, 60, 73))
    cuatro_b = validar((0, 1, 9, 16, 26, 47, 60, 71), (0, 2, 6, 20, 39, 42, 69, 74))
    total = 0
    for p, u, v in combinations(range(1, 122), 3):
        pasos = (p, u-p, v-u, 122-v)
        posible = (p >= 12 and u >= 35 and v >= 71 and (v != 71 or u <= 50)
                   and admite(minimos[0][1], pasos))
        formula = p in (12, 13) and 35 <= u <= 54 and 71+(u >= 51) <= v <= 92
        assert posible == formula
        if posible:
            assert admite(dos, pasos[:1])
            assert admite(tres, pasos[:2])
            assert admite(cuatro_a if u <= 50 else cuatro_b, pasos[:3])
            total += 1
    assert total == 872
    print(minimos, total)


if __name__ == "__main__":
    verificar()
