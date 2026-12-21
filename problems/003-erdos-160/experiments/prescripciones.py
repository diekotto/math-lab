"""Prescribir cualquier progresión con cuatro colores en intervalos de hasta 79."""

from collections import Counter
import gzip
from pathlib import Path
import sys
from tempfile import TemporaryDirectory


def patrones():
    nivel = ['0']
    while nivel:
        yield nivel
        nivel = [w+c for w in nivel for c in '0123'[:len(set(w))+1] if admisible(w, c)]


def admisible(w, c):
    return all(len({c, w[-h], w[-2*h], w[-3*h]}) >= 3 for h in range(1, len(w)//3+1))


def margenes(w):
    # Número de pasos enteros que admite a cada lado cada terna monocroma.
    x = y = 79
    for h in range(1, (len(w)+1)//2):
        for i in range(len(w)-2*h):
            if w[i] == w[i+h] == w[i+2*h]:
                x = min(x, h-i-1)
                y = min(y, i+3*h-len(w))
    return x, y


def crecer(w):
    return [margenes(w+c) for c in '0123' if admisible(w, c)]


def puede(continuaciones, antes, despues):
    return despues > 0 and any(antes <= a and despues-1 <= b for a, b in continuaciones)


def plantillas():
    for m, nivel in enumerate(patrones(), 1):
        if m == 1:
            continue
        for w in nivel:
            nombres = {}
            rev = ''.join(nombres.setdefault(c, str(len(nombres))) for c in w[::-1])
            x, y = margenes(w)
            izq, der = crecer(w[::-1]), crecer(w)
            for d in range(1, 78//(m-1)+1):
                ancho = 1+(m-1)*d
                a, b = (x+1)*d-1, (y+1)*d-1
                n = min(79, ancho+a+b)
                for i in range(max(0, n-ancho-b), min(a, (n-ancho)//2)+1):
                    j = n-ancho-i
                    if i == j and w > rev:
                        continue
                    if n == 79 and (puede(izq, j//d, i//d) or puede(der, i//d, j//d)):
                        continue
                    t = ['.']*n
                    t[i:i+m*d:d] = w
                    yield ''.join(t), 1 if i == j and w == rev else 2


def generar():
    from dobles import compilar, ejecutar

    datos = {t: None for t, _ in plantillas()}
    assert len(datos) == 322932
    with TemporaryDirectory() as carpeta:
        exe = compilar(carpeta, 'desigualdades', '-DTEST', '-DCENTRAR', '-DEQUILIBRAR')
        for n in sorted(set(map(len, datos))):
            grupo = [t for t in datos if len(t) == n]
            if n == 3:
                assert grupo == ['000']
                datos['000'] = '000'
                continue
            salida = ejecutar(exe, str(n), '8', entrada='\n'.join(grupo)+'\n')
            for t, w in zip(grupo, salida.split(), strict=True):
                assert len(w) == n
                datos[t] = w
            print(n, len(grupo), file=sys.stderr, flush=True)
    contenido = ('\n'.join(datos.values())+'\n').encode()
    sys.stdout.buffer.write(gzip.compress(contenido, compresslevel=6, mtime=0))


def verificar(archivo):
    cuenta = Counter()
    filas = {n: [(a, a+d, a+2*d, a+3*d) for d in range(1, (n+2)//3)
                 for a in range(n-3*d)] for n in range(3, 80)}
    assert len(filas[79]) == 1001
    with gzip.open(archivo, 'rt') as datos:
        for (t, veces), linea in zip(plantillas(), datos, strict=True):
            w = linea.rstrip('\n')
            n = len(t)
            assert len(w) == n and set(w) <= set('01234567')
            assert all(a == '.' or a == b for a, b in zip(t, w))
            assert all(len({w[a], w[b], w[c], w[d]}) >= 3 for a, b, c, d in filas[n])
            cuenta[n == 79, 'clases'] += 1
            cuenta[n == 79, 'orientadas'] += veces
    assert cuenta == {(True, 'clases'): 276619, (False, 'clases'): 46313,
                      (True, 'orientadas'): 552670, (False, 'orientadas'): 91749}
    print(sum(v for (_, t), v in cuenta.items() if t == 'clases'), 'prolongaciones verificadas')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('Uso con aserciones: prescripciones.py --generar | archivo.gz')
    if sys.argv[1] == '--generar':
        generar()
    else:
        verificar(Path(sys.argv[1]))
