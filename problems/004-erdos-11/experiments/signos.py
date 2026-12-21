"""Condición de signos módulo 3 para marcas de un solo divisor de M_k."""
from collections import defaultdict
from itertools import combinations
from math import gcd, isqrt


def arcos(a, m):
    """Representantes por el teorema chino de los códigos de A2 en las bases menores que k."""
    k = len(a)
    if k < 4 or m < 1:
        raise ValueError("Se necesita k ≥ 4 y un divisor positivo")
    modulo = 1
    for q in range(2, k):
        if all(q % t for t in range(2, isqrt(q)+1)):
            u = q**((k-2)//(q-1))
            if len({x % (u*q) for x in a}) < k:
                raise ValueError("Códigos repetidos al final de una base")
            modulo *= u
    aristas = {}
    for i, j in combinations(range(len(a)), 2):
        v = a[j]-a[i]
        g = gcd(modulo, v)
        if g % m:
            continue
        q = 1
        while g % (3*q) == 0:
            q *= 3
        aristas[i, j] = ((q, a[i] % q), int((v//g) % 3 == 2))
    return aristas


def orientar(a, m):
    """Devuelve los giros y un orden compatible o None si se fuerza un ciclo."""
    k = len(a)
    aristas = arcos(a, m)
    vecinos = defaultdict(list)
    for i, j, l in combinations(range(k), 3):
        if (i, j) not in aristas or (j, l) not in aristas:
            continue
        u, v = aristas[i, j], aristas[j, l]
        nodo, bit = aristas[i, l]
        t = sorted((u, v, (nodo, 1-bit)))
        if t[0][0] == t[2][0]:
            if t[0] == t[2]:
                return None
            continue
        if t[0][0] != t[1][0]:
            t.reverse()
        (n, b), (n2, b2), (r, c) = t
        assert n == n2
        if b == b2:
            paridad = 1 ^ b ^ c
            vecinos[n].append((r, paridad))
            vecinos[r].append((n, paridad))

    giros = {}
    for raiz, _ in aristas.values():
        if raiz in giros:
            continue
        giros[raiz] = 0
        pila = [raiz]
        while pila:
            n = pila.pop()
            for r, p in vecinos[n]:
                valor = giros[n] ^ p
                if r not in giros:
                    giros[r] = valor
                    pila.append(r)
                elif giros[r] != valor:
                    return None

    entradas = [0]*k
    for (i, j), (n, b) in aristas.items():
        entradas[i if giros[n] ^ b else j] += 1
    orden = sorted(range(k), key=entradas.__getitem__)
    assert all((entradas[i] > entradas[j]) == bool(giros[n] ^ b) and entradas[i] != entradas[j]
               for (i, j), (n, b) in aristas.items())
    return giros, tuple(orden)
