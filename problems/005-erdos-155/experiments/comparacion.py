"""Certificados racionales de los programas límite de Shearer de 3 a 10 marcas."""

from fractions import Fraction
from itertools import accumulate, combinations

if not __debug__:
    raise RuntimeError("Ejecutar sin -O.")


def comprobar(n, medios, escala):
    pares = set(combinations(range(n), 2))

    def cortas(r, ampliar=False):
        return {(i, j) for i, j in pares
                if j-i <= r or (j-i == r+1 and min(i, n-1-j) <= int(ampliar))
                or (ampliar and j-i == r+2 and min(i, n-1-j) == 0)}

    def largas(b):
        return {(i, j) for i, j in pares if i < b and j >= n-b}

    filas, complementos = {
        6: (2*[cortas(1), cortas(2)], [largas(2)]+8*[largas(1)]),
        7: (2*[cortas(2)], [largas(2)]+4*[largas(1)]),
        8: (2*[cortas(2), cortas(2, True)], 3*[largas(2)]+8*[largas(1)]),
        9: ([cortas(1), cortas(3)], [largas(2)]+4*[largas(1)]),
        10: ([cortas(3), cortas(3, True)],
             [largas(2), largas(3)-{(2, 7)}]+4*[largas(1)]),
    }.get(n, ([pares], [pares]))

    def coeficientes(familia):
        return [sum(i <= k < j for fila in familia for i, j in fila)
                for k in range(n-1)]

    assert coeficientes(filas) == coeficientes(complementos)
    a = sum(len(fila)**2 for fila in filas + complementos)
    b = 2*sum(map(len, complementos))
    limite = Fraction(a, b)
    huecos = [Fraction(medios[min(i, n-2-i)], escala) for i in range(n-1)]
    x = list(accumulate(huecos, initial=0))
    distancias = [x[j]-x[i] for i, j in pares]
    for lista in (distancias, [limite-d for d in distancias]):
        for k, suma in enumerate(accumulate(sorted(lista)), 1):
            assert 2*suma >= k*k
    print(n, a, b, limite, 1-len(pares)/limite)


if __name__ == "__main__":
    for n, (medios, escala) in enumerate((
        ((9,), 8), ((6, 9), 4), ((7, 12), 4), ((18, 41, 58), 12),
        ((24, 74, 77), 16), ((30, 73, 146, 106), 20),
        ((48, 111, 278, 204), 32), ((24, 52, 159, 127, 98), 16),
    ), 3):
        comprobar(n, medios, escala)
