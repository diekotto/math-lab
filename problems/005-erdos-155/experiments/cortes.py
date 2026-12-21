"""Enumera cortes de una regla de Sidon que acortarían su diámetro en tres."""

from itertools import combinations

from arcos import reglas, sidon
from singer import D, L


def cortes(a):
    largo = a[-1]
    for i in range(1, len(a)-1):
        cantidad = max(0, a[i+1]-a[i-1]-3)
        if not cantidad:
            continue
        u, v = a[:i], a[i+1:]
        libres = (1 << cantidad) - 1
        dentro = sum(1 << (y-x) for bloque in (u, v) for x, y in combinations(bloque, 2))
        for x in u:
            for y in v:
                libres &= ~(dentro >> (largo+1-y+x))
                if not libres:
                    break
            if not libres:
                break
        for h in range(1, cantidad+1):
            yield i, h, bool(libres & (1 << (h-1)))


def comprobar():
    total = 0
    for largo in range(3, 19):
        for a, _ in reglas(largo):
            conteo = 0
            for i, h, libre in cortes(a):
                b = a[i+1:] + tuple(x+largo+h for x in a[:i])
                assert b[-1] - b[0] <= largo-3 and libre == sidon(b)
                conteo += 1
            assert conteo == sum(max(y-x-3, 0) for x, y in zip(a, a[2:]))
            total += conteo

    assert total == 19346
    for a, n, esperados in (
        ((0, 1, 6, 19, 22, 26, 34, 36), 51, [(5, 9)]),
        (tuple(x for x in D if x <= L), 29474, []),
    ):
        casos = list(cortes(a))
        buenos = [(i, h) for i, h, libre in casos if libre]
        assert len(casos) == n and buenos == esperados
        print(total, len(a), n, buenos)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    comprobar()
