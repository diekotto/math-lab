"""Ampliar y contrastar la sexta componente de 77 a partir de dos testigos."""

from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from dobles import base, compilar, comprobar, ejecutar
from interiores77 import ampliar, canon, colocar, fijar, paleta

anteriores = (base/'interiores77.txt').read_text().split()
a = '01203244562642031013452531466144566030233150115425056612620304425310664543231'
listas = sorted([a, canon(a[:1]+'5'+a[2:])])


def marca(w, k, grupo):
    letras = 'AB' if k == 3 else 'CD'
    v = ''.join(letras[int(c not in grupo)] for c in w)
    return min(v, v[::-1])


def verificar(carpeta):
    uno = compilar(carpeta, 'desigualdades', '-DREPARTOS_77', '-DGRADO')
    dos = compilar(carpeta, 'independiente', '-DREPARTOS_77')
    for k in (2, 3):
        esperados = Counter((marca(w, k, g), w) for w in listas for g in combinations(paleta, k))
        plantillas = Counter(t for t, w in esperados)
        print(k, len(plantillas), Counter(plantillas.values()), flush=True)
        ruta = Path(carpeta)/'plantillas'
        ruta.write_text(''.join(t+'\n' for t in sorted(plantillas)))
        for salida in (ejecutar(uno, '77', '7', entrada=ruta.read_text()), ejecutar(dos, ruta)):
            resultados = Counter()
            for v in salida.splitlines():
                assert len(v) == 77
                comprobar(v)
                resultados[marca(v, k, paleta[:k]), canon(v)] += 1
            assert resultados == esperados


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    assert len(set(map(canon, anteriores+listas))) == 19
    assert not ampliar(listas)
    for w in listas:
        assert len(w) == 77 and set(w) == set(paleta)
        comprobar(w)
    if len(sys.argv) > 1:
        carpeta = Path(sys.argv[1])
        pares = {fijar(w, c) for w in listas for c in combinations(paleta, 2)}
        bloques = {canon(w[i:i+21]) for w in listas for i in range(57)}
        assert colocar(pares, carpeta/'pares') == 96
        assert colocar(bloques, carpeta/'bloques') == 3481
    else:
        with TemporaryDirectory() as carpeta:
            verificar(carpeta)
