"""Intentar completar dos clases de 79 o tres de su centro de 53."""

import json
from collections import Counter
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

from cobertura import fallos
from dobles import compilar, ejecutar
from seis import canon, valida
from tramos import leer


def plantillas(palabras, k):
    resultado = set()
    for w in palabras:
        assert len(set(w)) == 7
        for grupo in combinations('0123456', k):
            def molde(v):
                nombres = {}
                return ''.join(nombres.setdefault(c, str(len(nombres)))
                               if c in grupo else '.' for c in v)
            resultado.add(min(molde(w), molde(w[::-1])))
    return resultado


def probar(exe, origen, n, k):
    patrones = plantillas(origen, k)
    lado = '.'*((n-len(next(iter(origen))))//2)
    entrada = ''.join(lado+w+lado+'\n' for w in sorted(patrones))
    salida = ejecutar(exe, str(n), '7', entrada=entrada)
    print(n, k, len(patrones), salida, flush=True)
    if n == 78:
        assert len(salida) == n and valida(salida)
        assert any(all(b == '.' or a == b for a, b in zip(salida, v)) for v in entrada.split())
    else:
        assert salida.startswith(f'{len(patrones)} plantillas sin solución,')
    return len(patrones)


def medir():
    datos = leer('casi79')
    assert len(set(datos)) == len(datos) == 32856
    assert all(len(w) == 79 and w == canon(w) for w in datos)
    valores = {w: fallos(w) for w in datos}
    assert Counter(valores.values()) == {1: 8, 2: 870, 3: 31978}
    previas = {w for w, v in valores.items() if v <= 2}
    centros = {canon(w[13:66]) for w in datos}
    assert len(centros) == 16077
    conocida = json.loads(Path(__file__).with_name('casos.json').read_text())['publicada']
    with TemporaryDirectory() as carpeta:
        exe = compilar(carpeta, 'desigualdades', '-DGRADO')
        probar(exe, [conocida], 78, 2)
        probar(exe, [conocida[13:65]], 78, 3)
        assert probar(exe, centros, 79, 3) == 490559
        assert probar(exe, previas, 79, 2) == 15053


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    medir()
