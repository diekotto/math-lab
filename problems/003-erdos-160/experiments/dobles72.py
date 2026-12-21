"""Clasifica las listas máximas con dos copias contiguas de un bloque de 7 a 23."""

import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

from dobles import compilar, comprobar, ejecutar, ejemplo, listas
from seis import ampliar, canon, colores, normal, valida


cotas = {7: 72, 9: 72, 11: 69, 13: 66, 15: 66, 17: 64, 19: 66, 21: 68, 23: 72}


def prolongar(w):
    if len(w) == 19:
        yield w
        return
    for x in colores[:int(max(w))+2]:
        if all(len({x, w[-d], w[-2*d], w[-3*d]}) >= 3 for d in range(1, len(w)//3+1)):
            yield from prolongar(w+x)


def prefijos(metodo):
    if metodo == 'desigualdades':
        orbitas, patrones = listas(7)
        assert orbitas == 4 and len(patrones) == 78
        return [u for w in patrones for u in prolongar(w+w)]
    patrones = [''.join(v) for v in product(colores, repeat=7) if v[0] == '0']
    dobles = [w+w for w in patrones if normal(w) == w and valida(w+w)]
    assert len(dobles) == 78
    return [w for u in dobles for v in product(colores, repeat=4)
            if normal(w := u+''.join(v)) == w and valida(w)]


def enumerador(carpeta, metodo):
    directo = metodo == 'desigualdades'
    opciones = [] if directo else ['-DCONTROL_73']
    exe = compilar(carpeta, metodo, '-DENUMERAR', *opciones)

    def lote(j, n, filas):
        if directo:
            proc = subprocess.run([exe, str(n), '7'], input='\n'.join(filas)+'\n',
                                  text=True, capture_output=True, check=True)
            salida = proc.stdout.splitlines()
        else:
            archivo = Path(carpeta)/str(j)
            archivo.write_text(''.join(f+'-'*(73-n)+'\n' for f in filas))
            proc = subprocess.run([exe, archivo], text=True, capture_output=True, check=True)
            assert all(w[n:] == '-'*(73-n) for w in proc.stdout.splitlines())
            salida = [w[:n] for w in proc.stdout.splitlines()]
        casos, _, nodos, _ = proc.stderr.split()
        assert int(casos) == len(filas)
        return salida, int(nodos)

    for n in (70, 72):
        control = [ejemplo[:3]+'.'+ejemplo[4:n]]
        assert ejemplo[:n] in lote(0, n, control)[0]
    comprobar(ejemplo)
    assert ejemplo[3:26] == ejemplo[26:49]
    return lote


def huella(palabras):
    return sha256(''.join(w+'\n' for w in sorted(palabras)).encode()).hexdigest()


def extender(palabras, metodo):
    if metodo == 'desigualdades':
        return ampliar(palabras, 7)
    return {canon(v) for w in palabras for x in colores for v in (w+x, x+w) if valida(v)}


def siete(pool, lote, metodo):
    pref = prefijos(metodo)
    assert len(pref) == len(set(pref))
    largo = len(pref[0])
    print(metodo, largo, len(pref), flush=True)
    parciales = set()
    for i in range(0, 30, 3):
        entradas = ['.'*i+w+'.'*(70-i-largo) for w in pref]
        bloques = [pool.submit(lote, j, 70, entradas[j::96]) for j in range(96)]
        palabras = set()
        total = 0
        for bloque in bloques:
            salida, nodos = bloque.result()
            total += nodos
            for w in salida:
                assert len(w) == 70 and w[i:i+7] == w[i+7:i+14]
                comprobar(w)
                v = normal(w)
                assert v not in palabras
                palabras.add(v)
        print(i, total, len(palabras), huella(palabras), flush=True)
        parciales.update(map(canon, palabras))
    for n in (70, 71):
        print('longitud', n, len(parciales), huella(parciales), flush=True)
        for w in parciales:
            comprobar(w)
        parciales = extender(parciales, metodo)
    return parciales


def mayores(pool, lote, metodo, carpeta):
    if metodo == 'independiente':
        directas = ejecutar(compilar(carpeta, 'dobles')).splitlines()
    for p in range(9, 24, 2):
        if metodo == 'independiente':
            patrones = [w for w in directas if len(w) == p]
        else:
            _, patrones = listas(p)
        assert patrones and len(set(patrones)) == len(patrones)

        n = cotas[p]
        comienzos = n//2-p+1

        def probar(j):
            filas = ['.'*i+w+w+'.'*(n-2*p-i) for w in patrones[j::96] for i in range(comienzos)]
            return lote(j, n, filas)

        palabras = []
        total = 0
        for salida, nodos in pool.map(probar, range(96)):
            total += nodos
            palabras.extend(salida)
        print('periodo', p, n, len(patrones)*comienzos, total, len(palabras), flush=True)
        yield p, set(map(canon, palabras))


def catalogo():
    texto = (Path(__file__).parents[1]/'lean/Erdos160/Dobles.lean').read_text()
    datos = texto.split('def casos : List Caso :=', 1)[1].split(']', 1)[0].split('[', 1)[1]
    clases = {p: set() for p in range(7, 24, 2)}
    for linea in datos.splitlines():
        cifras, p, a = map(int, linea.strip(' (),').split(','))
        w, i = str(cifras).zfill(cotas[p]), a-1
        assert 0 <= i <= cotas[p]-2*p and w[i:i+p] == w[i+p:i+2*p]
        assert w == canon(w) and w not in clases[p]
        comprobar(w)
        clases[p].add(w)
    return clases


def contrastar(p, clases, metodo, referencia):
    print('clases', p, len(clases), huella(clases), flush=True)
    for w in sorted(clases):
        assert len(w) == cotas[p] and any(w[i:i+p] == w[i+p:i+2*p] for i in range(len(w)-2*p+1))
        comprobar(w)
    assert clases == referencia[p]
    assert not extender(clases, metodo)


if __name__ == '__main__':
    if not __debug__ or sys.argv[1:] not in (['desigualdades'], ['independiente']):
        raise SystemExit('Uso sin -O: python3 dobles72.py desigualdades|independiente')
    metodo = sys.argv[1]
    with TemporaryDirectory() as carpeta, ThreadPoolExecutor(max_workers=8) as pool:
        lote = enumerador(carpeta, metodo)
        referencia = catalogo()
        contrastar(7, siete(pool, lote, metodo), metodo, referencia)
        for p, clases in mayores(pool, lote, metodo, carpeta):
            contrastar(p, clases, metodo, referencia)
