"""Valor numérico del programa de Shearer para una lista de n marcas (contraste de proofs/shearer.md).

Uso:  python3 -B experiments/auditoria/10-shearer/programa_shearer.py [n_max [n_min [paso]]]

Resuelve, en coma flotante, por generación de cortes sobre el dual (símplex revisado):
  limite : min L  con  suma de k distancias >= k^2/2 y suma de k complementos (L-d) >= k^2/2,
           que es L_inf(n) de proofs/comparacion.md (épsilon = 0 en (4) de shearer.md);
  una    : min D  con  suma de k distancias >= k(k+1)/2 y de k complementos >= k(k-1)/2,
           que es L_1(n), el programa de Shearer para una sola regla.
Se imponen huecos simétricos (sin pérdida: el programa es convexo e invariante por reflexión).
Para cada programa da dos cotas en coma flotante:
  sup : L de un punto que cumple todas las restricciones (comprobadas al ordenar), luego >= óptimo;
  inf : cota dual por dualidad débil, corrigiendo los residuos del dual, luego <= óptimo.
Es evidencia numérica sin aritmética exacta. Compara (L - n^2 + (4 sqrt2/3) n^{3/2})/n con 59/36.
"""

from math import sqrt
import sys


def invertir(m):
    k = len(m)
    a = [fila[:] + [float(i == j) for j in range(k)] for i, fila in enumerate(m)]
    for c in range(k):
        p = max(range(c, k), key=lambda i: abs(a[i][c]))
        a[c], a[p] = a[p], a[c]
        piv = a[c][c]
        a[c] = [x / piv for x in a[c]]
        for i in range(k):
            if i != c and a[i][c] != 0.0:
                f = a[i][c]
                a[i] = [x - f * y for x, y in zip(a[i], a[c])]
    return [fila[k:] for fila in a]


def resolver(n, r_dist, r_comp, max_iter=400000):
    nv = n // 2  # huecos independientes: g_t = g_{n-2-t}
    var = [min(t, n - 2 - t) for t in range(n - 1)]
    filas = nv + 1  # más la fila de L
    tol = 1e-11 * n ** 4
    pares = [(i, j) for i in range(n) for j in range(i + 1, n)]
    # Coste primal min L, con una perturbación mínima de los huecos contra ciclos del dual.
    c = [1e-10 * (t + 1) / nv for t in range(nv)] + [1.0]
    unidad = [[float(i == j) for j in range(filas)] for i in range(filas)]
    base = [(unidad[i], 0.0) for i in range(filas)]  # (columna, beneficio) de cada básica
    binv = [f[:] for f in unidad]
    for it in range(max_iter):
        if it % 100 == 99:  # refactorizar para no acumular error
            binv = invertir([[base[j][0][i] for j in range(filas)] for i in range(filas)])
        xb = [sum(binv[i][j] * c[j] for j in range(filas)) for i in range(filas)]
        pi = [sum(base[i][1] * binv[i][j] for i in range(filas)) for j in range(filas)]
        g, L = [pi[var[t]] for t in range(n - 1)], pi[-1]
        pos = [0.0]
        for x in g:
            pos.append(pos[-1] + x)
        orden = sorted(pares, key=lambda p: pos[p[1]] - pos[p[0]])
        mejor = (tol, None)
        acum = 0.0
        for k, (i, j) in enumerate(orden, 1):
            acum += pos[j] - pos[i]
            if r_dist(k) - acum > mejor[0]:
                mejor = (r_dist(k) - acum, ("d", k))
        acum = 0.0
        for k, (i, j) in enumerate(reversed(orden), 1):
            acum += L - (pos[j] - pos[i])
            if r_comp(k) - acum > mejor[0]:
                mejor = (r_comp(k) - acum, ("c", k))
        if mejor[1] is None:
            assert min(g) > 0 and pos[-1] <= L + 1e-9 * n * n
            # Cota dual: y = xb (recortado a >= 0) con residuos R = A^T y.
            y = [max(0.0, v) for v in xb]
            R = [sum(base[i][0][j] * y[i] for i in range(filas)) for j in range(filas)]
            obj = sum(base[i][1] * y[i] for i in range(filas))
            # Para (g, L) factible: obj <= sum_j R_j x_j <= (R_L + max(R_g)^+) L, pues sum g <= L.
            inferior = obj / (R[-1] + max(0.0, max(R[:-1])))
            return L, inferior
        tipo, k = mejor[1]
        sel = orden[:k] if tipo == "d" else orden[len(orden) - k:]
        col = [0.0] * filas
        for i, j in sel:
            for t in range(i, j):
                col[var[t]] += 1.0
        if tipo == "c":
            col = [-x for x in col[:-1]] + [float(k)]
        beneficio = r_dist(k) if tipo == "d" else r_comp(k)
        d = [sum(binv[i][j] * col[j] for j in range(filas)) for i in range(filas)]
        cand = [(xb[i] / d[i], i) for i in range(filas) if d[i] > 1e-12]
        if not cand:
            raise RuntimeError("dual no acotado")
        _, p = min(cand)
        piv = d[p]
        binv[p] = [x / piv for x in binv[p]]
        for i in range(filas):
            if i != p and d[i] != 0.0:
                f = d[i]
                binv[i] = [x - f * y for x, y in zip(binv[i], binv[p])]
        base[p] = (col, beneficio)
    raise RuntimeError("sin convergencia")


def main():
    n_max = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    n_min = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    paso = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    c = 4 * sqrt(2) / 3

    def coef(L, n):
        return (L - n * n + c * n ** 1.5) / n

    print("  n | L_inf: inf     sup           coef(sup) | L_1: inf       sup           coef(sup)",
          flush=True)
    for n in range(n_min, n_max + 1, paso):
        si, ii = resolver(n, lambda k: k * k / 2, lambda k: k * k / 2)
        s1, i1 = resolver(n, lambda k: k * (k + 1) / 2, lambda k: k * (k - 1) / 2)
        print(f"{n:3d} | {ii:13.6f} {si:13.6f} {coef(si, n):8.4f} | {i1:13.6f} {s1:13.6f} {coef(s1, n):8.4f}",
              flush=True)
    print(f"59/36 = {59/36:.4f}")


if __name__ == "__main__":
    main()
