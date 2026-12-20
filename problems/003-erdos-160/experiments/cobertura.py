"""Medir qué se recupera al completar una sola vez cada centro distinto."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory

from dobles import base, compilar, ejecutar
from seis import ampliar, canon, catalogo, valida


def fallos(w):
    return sum(len({w[a], w[(2*a+b)//3], w[(a+2*b)//3], w[b]}) < 3
               for a in range(len(w)) for b in range(a+3, len(w), 3))


def completar(exe, n, k, centros):
    lado = '.'*((n-len(next(iter(centros))))//2)
    plantillas = ''.join(lado+w+lado+'\n' for w in sorted(centros))
    salida = ejecutar(exe, str(n), str(k), entrada=plantillas).splitlines()
    for w in salida:
        assert len(w) == n and set(w) == set('0123456'[:k]) and valida(w)
        assert canon(w[len(lado):-len(lado)]) in centros
    return set(map(canon, salida))


def medir(buscador, exacto, semilla, referencia):
    filas = ejecutar(buscador, str(semilla), '3000', '2800', '0', '47', '0', '0', '2', '5')
    directas, centros = set(), set()
    for i, fila in enumerate(filas.splitlines()):
        s, b, w = fila.split()
        assert int(s) == (semilla+i*0x9E3779B97F4A7C15) % 2**64
        assert len(w) == 53 and set(w) <= set('012345')
        if int(b) <= 2:
            assert fallos(w) == int(b)
            centros.add(canon(w[16:37]))
            if b == '0':
                directas.add(canon(w))
    assert len(filas.splitlines()) == 3000
    halladas = completar(exacto, 53, 6, centros)
    assert directas <= halladas <= referencia
    assert halladas == {w for w in referencia if canon(w[16:37]) in centros}
    print(semilla, len(directas), 'directas,', len(centros), 'centros,', len(halladas), 'clases')
    return len(directas), len(centros), len(halladas)


def nuevas76(carpeta, exacto):
    exe = compilar(carpeta, 'buscar', '-DCOBERTURA=76', '-DPAREJAS')
    seed = (763121+2460*0x9E3779B97F4A7C15) % 2**64
    _, b, w = ejecutar(exe, str(seed), '1', '9300', '0', '47', '0', '0', '2', '5').split()
    centro = canon(w[24:52])
    assert b == '0' and len(w) == 76 and not fallos(w)
    assert centro == '0120034035512152366214366045'
    grupo = completar(exacto, 76, 7, {centro})
    patron = Path(carpeta)/'plantilla'
    patron.write_text('.'*24+centro+'.'*24+'\n')
    segundo = compilar(carpeta, 'independiente', '-DPARIDAD_76')
    contraste = ejecutar(segundo, patron).splitlines()
    assert grupo == set(map(canon, contraste)) and len(contraste) == len(grupo)
    previas = set(map(canon, (base/'paridad76.txt').read_text().splitlines()))
    assert canon(w) in grupo and len(grupo) == 33 and len(grupo | previas) == 178
    assert all(not fallos(v) for v in grupo) and not ampliar(grupo, 7)
    print(centro, len(grupo), 'clases adicionales sin ampliación directa a 77')
    return grupo | previas


def desplazar(carpeta, exacto, previas):
    exe = compilar(carpeta, 'buscar', '-DCOBERTURA=79', '-DDESLIZAR=1')

    def ensayo(semilla, errores):
        _, b, w = ejecutar(exe, semilla, '1', '14800', '0', '47', '0', '0', '2', '5').split()
        assert len(w) == 79 and set(w) == set('0123456') and fallos(w) == int(b) == errores
        return w

    w = ensayo('9884163804176447466', 1)
    f = json.loads((base/'casos.json').read_text())['salto18']
    v = f[::-1].translate(str.maketrans('0123456', '2615430'))
    assert w == v[:6]+'6'+v[7:] and v[6] == '5'
    assert len({w[i-1] for i in (12,30,48,66)}) == 2
    z = ensayo('14162871085033128665', 2)
    centro = canon(z[30:53])
    t = ''.join('.'*26+u+'.'*27+'\n' for u in (centro, centro[::-1]))
    grupo = set(map(canon, ejecutar(exacto, '76', '7', entrada=t).splitlines()))
    patron = Path(carpeta)/'plantilla'
    patron.write_text(t)
    segundo = compilar(carpeta, 'independiente', '-DPARIDAD_76')
    assert grupo == set(map(canon, ejecutar(segundo, patron).splitlines()))
    assert len(grupo) == 2 and len(grupo | previas) == 180
    assert all(len(u) == 76 and not fallos(u) for u in grupo) and not ampliar(grupo, 7)
    print(centro, 'dos clases más en 76 sin ampliación directa a 77')
    print(*sorted(grupo), sep='\n')
    return grupo | previas


def impulso(carpeta, previas):
    exe = compilar(carpeta, 'buscar', '-DCOBERTURA=76', '-DIMPULSO')
    _, b, w = ejecutar(exe, '14767970566248983534', '1', '8800', '0', '17', '0', '0', '2', '5').split()
    assert len(w) == 76 and set(w) == set('0123456') and b == '0'
    assert valida(w) and not fallos(w) and canon(w) not in previas and not ampliar({w}, 7)
    print(canon(w), 'clase adicional en 76')


def intercambio(carpeta):
    exe = compilar(carpeta, 'buscar', '-DCOBERTURA=79', '-DIMPULSO', '-DINTERCAMBIO=1',
                   '-DAUDITAR_INTERCAMBIO')
    _, b, w = ejecutar(exe, '7846849882722170015', '1', '11800', '0', '17', '0', '0', '2', '5').split()
    a = json.loads((base/'casos.json').read_text())['casi']
    assert len(w) == 79 and set(w) == set('0123456') and fallos(w) == int(b) == 1
    assert canon(a) == canon(w) and len({w[i-1] for i in (3, 28, 53, 78)}) == 2
    print(w, 'inversión de A con otros nombres')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    datos = {958471: (17, 753, 99), 2872593: (15, 742, 99),
             5740007: (17, 774, 94), 13402351: (18, 758, 94)}
    with TemporaryDirectory() as carpeta:
        exacto = compilar(carpeta, 'desigualdades', '-DENUMERAR', '-DGRADO')
        buscador = compilar(carpeta, 'buscar', '-DCOBERTURA=53')
        referencia = set(map(canon, catalogo()))
        for semilla, valores in datos.items():
            assert medir(buscador, exacto, semilla, referencia) == valores
        previas = nuevas76(carpeta, exacto)
        previas = desplazar(carpeta, exacto, previas)
        impulso(carpeta, previas)
        intercambio(carpeta)
