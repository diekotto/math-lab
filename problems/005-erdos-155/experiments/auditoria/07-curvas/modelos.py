#!/usr/bin/env python3
"""Contraste numérico de proofs/dos-copias.md y proofs/conica.md en órdenes primos pequeños.

Para Singer, Bose–Chowla y Ruzsa con q=p primo construye D en Z_v y, para cada
traslación h probada y cada marca a de D, la involución parcial de D
    t <-> c   si   t + c - (a - h) pertenece a D (mod v).
Comprueba con aritmética exacta en F_p:
  1. que cada involución es una homografía de traza cero en el parámetro del modelo
     (con menos de 4 parejas o menos de 7 matrices el control queda indeterminado);
  2. que las clases de esas matrices están en una cónica no degenerada del plano
     de traza cero (la parametrización cuadrática de dos-copias §1);
  3. las fórmulas explícitas de Bose y Ruzsa escritas en dos-copias §1.
Mide además en coma flotante la norma de sum_{a in B} P_a en las funciones de
media cero y la compara con 4 q^{1/3} sqrt|B| (conica.md (1)).
Comprueba por último el ejemplo de la mitad (dos-copias §3).

Uso: python3 modelos.py
Solo biblioteca estándar. Semilla fija.
"""
import math
import random

random.seed(20261222)


# ---------- cuerpos F_{p^k} como tuplas de coeficientes ----------

def poly_mulmod(a, b, mod, p):
    k = len(mod) - 1  # mod mónico de grado k, coeficientes de grado 0..k
    r = [0] * (2 * k - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    for d in range(2 * k - 2, k - 1, -1):
        c = r[d]
        if c:
            for i in range(k + 1):
                r[d - k + i] = (r[d - k + i] - c * mod[i]) % p
    return tuple(r[:k])


def irreducible(p, k):
    """Primer polinomio mónico sin raíces (k<=3 basta para irreducible)."""
    from itertools import product
    for coefs in product(range(p), repeat=k):
        mod = list(coefs) + [1]
        if all(sum(mod[i] * pow(x, i, p) for i in range(k + 1)) % p for x in range(p)):
            return mod
    raise RuntimeError


def log_table(p, k, mod):
    order = p ** k - 1
    from itertools import product
    one = tuple([1] + [0] * (k - 1))
    for cand in product(range(p), repeat=k):
        if not any(cand):
            continue
        g = tuple(cand)
        log = {}
        x = one
        for i in range(order):
            if x in log:
                break
            log[x] = i
            x = poly_mulmod(x, g, mod, p)
        if len(log) == order:
            return g, log
    raise RuntimeError


# ---------- modelos: D en Z_v y parámetro de cada marca ----------

def bose(p):
    mod = irreducible(p, 2)  # theta^2 = -mod[1] theta - mod[0]
    _, log = log_table(p, 2, mod)
    v = p * p - 1
    marks = {}
    for s in range(p):
        marks[log[(s, 1)]] = s  # theta + s
    T, N = (-mod[1]) % p, mod[0] % p  # theta^2 = T theta - N
    return v, marks, {"mod": mod, "log": log, "T": T, "N": N}


def ruzsa(p):
    g = next(x for x in range(2, p) if all(pow(x, (p - 1) // r, p) != 1
                                           for r in range(2, p) if (p - 1) % r == 0 and all(r % s for s in range(2, r))))
    lg = {pow(g, i, p): i for i in range(p - 1)}
    v = p * (p - 1)
    marks = {}
    for s in range(1, p):
        # a = s mod p, a = log s mod p-1
        a = next(a for a in range(lg[s], v, p - 1) if a % p == s)
        marks[a] = s
    return v, marks, {"g": g, "lg": lg}


def singer(p):
    mod = irreducible(p, 3)
    _, log = log_table(p, 3, mod)
    v = p * p + p + 1
    # traza: Tr(x) = x + x^p + x^{p^2}
    def fpow(x, e):
        r = (1, 0, 0)
        while e:
            if e & 1:
                r = poly_mulmod(r, x, mod, p)
            x = poly_mulmod(x, x, mod, p)
            e >>= 1
        return r
    def tr(x):
        a = fpow(x, p)
        b = fpow(a, p)
        return (x[0] + a[0] + b[0]) % p, (x[1] + a[1] + b[1]) % p, (x[2] + a[2] + b[2]) % p
    W = [x for x in log if tr(x) == (0, 0, 0)]
    # base u, w del plano de traza cero
    u = W[0]
    w = next(x for x in W if all(tuple(c * y % p for y in u) != x for c in range(p)))
    marks = {}
    for s in range(p):
        e = tuple((u[i] + s * w[i]) % p for i in range(3))
        marks[log[e] % v] = s
    marks[log[w] % v] = None  # infinito
    return v, marks, {}


# ---------- álgebra lineal en F_p ----------

def nullspace_mod(rows, ncols, p):
    rows = [list(r) for r in rows]
    piv = []
    r = 0
    for c in range(ncols):
        pr = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if pr is None:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        inv = pow(rows[r][c], p - 2, p)
        rows[r] = [x * inv % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        vec = [0] * ncols
        vec[f] = 1
        for i, c in enumerate(piv):
            vec[c] = (-rows[i][f]) % p
        basis.append(vec)
    return basis


def mobius_of(pairs, p):
    """Matriz (al, be, ga, de) con c*(ga t + de) = al t + be; t, c en P^1 (None = inf)."""
    rows = []
    for t, c in pairs:
        if t is None and c is None:
            rows.append([0, 0, 1, 0])  # ga = 0
        elif t is None:
            rows.append([1, 0, (-c) % p, 0])  # al = c ga
        elif c is None:
            rows.append([0, 0, t, 1])  # ga t + de = 0
        else:
            rows.append([t % p, 1, (-c * t) % p, (-c) % p])
    ns = nullspace_mod(rows, 4, p)
    return ns


def involutions(v, marks, h):
    Dset = set(marks)
    out = {}
    for a in marks:
        xi = (a - h) % v
        sig = {}
        for t in marks:
            for c in marks:
                if (t + c - xi) % v in Dset:
                    sig[t] = c  # para cada t hay a lo sumo un c salvo t = xi
        out[a] = sig
    return out


def check_conic(points, p):
    """points: vectores (al, be, ga). ¿Están en una sola cónica no degenerada y no en una recta?"""
    mons = [[x * x % p, y * y % p, z * z % p, x * y % p, x * z % p, y * z % p] for x, y, z in points]
    ns = nullspace_mod(mons, 6, p)
    lin = nullspace_mod([list(pt) for pt in points], 3, p)
    nondeg = None
    if len(ns) == 1 and p % 2:
        A, B, C, D_, E, F = ns[0]
        inv2 = pow(2, p - 2, p)
        M = [[A, D_ * inv2, E * inv2], [D_ * inv2, B, F * inv2], [E * inv2, F * inv2, C]]
        det = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
               - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
               + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])) % p
        nondeg = det != 0
    return len(ns), len(lin), nondeg


def centered_norm(n_index, ops):
    """Norma de sum P_a en el complemento de las constantes (iteración de potencias)."""
    idx = {m: i for i, m in enumerate(n_index)}
    n = len(n_index)
    x = [random.random() - 0.5 for _ in range(n)]
    def center(z):
        m = sum(z) / n
        return [t - m for t in z]
    def apply(z):
        z = center(z)
        y = [0.0] * n
        for sig in ops:
            for t, c in sig.items():
                y[idx[c]] += z[idx[t]]
        return center(y)
    lam = 0.0
    for _ in range(300):
        y = apply(apply(x))
        nrm = math.sqrt(sum(t * t for t in y))
        if nrm == 0:
            return 0.0
        lam = math.sqrt(nrm / math.sqrt(sum(t * t for t in x)))
        x = [t / nrm for t in y]
    return lam


def is_sidon_mod(A, v):
    seen = set()
    for i, a in enumerate(A):
        for b in A[i:]:
            s = (a + b) % v
            if s in seen:
                return False
            seen.add(s)
    return True


def main():
    print("== 1-3. Homografías, cónica y fórmulas explícitas ==")
    for name, build, primes in (("Ruzsa", ruzsa, [5, 7, 11, 13, 17, 19]),
                                ("Bose", bose, [5, 7, 11, 13, 17, 19]),
                                ("Singer", singer, [3, 5, 7, 11, 13])):
        for p in primes:
            v, marks, extra = build(p)
            hs = random.sample(range(1, v), min(6, v - 1))
            bad_mob = bad_tr = bad_conic = bad_formula = indet = 0
            for h in hs:
                inv = involutions(v, marks, h)
                pts = []
                for a, sig in inv.items():
                    if ((a - h) % v) in marks:
                        continue  # a - h en D: excluido (E_0)
                    pairs = [(marks[t], marks[c]) for t, c in sig.items()]
                    ns = mobius_of(pairs, p)
                    if len(pairs) < 4:
                        indet += 1
                        continue
                    if len(ns) != 1:
                        bad_mob += 1
                        continue
                    al, be, ga, de = ns[0]
                    if (al + de) % p:
                        bad_tr += 1
                    pts.append((al, be, ga))
                    if name == "Bose":
                        s = marks[a]
                        T, N, log, mod = extra["T"], extra["N"], extra["log"], extra["mod"]
                        # delta = (theta + s)/H con H = g^h: representante de a - h
                        inv_log = {e: x for x, e in log.items()}
                        delta = inv_log[(a - h) % v]
                        d, e = delta
                        M = (d, (-d * d + (1 - e) * (d * T + e * N)) % p, e, (-d) % p)
                        # comparar con ns[0] salvo escala
                        if any((M[i] * ns[0][j] - M[j] * ns[0][i]) % p for i in range(4) for j in range(4)):
                            bad_formula += 1
                    if name == "Ruzsa":
                        s = marks[a]
                        g, lg = extra["g"], extra["lg"]
                        # a - h = (s - dd, r s): componentes aditiva y multiplicativa
                        xi = (a - h) % v
                        add, mul = xi % p, pow(g, xi % (p - 1), p)
                        dd = (s - add) % p
                        r = mul * pow(s, p - 2, p) % p
                        M = (r * s % p, (-r * s * (s - dd)) % p, 1, (-r * s) % p)
                        if any((M[i] * ns[0][j] - M[j] * ns[0][i]) % p for i in range(4) for j in range(4)):
                            bad_formula += 1
                if len(pts) < 7:
                    indet += 1
                    continue
                nconic, nline, nondeg = check_conic(pts, p)
                if not (nconic == 1 and nline == 0 and nondeg in (True, None)):
                    bad_conic += 1
            print(f"{name:6s} p={p:2d} v={v:5d} |D|={len(marks):3d}  h probados={len(hs)}  "
                  f"no-homografía={bad_mob}  traza≠0={bad_tr}  fuera-de-cónica={bad_conic}  "
                  f"fórmula≠={bad_formula if name != 'Singer' else '-'}  indeterminados={indet}")

    print("\n== 4. Norma de sum_{a in B} P_a en media cero frente a 4 q^(1/3) sqrt|B| ==")
    for name, build, p in (("Ruzsa", ruzsa, 31), ("Bose", bose, 31), ("Singer", singer, 13)):
        v, marks, _ = build(p)
        Dl = sorted(marks)
        for h in random.sample(range(1, v), 3):
            inv = involutions(v, marks, h)
            for frac in (1.0, 0.5):
                B = Dl if frac == 1.0 else random.sample(Dl, len(Dl) // 2)
                B = [a for a in B if ((a - h) % v) not in marks]
                nrm = centered_norm(Dl, [inv[a] for a in B])
                bound = 4 * p ** (1 / 3) * math.sqrt(len(B))
                print(f"{name:6s} q={p} h={h:5d} |B|={len(B):3d}  norma={nrm:7.3f}  "
                      f"2sqrt|B|={2*math.sqrt(len(B)):6.2f}  cota={bound:7.2f}  ok={nrm <= bound}")

    print("\n== 5. Ejemplo de la mitad (dos-copias §3) ==")
    for p in (5, 7, 11, 13, 17, 19, 23):
        v, marks, _ = bose(p)
        D = sorted(marks)
        u = 1 + v // 2
        A = sorted(u * a % v for a in D)
        Ds = set(D)
        D2 = {(d + v // 2) % v for d in D}
        print(f"Bose  q={p:2d}: Sidon mod v={is_sidon_mod(A, v)}  |A∩D|={len(Ds & set(A))}  "
              f"|A∩(D+v/2)|={len(D2 & set(A))}  (q±1)/2=({(p-1)//2},{(p+1)//2})")
    for p in (5, 13, 17, 29):
        v, marks, _ = ruzsa(p)
        D = sorted(marks)
        u = 1 + v // 2
        A = sorted(u * a % v for a in D)
        Ds = set(D)
        D2 = {(d + v // 2) % v for d in D}
        print(f"Ruzsa p={p:2d}: Sidon mod v={is_sidon_mod(A, v)}  |A∩D|={len(Ds & set(A))}  "
              f"|A∩(D+v/2)|={len(D2 & set(A))}  n/2={len(D)//2}")


if __name__ == "__main__":
    main()
