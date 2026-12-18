"""Contrasta en enteros las últimas desigualdades de giro-tres-coordenadas.md."""

from functools import cache
from math import comb


def posible(aristas, s, w):
    def pares(n):
        if not n:
            return 0
        d, resto = divmod(aristas, n)
        return n*d*(d-1)//2 + resto*d

    return (aristas <= s*w and pares(s) <= comb(w, 2)
            and pares(w) <= comb(s, 2))


@cache
def doble_rho(p, u, w, aristas):
    mejor = 0
    for f in range(min(p, 8)+1):
        # Al retirar los aislados de U se pierden a lo sumo w aristas.
        if not posible(max(0, aristas-w), min(u, p-f), w):
            continue
        minimo = 3 if f == 7 else 2
        t = 0 if f == 8 else (p-f)//minimo
        mejor = max(mejor, 2*f + min(t, p-u))
    return mejor


def contraste():
    maximos = []
    for w in range(24):
        mejor = 0
        for u in range(24-w):
            for aristas in range(5*w+1):
                if not posible(aristas, u, w):
                    continue
                for p in range(u, 24-w):
                    for q in range(p, 24+u-w-p):
                        doble = 2*(1488+p+q-u-3*w+aristas)
                        doble += doble_rho(p, u, w, aristas) + doble_rho(q, u, w, aristas)
                        if doble >= 2*1533:
                            raise ValueError((p, q, u, w, aristas, doble))
                        mejor = max(mejor, doble)
        maximos.append(mejor)
    print("Cotas de la relajación bajo la hipótesis de 1533, para w de 0 a 23")
    print([x//2 for x in maximos])


if __name__ == "__main__":
    contraste()
