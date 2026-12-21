"""Comparación exacta de cualquier par de histogramas del corte 7. Solo enteros."""
from functools import cache
from math import comb, isqrt, prod
from pathlib import Path

K, N, J = 121, 512, 245
Q = 1 << 2562
W = Q << (K+28)
S = (W << 40)*K**J
CERTIFICADO = Path(__file__).with_name("separacion7.txt")


def _techo(a, b):
    return -(-a//b)


def _serie(x, s, exponencial=False):
    """Cotas para s*exp(x/s) o -s*log(1-x/s)."""
    if not 0 <= 2*x <= s:
        raise ValueError("Argumento fuera de la cota de la serie")
    z, i, p = (s if exponencial else 0), 1, x
    while p:
        z += p if exponencial else p//i
        i += 1
        p = p*x//(s*i if exponencial else s)
    return z, z+3*i+4


def _logzetas(ps):
    """Logaritmos de los productos parciales de zeta sobre primos mayores que N."""
    h = a = 0
    for i in range(1, S.bit_length()):
        h += S//i
        a += (h//i) >> i
    lo, hi = [0, 2*a], [0, 2*(a+S.bit_length()+2)]
    for j in range(1, J+1):
        if j > 1:
            lo.append(2*sum(lo[i]*lo[j-i] for i in range(1, j))//((2*j+1)*S))
            hi.append(_techo(2*sum(hi[i]*hi[j-i] for i in range(1, j)), (2*j+1)*S))
        a, b = lo[j], hi[j]
        for p in ps:
            d = p**(2*j)
            a -= _techo(a, d)
            b -= b//d
        x, y = S-_techo(S*S, max(a, S)), S-S*S//b
        yield _serie(x, S)[0], _serie(y, S)[1]


def _productos():
    """Cotas a escala W de la probabilidad de que sobrevivan r etiquetas dadas."""
    if 4*N*K**(J+1)*W > N**(2*(J+1)):
        raise ValueError("Demasiado resto en el producto de Euler")
    ps = [p for p in range(2, N+1) if all(p % d for d in range(2, isqrt(p)+1))]
    cuadrados = [p*p for p in ps if p > 7]
    logs = tuple(_logzetas(ps))
    yield W, W
    for r in range(1, K+1):
        pesos = [r**j for j in range(J+1)]
        a = b = 0
        for j, (x, y) in enumerate(logs, 1):
            z, resto = divmod(pesos[j], j)
            if resto or z < 0:
                raise ValueError("Número de ciclos primitivos inválido")
            for i in range(2*j, J+1, j):
                pesos[i] -= pesos[j]
            a += z*x
            b += z*y
        u = _serie(W*a//S, W, True)[0]
        v = _serie(_techo(W*b, S)+1, W, True)[1]
        num = W*W*prod(m-r for m in cuadrados)
        den = prod(cuadrados)
        yield num//(v*den), _techo(num, u*den)


def aproximaciones():
    """Cada F_m está a menos de 2/Q del valor devuelto dividido por Q."""
    cs = list(_productos())
    f = [Q]
    for m in range(1, K+1):
        a = b = 0
        for r, (x, y) in enumerate(cs[:m+1]):
            z = comb(m, r)
            a += z*(-y if r % 2 else x)
            b += z*(-x if r % 2 else y)
        if not (0 < a <= b and (b-a)*Q < W):
            raise ValueError("El intervalo del fallo es demasiado ancho")
        f.append((a+b)*Q//(2*W))
    return tuple(f)


def verificar(f, multiplicadores):
    """Rango módulo 2 de las filas redondeadas y máximo error, en unidades de 1/Q."""
    if len(f) != K+1 or f[0] != Q:
        raise ValueError("Se necesita el vector desde F_0 hasta F_121")
    pivotes = {}
    error = 0
    for q in multiplicadores:
        if type(q) is not int or not 0 < q < Q:
            raise ValueError("Multiplicador inválido")
        fila = 0
        for i, x in enumerate(f):
            v, resto = divmod(q*x, Q)
            if 2*resto > Q:
                v += 1
                resto -= Q
            error = max(error, abs(resto)+2*q)
            fila |= (v % 2) << i
        while fila:
            j = fila.bit_length()
            if j not in pivotes:
                pivotes[j] = fila
                break
            fila ^= pivotes[j]
    if len(pivotes) != K+1 or 22050*error >= Q:
        raise ValueError("El certificado no demuestra separación")
    return (Q-1)//error


@cache
def pesos7():
    f = aproximaciones()
    verificar(f, map(int, CERTIFICADO.read_text().split()))
    return f


def comparar7(h, g):
    """Solo en el modelo con cola individual. Se admiten incluso tamaños distintos."""
    f = pesos7()

    def coste(x):
        if not (2 <= len(x) <= K+1 and all(type(n) is int and n >= 0 for n in x)
                and sum(x) == 11025):
            raise ValueError("Histograma inválido para el corte en 7")
        return sum(n*p for n, p in zip(reversed(x), f))

    a, b = coste(h), coste(g)
    return "primera" if a < b else "segunda" if b < a else "empate"


if __name__ == "__main__":
    f = aproximaciones()
    limite = verificar(f, map(int, CERTIFICADO.read_text().split()))
    print("Rango", len(f), "cota inclusiva de la suma de valores absolutos", limite)
