"""Medir el rendimiento con la misma muestra de 79 en cada configuración."""

from concurrent.futures import ThreadPoolExecutor
from subprocess import run
from tempfile import TemporaryDirectory
from time import monotonic
import os
import sys

from dobles import compilar
from seis import valida


def medir(carpeta, procesos):
    exe = compilar(carpeta, 'desigualdades', '-DESTIMAR')
    fin = monotonic()+130

    def muestra(i):
        if monotonic() >= fin:
            raise SystemExit('Se agotó el tiempo de medición')
        r = run([exe, '79', '7', '1100', str(113314+i), '35000000000'],
                input='19 2 1 1\n', text=True, capture_output=True, check=True, timeout=15)
        w = r.stdout.strip()
        if len(w) == 79 and set(w) <= set('0123456') and valida(w):
            raise SystemExit(f'Verificar testigo de 79 por separado: {w}')
        campos = w.split()
        assert len(campos) == 11 and campos[:4] == ['19', '2', '1', '1'] and campos[7] == '0'
        return float(campos[4]), int(campos[6])

    referencia = None
    print('procesos segundos nodos millones/s aceleración días_estimados', flush=True)
    for p in procesos:
        inicio = monotonic()
        with ThreadPoolExecutor(max_workers=p) as pool:
            datos = list(pool.map(muestra, range(80)))
        dt = monotonic()-inicio
        if referencia is None:
            referencia, base = datos, dt
        assert datos == referencia
        total = sum(n for _, n in datos)
        dias = 29.2e12*dt/total/86400
        print(p, f'{dt:.3f}', total, f'{total/dt/1e6:.3f}', f'{base/dt:.2f}', f'{dias:.1f}', flush=True)


if __name__ == '__main__':
    procesos = [1, *map(int, sys.argv[1:])]
    disponibles = os.cpu_count() or 1
    if not __debug__ or not 2 <= len(procesos) <= 7 or not all(1 < p <= disponibles for p in procesos[1:]):
        raise SystemExit('Uso con aserciones: python3 paralelismo.py 4 8 10')
    with TemporaryDirectory() as carpeta:
        medir(carpeta, procesos)
