"""Generar los núcleos de 65 con 17 marcas de paso cuatro para ampliarlos."""

from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import groupby, islice, pairwise
from random import Random
from subprocess import run
from tempfile import TemporaryDirectory
import sys

from dobles import compilar
from escalas18 import moldes, por_filas
from interiores77 import canon
from prescripciones import patrones
from seis import valida


def plantillas():
    nivel = next(islice(patrones(), 16, None))
    entrada = list(moldes(65, 4, nivel))
    marcas = set(map(canon, entrada))
    assert len(entrada) == len(marcas) == 970
    assert marcas == set(por_filas(65, 4, nivel))
    Random(136415).shuffle(entrada)
    return entrada


def enumerar(carpeta, programa):
    entrada = plantillas()
    if programa == 'desigualdades':
        args = [compilar(carpeta, programa, '-DCENTRAR', '-DENUMERAR'), '65', '7']
    else:
        args = [compilar(carpeta, programa, '-DLONGITUD=65')]

    def calcular(t):
        r = run(args, input=(t+'\n').encode(), capture_output=True, check=True)
        assert r.stderr.startswith(b'1 plantillas, ') and len(r.stdout) % 66 == 0
        return int(r.stderr.split()[2]), r.stdout

    nodos, listas = 0, 0
    with ThreadPoolExecutor(max_workers=7) as pool:
        for i, (n, b) in enumerate(pool.map(calcular, entrada), 1):
            nodos += n
            listas += len(b)//66
            sys.stdout.buffer.write(b)
            if i % 50 == 0 or i == len(entrada):
                print(i, nodos, listas, file=sys.stderr, flush=True)


def normalizar(w):
    assert len(w) == 66 and w.endswith(b'\n') and not w[:-1].strip(b'0123456')
    # La plantilla ya fija 0 a 3. Una lista de 65 debe usar los siete colores.
    nombres = b''.join(sorted([b'4', b'5', b'6'], key=w.index))
    return w.translate(bytes.maketrans(nombres, b'456'))


def resumen():
    marcas = [x[::4].encode() for x in plantillas()]
    huellas = {}
    for clave, grupo in groupby(sys.stdin.buffer, lambda w: w[::4]):
        assert clave in marcas and clave not in huellas
        listas = sorted(map(normalizar, grupo))
        assert all(a != b for a, b in pairwise(listas))
        assert valida(listas[0][:-1]) and valida(listas[-1][:-1])
        huellas[clave] = len(listas), sha256(b''.join(listas)).hexdigest()
    for clave in marcas:
        print(clave.decode(), *huellas.get(clave, (0, sha256().hexdigest())))


if __name__ == '__main__':
    if not __debug__ or sys.argv[1:] not in (['desigualdades'], ['opuestos'], ['resumen']):
        raise SystemExit('Uso con aserciones: paso4.py desigualdades | opuestos | resumen')
    if sys.argv[1] == 'resumen':
        resumen()
    else:
        with TemporaryDirectory() as carpeta:
            enumerar(carpeta, sys.argv[1])
