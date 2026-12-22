#!/usr/bin/env python3
"""Contraste numérico de las hipótesis 1 y 3 de proofs/cajas.md sobre la copia reflejada.

Para Bose–Chowla y Ruzsa con q=p primo toma como conjunto de altas X=(h-D)\\D,
que según proofs/curvas.md (2) está en una cónica del plano del grupo. Para cada
x en X y a en D define c=phi_x(a) y b=tau_x(a) por a+b=x+c con b, c en D.
Comprueba sobre puntos racionales:
  - hipótesis 1 (parte racional): las involuciones tau_x son distintas;
  - hipótesis 3 (parte racional): para cada (a, c) hay a lo sumo 2 altas con
    phi_x(a)=c (Bézout recta-cónica);
y mide la norma en media cero del operador T(c,a)=#{x: phi_x(a)=c}/|X|,
comparada con un conjunto aleatorio de exteriores del mismo tamaño.
No sustituye a la prueba: los lemas son asintóticos con constantes no explícitas.

Uso: python3 curvas_hipotesis.py
"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from modelos import bose, ruzsa  # noqa: E402

random.seed(7)


def maps(v, D, Dset, x):
    phi, tau = {}, {}
    for a in D:
        for b in D:
            c = (a + b - x) % v
            if c in Dset:
                phi[a] = c
                tau[a] = b
    return phi, tau


def centered_norm(D, phis):
    idx = {m: i for i, m in enumerate(D)}
    n = len(D)
    N = len(phis)
    def center(z):
        m = sum(z) / n
        return [t - m for t in z]
    def T(z):
        z = center(z)
        y = [0.0] * n
        for phi in phis:
            for a, c in phi.items():
                y[idx[c]] += z[idx[a]] / N
        return center(y)
    def Tt(z):
        z = center(z)
        y = [0.0] * n
        for phi in phis:
            for a, c in phi.items():
                y[idx[a]] += z[idx[c]] / N
        return center(y)
    x = [random.random() - 0.5 for _ in range(n)]
    lam = 0.0
    for _ in range(300):
        y = Tt(T(x))
        nrm = math.sqrt(sum(t * t for t in y))
        if nrm == 0:
            return 0.0
        lam = math.sqrt(nrm)
        x = [t / nrm for t in y]
    return lam


def main():
    for name, build in (("Bose", bose), ("Ruzsa", ruzsa)):
        for p in (13, 23, 31):
            v, marks, _ = build(p)
            D = sorted(marks)
            Dset = set(D)
            for h in random.sample(range(1, v), 2):
                X = sorted({(h - d) % v for d in D} - Dset)
                data = [maps(v, D, Dset, x) for x in X]
                taus = [tuple(sorted(t.items())) for _, t in data]
                distinct = len(set(taus)) == len(taus)
                cnt = {}
                for phi, _ in data:
                    for a, c in phi.items():
                        cnt[(a, c)] = cnt.get((a, c), 0) + 1
                hyp3 = max(cnt.values())
                nX = centered_norm(D, [phi for phi, _ in data])
                ext = [x for x in range(v) if x not in Dset]
                R = random.sample(ext, len(X))
                nR = centered_norm(D, [maps(v, D, Dset, x)[0] for x in R])
                print(f"{name:5s} q={p:2d} h={h:4d} |X|={len(X):2d}  tau distintas={distinct}  "
                      f"max#{{x:phi_x(a)=c}}={hyp3}  norma(T_X)={nX:.3f}  norma(aleatorio)={nR:.3f}  "
                      f"2/sqrt|X|={2/math.sqrt(len(X)):.3f}")


if __name__ == "__main__":
    main()
