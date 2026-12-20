"""Reconstruir el árbol y auditar los certificados de preguntas sobre [53]."""

import re
from ast import literal_eval
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path

from seis import catalogo, valida


def iguales(w, p):
    i, j = p
    return w[i-1] == w[j-1]


def construir(lista, preguntas):
    cortes = {}
    for p in preguntas:
        m = sum(iguales(w, p) << i for i, w in enumerate(lista))
        cortes.setdefault(m, p)

    @lru_cache(None)
    def buscar(s, d):
        n = bin(s).count('1')
        if n == 1:
            return s.bit_length()-1
        if n > 2**d:
            return None
        opciones = {}
        for m, p in cortes.items():
            a = m & s
            if not a or a == s or a in opciones or s ^ a in opciones:
                continue
            k = bin(a).count('1')
            if max(k, n-k) <= 2**(d-1):
                opciones[a] = (abs(n-2*k), p)
        for a in sorted(opciones, key=lambda a: opciones[a][0]):
            si = buscar(a, d-1)
            if si is not None:
                no = buscar(s ^ a, d-1)
                if no is not None:
                    return (*opciones[a][1], si, no)
        return None

    arbol = buscar(2**len(lista)-1, 8)
    print(len(cortes), 'cortes orientados con constantes incluidas', buscar.cache_info())
    return arbol


def leer(fuente):
    def bloque(inicio, fin):
        return fuente.split('def '+inicio+' : ', 1)[1].split(':=', 1)[1].split(fin, 1)[0].strip()

    tokens = iter(re.findall(r'paso|hoja|\d+', bloque('arbol', 'def indice')))

    def nodo():
        if next(tokens) == 'hoja':
            return int(next(tokens))
        return int(next(tokens)), int(next(tokens)), nodo(), nodo()

    arbol = nodo()
    assert next(tokens, None) is None
    return arbol, literal_eval(bloque('fijas', 'theorem')), literal_eval(bloque('grupos', 'abbrev'))


def comprobar(lista, preguntas, arbol, fijas, grupos):
    def profundidad(w, k):
        t = arbol
        d = 0
        while not isinstance(t, int):
            i, j, si, no = t
            assert (i, j) in preguntas
            t = si if iguales(w, (i, j)) else no
            d += 1
        assert t == k
        return d

    assert len(lista) == 198 and all(valida(w) for w in lista)
    rutas = Counter(profundidad(w, k) for k, w in enumerate(lista))
    assert rutas == {7: 58, 8: 140} and 2**7 < len(lista)
    assert len(fijas) == 22 and set(fijas) <= set(preguntas)
    assert len({tuple(iguales(w, p) for p in fijas) for w in lista}) == len(lista)
    assert Counter(map(len, grupos)) == {1: 17, 3: 13}
    assert all(0 <= i < j < len(lista) for g in grupos for i, j in g)
    demanda = sum((len(g)+1)//2 for g in grupos)
    cargas = Counter()
    veces = Counter()
    for p in preguntas:
        b = [iguales(w, p) for w in lista]
        cubre = [sum(b[i] != b[j] for i, j in g) for g in grupos]
        veces.update(cubre)
        cargas[sum(x > 0 for x in cubre)] += 1
    assert veces == {0: 40680, 1: 393, 2: 267}
    assert cargas == {0: 908, 1: 280, 2: 190}
    assert demanda == 43 > 21*max(cargas)
    print('Profundidades', rutas, 'demanda', demanda, 'cargas', cargas, 'separaciones', veces)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar sin -O para habilitar las aserciones.')
    fuente = Path(__file__).parent.parent/'lean/Erdos160/Preguntas.lean'
    datos = catalogo()
    pares = list(combinations(range(1, 54), 2))
    t, qs, gs = leer(fuente.read_text())
    comprobar(datos, pares, t, qs, gs)
    assert construir(datos, pares) == t
