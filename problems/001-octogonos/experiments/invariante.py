"""¿Cuántas parejas libres exige el álgebra sola? Fichas con signo y búsqueda exacta por encuentro en el medio.

Con fichas enteras A y B (también negativas) y huecos d_f, d_g en {0, 1}:
    A(izq) + A(der) + B + d_f = 1        B(arriba) + B(abajo) + A + d_g = 1.
Al eliminar B queda (S_v S_h - 1) A = 1 + d_g - S_v d_f. Con q = (S_v S_h - 1)^(-1) exacta,
A = 1/3 + q * (d_g - S_v d_f) debe ser entera. Toda solución real cumple esta condición.
"""
import random
from fractions import Fraction
from itertools import combinations
from math import lcm

import numpy as np


def inversa(n):
    """q con (suma de las cuatro vecinas diagonales - identidad) q = delta en el origen. Gauss con fracciones."""
    N = n * n
    M = [[Fraction(0)] * (N + 1) for _ in range(N)]
    for i in range(n):
        for j in range(n):
            M[i * n + j][i * n + j] -= 1
            for di in (-1, 1):
                for dj in (-1, 1):
                    M[i * n + j][(i + di) % n * n + (j + dj) % n] += 1
    M[0][N] = Fraction(1)
    for c in range(N):
        p = next(r for r in range(c, N) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        M[c] = [v / M[c][c] for v in M[c]]
        for r in range(N):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return {(i, j): M[i * n + j][N] for i in range(n) for j in range(n)}


class Tablero:
    def __init__(self, n):
        self.n = n
        q = inversa(n)
        self.D = lcm(*(v.denominator for v in q.values()))
        self.Q = {c: int(v * self.D) % self.D for c, v in q.items()}
        self.coords = list(q)
        self.celdas = [(t, i, j) for t in "fg" for i, j in self.coords]

    def sindrome(self, hueco, x):
        t, i, j = hueco
        n, Q = self.n, self.Q
        if t == "g":
            return Q[(x[0] - i) % n, (x[1] - j) % n]
        return -Q[(x[0] - i - 1) % n, (x[1] - j) % n] - Q[(x[0] - i + 1) % n, (x[1] - j) % n]

    def compatible(self, huecos, modulo=None):
        # Sin `modulo`: condición completa. Con modulo = D/3: solo la parte ajena al recuento módulo 3.
        modulo = modulo or self.D
        objetivo = -self.D // 3 % modulo
        return all(sum(self.sindrome(h, x) for h in huecos) % modulo == objetivo for x in self.coords)


def huecos_de(n, A, B):
    f = [("f", i, j) for i in range(n) for j in range(n)
         if (i, (j - 1) % n) not in A and (i, (j + 1) % n) not in A and (i, j) not in B]
    g = [("g", i, j) for i in range(n) for j in range(n)
         if ((i - 1) % n, j) not in B and ((i + 1) % n, j) not in B and (i, j) not in A]
    return f + g


def huecos_banda(n):
    fila = ("NE E O SO S N".split() * (n // 6 + 1))[:n]
    celdas = [(i, j) for i in range(n) for j in range(n)]
    A = {(i, j) for i, j in celdas if not set(fila[(i + j) % n]) & set("NS")}
    B = {(i, j) for i, j in celdas if not set(fila[(i + j) % n]) & set("EO")}
    return huecos_de(n, A, B)


def buscar(tab, w, modulo=None, sondas=6):
    """Todos los conjuntos compatibles de w huecos que contienen f(0,0) o g(0,0). Por traslación no hay más casos."""
    m = tab.D // 3
    k = sondas
    while m ** k >= 2 ** 62:
        k -= 1
    xs = random.Random(1).sample(tab.coords, k)
    pesos = np.array([m ** e for e in range(k)], dtype=np.int64)
    hallados = set()
    for origen in (("f", 0, 0), ("g", 0, 0)):
        resto = [c for c in tab.celdas if c != origen]
        S = np.array([[tab.sindrome(c, x) % m for x in xs] for c in resto], dtype=np.int64)
        s0 = np.array([tab.sindrome(origen, x) % m for x in xs], dtype=np.int64)

        def sumas(r):
            if r == 0:
                return np.zeros((1, 0), dtype=np.int32), np.zeros((1, k), dtype=np.int64)
            idx = np.array(list(combinations(range(len(resto)), r)), dtype=np.int32)
            return idx, sum(S[idx[:, col]] for col in range(r)) % m

        izquierda = (w - 1) // 2
        idx_i, tot_i = sumas(izquierda)
        claves_i = ((tot_i + s0) % m) @ pesos
        orden = np.argsort(claves_i, kind="stable")
        claves_i, idx_i = claves_i[orden], idx_i[orden]
        # Lado derecho: un primer elemento a y un subconjunto de índices mayores.
        idx_p, tot_p = sumas(w - 2 - izquierda)
        for a in range(len(resto)):
            sel = idx_p[:, 0] > a if idx_p.shape[1] else np.ones(1, dtype=bool)
            if not sel.any():
                continue
            idx_d = np.concatenate([np.full((int(sel.sum()), 1), a, dtype=np.int32), idx_p[sel]], axis=1)
            claves = (-(tot_p[sel] + S[a]) % m) @ pesos
            pos = np.minimum(np.searchsorted(claves_i, claves), len(claves_i) - 1)
            for t in np.nonzero(claves_i[pos] == claves)[0]:
                p = pos[t]
                while p < len(claves_i) and claves_i[p] == claves[t]:
                    indices = (*idx_i[p], *idx_d[t])
                    huecos = [origen] + [resto[u] for u in indices]
                    if len(set(indices)) == w - 1 and tab.compatible(huecos, modulo):
                        hallados.add(frozenset(huecos))
                    p += 1
    return hallados


def controles():
    cinco, siete, once = Tablero(5), Tablero(7), Tablero(11)
    if (cinco.D, siete.D, once.D) != (6, 39, 2967):
        raise ValueError("Exponentes inesperados")
    for tab in (cinco, once):
        banda = huecos_banda(tab.n)
        if len(banda) != tab.n or not tab.compatible(banda) or tab.compatible(banda[1:]):
            raise ValueError("La banda no pasa el control")
    if buscar(cinco, 2) or not buscar(cinco, 5) or buscar(siete, 2) or not buscar(siete, 5):
        raise ValueError("No se reproduce la relajación en 5 y 7")
    # En 11, con seis huecos y sin el recuento módulo 3, deben salir todas las parejas de piezas disjuntas.
    n = 11
    piezas = [p for i in range(n) for j in range(n) for p in (
        frozenset({("f", i, j), ("g", (i - 1) % n, j), ("g", (i + 1) % n, j)}),
        frozenset({("g", i, j), ("f", i, (j - 1) % n), ("f", i, (j + 1) % n)}))]
    esperadas = {p | r for p, r in combinations(piezas, 2)
                 if not p & r and {("f", 0, 0), ("g", 0, 0)} & (p | r)}
    if len(esperadas) != 1401 or not esperadas <= buscar(once, 6, modulo=once.D // 3):
        raise ValueError("La búsqueda pierde parejas de piezas")
    return once


if __name__ == "__main__":
    once = controles()
    print("Controles superados: banda en 5 y 11, relajación en 5 y 7, 1401 parejas de piezas en 11")
    for w in (2, 5, 8):
        if buscar(once, w):
            raise ValueError(f"Hay {w} huecos compatibles en 11 × 11")
        print(f"11 × 11: ningún conjunto de {w} huecos es compatible", flush=True)
    print("Con el recuento módulo 3, toda solución de 11 × 11 tiene al menos 11 parejas libres: a(11) ≥ 165")
