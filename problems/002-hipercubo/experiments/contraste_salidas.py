"""Reproduce las tablas pequeñas de proofs/salidas.md con aritmética entera."""

from itertools import product


def phi(x):
    return x*(x-1)//2


def vecinos(a, b, faltan):
    if not a:
        return 0
    q, r = divmod(max(0, a*(b-3)+phi(a)+faltan), a)
    return (a-r)*phi(q) + r*phi(q+1)


def tablas(h):
    n = 1 << h
    d = 9-h
    for s in range(2, 5):
        t = d-s
        for u in range(h+1):
            for aa in product(range(s+1), repeat=n):
                for bb in product(range(t+1), repeat=n):
                    if 2*sum(aa) <= n*s or 2*sum(bb) <= n*t:
                        continue
                    if (aa, bb) > (aa[::-1], bb[::-1]):
                        continue

                    ra, rb = u*(sum(aa)-s), u*(sum(bb)-t)
                    f = h-u + ra + rb
                    if h and not u:
                        f += abs(aa[0]-aa[1]) + abs(bb[0]-bb[1])
                    q = (6*n-2*h)*(d+1)-n*(phi(d)+s*t)+2*f
                    p = 0
                    c = []
                    for a, b in zip(aa, bb):
                        q += a*(a-2-s+t) + b*(b-2-t+s)
                        p += phi(6-a-b-u) + vecinos(a, b, ra) + vecinos(b, a, rb)
                        c.append(6-a-b-u+2*a-s)
                    if q+p <= 12:
                        if not h:
                            yield s, aa[0], bb[0]
                        else:
                            r = tuple((3*x+(2*u-1)*y) % 8 for x, y in zip(c, c[::-1]))
                            yield s, u, aa, bb, q, p, r


def excepcion():
    # El valor común pertenece a [-7,6] por -3 <= y <= 6.
    for t in (5, 6):
        d = 2+t
        for signos in product((-1, 1), repeat=d):
            a, b = signos[:2].count(1), signos[2:].count(1)
            if not 1 <= b <= t-2:
                continue
            for i, l, salto in product(range(d), range(-7, 7), (-3, 3)):
                valores = [l]*d
                valores[i] += salto
                p = sum(phi(z*(-1-x if j < 2 else x))
                        for j, (z, x) in enumerate(zip(signos, valores)))
                if p < min(a, b):
                    raise ValueError((signos, valores, p))


def comprobar():
    puntos = list(tablas(0))
    if puntos != [(2, 2, 4), (3, 2, 4), (4, 3, 3)]:
        raise ValueError(puntos)
    print("Vértices", puntos)
    aristas = list(tablas(1))
    if len(aristas) != 8:
        raise ValueError(aristas)
    for fila in aristas:
        s, u, aa, bb, q, p, r = fila
        print(*fila)
        if 18-q-2*p > 10:
            raise ValueError(fila)
        for w, residuos in ((0, [0, 0]), (7, [1, 3])):
            if sorted(min(x, 8-x) for x in r) != residuos:
                continue
            coste = sum(min(a, b) + phi(6-a-b-u) for a, b in zip(aa, bb))
            if w:
                coste -= 1 if s == 2 and 1 <= min(bb) and max(bb) <= 6-s else 2
            minimo = max(p, coste)
            if q+minimo <= 12 and q+2*minimo+w <= 18:
                raise ValueError((fila, w))
    excepcion()
    print("Comprobadas las tablas y la contribución de la fila excepcional")


if __name__ == "__main__":
    comprobar()
