"""Verificar las fronteras de uno a seis colores y las 48 exclusiones externas."""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

from ausencias import frontera, leer, maximos
from marca import capas, enumerar, extremos, filas, huella, valida

fuente = Path(__file__).parents[1]/'lean/Erdos160/Fronteras.lean'
firmas = {
    46: '88763e8c5fc672dcf2641f19515436edd4f82b8fb41ce4f0216cc934092d90b7',
    50: 'a070c359ac16a73a837943ef5c7832c9118d3ce54f56905ed83b4c63a7868be6',
}
nuevos = {
    46: {(45, 9), (47, 8)},
    50: {(49, 5), (50, 4), (51, 3), (53, 1)},
}


def tabla(k):
    datos = re.search(rf'\| {k} => \[([^\]]+)\]', fuente.read_text())[1]
    pares = []
    for a, b, w in re.findall(r'\((\d+), (\d+), (\d+)\)', datos):
        x, y = int(a), int(b)
        w = w.zfill(x+y+1)
        assert len(w) == x+y+1 and w[x] == '0' and set(w[:x]+w[x+1:]) <= set('012345'[:k])
        assert valida(w, filas(len(w), x))
        assert x >= y and (not pares or (pares[-1][0] < x and pares[-1][1] > y))
        pares.append((x, y))
    return pares


def cabe(x, y, pares):
    return any(a >= x and b >= y for a, b in pares)


def borde(pares):
    resultado = []
    a = 0
    for u, v in pares:
        if u > v:
            resultado.append((max(a, v+1), v+1))
        a = u+1
    resultado.append((a, 0))
    return resultado


def comprobar():
    for k in range(7):
        pares = tabla(k)
        negativos = borde(pares)
        print(k, 'colores', len(pares), 'máximos y', len(negativos), 'exclusiones', negativos)
        assert len(negativos) == [1, 2, 2, 4, 9, 16, 19][k]
        for x in range(80):
            for y in range(x+1):
                assert cabe(x, y, pares) != any(a <= x and b <= y for a, b in negativos)
    largas = frontera(capas(leer(), '012345'))
    regiones = {(t-1, (51 if t == 50 else 54)-t): grupo
                for t, grupo in {**maximos, **nuevos}.items()}
    assert set(tabla(6)) == largas.union(*regiones.values())
    for x, y in borde(tabla(6)):
        if x+y >= 58:
            assert not cabe(x, y, largas)
        else:
            assert any(a <= x and b <= y and not cabe(x, y, grupo)
                       for (a, b), grupo in regiones.items())


def cortas(programa):
    with TemporaryDirectory() as carpeta:
        for k in range(3, 6):
            pares = tabla(k)
            x, y = pares[0]
            buenas = enumerar(carpeta, programa, x+y+1, k, x+1, True)
            assert buenas and all(valida(w, filas(len(w), x)) for w in buenas)
            for x, y in borde(pares):
                assert not enumerar(carpeta, programa, x+y+1, k, x+1, True)
            print(k, 'colores', len(buenas), 'testigos de control y borde vacío', flush=True)


def recorte(programa, t):
    n = 51 if t == 50 else 54
    with TemporaryDirectory() as carpeta:
        inicial = enumerar(carpeta, programa, n, 6, t, True)
    assert huella(inicial) == firmas[t]
    ps = filas(n, t-1)
    assert all(valida(w, ps) for w in inicial)
    grupos = list(capas(inicial, '012345'))
    assert set.union(*grupos) == extremos(inicial, '012345')
    assert frontera(grupos) == nuevos[t]
    print(t, list(map(len, grupos)), sorted(frontera(grupos)), flush=True)


if __name__ == '__main__':
    if not __debug__ or sys.argv[1:] not in ([], ['desigualdades'], ['auditar']):
        raise SystemExit('Usar aserciones. Sin argumentos o con desigualdades o auditar.')
    comprobar()
    if len(sys.argv) > 1:
        programa = sys.argv[1]
        cortas(programa)
        with ThreadPoolExecutor(max_workers=2) as equipo:
            list(equipo.map(lambda t: recorte(programa, t), nuevos))
