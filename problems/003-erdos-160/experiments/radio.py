"""Comparar las plantillas con una referencia literal y recuperar las 99 clases de 53."""

from gzip import open as abrir
from hashlib import sha256
from itertools import combinations
from tempfile import TemporaryDirectory

from dobles import base, compilar, ejecutar
from interiores77 import canon
from seis import catalogo


def control(carpeta):
    with abrir(base/'centros29.txt.gz', 'rb') as f:
        datos = f.read()
    assert sha256(datos).hexdigest() == '5407d998e02d57d03a1fe4286a806a7528e3a350b90a420fb2c4300058aed707'
    centros = datos.decode('ascii').splitlines()
    assert len(centros) == 59386 and centros == sorted(set(centros))
    assert all(len(w) == 29 and set(w) <= set('0123456') and canon(w) == w for w in centros)

    referencia = set(map(canon, catalogo()))
    entradas = set()
    for w in referencia:
        centro = list(w[12:41])
        for i in (3, 20):
            centro[i] = str((int(centro[i])+1)%6)
        entradas.add(''.join(centro))
    assert {canon(v) for v in entradas}.isdisjoint(canon(w[12:41]) for w in referencia)
    fallos = {canon(v[:i]+'.'+v[i+1:j]+'.'+v[j+1:])
              for v in entradas for i, j in combinations(range(29), 2)}
    lado = '.'*12
    radio = compilar(carpeta, 'radio')
    plantillas = ejecutar(radio, '53', entrada='\n'.join(sorted(entradas))+'\n').splitlines()
    assert sorted(plantillas) == sorted(lado+v+lado for v in fallos)
    resolver = compilar(carpeta, 'desigualdades', '-DGRADO', '-DENUMERAR')
    resultado = ejecutar(resolver, '53', '6', entrada='\n'.join(plantillas)+'\n')
    assert set(map(canon, resultado.splitlines())) == referencia
    print(len(entradas), 'centros alterados', len(fallos), 'plantillas', len(referencia), 'clases')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    with TemporaryDirectory() as carpeta:
        control(carpeta)
