"""Descargar registros y colas. No modifica la cuenta AWS."""

from pathlib import Path
from subprocess import check_output, run
import gzip
import json
import os
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'experiments'))
from seis import valida


def resumen(carpeta, total):
    nodos = 0
    ritmo = 0
    faltan = []
    pendientes = 0
    testigos = set()
    if (carpeta/'testigo.txt').exists():
        testigos.add((carpeta/'testigo.txt').read_text().strip())
    for i in range(total):
        archivo = carpeta/f'{i}.json.gz'
        if not archivo.exists():
            faltan.append(i)
            continue
        estado = json.loads(gzip.decompress(archivo.read_bytes()))
        if (estado['indice'], estado['total']) != (i, total):
            raise ValueError(f'Reparto incompatible en {archivo}')
        testigos.update(estado['listas'])
        nodos += estado['nodos']
        velocidad = estado['nodos']/estado['segundos']/1e6
        ritmo += velocidad
        pendientes += len(estado['pendientes'])
        print(f'{i} · {velocidad:.2f} M nodos/s · {len(estado["pendientes"])} rutas pendientes')
    for w in testigos:
        if len(w) != 79 or not set(w) <= set('0123456') or not valida(w):
            raise ValueError('Testigo inválido')
        print('Testigo comprobado en las 1001 progresiones', w)
    if faltan:
        raise SystemExit(f'Faltan resultados de {faltan}. Revisar los registros en {carpeta}')
    print(f'{nodos:,} nodos contabilizados · suma de ritmos medios {ritmo:.2f} M/s')
    if not testigos:
        if pendientes:
            print('Barrido incompleto')
        else:
            print('Colas agotadas. Pendiente auditar la cobertura y las podas.')


if __name__ == '__main__':
    os.chdir(Path(__file__).resolve().parent)
    datos = json.loads(check_output(['terraform', 'output', '-json']))
    bucket = datos['bucket']['value']
    carpeta = Path('runs')/bucket
    carpeta.mkdir(parents=True, exist_ok=True)
    print(carpeta, flush=True)
    run(['aws', '--region', 'eu-west-1', 's3', 'cp', f's3://{bucket}/runs/',
         str(carpeta), '--recursive', '--no-progress'], check=True)
    resumen(carpeta, len(datos['instances']['value']))
