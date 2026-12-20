"""Probar el cruce en 78 y recorrer las parejas de A a H con un mismo color libre."""

import json
from pathlib import Path
from random import Random
from subprocess import run
import sys
from tempfile import TemporaryDirectory

from dobles import base, compilar, comprobar


def ensayo(carpeta, nombre):
    datos = json.loads((base/'casos.json').read_text())
    listas = [datos[k] for k in ('casi', 'otra', 'consecutiva', 'desplazada', 'invertida',
                                'salto18', 'salto17', 'salto7')]
    programa = compilar(carpeta, nombre, '-DCRUCES', '-DGRADO')
    entrada = Path(carpeta)/'listas'

    def cruzar(padres):
        n = len(padres[0])
        entrada.write_text('\n'.join(padres)+'\n')
        args = [n, 7] if nombre == 'desigualdades' else [entrada, n]
        return run([programa, *map(str, args)], input=entrada.read_text(), capture_output=True,
                   text=True, check=True)

    original = datos['publicada']
    azar = Random(23598)
    alteradas = [''.join(str((int(c)+azar.randint(1, 6)) % 7) if i % 2 == r else c
                         for i, c in enumerate(original)) for r in (0, 1)]
    control = cruzar(alteradas)
    assert control.stderr.split() == ['1', '2', '0', '0123456', '0']
    assert control.stdout.strip() == original + ('-' if nombre == 'independiente' else '')
    comprobar(original)
    print('Recuperada la lista de 78', flush=True)

    resultado = cruzar(listas)
    if resultado.stderr:
        print(resultado.stderr, resultado.stdout, flush=True)
        w = resultado.stdout.strip()
        assert len(w) == 79
        comprobar(w)
        return
    print(resultado.stdout.strip())
    assert resultado.stdout.startswith('2540160 cruces sin solución, ')


if __name__ == '__main__':
    if not __debug__ or sys.argv[1:] not in (['independiente'], ['desigualdades']):
        raise SystemExit('Ejecutar con aserciones y elegir independiente o desigualdades')
    with TemporaryDirectory() as carpeta:
        ensayo(carpeta, sys.argv[1])
