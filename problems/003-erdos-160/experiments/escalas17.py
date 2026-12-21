"""Siete colores con una progresión de 17 términos que usa a lo sumo cuatro."""

from concurrent.futures import ThreadPoolExecutor
from itertools import islice
from pathlib import Path
from random import Random
from subprocess import run
from tempfile import TemporaryDirectory
import sys

from dobles import compilar
from escalas18 import moldes, por_filas, revisar
from interiores77 import canon
from prescripciones import patrones
from seis import ampliar, valida


def cortos(carpeta, programa, nivel):
    esperadas = Path(__file__).with_suffix('.txt').read_text().split()
    assert len(esperadas) == len(set(esperadas)) == 32
    for d, (n, t, k) in enumerate([(73, 3363, 2), (70, 2242, 2), (72, 3966, 28)], 1):
        clases = revisar(carpeta, programa, n, d, nivel, t)
        assert len(clases) == k and clases == set(esperadas[:k])
        assert not ampliar(clases, 7)
        esperadas = esperadas[k:]


def cuatro(carpeta, programa, nivel):
    entrada = list(moldes(79, 4, nivel))
    marcas = set(map(canon, entrada))
    assert len(entrada) == len(marcas) == 5201
    assert marcas == set(por_filas(79, 4, nivel))
    Random(129911).shuffle(entrada)
    uno = programa == 'desigualdades'
    exe = compilar(carpeta, programa, '-DCENTRAR')
    args = [exe, '79', '7'] if uno else [exe]
    parar = False

    def calcular(i):
        nonlocal parar
        if parar:
            return 0
        grupo = entrada[i:i+13]
        datos = ''.join(t+'\n' for t in grupo)
        r = run(args, input=datos, text=True, capture_output=True, check=True)
        if r.stdout and 'plantillas' not in r.stdout:
            parar = True
            print(r.stdout, flush=True)
            w = r.stdout.strip()
            assert len(w) == 79 and set(w) <= set('0123456') and valida(w)
            raise RuntimeError('Testigo de 79. Verificar por separado.')
        if uno:
            assert r.stdout.startswith(f'{len(grupo)} plantillas sin solución,')
            return int(r.stdout.split()[4])
        assert r.stderr.startswith(f'{len(grupo)} plantillas,')
        return int(r.stderr.split()[2])

    nodos = 0
    with ThreadPoolExecutor(max_workers=5 if uno else 7) as pool:
        for i, cuenta in enumerate(pool.map(calcular, range(0, len(entrada), 13)), 1):
            nodos += cuenta
            if i % 20 == 0 or i*13 >= len(entrada):
                print(min(i*13, len(entrada)), nodos, flush=True)


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3 or sys.argv[1] not in ('cortos', 'cuatro') or (
            sys.argv[2] not in ('desigualdades', 'opuestos') and sys.argv[1:] != ['cortos', 'independiente']):
        raise SystemExit('Uso con aserciones: escalas17.py cortos|cuatro desigualdades|opuestos '
                         '(también cortos independiente)')
    with TemporaryDirectory() as carpeta:
        modo = cuatro if sys.argv[1] == 'cuatro' else cortos
        modo(carpeta, sys.argv[2], next(islice(patrones(), 16, None)))
