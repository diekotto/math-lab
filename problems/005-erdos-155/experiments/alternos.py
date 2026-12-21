"""Contraste sin máscaras. Añade una marca en cada extremo por turnos."""


def pares(marcas, limite, a=(0, 1), b=(0, 2), usadas=frozenset({1, 2})):
    if len(b) == marcas:
        yield a, b
        return
    izquierda = len(a) == len(b)
    regla = a if izquierda else b
    for z in range(regla[-1] + 1, limite + 1):
        nuevas = {z - x for x in regla}
        if nuevas.isdisjoint(usadas):
            if izquierda:
                yield from pares(marcas, limite, (*a, z), b, usadas | nuevas)
            else:
                yield from pares(marcas, limite, a, (*b, z), usadas | nuevas)


def recortes(a, b):
    return tuple(max(a[i] + b[t - i] for i in range(t + 1))
                 for t in range(1, len(a)))


if __name__ == "__main__":
    for n, tope, cuenta in [(4, 14, 2), (6, 37, 11)]:
        casos = list(pares(n, tope))
        assert len(casos) == cuenta
        assert min(max(a[-1], b[-1]) for a, b in casos) == tope
        print(n, tope, cuenta)
        for a, b in casos:
            print(a, b, recortes(a, b))
