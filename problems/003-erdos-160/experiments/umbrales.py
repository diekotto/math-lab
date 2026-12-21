"""Clasificar todas las prescripciones compatibles en cada primera longitud de fallo."""

from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from dobles import compilar, ejecutar
from prescripciones import escalones, margenes, patrones
from seis import normal, valida


def casos(n):
    for nivel in patrones():
        m = len(nivel[0])
        if m > n:
            break
        for w in nivel:
            x, y = margenes(w)
            rev = normal(w[::-1])
            for d in range(1, (1 if m == 1 else (n-1)//(m-1))+1):
                libres = n-1-(m-1)*d
                for l in range(libres//2+1):
                    r = libres-l
                    if l//d > x or r//d > y or (l == r and w > rev):
                        continue
                    t = ['.']*n
                    t[l:l+m*d:d] = w
                    yield ''.join(t)


def clasificar():
    esperadas = set(Path(__file__).with_suffix('.txt').read_text().split())
    assert len(esperadas) == 23
    with TemporaryDirectory() as carpeta:
        buscar = compilar(carpeta, 'desigualdades', '-DTEST', '-DCENTRAR', '-DEQUILIBRAR')
        control = compilar(carpeta, 'contrastar-prescripciones')
        for k, cantidad in [(4, 7), (5, 8), (6, 7), (7, 1)]:
            n = escalones[k][0]+1
            marcas = list(casos(n))
            assert len(set(marcas)) == len(marcas)
            salida = ejecutar(buscar, str(n), str(k), entrada='\n'.join(marcas)+'\n')
            fallos = []
            for t, w in zip(marcas, salida.split(), strict=True):
                if w == '-':
                    fallos.append(t)
                else:
                    assert len(w) == n and set(w) <= set('0123456'[:k])
                    assert all(a in ('.', b) for a, b in zip(t, w)) and valida(w)
            r = run([control, str(k), '--frontera'], input=salida, text=True, capture_output=True, check=True)
            assert r.stdout.split() == fallos
            assert len(fallos) == cantidad and set(fallos) == {x for x in esperadas if len(x) == n}
            print(k, r.stderr.strip(), len(fallos), flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    clasificar()
