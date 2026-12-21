"""Ampliar y contrastar las componentes sexta a décima de longitud 77."""

from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from dobles import base, compilar, comprobar, ejecutar
from interiores77 import ampliar, canon, colocar, componentes, fijar, paleta

anteriores = (base/'interiores77.txt').read_text().split()
a = '01203244562642031013452531466144566030233150115425056612620304425310664543231'
listas = sorted([a, canon(a[:1]+'5'+a[2:])])
nuevas = """
01120130403526454252331612643450031004552164516326211345462205300543316012563
01120130403526654252331612643450031004552164516326211345462205300543316012563
01202345530026641102354624451016533160103224660154645325230211053463314060450
01202345530026641102354624451016533160103224660154645325230211053463314065450
01202345530026641102354624451016533160103224660154645325230211053463315060450
01223424051163014546625413325330601205560644504461312362254116035520032446140
""".split()


def marca(w, k, grupo):
    letras = 'AB' if k == 3 else 'CD'
    v = ''.join(letras[int(c not in grupo)] for c in w)
    return min(v, v[::-1])


def verificar(carpeta, grupo, esperado):
    uno = compilar(carpeta, 'desigualdades', '-DREPARTOS_77', '-DGRADO')
    dos = compilar(carpeta, 'independiente', '-DREPARTOS_77')
    for k in (2, 3):
        esperados = Counter((marca(w, k, g), w) for w in grupo for g in combinations(paleta, k))
        assert componentes(grupo, {w: {t for t, v in esperados if v == w} for w in grupo}) == esperado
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
    args = sys.argv[1:]
    if args[:1] == ['decima']:
        args = args[1:]
        grupo = (base/'decima77.txt').read_text().split()
        esperado, cantidades = [list(range(1, 25))], (576, 6431)
        assert len(set(map(canon, anteriores+listas+nuevas+grupo))) == 49
    elif args[:1] == ['nuevas']:
        args = args[1:]
        grupo, esperado, cantidades = nuevas, [[1, 2], [3, 4, 5], [6]], (288, 11623)
    else:
        grupo, esperado, cantidades = listas, [[1, 2]], (96, 3481)
    assert len(args) <= 1
    assert len(set(map(canon, anteriores+listas+nuevas))) == 25
    assert grupo == sorted(map(canon, grupo)) and not ampliar(grupo)
    for w in grupo:
        assert len(w) == 77 and set(w) == set(paleta)
        comprobar(w)
    if args:
        carpeta = Path(args[0])
        pares = {fijar(w, c) for w in grupo for c in combinations(paleta, 2)}
        bloques = {canon(w[i:i+21]) for w in grupo for i in range(57)}
        assert colocar(pares, carpeta/'pares') == cantidades[0]
        assert colocar(bloques, carpeta/'bloques') == cantidades[1]
    else:
        with TemporaryDirectory() as carpeta:
            verificar(carpeta, grupo, esperado)
