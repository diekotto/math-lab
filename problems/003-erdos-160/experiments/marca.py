"""Enumerar por separado una marca de color único y un hueco real en la posición 36."""

from hashlib import sha256
from itertools import product
import sys
from tempfile import TemporaryDirectory

from dobles import compilar, ejecutar
from interiores77 import canon
from seis import centros, normal

huella_marca = 'd945e8fef5534ff3a42194262757e51abefde5fb020888bfc6150b2db52831c2'
huella_hueco = 'ff84e2bbf9a2022eae3f6f6bc71ab082a7690f6be7f19ea5da2676c01705b85f'


def huella(palabras):
    return sha256(''.join(w+'\n' for w in sorted(palabras)).encode()).hexdigest()


def enumerar(carpeta, programa, n, k, t, hueco):
    opciones = ['-DMARCA']
    if hueco:
        opciones.append(f'-DOMITIR={t}')
    if programa == 'auditar':
        exe = compilar(carpeta, programa, f'-DENUMERAR={n}', *opciones)
        salida = ejecutar(exe, str(k+1), str(t))
    else:
        exe = compilar(carpeta, programa, '-DENUMERAR', '-DGRADO', *opciones)
        patron = '.'*(t-1)+str(k)+'.'*(n-t)
        patrones = [patron]
        if n in (53, 54) or (n, t) == (51, 50):
            bloques = {u for w in centros() for u in (w, normal(w[::-1]))}
            i = {30: 10, 36: 14, 42: 17, 46: 18, 48: 20, 50: 19, 54: 21}[t]
            assert len(bloques) == 82101 and i+11 < t
            patrones = [patron[:i]+u+patron[i+11:] for u in sorted(bloques)]
        salida = ejecutar(exe, str(n), str(k+1), entrada='\n'.join(patrones)+'\n')
    palabras = salida.splitlines()
    assert all(len(w) == n and w[t-1] == str(k) and w.count(str(k)) == 1
               and set(w) <= set('0123456'[:k+1]) for w in palabras)
    normales = {normal(w[:t-1]+w[t:]) for w in palabras}
    assert len(normales) == len(palabras)
    return {s[:t-1]+('.' if hueco else str(k))+s[t-1:] for s in normales}


def filas(n, t=None):
    return [(i, i+d, i+2*d, i+3*d) for d in range(1, (n-1)//3+1)
            for i in range(n-3*d) if t not in (i, i+d, i+2*d, i+3*d)]


def valida(w, progresiones):
    return all(len({w[i], w[j], w[k], w[l]}) >= 3 for i, j, k, l in progresiones)


def control(carpeta, programa, hueco):
    n, t = 10, 7
    marca = '.' if hueco else '3'
    ps = filas(n, t-1 if hueco else None)
    todas = {normal(''.join(v)) for v in product('012', repeat=n-1)
             if valida(''.join(v[:t-1])+marca+''.join(v[t-1:]), ps)}
    esperadas = {w[:t-1]+marca+w[t-1:] for w in todas}
    assert esperadas == enumerar(carpeta, programa, n, 3, t, hueco)
    print(n, 'posiciones', len(todas), 'particiones con tres colores más', marca, flush=True)


def crecer(w, paleta):
    libres = set(paleta)
    for d in range(1, len(w)//3+1):
        vistos = {w[-d], w[-2*d], w[-3*d]}
        if '.' in vistos:
            continue
        if len(vistos) == 1:
            return
        if len(vistos) == 2:
            libres -= vistos
    for c in libres:
        yield canon(w+c)


def capas(inicial, paleta):
    capa = {canon(w) for w in inicial}
    while capa:
        yield capa
        capa = {u for w in capa for v in (w, w[::-1]) for u in crecer(v, paleta)}


def extremos(inicial, paleta):
    resultados = set()

    def recorre(w, izquierda):
        resultados.add(canon(w))
        for c in paleta:
            for izq in ([False, True] if izquierda else [False]):
                v = c+w if izq else w+c
                n = len(w)
                for d in range(3, len(v), 3):
                    a, b = (0, d) if izq else (n-d, n)
                    s = {v[a], v[(2*a+b)//3], v[(a+2*b)//3], v[b]}
                    if '.' not in s and len(s) < 3:
                        break
                else:
                    recorre(v, izq)

    for w in inicial:
        recorre(w, True)
    return resultados


def comprobar(inicial, hueco):
    ps = filas(53, 35 if hueco else None)
    assert all(valida(w, ps) for w in inicial)
    print(len(inicial), 'particiones en', len(ps), 'filas', flush=True)
    identificador = huella(inicial)
    print(identificador, flush=True)
    if hueco:
        assert len(inicial) == 680274 and identificador == huella_hueco
        incidentes = [f for f in filas(53) if 35 in f]
        marcadas = {w.replace('.', '6') for w in inicial if valida(w, incidentes)}
    else:
        assert len(inicial) == 57682 and identificador == huella_marca
    paleta = '012345' if hueco else '0123456'
    sucesion = list(capas(inicial, paleta))
    totales = list(map(len, sucesion))
    print('Clases por longitud', totales, flush=True)
    if hueco:
        assert totales == [680274, 294710, 68689, 12807, 2726, 405, 40, 3]
    else:
        assert totales == [57682, 82807, 69052, 33978, 21282, 7800, 2600, 1003, 185, 58, 28, 21, 3]
    print(sorted(sucesion[-1]), flush=True)
    assert set.union(*sucesion) == extremos(inicial, paleta)
    for w in sucesion[-1]:
        assert valida(w, filas(len(w), w.index('.') if hueco else None))
    print('Coinciden las dos enumeraciones de ampliaciones.', flush=True)
    if hueco:
        print('Al reponer las filas incidentes con un color exclusivo', flush=True)
        comprobar(marcadas, False)


if __name__ == '__main__':
    if (not __debug__ or len(sys.argv) != 3 or sys.argv[1] not in ('auditar', 'desigualdades')
            or sys.argv[2] not in ('marca', 'hueco')):
        raise SystemExit('Ejecutar con aserciones. Elegir auditar o desigualdades y marca o hueco.')
    modo = sys.argv[2] == 'hueco'
    with TemporaryDirectory() as carpeta:
        control(carpeta, sys.argv[1], modo)
        comprobar(enumerar(carpeta, sys.argv[1], 53, 6, 36, modo), modo)
