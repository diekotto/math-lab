"""Clasificar las listas válidas de 76 que comparten un tramo de paso dos."""

from collections import Counter
import sys
from tempfile import TemporaryDirectory
from pathlib import Path

from dobles import base, compilar, comprobar, ejecutar
from interiores77 import ampliar, canon, componentes, paleta


def colocar(v, i):
    return '.'*i+'.'.join(v)+'.'*(21-i)


def catalogo():
    listas = (base/'paridad76.txt').read_text().splitlines()
    assert len(listas) == 145 and listas == sorted(set(map(canon, listas)))
    for w in listas:
        assert len(w) == 76
        comprobar(w)
    patrones = {w: {canon(w[i:i+56:2]) for i in range(22)} for w in listas}
    bloques = set.union(*patrones.values())
    assert len(bloques) == 736 and all(set(b) == set(paleta) for b in bloques)
    plantillas = {canon(colocar(v, i)) for b in bloques for v in (b, b[::-1]) for i in range(22)}
    assert len(plantillas) == 16192
    print('Componentes por tamaño', Counter(map(len, componentes(listas, patrones))))

    assert sum(bool(ampliar([w])) for w in listas) == 29
    a = ampliar(listas)
    assert a == set((base/'interiores77.txt').read_text().splitlines())
    b = ampliar(a)
    assert len(a) == 17 and len(b) == 4 and not ampliar(b)

    # Reconstruir cada hoja esperada con los nombres literales de la plantilla.
    esperadas = Counter()
    admiten = Counter()
    for w in listas:
        for v in (w, w[::-1]):
            for i in range(22):
                bloque = v[i:i+56:2]
                cambio = str.maketrans(''.join(dict.fromkeys(bloque)), paleta)
                t = colocar(bloque.translate(cambio), i)
                if t in plantillas:
                    esperadas[v.translate(cambio)] += 1
                    admiten[t] += 1
    assert len(admiten) == 964 and sum(esperadas.values()) == 3190
    print('Plantillas por número de hojas', Counter(admiten.values()), flush=True)
    return '\n'.join(sorted(plantillas))+'\n', esperadas


def contrastar(salida, esperadas):
    hojas = salida.splitlines()
    assert Counter(hojas) == esperadas
    for v in set(hojas):
        assert len(v) == 76
        comprobar(v)
    print(len(hojas), 'hojas con las multiplicidades previstas')


if __name__ == '__main__':
    if not __debug__ or sys.argv[1:] not in (['independiente'], ['desigualdades']):
        raise SystemExit('Ejecutar con aserciones y elegir independiente o desigualdades')
    entrada, esperadas = catalogo()
    with TemporaryDirectory() as carpeta:
        nombre = sys.argv[1]
        binario = compilar(carpeta, nombre, '-DPARIDAD_76', '-DGRADO')
        if nombre == 'independiente':
            ruta = Path(carpeta)/'plantillas'
            ruta.write_text(entrada)
            salida = ejecutar(binario, ruta)
        else:
            salida = ejecutar(binario, '76', '7', entrada=entrada)
        contrastar(salida, esperadas)
