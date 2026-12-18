"""Contrasta las identidades de dos-mitades-impares.md en ejemplos y cortes mixtos."""

from itertools import permutations
from pathlib import Path
from random import Random

from mitades import comprobar
from otras_mitades import cara
from verificar_desplazamientos import leer_original


V = set(range(256))
CUBO = {(x, x + (1 << i)) for x in V for i in range(8) if not x >> i & 1}


def signo(x, y, aristas):
    return 1 if (min(x, y), max(x, y)) in aristas else -1


def caminos(aristas, puentes, u, centro):
    pasos = [1 << i for i in range(8)]

    def s(x, i):
        return signo(x, x ^ i, aristas)

    def w(x):
        return 4*u[x] + sum(s(x, i)*u[x ^ i] for i in pasos)

    def t(i, j):
        return s(centro, i)*s(centro ^ i, j)

    def triple(i, j, k):
        return t(i, j)*s(centro ^ i ^ j, k)

    for i in pasos:
        x = centro ^ i
        fila = sum(t(i, j) for j in pasos if j != i and x ^ j in puentes)
        if fila != s(centro, i)*(4*(x not in puentes) - w(x)) - (centro in puentes):
            raise ValueError("Identidad de dos pasos incorrecta")
    for i, j in permutations(pasos, 2):
        x = centro ^ i ^ j
        fila = 0
        for k in pasos:
            if k in (i, j):
                continue
            v = triple(i, j, k)
            if v != -triple(j, i, k) or v != -triple(i, k, j):
                raise ValueError("El producto del camino no es alternante")
            if x ^ k in puentes:
                fila += v
        borde = s(centro, i)*(centro ^ i in puentes) - s(centro, j)*(centro ^ j in puentes)
        if fila + borde != t(i, j)*(4*(x not in puentes) - w(x)):
            raise ValueError("Identidad de tres pasos incorrecta")


def contraste(a, b, puentes):
    m = len(a) + len(b) + len(puentes)
    internas = {(x, y) for x, y in CUBO if x in puentes and y in puentes}
    if internas & a & b:
        raise ValueError("Cuadrado transversal completo")
    ausentes = internas - a - b
    coste = 2 * len(ausentes)
    puntual = [0] * 256
    for mitad in (a, b):
        copia = {e for e in CUBO if (e in mitad) ^ ((e[0] in puentes) == (e[1] in puentes))}
        auxiliar = {(2*x, 2*y) for x, y in mitad} | {(2*x+1, 2*y+1) for x, y in copia}
        auxiliar.update((2*x, 2*x+1) for x in puentes)
        if set(comprobar(auxiliar, len(auxiliar))) - {1, 3}:
            raise ValueError("Extensión auxiliar con un cuadrado par")
        u = [6 - (x in puentes) for x in range(256)]
        for x, y in mitad:
            u[x] -= 1
            u[y] -= 1
        caminos(mitad, puentes, u, max(V, key=lambda x: abs(u[x])))
        norma = sum(z*z for z in u)
        forma = 3*norma + 2*sum(signo(x, y, mitad)*u[x]*u[y] for x, y in CUBO)
        if forma != 1536 - len(auxiliar) or (forma + norma) % 2:
            raise ValueError("Forma cuadrática incorrecta")
        directo = 3072 - 4*len(mitad) - 2*len(puentes) + 2*len(mitad & internas) - len(internas)
        if directo != (forma + norma)//2:
            raise ValueError("Coste directo incorrecto")
        coste += directo
        for x in puentes:
            puntual[x] += 4*u[x] + sum(signo(x, y, mitad)*u[y] for y in (x ^ (1 << i) for i in range(8)))
    if coste != 4*(1536-m):
        raise ValueError("Identidad global incorrecta")
    for x in puentes:
        if puntual[x] != 2*sum(x in e for e in ausentes):
            raise ValueError(f"Identidad puntual incorrecta en {x}")


def cota_bipartita(n):
    # Suma mínima de pares de vecinos para e aristas repartidas en c vértices.
    def pares(e, c):
        d, resto = divmod(e, c)
        return c*d*(d-1)//2 + resto*d

    return max(e for b in range(1, n//2+1) for e in range(b*(n-b)+1)
               if pares(e, n-b) <= b*(b-1)//2)


if __name__ == "__main__":
    cotas = [cota_bipartita(n) for n in (3, 5, 6, 7, 8, 9, 11)]
    if cotas != [2, 4, 6, 7, 9, 10, 14]:
        raise ValueError(cotas)
    original = leer_original()
    otro = Path(__file__).with_name("testigo_dieciseis.txt")
    segundo = {tuple(map(int, fila.split())) for fila in otro.read_text().splitlines()}
    azar = Random(1533)
    for grafo in (original, segundo):
        for i in range(9):
            a, b = (cara(grafo, i, v) for v in (0, 1))
            p = {(x & ((1 << i)-1)) | ((x >> (i+1)) << i) for x, y in grafo if x ^ y == 1 << i}
            contraste(a, b, p)
            contraste(a, b, p - {min(p)})
            contraste(a, b, set())
            comunes = a & b
            orden = sorted(V)
            azar.shuffle(orden)
            mixto = set()
            for x in orden:
                if all((min(x, y), max(x, y)) not in comunes for y in mixto):
                    mixto.add(x)
            contraste(a, b, mixto)
    print("Cotas bipartitas:", cotas)
    print("Identidades global y puntual en 72 configuraciones, incluidas 18 con un puente menos")
    print("Productos de signos de dos y tres pasos en 144 mitades")
