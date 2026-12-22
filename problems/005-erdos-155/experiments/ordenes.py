"""Holguras racionales de los arcos de todos los órdenes y control de borrados."""

from fractions import Fraction as Q

from arcos import reglas, sidon


DELTA = Q(1, 10**10)


def coste(k, j):
    if not j:
        return 0
    if k == 1:
        b = Q(201, 100)*(1+j)
        a = b-1+b*sum(Q(r, r-1) for r in range(2, j+2))
        d1, d2 = a, 0
    else:
        d1, d2 = j*(j+2), j+1
    assert -2*(k*d1+(2*k-1)*d2)+j*k+Q(j*(j+1), 2) < 0
    assert 2*(d1+2*d2+j)*DELTA <= Q(1, 10**7)
    return 2*(d1+2*d2)-j


def constantes():
    assert 60*31 < 10**14*DELTA
    assert Q(1, 10**7)+Q(2*(2+10**7), 10**14) < Q(1, 10**6)
    assert Q(201, 100)*Q(499, 1000) > 1
    assert 3*Q(22, 7)-Q(1, 2) < 9
    eps = Q(26, 10**5)
    assert 1-(9*(Q(28, 2000)+eps))**2/2 > Q(99, 100)
    assert Q(2, 9)*Q(31, 32)*Q(99, 100) > Q(213, 1000)
    cotas = []
    for k in range(1, 30):
        n = max(8, k+1)
        s = 0
        for r in range(1, n):
            c = 2*(k-r)+1 if r <= k else coste(k, r-k)+coste(k, r-k-1)
            s += (n-r)*c
        if k >= 8:
            assert 6*s == k*(k+1)*(4*k-1)
        cota = n*(1-Q(213, 1000)*(n-1))+18*s*(Q(7, 10**5) if k == 1 else eps)
        cotas.append(cota+Q(18*n*n, 10**6))
    assert max(cotas) < 0
    print("Cota máxima para las fases", max(cotas), "en orden", cotas.index(max(cotas))+1)

    n, h = 30, Q(3, 10)
    assert Q(2*n-2, 2000)+eps < Q(3, 100)
    superior = Q(1, 4)+Q(3, 100)**2+(2*n-1)*(eps+2*DELTA)
    v = 1/(n*h)+Q(n-1, n)*(1+DELTA/h+1/(4000*h*h))
    inferior = Q(314, 100)**2/(32*v)-h/(3*n)
    inferior -= Q(n-1, n)*(h*h/6+DELTA*h/3+Q(1, 4000))
    assert inferior > Q(267, 1000) > Q(2663, 10000) > superior
    print("Cotas cruzadas", float(inferior), float(superior))


def control():
    circulos = arcos = 0
    for d in range(3, 19):
        for a, _ in reglas(d):
            m = len(a)
            for p in range(d+1, 2*d+1):
                if len({(y-x) % p for x in a for y in a if x != y}) < m*(m-1):
                    continue
                circulos += 1
                doble = a+tuple(x+p for x in a)
                for k in range(1, m):
                    h = 0
                    for i in range(m):
                        largo = doble[i+k]-doble[i]
                        resto = doble[i+k:i+m+1]
                        assert resto[-1]-resto[0] == p-largo and sidon(resto)
                        h = max(h, largo)
                        arcos += 1
                    assert 10**5*(h-k*(m-1))+50000 > (50006 if k == 1 else 50025)*m
    print(circulos, "círculos y", arcos, "arcos")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    constantes()
    control()
