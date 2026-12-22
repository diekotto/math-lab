"""Contrastes por ordenador de proofs/arcos.md y proofs/ordenes.md.

1. Recuenta por otro método (búsqueda en profundidad) las reglas de diámetro
   3 a 18, los círculos válidos con periodo en [l+1, 2l], los cambios de corte
   y los arcos que citan arcos.py y ordenes.py (1322, 5656, 49304, 70440).
2. En conjuntos de Singer de orden primo q (P = q^2+q+1, m = q+1, el caso
   más ajustado P = m(m-1)+1) mide el exceso del mayor arco de k huecos
   sobre k(m-1)+(m-1)/2, dividido por m, y lo compara con c_k.
Uso: python3 -B circulos_independiente.py [q ...]   (por defecto q = 2003)
"""

import sys
from itertools import combinations


def reglas(l):
    """Reglas de Golomb con 0 y l y al menos 3 marcas."""
    out = []

    def dfs(marcas, difs, siguiente):
        if len(marcas) >= 2:
            nuevas = {l - x for x in marcas}
            if len(nuevas) == len(marcas) and not (nuevas & difs):
                out.append(tuple(marcas) + (l,))
        for x in range(siguiente, l):
            nuevas = {x - y for y in marcas} | {l - x}
            if len(nuevas) == len(marcas)+1 and not (nuevas & difs):
                # l-x se comprueba aquí para podar; se vuelve a incluir al cerrar.
                dfs(marcas + [x], difs | {x - y for y in marcas}, x+1)

    dfs([0], set(), 1)
    return out


def es_sidon_mod(a, p):
    d = {(y-x) % p for x in a for y in a if x != y}
    return len(d) == len(a)*(len(a)-1)


def recuentos():
    nreglas = circulos = cortes = arcos = 0
    for l in range(3, 19):
        for a in reglas(l):
            assert len({y-x for x, y in combinations(a, 2)}) == len(a)*(len(a)-1)//2
            nreglas += 1
            m = len(a)
            cortes += (m-2)*l
            for p in range(l+1, 2*l+1):
                if es_sidon_mod(a, p):
                    circulos += 1
                    arcos += m*(m-1)
    print("reglas, círculos, cortes, arcos:", nreglas, circulos, cortes, arcos)
    assert (nreglas, circulos, cortes, arcos) == (1322, 5656, 49304, 70440)


def primos(n):
    f, d = set(), 2
    while d*d <= n:
        while n % d == 0:
            f.add(d)
            n //= d
        d += 1
    if n > 1:
        f.add(n)
    return f


def singer(q):
    """Singer: {i < n : theta^i tiene coeficiente nulo en theta^2}, n = q^2+q+1."""
    n = q*q+q+1
    for c0 in range(1, q):
        for c1 in range(q):
            for c2 in range(q):
                # x^3 = c2 x^2 + c1 x + c0
                def mul_theta(v):
                    a, b, c = v
                    return ((c*c0) % q, (a + c*c1) % q, (b + c*c2) % q)

                def potencia(e):
                    # theta^e por cuadrados con multiplicación genérica
                    res, base = (1, 0, 0), (0, 1, 0)
                    while e:
                        if e & 1:
                            res = mul(res, base)
                        base = mul(base, base)
                        e >>= 1
                    return res

                def mul(u, v):
                    prod = [0]*5
                    for i in range(3):
                        for j in range(3):
                            prod[i+j] += u[i]*v[j]
                    for g in (4, 3):
                        t = prod[g]
                        prod[g] = 0
                        prod[g-1] += t*c2
                        prod[g-2] += t*c1
                        prod[g-3] += t*c0
                    return tuple(x % q for x in prod[:3])

                # Raíz sin factor lineal: ninguna raíz en GF(q).
                if any((x**3 - c2*x*x - c1*x - c0) % q == 0 for x in range(q)):
                    continue
                # Orden de theta en el cociente por GF(q)^*: debe ser n.
                if all(potencia(n//p)[1:] != (0, 0) for p in primos(n)):
                    v, a = (1, 0, 0), []
                    for i in range(n):
                        if v[2] == 0:
                            a.append(i)
                        v = mul_theta(v)
                    return n, a
    raise RuntimeError


def excesos(q):
    n, a = singer(q)
    m = len(a)
    assert m == q+1 and es_sidon_mod(a, n)
    doble = a + [x+n for x in a]
    peor, primeros = None, []
    for k in range(1, m):
        H = max(doble[i+k]-doble[i] for i in range(m))
        e = (H - k*(m-1) - (m-1)/2)/m
        c = 0.001 if k == 2 else 0.00025
        assert H - k*(m-1) - (m-1)/2 > c*m
        if k <= 2:
            primeros.append(round(e, 3))
        if peor is None or e < peor[1]:
            peor = (k, e)
    print(f"Singer q={q}, m={m}, P={n}: menor exceso normalizado {peor[1]:.4f} en k={peor[0]}"
          f"; k=1, 2: {primeros} (teorema: > 0,00025; 0,001 si k=2)")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    recuentos()
    for q in map(int, sys.argv[1:] or ["2003"]):
        excesos(q)
