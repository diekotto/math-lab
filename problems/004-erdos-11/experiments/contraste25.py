"""Control de 25 y 26 por productos de Euler, sin propagar histogramas."""
from fractions import Fraction
from math import ceil, comb, floor, lcm, prod

from contraste import primos
from criba7 import por_bloques
from verifica import A

R = (1, 2, *range(4, 25), 46, 63)
N, J, H = 4000, 11, 300
ESCALA = 10**80


def factores(ps):
    # Producto de 1 - p^(-2j) para p > N, por la serie de eta con H términos.
    L = lcm(*range(1, H+1))
    w = [(-1)**i * sum(comb(t, i) << (H-1-t) for t in range(i, H)) for i in range(H)]
    for j in range(1, J+1):
        s = 2*j
        a = sum(x*(L//i)**s for i, x in enumerate(w, 1))
        b = L**s
        num = ESCALA*(1 << H)*b*(2**s-2)*prod(ps)**s
        den = 2**s*prod(p**s-1 for p in ps)
        yield num//((a+b)*den), -(-num//(a*den))


def producto(r, cuadrados, base, superior):
    # Redondear hacia fuera en cada multiplicación, también al elevar al cuadrado.
    def dividir(x, y):
        return -(-x//y) if superior else x//y

    v = dividir(ESCALA*prod(m-r for m in cuadrados), prod(cuadrados))
    pesos = {}
    for j, par in enumerate(base, 1):
        pesos[j] = r**j-sum(x for d, x in pesos.items() if j % d == 0)
        e, resto = divmod(pesos[j], j)
        if resto or e < 0:
            raise ValueError("Número de ciclos primitivos inválido")
        z = par[superior]
        while e:
            if e % 2:
                v = dividir(v*z, ESCALA)
            z = dividir(z*z, ESCALA)
            e //= 2
    if not superior:
        error = Fraction(r**(J+1)*N**2, (J+1)*(2*J+1)*(N*N-r)*N**(2*J+1))
        v -= ceil(ESCALA*error)
    return v


def productos(k=25):
    if k not in (25, 26):
        raise ValueError("El contraste es para 25 o 26 etiquetas")
    ps = list(primos(N))
    base = tuple(factores(ps))
    cuadrados = [p*p for p in ps if p > 7]
    return [(producto(r, cuadrados, base, False), producto(r, cuadrados, base, True))
            for r in range(k+1)]


def por_productos(h, tabla):
    """Fallo del modelo con bloques individuales a partir de 11."""
    k = len(h)-1
    if k not in (25, 26) or len(tabla) != k+1:
        raise ValueError("La tabla no corresponde a 25 o 26 etiquetas")
    lo = hi = 0
    for r, (p, q) in enumerate(tabla):
        peso = sum(x*comb(k-i, r) for i, x in enumerate(h))
        lo += peso*(-q if r % 2 else p)
        hi += peso*(-p if r % 2 else q)
    return Fraction(lo, ESCALA*sum(h)), Fraction(hi, ESCALA*sum(h))


if __name__ == '__main__':
    tabla = productos()
    a, b = por_productos(por_bloques(A), tabla)
    c, d = por_productos(por_bloques(R), tabla)
    if not (0 < a <= b and 0 < c <= d and 4138617064*d < 10**10*a and 10**10*b < 4138617067*c):
        raise ValueError("La razón de fallos no queda certificada")
    print("Productos de Euler, 10^10 por la razón de fallos A/R", floor(10**10*a/d), ceil(10**10*b/c))
