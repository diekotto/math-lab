"""Estimar el coste de recorrer todos los centros de longitud impar en 79."""

from collections import Counter
from itertools import combinations, product
from math import factorial
from random import Random
from statistics import mean, stdev
from subprocess import run
from tempfile import TemporaryDirectory
from time import perf_counter

from dobles import compilar, comprobar

colores = '0123456'
escala = 2*factorial(7)


def opciones(w):
    libres = set(colores)
    for d in range(1, len(w)//3+1):
        vistos = {w[-d], w[-2*d], w[-3*d]}
        if len(vistos) == 1:
            return ''
        if len(vistos) == 2:
            libres -= vistos
    return ''.join(sorted(libres))


def normal(w):
    nombres = {}
    return ''.join(nombres.setdefault(c, str(len(nombres))) for c in w)


def patron(w):
    a, b = normal(w), normal(w[::-1])
    multiplicador = factorial(7-len(set(w))) * (2 if a == b else 1)
    return min(a, b), multiplicador


def control():
    # A longitud seis solo hay tres filas, todas de paso uno.
    def iguales(v):
        return tuple(v[i] == v[j] for i, j in combinations(range(6), 2))

    clases = Counter()
    patrones = {}
    for letras in product(colores, repeat=6):
        w = ''.join(letras)
        valida = all(len(set(w[i:i+4])) >= 3 for i in range(3))
        assert valida == all(c in opciones(w[:i]) for i, c in enumerate(w))
        if valida:
            clave = min(iguales(w), iguales(w[::-1]))
            clases[clave] += 1
            valor = patron(w)
            assert patrones.setdefault(clave, valor) == valor
    assert len(clases) == len({v for v, _ in patrones.values()}) == 49
    assert all(clases[k]*p == escala for k, (_, p) in patrones.items())
    print('Control de seis posiciones', len(clases), flush=True)


def muestra(n, azar):
    w = ''
    inversa = 1
    for _ in range(n):
        libres = opciones(w)
        if not libres:
            return '', 0
        inversa *= len(libres)
        w += azar.choice(libres)
    v, factor = patron(w)
    return v, inversa*factor


def estimar(programa, k, intentos, semilla):
    azar = Random(semilla)
    datos = [muestra(k, azar) for _ in range(intentos)]
    lado = '.'*((79-k)//2)
    entrada = ''.join(lado+w+lado+'\n' for w, _ in datos if w)
    inicio = perf_counter()
    salida = run([programa, '79', '7'], input=entrada, text=True, capture_output=True, check=True)
    tiempo = perf_counter()-inicio
    *cuentas, final = salida.stdout.splitlines()
    if 'plantillas' not in final:
        assert len(final) == 79
        comprobar(final)
        raise SystemExit('Solución ' + final)
    nodos = iter(map(int, cuentas))
    centros = [p for _, p in datos]
    costes = [p*next(nodos) if p else 0 for p in centros]
    total = sum(map(int, cuentas))
    assert next(nodos, None) is None
    assert final == f'{len(cuentas)} plantillas sin solución, {total} nodos'
    print('Longitud', k, 'semilla', semilla, 'muestras', intentos, 'centros completos', len(cuentas))
    print('Nodos visitados', total, 'segundos', round(tiempo, 3))
    for etiqueta, valores in [('Centros', centros), ('Nodos', costes)]:
        print(etiqueta, round(mean(valores)/escala), 'error estándar',
              round(stdev(valores)/escala/intentos**0.5))
    print('Días por núcleo', round(mean(costes)/escala*tiempo/total/86400, 1), flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones')
    control()
    with TemporaryDirectory() as carpeta:
        programa = compilar(carpeta, 'desigualdades', '-DGRADO', '-DMEDIR')
        estimar(programa, 21, 100000, 170177)
        estimar(programa, 19, 12000, 170196)
