"""Segunda exclusión de 2, 5 y 8 parejas libres en 11 × 11, con pesos módulo 23 y 43.

Una pieza es el trío de casillas que ocupa una ficha: A(i,j) ocupa f(i,j-1), f(i,j+1) y g(i,j);
B(i,j) ocupa f(i,j), g(i-1,j) y g(i+1,j). Un peso es una función de las 2n² casillas a Z/p con
suma cero en cada pieza. Como cada casilla está en tres piezas y p no es 3, la suma total es cero.
En una solución las casillas ocupadas se reparten en piezas, luego los huecos suman cero en todo peso.
No usa la inversa racional de invariante.py.
"""
from itertools import combinations
from math import comb

import numpy as np

N = 11
PRIMOS = (23, 43)
CASILLAS = [(t, i, j) for t in "fg" for i in range(N) for j in range(N)]
INDICE = {c: k for k, c in enumerate(CASILLAS)}
PIEZAS = [p for i in range(N) for j in range(N) for p in (
    (("f", i, (j - 1) % N), ("f", i, (j + 1) % N), ("g", i, j)),
    (("f", i, j), ("g", (i - 1) % N, j), ("g", (i + 1) % N, j)))]


def pesos(p):
    """Base del espacio de pesos módulo p, por eliminación de Gauss sobre las 242 piezas."""
    filas = [[0] * len(CASILLAS) for _ in PIEZAS]
    for fila, pieza in zip(filas, PIEZAS):
        for c in pieza:
            fila[INDICE[c]] = 1
    pivotes = []
    r = 0
    for col in range(len(CASILLAS)):
        f = next((x for x in range(r, len(filas)) if filas[x][col]), None)
        if f is None:
            continue
        filas[r], filas[f] = filas[f], filas[r]
        inv = pow(filas[r][col], -1, p)
        filas[r] = [v * inv % p for v in filas[r]]
        for x in range(len(filas)):
            if x != r and filas[x][col]:
                m = filas[x][col]
                filas[x] = [(a - m * b) % p for a, b in zip(filas[x], filas[r])]
        pivotes.append(col)
        r += 1
    base = []
    for libre in (c for c in range(len(CASILLAS)) if c not in pivotes):
        k = [0] * len(CASILLAS)
        k[libre] = 1
        for fila, col in zip(filas, pivotes):
            k[col] = -fila[libre] % p
        if any(sum(k[INDICE[c]] for c in pieza) % p for pieza in PIEZAS):
            raise ValueError("Peso inválido")
        base.append(k)
    return base


def tabla():
    """Una fila por casilla y una columna por peso de la base, con su módulo."""
    columnas, modulos = [], []
    for p in PRIMOS:
        for k in pesos(p):
            columnas.append(k)
            modulos.append(p)
    return np.array(columnas, dtype=np.int64).T, np.array(modulos, dtype=np.int64)


def buscar(S, modulos, w):
    """Conjuntos de w casillas con suma cero en todos los pesos y que contienen f(0,0) o g(0,0).

    Devuelve también cuántos subconjuntos del lado derecho se han examinado.
    """
    usados, escala, rango = [], [], 1
    for col, p in enumerate(modulos):       # tantas columnas como quepan en 62 bits forman la clave
        if rango * p < 2 ** 62:
            usados.append(col)
            escala.append(rango)
            rango *= int(p)
    mod, escala = modulos[usados], np.array(escala, dtype=np.int64)
    hallados, examinados = set(), 0
    for origen in (INDICE["f", 0, 0], INDICE["g", 0, 0]):
        resto = np.array([c for c in range(len(CASILLAS)) if c != origen])
        T = S[resto][:, usados]
        pares = np.array(list(combinations(range(len(resto)), 2)), dtype=np.int32)
        suma_pares = (T[pares[:, 0]] + T[pares[:, 1]]) % mod
        derecha = {2: 1, 5: 2, 6: 2, 8: 4}[w]              # casillas del lado derecho
        libres = w - 1 - derecha                          # el lado izquierdo es el origen más estas
        idx_i = np.array(list(combinations(range(len(resto)), libres)), dtype=np.int32).reshape(-1 if libres else 1, libres)
        tot_i = S[origen][usados] + np.zeros((len(idx_i), len(usados)), dtype=np.int64)
        for c in range(libres):
            tot_i += T[idx_i[:, c]]
        claves_i = (-tot_i % mod) @ escala
        orden = np.argsort(claves_i, kind="stable")
        claves_i, idx_i = claves_i[orden], idx_i[orden]
        if derecha == 1:
            bloques = [(np.arange(len(resto), dtype=np.int32).reshape(-1, 1), T)]
        elif derecha == 2:
            bloques = [(pares, suma_pares)]
        else:                                            # cuatro: dos pares a<b<c<d
            bloques = ((np.concatenate([np.broadcast_to(pares[u], (sel.sum(), 2)), pares[sel]], axis=1),
                        (suma_pares[sel] + suma_pares[u]) % mod)
                       for u in range(len(pares)) for sel in [pares[:, 0] > pares[u, 1]] if sel.any())
        for idx_d, tot_d in bloques:
            examinados += len(idx_d)
            claves = tot_d @ escala
            pos = np.minimum(np.searchsorted(claves_i, claves), len(claves_i) - 1)
            for t in np.nonzero(claves_i[pos] == claves)[0]:
                q = pos[t]
                while q < len(claves_i) and claves_i[q] == claves[t]:
                    elegidas = [origen] + [int(resto[x]) for x in (*idx_i[q], *idx_d[t])]
                    if len(set(elegidas)) == w and not (S[elegidas].sum(axis=0) % modulos).any():
                        hallados.add(frozenset(elegidas))
                    q += 1
    return hallados, examinados


if __name__ == "__main__":
    S, modulos = tabla()
    print("Pesos independientes:", {p: int((modulos == p).sum()) for p in PRIMOS})
    banda = "NE E O SO S N NE E O SO S".split()
    A = {(i, j) for i in range(N) for j in range(N) if not set(banda[(i + j) % N]) & set("NS")}
    B = {(i, j) for i in range(N) for j in range(N) if not set(banda[(i + j) % N]) & set("EO")}
    ocupadas = {c for (i, j) in A for c in PIEZAS[2 * (i * N + j)]} | {c for (i, j) in B for c in PIEZAS[2 * (i * N + j) + 1]}
    huecos = [INDICE[c] for c in CASILLAS if c not in ocupadas]
    if len(ocupadas) != 3 * (len(A) + len(B)) or len(huecos) != 11 or (S[huecos].sum(axis=0) % modulos).any():
        raise ValueError("La banda de 165 no pasa el control")
    if not (S[huecos[1:]].sum(axis=0) % modulos).any():
        raise ValueError("Los pesos no detectan la falta de un hueco")
    parejas = {frozenset(INDICE[c] for c in p + r) for p, r in combinations(PIEZAS, 2)
               if not set(p) & set(r) and {("f", 0, 0), ("g", 0, 0)} & set(p + r)}
    seis, _ = buscar(S, modulos, 6)
    if len(parejas) != 1401 or not parejas <= seis:
        raise ValueError("La búsqueda pierde parejas de piezas")
    print(f"Controles superados: banda de 11 huecos y 1401 parejas de piezas entre {len(seis)} conjuntos de seis")
    for w in (2, 5, 8):
        hallados, examinados = buscar(S, modulos, w)
        if hallados or examinados != 2 * comb(241, {2: 1, 5: 2, 8: 4}[w]):
            raise ValueError(f"w={w}: {len(hallados)} conjuntos con suma cero, {examinados} examinados")
        print(f"Ningún conjunto de {w} huecos suma cero en todos los pesos", flush=True)
