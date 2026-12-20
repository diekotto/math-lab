"""Contrasta las particiones completas y las extensiones a 73 por dos métodos."""

import json
import subprocess
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

from ciclos import listas


base = Path(__file__).parent
ejemplo = '003165200121365332434624501652001213653324346245016520012136530243462631'


def comprobar(w):
    assert set(w) <= set('0123456')
    for d in range(1, (len(w)-1)//3+1):
        for i in range(len(w)-3*d):
            assert len(set(w[i:i+4*d:d])) >= 3


def compilar(dir, nombre, *opciones):
    binario = Path(dir)/nombre
    subprocess.run(['c++', '-std=c++20', '-O3', '-Wall', '-Wextra', *opciones,
                    base/(nombre+'.cpp'), '-o', binario], check=True)
    return binario


def ejecutar(binario, *args, entrada=None):
    return subprocess.check_output([binario, *args], input=entrada, text=True).strip()


def contrastar(dir):
    enumerador = compilar(dir, 'dobles')
    por_dominio = compilar(dir, 'independiente')
    por_fila = compilar(dir, 'auditar', '-DCONTROL_73')
    referencia = iter(ejecutar(enumerador).splitlines())
    archivo = Path(dir)/'plantillas'
    control = json.loads((base/'casos.json').read_text())['publicada'][:72]+'.'
    archivo.write_text(control+'------\n')
    for w in [ejecutar(por_fila, entrada=control), ejecutar(por_dominio, archivo)[:73]]:
        assert len(w) == 73 and w[:72] == control[:72]
        comprobar(w)
    assert len(ejemplo) == 72 and ejemplo[3:26] == ejemplo[26:49]
    comprobar(ejemplo)

    total = 0
    for p in range(1, 24, 2):
        orbitas, palabras = listas(p)
        assert all(w == next(referencia) for w in palabras)
        print(p, orbitas, len(palabras), sorted(Counter(len(set(w)) for w in palabras).items()), flush=True)
        if p < 11:
            continue
        cantidad = len(palabras)*(37-p)
        total += cantidad
        with archivo.open('w') as f:
            for w in palabras:
                for i in range(37-p):
                    f.write('.'*i+w+w+'.'*(73-2*p-i)+'------\n')
        salida = ejecutar(por_dominio, archivo)
        assert salida.startswith(f'{cantidad} plantillas sin solución,'), salida
        # El otro programa ignora los seis marcadores porque trabaja en 73 posiciones.
        with archivo.open() as f, subprocess.Popen([por_fila], stdin=subprocess.PIPE,
                                                    stdout=subprocess.PIPE, text=True) as proc:
            for linea in f:
                proc.stdin.write(linea[:73]+'\n')
            proc.stdin.close()
            otro = proc.stdout.read().strip()
            assert proc.wait() == 0 and otro == f'{cantidad} plantillas sin solución', otro
        print(salida, flush=True)
    assert next(referencia, None) is None
    print(total, 'plantillas contrastadas')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con las aserciones habilitadas')
    with TemporaryDirectory() as carpeta:
        contrastar(carpeta)
