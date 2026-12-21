"""Prescribir cualquier progresión con cuatro colores en intervalos de hasta 79."""

from collections import Counter
import gzip
from pathlib import Path
import sys
from tempfile import TemporaryDirectory


# Tope, representantes y casos orientados en el tope y por debajo.
escalones = {
    4: (9, 483, 926, 7, 10),
    5: (12, 2466, 4858, 240, 449),
    6: (15, 7048, 14007, 409, 761),
    7: (36, 49445, 98717, 18871, 37378),
    8: (79, 276619, 552670, 46313, 91749),
}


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


def plantillas(tope=79):
    for m, nivel in enumerate(patrones(), 1):
        if m == 1:
            continue
        for w in nivel:
            nombres = {}
            rev = ''.join(nombres.setdefault(c, str(len(nombres))) for c in w[::-1])
            x, y = margenes(w)
            izq, der = crecer(w[::-1]), crecer(w)
            for d in range(1, (tope-1)//(m-1)+1):
                ancho = 1+(m-1)*d
                a, b = (x+1)*d-1, (y+1)*d-1
                n = min(tope, ancho+a+b)
                for i in range(max(0, n-ancho-b), min(a, (n-ancho)//2)+1):
                    j = n-ancho-i
                    if i == j and w > rev:
                        continue
                    if n == tope and (puede(izq, j//d, i//d) or puede(der, i//d, j//d)):
                        continue
                    t = ['.']*n
                    t[i:i+m*d:d] = w
                    yield ''.join(t), 1 if i == j and w == rev else 2


def generar(k):
    from dobles import compilar, ejecutar

    tope, a, _, b, _ = escalones[k]
    datos = {t: None for t, _ in plantillas(tope)}
    assert len(datos) == a+b
    with TemporaryDirectory() as carpeta:
        exe = compilar(carpeta, 'desigualdades', '-DTEST', '-DCENTRAR', '-DEQUILIBRAR')
        for n in sorted(set(map(len, datos))):
            grupo = [t for t in datos if len(t) == n]
            if n == 3:
                assert grupo == ['000']
                datos['000'] = '000'
                continue
            salida = ejecutar(exe, str(n), str(k), entrada='\n'.join(grupo)+'\n')
            for t, w in zip(grupo, salida.split(), strict=True):
                assert len(w) == n
                datos[t] = w
            print(n, len(grupo), file=sys.stderr, flush=True)
    contenido = ('\n'.join(datos.values())+'\n').encode()
    sys.stdout.buffer.write(gzip.compress(contenido, compresslevel=6, mtime=0))


def verificar(archivo, k):
    tope, rep, total, previas, anterior = escalones[k]
    cuenta = Counter()
    filas = {n: [(a, a+d, a+2*d, a+3*d) for d in range(1, (n+2)//3)
                 for a in range(n-3*d)] for n in range(3, 80)}
    assert len(filas[79]) == 1001
    with gzip.open(archivo, 'rt') as datos:
        for (t, veces), linea in zip(plantillas(tope), datos, strict=True):
            w = linea.rstrip('\n')
            n = len(t)
            assert len(w) == n and set(w) <= set('01234567'[:k])
            assert all(a == '.' or a == b for a, b in zip(t, w))
            assert all(len({w[a], w[b], w[c], w[d]}) >= 3 for a, b, c, d in filas[n])
            cuenta[n == tope, 'clases'] += 1
            cuenta[n == tope, 'orientadas'] += veces
    assert cuenta == {(True, 'clases'): rep, (False, 'clases'): previas,
                      (True, 'orientadas'): total, (False, 'orientadas'): anterior}
    print(sum(v for (_, t), v in cuenta.items() if t == 'clases'), 'prolongaciones verificadas')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) not in (2, 3) or (
            len(sys.argv) == 3 and sys.argv[2] not in list('45678')):
        raise SystemExit('Uso con aserciones: prescripciones.py (--generar | archivo.gz) [4..8]')
    k = int(sys.argv[2]) if len(sys.argv) == 3 else 8
    if sys.argv[1] == '--generar':
        generar(k)
    else:
        verificar(Path(sys.argv[1]), k)
