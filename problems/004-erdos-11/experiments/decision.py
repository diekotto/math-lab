"""Etapa finita de la búsqueda de A5. La demostración está en proofs/decision.md."""
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, count
from math import comb, lcm, prod

from comparador import (_corte, _individual, _limite, _primos, _validar,
                        comparar_modelos, fallos_modelo, histograma)
from criba7 import _lista


def firma(h, corte):
    k = len(h)-1
    _validar(h, corte)
    cuadrados = [p*p for p in _primos(_corte(k, corte))]
    return tuple(Fraction(sum(x*comb(k-j, r) for j, x in enumerate(h)),
                          prod(z if z <= k else z-r for z in cuadrados))
                 for r in range(2, k+1))


@cache
def periodos(corte):
    return tuple(next(t for t in range(1, p*p) if pow(2, t, p*p) == 1)
                 for p in _primos(corte))


def perfil(a, corte):
    """L por pareja en orden de etiquetas, sin suponer que la cola sea individual."""
    a = _lista(a)
    ds = periodos(_corte(len(a), corte))
    return tuple(lcm(*(d for d in ds if (x-y) % d == 0)) for x, y in combinations(a, 2))


def cola_individual(a, corte):
    """Un False indica que no se ha certificado la cola en este corte."""
    a = _lista(a)
    y = _corte(len(a), corte)
    return all(d < ((y+1)**2).bit_length() or _individual(d, y)
               for d in {abs(x-y) for x, y in combinations(a, 2)})


def modelos(k, corte):
    """Todos los histogramas del corte, hasta traslación y permutación."""
    y = _corte(k, corte)
    ds = periodos(y)
    if len(ds) == 1:
        # Un solo primo permite permutar todas sus clases.
        d, = ds
        p, = _primos(y)
        for partes in combinations_with_replacement(range(k+1), d):
            if sum(partes) == k:
                h = [p*p-d] + [0]*k
                for n in partes:
                    h[n] += 1
                yield tuple(h)
        return
    m = lcm(*ds)
    for resto in combinations_with_replacement(range(m), k-1):
        a = tuple(1+r+i*m for i, r in enumerate((0, *resto)))
        yield histograma(a, y)


def etapa(k, corte, maximo, hasta):
    """Devuelve un testigo probado o None. No concluye inexistencia."""
    y = _corte(k, corte)
    n = _limite(y, hasta)
    if type(maximo) is not int or maximo < k:
        raise ValueError("La caja debe tener al menos k exponentes")
    rivales = set(modelos(k, y))
    for resto in combinations(range(2, maximo+1), k-1):
        a = (1, *resto)
        if not cola_individual(a, y):
            continue
        h = histograma(a, y)
        if all(h == g or comparar_modelos(h, g, y, n) == "primera" for g in rivales):
            return a
    return None


def _ronda(k, corte, listas, primeras, descartadas):
    """Las listas de contraste pueden ganar incluso si su perfil no divide M."""
    y = _corte(k, corte)
    m = prod(q**((k-2)//(q-1)) for q in (2, *_primos(k-1)) if q < k)
    mejor = Fraction(1)
    inferiores = {}
    for a in listas:
        if not cola_individual(a, y):
            continue
        h = histograma(a, y)
        inferior, superior = fallos_modelo(h, y, y)
        mejor = min(mejor, superior)
        if all(m % d == 0 for d in perfil(a, y)):
            v = firma(h, y)
            primeras.setdefault(v, a)
            inferiores[v] = inferior
    descartadas.update(v for v, cota in inferiores.items() if cota > mejor)
    return next((a for v, a in primeras.items() if v not in descartadas), None)


def provisionales(k):
    """Etapas sin parada certificada. None también es provisional."""
    _corte(k, 1)
    primeras, descartadas = {}, set()
    for n in count(k):
        listas = ((1, *resto) for resto in combinations(range(2, n+1), k-1))
        yield _ronda(k, n, listas, primeras, descartadas)
