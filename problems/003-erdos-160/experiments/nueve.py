"""Prolonga en ambos sentidos todas las repeticiones literales de nueve cifras."""

import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from ciclos import listas
from dobles import base, compilar, comprobar, ejecutar


def plantillas(n):
    orbitas, palabras = listas(9)
    assert orbitas == 11 and len(palabras) == 450
    for w in palabras:
        for i in range((n-18)//2+1):
            yield '.'*i+w+w+'.'*(n-18-i)


def contrastar(dir, segundo):
    control = json.loads((base/'casos.json').read_text())['publicada'][:72]+'.'
    casos = list(plantillas(73))
    assert len(set(casos)) == len(casos) == 12600

    if segundo:
        binario = compilar(dir, 'independiente', '-DCONTROL_73')
        archivo = Path(dir)/'plantillas'

        def resolver(lineas):
            archivo.write_text(lineas)
            return ejecutar(binario, archivo)
    else:
        binario = compilar(dir, 'desigualdades')

        def resolver(lineas):
            return ejecutar(binario, '73', '7', entrada=lineas)

    w = resolver(control+'\n')
    assert len(w) == 73 and w[:72] == control[:72]
    comprobar(w)
    resultado = resolver('\n'.join(casos)+'\n')
    print(resultado, flush=True)
    assert resultado == '12600 plantillas sin solución, 1570810236 nodos'


if __name__ == '__main__':
    if not __debug__ or sys.argv[1:] not in ([], ['--contraste']):
        raise SystemExit('Uso con aserciones habilitadas: python3 nueve.py [--contraste]')
    with TemporaryDirectory() as carpeta:
        contrastar(carpeta, bool(sys.argv[1:]))
