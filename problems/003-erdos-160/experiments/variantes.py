"""Comparar todas las componentes con hasta cinco fallos desde 889 particiones."""

import json
import sys
from collections import Counter
from tempfile import TemporaryDirectory

from cobertura import fallos
from dobles import base, compilar, ejecutar
from seis import canon
from tramos import leer


def caminos(inicios):
    vistas = set()
    for w in inicios:
        if w in vistas:
            continue
        r = json.loads(ejecutar('node', '--single-threaded', base/'caminos.mjs', '5', w, 'registro'))
        vistas.update(map(canon, r['una']+r['dos']))
        assert w in vistas
        yield w, r['distancia'], r['histograma'], r['una']


def capas(inicios):
    with TemporaryDirectory() as carpeta:
        exe = compilar(carpeta, 'componente')
        salida = ejecutar(exe, '5', entrada='\n'.join(inicios)+'\n')
    partes = salida.split('Inicio ')[1:]
    assert len(partes) == len(inicios)
    for w, bloque in zip(inicios, partes):
        inicio, *una, fin = bloque.splitlines()
        assert inicio == w
        if fin != 'Ya cubierta':
            total, _, _, _, distancia, marca, *resto = fin.split()
            assert marca == 'histograma'
            hist = list(map(int, resto))
            assert sum(hist) == int(total)
            yield w, int(distancia.rstrip(',')), hist, una


def medir(recorrido):
    datos = (base/'finalistas.txt').read_text().split()
    datos.extend(w for w in leer('casi79') if fallos(w) <= 2)
    conocidas = json.loads((base/'casos.json').read_text())
    datos.extend(w for w in conocidas.values() if len(w) == 79)
    assert len(datos) == 113+878+8 and all(1 <= fallos(w) <= 2 for w in datos)
    inicios = list(dict.fromkeys(map(canon, datos)))
    assert len(inicios) == 889
    formas, pasos = set(), Counter()
    cantidad = 0
    for w, dist, hist, una in recorrido(inicios):
        assert len(hist) == 6 and not hist[0] and hist[1] == len(una)
        print(w, dist, *hist, flush=True)
        for v in sorted(una):
            assert len(v) == 79 and fallos(v) == 1
            print(v)
            formas.add(canon(v))
        pasos.update(dict(enumerate(hist)))
        cantidad += 1
    assert cantidad == 435 and sum(pasos.values()) == 55995384
    assert sorted(formas) == (base/'variantes79.txt').read_text().split()
    print(cantidad, *[pasos[i] for i in range(6)])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    medir({'js': caminos, 'cpp': capas}[sys.argv[1]])
