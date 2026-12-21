"""h[j] cuenta los residuos módulo 11025 que eliminan j exponentes con 9, 25 o 49."""
from itertools import product


def _lista(exponentes):
    a = tuple(exponentes)
    if not a or any(type(x) is not int or x < 1 for x in a) or len(set(a)) != len(a):
        raise ValueError("Se necesitan exponentes enteros positivos y distintos")
    return a


def por_residuos(exponentes):
    a = _lista(exponentes)
    potencias = [pow(2, x, 11025) for x in a]
    h = [0] * (len(a) + 1)
    for n in range(11025):
        j = sum((n-x) % 9 == 0 or (n-x) % 25 == 0 or (n-x) % 49 == 0
                for x in potencias)
        h[j] += 1
    return tuple(h)


def por_bloques(exponentes):
    a = _lista(exponentes)
    tablas = []
    for modulo, periodo in ((9, 6), (25, 20), (49, 21)):
        bloques = [0] * periodo
        for i, x in enumerate(a):
            bloques[x % periodo] |= 1 << i
        tabla = [(b, 1) for b in bloques if b]
        # Todos los residuos restantes dan el mismo bloque vacío.
        tabla.append((0, modulo - len(tabla)))
        tablas.append(tabla)

    h = [0] * (len(a) + 1)
    for (x, u), (y, v), (z, w) in product(*tablas):
        h[(x | y | z).bit_count()] += u * v * w
    return tuple(h)
