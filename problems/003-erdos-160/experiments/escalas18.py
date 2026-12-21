"""Extremos con siete colores y dieciocho lugares en progresión con cuatro."""

from concurrent.futures import ThreadPoolExecutor
from itertools import islice
from pathlib import Path
from random import Random
from subprocess import run
from tempfile import TemporaryDirectory
import sys

from dobles import compilar
from interiores77 import canon
from prescripciones import margenes, patrones
from seis import ampliar, normal, valida


def moldes(n, d, nivel):
    m = len(nivel[0])
    for w in nivel:
        x, y = margenes(w)
        libres = n-1-(m-1)*d
        for i in range(libres//2+1):
            j = libres-i
            if i//d > x or j//d > y or (i == j and w > normal(w[::-1])):
                continue
            t = ['.']*n
            t[i:i+m*d:d] = w
            yield ''.join(t)


def por_filas(n, d, nivel):
    m = len(nivel[0])
    filas = [{a, (2*a+b)//3, (a+2*b)//3, b} for a in range(n) for b in range(a+3, n, 3)]
    for i in range(n-(m-1)*d):
        sitios = {i+j*d: j for j in range(m)}
        cortes = [[sitios[p] for p in f if p in sitios] for f in filas]
        ternas = [t for t in cortes if len(t) == 3]
        for w in nivel:
            if all(not (w[a] == w[b] == w[c]) for a, b, c in ternas):
                t = ['.']*n
                t[i:i+m*d:d] = w
                yield canon(''.join(t))


def revisar(carpeta, programa, n, d, nivel, cantidad):
    entrada = list(moldes(n, d, nivel))
    marcas = set(map(canon, entrada))
    assert len(entrada) == len(marcas) == cantidad
    assert marcas == set(por_filas(n, d, nivel))
    Random(1204647).shuffle(entrada)
    uno = programa == 'desigualdades'
    opciones = ['-DCENTRAR'] if d != 1 or len(nivel[0]) == 17 else (['-DGRADO'] if uno else [])
    if not uno:
        opciones.append(f'-DLONGITUD={n}')
    exe = compilar(carpeta, programa, '-DENUMERAR', *opciones)
    lote = 6 if d == 4 else 100

    def calcular(i):
        grupo = entrada[i:i+lote]
        datos = ''.join(t+'\n' for t in grupo)
        if programa != 'independiente':
            args = [str(n), '7'] if uno else []
            r = run([exe, *args], input=datos, text=True, capture_output=True, check=True)
        else:
            ruta = Path(carpeta)/str(i)
            ruta.write_text(datos)
            r = run([exe, ruta], text=True, capture_output=True, check=True)
        assert r.stderr.startswith(f'{len(grupo)} plantillas, ')
        return int(r.stderr.split()[2]), r.stdout.split()

    nodos, listas = 0, []
    with ThreadPoolExecutor(max_workers=4) as pool:
        for cuenta, grupo in pool.map(calcular, range(0, cantidad, lote)):
            nodos += cuenta
            listas.extend(grupo)
    assert all(len(w) == n and set(w) == set('0123456') and valida(w) for w in listas)
    clases = set(map(canon, listas))
    assert len(set(map(normal, listas))) == len(listas)
    if d == 4:
        assert len(listas) == 5430
        assert all(canon('...'.join(w[::4])) in marcas for w in listas)
    print(n, d, cantidad, nodos, len(listas), len(clases), flush=True)
    return clases


def comprobar(programa):
    nivel = next(islice(patrones(), 17, None))
    esperadas = Path(__file__).with_suffix('.txt').read_text().split()
    assert len(esperadas) == len(set(esperadas)) == 272
    with TemporaryDirectory() as carpeta:
        for d, (n, t, u, k) in enumerate([(70, 1008, 1026, 195), (68, 646, 666, 12),
                                         (72, 2242, 2042, 18), (69, 571, 0, 47)], 1):
            clases = revisar(carpeta, programa, n, d, nivel, t)
            if d == 4:
                assert len(clases) == 5328
                for cuenta in (2109, 481, 47):
                    clases = ampliar(clases, 7)
                    assert len(clases) == cuenta
                assert not ampliar(clases, 7)
            else:
                assert not revisar(carpeta, programa, n+1, d, nivel, u)
            assert len(clases) == k and clases == set(esperadas[:k])
            for w in clases:
                assert valida(w)
                assert [e for e in range(1, 5) for i in range(len(w)-17*e)
                        if len(set(w[i:i+18*e:e])) <= 4] == [d]
            esperadas = esperadas[k:]


if __name__ == '__main__':
    if not __debug__ or sys.argv[1:] not in (['desigualdades'], ['independiente']):
        raise SystemExit('Uso con aserciones: escalas18.py desigualdades | independiente')
    comprobar(sys.argv[1])
