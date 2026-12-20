"""Cubrir todas las posiciones de un hueco con cinco recortes de longitud 54."""

from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

from marca import canon, capas, enumerar, extremos, filas, huella, valida
from seis import ampliar

base = Path(__file__).parent
paleta = '012345'
firmas = {
    30: '881a5baa9d7c16576345ba7f749e58e0467590358beff4bbf1fef9168254fecb',
    36: 'ad1fc20858cf081783272081738810110591c5373aa9b44862954a7b49d8a0c3',
    42: '564ebade76cf50e89d88a9c40c98a955a75a55093550771ea58ab7f1b15efda8',
    48: '6cf58aae48aeda1cf4a3854313fb93d905d391b3779f7ae2c577027732d92d99',
    54: 'b98b23d3fd2e3cdb2f4c79ebe8df7e80f929b3cbf5361c231c0df1c783d5bef0',
}
maximos = {
    42: {(41, 15), (42, 14), (44, 13)},
    48: {(47, 8), (48, 7)},
    54: {(53, 1)},
}


def frontera(grupos):
    lados = {tuple(sorted((w.index('.'), len(w)-1-w.index('.')), reverse=True))
             for grupo in grupos for w in grupo}
    return {(x, y) for x, y in lados if not any(a >= x and b >= y for a, b in lados-{(x, y)})}


def posiciones(n, m):
    paso = n-m+1
    puntos = range(n//2+1, m+1, paso)
    assert [t+s for t in puntos for s in range(paso)] == list(range(n//2+1, n+1))
    return puntos


def recorte(programa, t, n=59, m=54, k=6):
    with TemporaryDirectory() as carpeta:
        inicial = enumerar(carpeta, programa, m, k, t, True)
    if n == 59:
        assert huella(inicial) == firmas[t]
    ps = filas(m, t-1)
    assert all(valida(w, ps) for w in inicial)
    sucesion = list(capas(inicial, paleta[:k]))
    assert set.union(*sucesion) == extremos(inicial, paleta[:k])
    if n == 59 and t in maximos:
        assert frontera(sucesion) == maximos[t]
    print(t, list(map(len, sucesion)), flush=True)
    return sucesion[n-m] if len(sucesion) > n-m else set()


def control(programa, n):
    referencias = set()
    for t in range(n):
        ps = filas(n, t)
        for v in product('012', repeat=n-1):
            w = ''.join(v[:t])+'.'+''.join(v[t:])
            if valida(w, ps):
                referencias.add(canon(w))
    grupos = [recorte(programa, t, n, 10, 3) for t in posiciones(n, 10)]
    assert set.union(*grupos) == referencias
    print(n, 'posiciones', len(referencias), 'clases con tres colores y un hueco', flush=True)


def leer():
    texto = (base/'huecos59.txt').read_text()
    palabras = set(texto.splitlines())
    assert texto == ''.join(w+'\n' for w in sorted(palabras))
    assert huella(palabras) == 'b6c3def94db98dbd61ba395b51edc605231c7a7294d6cee8db103924fc5c3cc9'
    return palabras


def comprobar(inicial):
    assert all(len(w) == 59 and w.count('.') == 1 and set(w) <= set(paleta+'.')
               and canon(w) == w and valida(w, filas(59, w.index('.'))) for w in inicial)
    sucesion = list(capas(inicial, paleta))
    assert set.union(*sucesion) == extremos(inicial, paleta)
    assert list(map(len, sucesion)) == [93, 10]
    lean = (base.parent/'lean/Erdos160/Ausencias.lean').read_text()
    for grupo in sucesion:
        n = len(next(iter(grupo)))
        ps = filas(n)
        assert all(valida(w, filas(n, w.index('.'))) for w in grupo)
        assert all(set(w) == set(paleta+'.') for w in grupo)
        huecos = {v.index('.')+1 for w in grupo for v in (w, w[::-1])}
        assert huecos == (set(range(19, 42)) if n == 59 else {23,25,27,28,30,31,33,34,36,38})
        marcadas = {canon(w.replace('.', '6')) for w in grupo if valida(w, ps)}
        print(n, len(grupo), 'con hueco y', len(marcadas), 'con marca')
        assert len(marcadas) == (5 if n == 59 else 0)
        if marcadas:
            tabla = re.search(r'def aisladas : List Nat :=\s*\[([\d,\s]+)\]', lean)[1]
            assert [w.strip().zfill(n) for w in tabla.split(',')] == sorted(marcadas)
            assert not ampliar(marcadas, 7)
            print(*sorted(marcadas), sep='\n')
    tabla = re.search(r'def datos : List Nat :=\s*\[([\d,\s]+)\]', lean)[1]
    n = len(next(iter(sucesion[-1])))
    assert [w.strip().zfill(n).replace('6', '.') for w in tabla.split(',')] == sorted(sucesion[-1])
    print(*sorted(sucesion[-1]), sep='\n')


if __name__ == '__main__':
    if not __debug__ or sys.argv[1:] not in ([], ['desigualdades'], ['auditar']):
        raise SystemExit('Usar aserciones. Sin argumentos o con desigualdades o auditar.')
    palabras = leer()
    comprobar(palabras)
    if len(sys.argv) > 1:
        programa = sys.argv[1]
        control(programa, 11)
        control(programa, 12)
        with ThreadPoolExecutor(max_workers=3) as equipo:
            grupos = list(equipo.map(lambda t: recorte(programa, t), posiciones(59, 54)))
        assert sum(map(len, grupos)) == len(palabras)
        assert set.union(*grupos) == palabras
        print('Catálogo completo idéntico al archivo.')
