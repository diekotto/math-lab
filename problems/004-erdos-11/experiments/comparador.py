"""Comparación certificada de densidades. Cada lista o patrón tiene k etiquetas."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import ceil, comb, floor, gcd, isqrt, prod

from criba7 import _lista


@dataclass(frozen=True)
class Patron:
    k: int
    codigos: dict[int, tuple[int, ...]]


@cache
def _primos(y):
    return tuple(p for p in range(3, y+1, 2)
                 if all(p % d for d in range(3, isqrt(p)+1, 2)))


def _corte(k, corte):
    if type(k) is not int or k < 1 or type(corte) is not int or corte < 1:
        raise ValueError("Tamaño y corte deben ser enteros positivos")
    return max(corte, isqrt(k))


def _limite(y, hasta):
    if type(hasta) is not int or hasta < 1:
        raise ValueError("El límite de la suma debe ser un entero positivo")
    return max(2, y, hasta)


def _pares(a):
    if not isinstance(a, Patron):
        lista = sorted(_lista(a))
        return len(lista), {(i, j): lista[j]-lista[i] for i, j in combinations(range(len(lista)), 2)}

    k = a.k
    _corte(k, 1)
    bases = ((2,) if k > 2 else ()) + _primos(k-1)
    if any(type(q) is not int for q in a.codigos) or set(a.codigos) != set(bases):
        raise ValueError("Se necesita una fila por primo menor que k")
    pares = dict.fromkeys(combinations(range(k), 2), 1)
    for q in bases:
        c = tuple(a.codigos[q])
        m = q ** (1 + (k-2)//(q-1))
        if len(c) != k or any(type(x) is not int or not 0 <= x < m for x in c) or len(set(c)) != k:
            raise ValueError(f"Códigos inválidos en base {q}")
        for i, j in pares:
            pares[i, j] *= gcd(c[i]-c[j], m)
    return k, pares


def _histograma(k, pares, corte):
    uniones = {0: 1}
    individuales = []
    for p in _primos(corte):
        m = p*p
        filas = [1 << i for i in range(k)]
        for (i, j), d in pares.items():
            if pow(2, d, m) == 1:
                filas[i] |= 1 << j
                filas[j] |= 1 << i
        bloques = set(filas)
        if len(bloques) == k:
            individuales.append(m)
            continue
        siguiente = Counter()
        for u, peso in uniones.items():
            siguiente[u] += (m-len(bloques))*peso
            for b in bloques:
                siguiente[u | b] += peso
        uniones = siguiente

    h = [0]*(k+1)
    for u, peso in uniones.items():
        h[u.bit_count()] += peso
    return _extender(h, individuales)


def _extender(h, cuadrados):
    """Con bloques individuales solo importa el tamaño de la unión."""
    h = list(h)
    k = len(h)-1
    for m in cuadrados:
        for j in range(k, 0, -1):
            h[j] = (m-k+j)*h[j] + (k-j+1)*h[j-1]
        h[0] *= m-k
    return tuple(h)


def histograma(a, corte=7):
    k, pares = _pares(a)
    return _histograma(k, pares, _corte(k, corte))


def _validar(h, corte):
    k = len(h)-1
    primos = _primos(_corte(k, corte))
    masa = prod(p*p for p in primos)
    if any(type(x) is not int or x < 0 for x in h) or sum(h) != masa:
        raise ValueError("Histograma inválido para este corte")
    if sum(j*x for j, x in enumerate(h)) != k*(masa-prod(p*p-1 for p in primos)):
        raise ValueError("Primer momento incorrecto")


def momentos(h):
    return tuple(sum(comb(j, t)*x for j, x in enumerate(h) if x and j >= t)
                 for t in range(len(h)))


def cocientes(k, corte=7, hasta=4000):
    """Cotas superiores u[1..k] válidas incluso retirando primos de la cola."""
    y = _corte(k, corte)
    n = _limite(y, hasta)
    cuadrados = [p*p for p in _primos(n) if p > y]
    unidad = 10**9
    q = unidad
    u = [Fraction(1)]
    cola = (unidad+n-1)//n
    for i in range(k):
        denominadores = (m*q + i*(unidad-q) for m in cuadrados)
        q = min(unidad, cola + sum((unidad*q+d-1)//d for d in denominadores))
        u.append(Fraction(q, unidad))
    return tuple(u)


def intervalo(delta, u):
    """Devuelve m, inferior y superior para sum(delta[j]*F[k-j]) / F[m]."""
    k = len(delta)-1
    grado = max((j for j, x in enumerate(delta) if x), default=0)
    inferior = superior = Fraction(delta[0])
    for j in range(1, grado+1):
        q = u[k-j+1]
        inferior = delta[j] + min(0, q*inferior)
        superior = delta[j] + max(0, q*superior)
    return k-grado, inferior, superior


@cache
def _sumas(n):
    """Acota F_1 y las sumas de 1/p² y 1/p⁴ sobre p > n."""
    def euler(s, minimo, maximo):
        parcial = sum(Fraction(1, j**s) for j in range(1, n+1))
        producto = prod(Fraction(p**s-1, p**s) for p in (2, *_primos(n)))
        a, b = (parcial+minimo)*producto, (parcial+maximo)*producto
        escala = n**6
        return (Fraction(max(0, floor(escala*(1-1/a))), escala),
                Fraction(ceil(escala*(1-1/b)), escala),
                Fraction(ceil(escala*(b-1)), escala))

    # Cotas telescópicas para los restos de zeta(4) y zeta(2).
    v = Fraction(1, 4*(n+1)**2)
    a = Fraction(2, 2*n+1)
    alto4 = a**3/3
    bajo4 = alto4*(1-v)**3/(1+v/3)
    q, _, Q = euler(4, bajo4, alto4)
    w, W, t = euler(2, a-alto4/(4*(1-v)), a-bajo4/4)
    t = min(t, Fraction(1, n))
    # F_1 está entre T - (T²-Q)/2 y esa cantidad más T³/4.
    bajo = max(w, w+(w*w-Q)/2-t**3/4)
    alto = min(t, W+(t*t-q)/2)
    return (w, W), (bajo, alto), (q, Q)


@cache
def _cola(k, n):
    """Intervalos para F_m con primos mayores que n. Se redondea hacia fuera."""
    primero, (t, T), (q, Q) = _sumas(n)

    def distintos(m):
        # Masa de asignar m primos diferentes. Bonferroni sobre parejas repetidas.
        c = comb(m, 2)
        minimo = t**m - c*Q*T**(m-2)
        repetido = c*q*t**(m-2)
        if m > 2:
            repetido -= comb(c, 2)*Q*T**(m-3)/(n+1)**2
        return max(0, minimo), T**m-max(0, repetido)

    limites = [(1, 1), primero]
    a, b = distintos(2)
    for m in range(2, k+1):
        c, d = distintos(m+1)
        inferior = max(0, a-Fraction(m, 2)*d)
        superior = min(b, b-Fraction(m, 2)*c+m*m*T**(m+2)/4)
        limites.append((inferior, superior))
        a, b = c, d
    return tuple(limites)


def fallos_modelo(h, corte=7, hasta=4000):
    """Intervalo racional del fallo si los primos posteriores al corte son individuales."""
    _validar(h, corte)
    k = len(h)-1
    y = _corte(k, corte)
    n = _limite(y, hasta)
    pesos = _extender(h, (p*p for p in _primos(n) if p > y))
    limites = _cola(k, n)
    return tuple(Fraction(sum(x*f[i] for x, f in zip(reversed(pesos), limites)), sum(pesos))
                 for i in (0, 1))


def comparar_modelos(h, g, corte=7, hasta=4000):
    """Compara histogramas con todos los primos posteriores en bloques individuales."""
    if len(h) != len(g):
        raise ValueError("Los tamaños deben coincidir")
    _validar(h, corte)
    _validar(g, corte)
    _limite(corte, hasta)
    delta = tuple(x-y for x, y in zip(h, g))
    if not any(delta):
        return "empate"
    diferencias = momentos(delta)
    if max(diferencias) <= 0:
        return "primera"
    if min(diferencias) >= 0:
        return "segunda"
    _, lo, hi = intervalo(delta, cocientes(len(h)-1, corte, hasta))
    if hi < 0:
        return "primera"
    if lo > 0:
        return "segunda"
    a, b = fallos_modelo(h, corte, hasta)
    c, d = fallos_modelo(g, corte, hasta)
    if b < c:
        return "primera"
    if d < a:
        return "segunda"
    return "indeterminado"


def _retirar(v, corte):
    for p in _primos(corte):
        while v % p == 0:
            v //= p
    return v


def _sin_cuadrados(v, paso):
    p = 1+paso
    while p**3 <= v:
        if v % p == 0:
            v //= p
            if v % p == 0:
                return False
        p += paso
    return v == 1 or isqrt(v)**2 != v


@cache
def _individual(d, corte):
    if d % 2 == 0:
        if d > 128:
            return False
        x = 2**(d//2)
        return all(_sin_cuadrados(_retirar(v, corte), 2) for v in (x-1, x+1))
    if d > 87:
        return False
    v = _retirar(2**d-1, corte)
    # Retirar todos los órdenes propios. Los primos restantes son 1 módulo 2d.
    for t in range(1, d):
        if d % t == 0:
            w = gcd(v, 2**t-1)
            v //= w
            if gcd(v, w) != 1 or not _individual(t, corte):
                return False
    return _sin_cuadrados(v, 2*d)


def verificar_testigo(a, h, corte=7):
    """Rechaza tanto una tabla adulterada como una cola individual sin justificar."""
    k, pares = _pares(a)
    y = _corte(k, corte)
    _validar(h, y)
    if tuple(h) != _histograma(k, pares, y):
        raise ValueError("El histograma no corresponde al testigo")
    if not all(_individual(d, y) for d in set(pares.values())):
        raise ValueError("No se ha certificado una cola de bloques individuales")


def comparar(a, b, corte=7, hasta=4000):
    """Qué lista o patrón tiene mayor densidad, sin suponer exacta la relajación."""
    k, pares = _pares(a)
    tam, otros = _pares(b)
    if k != tam:
        raise ValueError("Los tamaños deben coincidir")
    y = _corte(k, corte)
    _limite(y, hasta)
    if pares == otros:
        return "empate"
    h, g = (_histograma(k, t, y) for t in (pares, otros))
    # Aunque queden colisiones, un superviviente fijo cae con probabilidad ≤ 1/y.
    masa = sum(h)
    if (g[k]-h[k])*y > masa-h[k]:
        return "primera"
    if (h[k]-g[k])*y > masa-g[k]:
        return "segunda"
    signo = comparar_modelos(h, g, y, hasta)
    if signo == "indeterminado":
        return signo
    if signo != "segunda" and not all(_individual(d, y) for d in set(pares.values())):
        return "indeterminado"
    if signo != "primera" and not all(_individual(d, y) for d in set(otros.values())):
        return "indeterminado"
    return signo
