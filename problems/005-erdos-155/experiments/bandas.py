"""Control finito de los modelos en bandas. Biblioteca estándar de Python."""

from decimal import Decimal, localcontext

D = 10_000


def cola(a, b, p, q):
    with localcontext() as ctx:
        ctx.prec = 40
        tol = Decimal("1e-18")
        for k in range(20, 3001):
            t = Decimal(k).ln()
            r = 2 if t < 4 else 3 if t < 8 else 4
            assert min(abs(t-4), abs(t-8), abs(b*t-a*2**r)) > tol
            if b*t >= a*2**r:
                z = p*k*k*t/q
                assert tol < z-int(z) < 1-tol
                yield int(z)


def comprobar(a, b, p, q):
    z = list(cola(a, b, p, q))
    x, y = [0, 1, *z], [0, 2, *z]
    dist = [0]*(D+1)
    for lista in (x, y):
        for i, t in enumerate(lista):
            for j in range(i+1, len(lista)):
                d = lista[j]-t
                if d > D:
                    break
                dist[d] += 1
    total = 0
    for d, n in enumerate(dist):
        total += n
        assert total <= d

    c = [max(x[i]+y[s-i] for i in range(s+1)) for s in range(300)]
    h = [c[s]-j for s in range(1, 300, 2) for j in (2, 0)]
    assert all(r <= t for r, t in zip(c, h))
    assert all(h[i]-h[i-1] >= 22 for i in range(2, 300, 2))
    print(a, b, p, q, total)
    return total


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    assert comprobar(3, 4, 1, 3) == 6392
    assert comprobar(2, 3, 9, 20) == 6618
    assert comprobar(1, 2, 7, 10) == 8258
