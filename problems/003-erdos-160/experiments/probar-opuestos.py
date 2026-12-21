"""Comparar dominios, orden de búsqueda y soluciones de dos enumeradores."""

from pathlib import Path
from random import Random
from subprocess import run
from tempfile import TemporaryDirectory
import json

from dobles import compilar
from seis import normal, valida


def contrastar(carpeta):
    base = Path(__file__).parent
    r = Random(129270)
    for n in (10, 23, 70, 72, 73, 78):
        muestras = [''.join(r.choice('0123456') for _ in range(n)) for _ in range(80)]
        if n < 24:
            for i, x in enumerate(muestras):
                huecos = r.sample(range(n), r.randint(1, 4))
                muestras[i] = ''.join('.' if j in huecos else c for j, c in enumerate(x))
        elif n < 78:
            for x in (base/'escalas17.txt').read_text().split():
                if len(x) != n:
                    continue
                for _ in range(4):
                    huecos = set(r.sample(range(n), 28))
                    muestras.append(''.join('.' if j in huecos else c for j, c in enumerate(normal(x))))
        else:
            x = json.loads((base/'casos.json').read_text())['publicada']
            muestras.extend([x, x[:38]+'.'*12+x[50:]])
        a = compilar(carpeta, 'opuestos', f'-DLONGITUD={n}')
        b = compilar(carpeta, 'independiente', f'-DLONGITUD={n}', '-DCENTRAR', '-DENUMERAR')
        f = Path(carpeta)/'plantillas'
        f.write_text('\n'.join(muestras)+'\n')
        p = run([a], input=f.read_text(), capture_output=True, check=True, text=True)
        q = run([b, f], capture_output=True, check=True, text=True)
        assert p.stderr == q.stderr and p.stdout == q.stdout
        assert all(valida(y) and len(y) == n for y in p.stdout.split())
        print(n, p.stderr.strip(), len(p.stdout.split()))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    with TemporaryDirectory() as carpeta:
        contrastar(carpeta)
