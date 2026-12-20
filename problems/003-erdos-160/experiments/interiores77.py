"""Cierre de 17 particiones de 77 posiciones y plantillas para el intervalo de 79."""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from dobles import base, compilar, comprobar, ejecutar

paleta = '0123456'


def canon(w):
    def normal(v):
        nombres = {}
        return ''.join('.' if c == '.' else nombres.setdefault(c, str(len(nombres))) for c in v)
    return min(normal(w), normal(w[::-1]))


def fijar(w, colores):
    return canon(''.join(c if c in colores else '.' for c in w))


def ampliar(listas):
    return {canon(v+c) for w in listas for v in (w, w[::-1]) for c in paleta
            if all(len(set((v+c)[-1::-d][:4])) >= 3 for d in range(1, len(v)//3+1))}


def componentes(listas, fijos):
    libres = set(listas)
    grupos = []
    while libres:
        grupo = {min(libres)}
        while True:
            vecinos = {w for w in libres if any(fijos[w] & fijos[v] for v in grupo)}
            if vecinos == grupo:
                break
            grupo = vecinos
        libres -= grupo
        grupos.append([i for i, w in enumerate(listas, 1) if w in grupo])
    return grupos


def comprobar_cierre(listas, fijos):
    with TemporaryDirectory() as carpeta:
        primero = compilar(carpeta, 'paletas', '-DCONTROL_77')
        inicio = [w for i, w in enumerate(listas, 1) if i != 8]
        hojas = ejecutar(primero, '5', '0', '17', entrada='\n'.join(inicio)+'\n')
        assert sorted(hojas.splitlines()) == ['0 '+w for w in listas]

        segundo = compilar(carpeta, 'desigualdades', '-DREPARTOS_77', '-DGRADO')
        plantillas = sorted(set.union(*fijos.values()))
        assert len(plantillas) == 236
        entrada = '\n'.join(t.replace('0', '5').replace('1', '6') for t in plantillas)+'\n'
        salida = ejecutar(segundo, '77', '7', entrada=entrada).splitlines()
        for w in salida:
            assert len(w) == 77
            comprobar(w)
        actual = Counter((fijar(w, '56'), canon(w)) for w in salida)
        esperado = Counter((t, w) for w in listas for t in fijos[w])
        assert actual == esperado and len(actual) == 357
        print('Dos clases fijas', Counter(Counter(t for t, w in actual).values()))
        otro = compilar(carpeta, 'independiente', '-DREPARTOS_77')
        for k in (3, 2):
            abc = 'AB' if k == 3 else 'CD'

            def marca(w, colores):
                s = ''.join(abc[int(c not in colores)] for c in w)
                return min(s, s[::-1])

            grupos = {w: {marca(w, c) for c in combinations(paleta, k)} for w in listas}
            plantillas = sorted(set.union(*grupos.values()))
            archivo = Path(carpeta)/'marcas'
            archivo.write_text('\n'.join(plantillas)+'\n')
            esperado = Counter((t, w) for w in listas for t in grupos[w])
            assert len(esperado) == (595 if k == 3 else 357)
            for s in (ejecutar(segundo, '77', '7', entrada=archivo.read_text()), ejecutar(otro, archivo)):
                hojas = s.splitlines()
                for w in hojas:
                    assert len(w) == 77
                    comprobar(w)
                assert Counter((marca(w, paleta[:k]), canon(w)) for w in hojas) == esperado
            print(k, 'y', 7-k, componentes(listas, grupos), Counter(Counter(t for t, w in esperado).values()))


def colocar(patrones, destino):
    casos = sorted({canon('.'*i+v+'.'*(79-i-len(v))) for w in patrones
                    for v in (w, w[::-1]) for i in range(80-len(v))})
    print(destino.name, len(patrones), len(casos))
    destino.write_text('\n'.join(casos)+'\n')
    return len(casos)


def main():
    listas = (base/'interiores77.txt').read_text().splitlines()
    assert len(listas) == 17 and listas == sorted(set(map(canon, listas)))
    for w in listas:
        assert len(w) == 77 and set(w) == set(paleta)
        comprobar(w)
    datos = json.loads((base/'casos.json').read_text())
    assert listas[3] == canon(datos['canli'])
    w = datos['publicada']
    conocidas = {canon(w[:3]+a+w[4:-1]+b) for a in '03' for b in '06'}
    alcanzan = [i for i, w in enumerate(listas, 1) if ampliar([w])]
    assert alcanzan == [10, 12, 13, 14, 15, 17]
    assert ampliar(listas) == conocidas and len(conocidas) == 4 and not ampliar(conocidas)
    for w in conocidas:
        comprobar(w)
    fijos = {w: {fijar(w, c) for c in combinations(paleta, 2)} for w in listas}
    print('Componentes', componentes(listas, fijos))
    print('Llegan a 78', alcanzan)
    if len(sys.argv) == 1:
        comprobar_cierre(listas, fijos)
    else:
        carpeta = Path(sys.argv[1])
        assert colocar(set.union(*fijos.values()), carpeta/'pares77') == 668
        bloques = {canon(w[i:i+21]) for w in listas for i in range(57)}
        assert len(bloques) == 289
        assert colocar(bloques, carpeta/'bloques21') == 17051


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) > 2:
        raise SystemExit('Uso con aserciones habilitadas: python3 interiores77.py [directorio]')
    main()
