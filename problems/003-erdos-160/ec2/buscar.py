"""Reparto exacto por rutas. Cada máquina conserva su propia cola en S3."""

from collections import deque
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import Path
from subprocess import check_output
from time import monotonic
import gzip
import json
import os
import sys

from seis import valida


def recorrer(n, k, rutas, profundidad=80, limite=16_000_000):
    salida = check_output(['./ramas', str(n), str(k), str(profundidad), str(limite)],
                          input='\n'.join(rutas)+'\n', text=True, timeout=120).splitlines()
    fin = salida.pop()
    if not fin.startswith('#') or not 0 < int(fin[1:]) <= limite:
        raise ValueError('Salida incompleta')
    pendientes, listas = [], []
    for linea in salida:
        if linea.startswith('='):
            w = linea[1:]
            if len(w) != n or not set(w) <= set('0123456'[:k]) or not valida(w):
                raise ValueError('Testigo inválido')
            listas.append(w)
        else:
            pendientes.append(linea)
    return int(fin[1:]), pendientes, listas


def repartir(n, k, profundidad, indice, total):
    nodos, rutas, listas = recorrer(n, k, ['-'], profundidad)
    if listas or not 0 <= indice < total:
        raise ValueError('Frontera inválida')
    return dict(nodos=nodos if indice == 0 else 0, pendientes=rutas[indice::total],
                listas=[], segundos=0, indice=indice, total=total)


def buscar(n, k, estado, procesos, fin, guardar, limite=16_000_000, intervalo=45):
    cola = deque(estado.pop('pendientes'))
    activos = {}
    inicio = monotonic()
    previo = estado['segundos']
    siguiente = inicio + intervalo
    with ThreadPoolExecutor(max_workers=procesos) as pool:
        while True:
            while cola and len(activos) < procesos and monotonic() < fin:
                tam = min(32, max(1, len(cola) // (procesos-len(activos))))
                lote = [cola.popleft() for _ in range(tam)]
                activos[pool.submit(recorrer, n, k, lote, 80, limite)] = lote
            if activos:
                hechos, _ = wait(activos, return_when=FIRST_COMPLETED)
                for tarea in hechos:
                    nodos, pendientes, listas = tarea.result()
                    del activos[tarea]
                    estado['nodos'] += nodos
                    estado['listas'].extend(listas)
                    cola.extendleft(reversed(pendientes))
            ahora = monotonic()
            testigo = n == 79 and estado['listas']
            fin_local = not activos and (not cola or ahora >= fin)
            if ahora >= siguiente or fin_local or testigo:
                # Si se interrumpe, repetir íntegros los lotes aún sin contabilizar.
                rutas = list(cola) + [r for lote in activos.values() for r in lote]
                estado['segundos'] = previo + ahora - inicio
                copia = dict(estado, pendientes=rutas)
                if guardar(copia) or testigo or fin_local:
                    return copia
                siguiente = ahora + intervalo


def aws(*args):
    return check_output(['aws', *args], timeout=30)


def s3(bucket, indice, total, segundos):
    def claves():
        datos = aws('s3api', 'list-objects-v2', '--bucket', bucket, '--prefix', 'runs/',
                    '--output', 'json')
        return {obj['Key'] for obj in json.loads(datos).get('Contents', [])}

    base = 's3://' + bucket + '/runs/'
    nombre = f'{indice}.json.gz'

    def guardar(estado):
        if estado['listas']:
            Path('testigo.txt').write_text(estado['listas'][0]+'\n')
            aws('s3', 'cp', 'testigo.txt', base+'testigo.txt')
        Path(nombre).write_bytes(gzip.compress(json.dumps(estado).encode(), compresslevel=1))
        aws('s3', 'cp', nombre, base+nombre)
        print(estado['nodos'], len(estado['pendientes']), flush=True)
        return 'runs/testigo.txt' in claves()

    objetos = claves()
    if 'runs/testigo.txt' in objetos:
        return
    if 'runs/'+nombre in objetos:
        aws('s3', 'cp', base+nombre, nombre)
        estado = json.loads(gzip.decompress(Path(nombre).read_bytes()))
        if (estado['indice'], estado['total']) != (indice, total):
            raise ValueError('Reparto incompatible')
    else:
        estado = repartir(79, 7, 12, indice, total)
    buscar(79, 7, estado, os.cpu_count(), monotonic()+segundos, guardar)


if __name__ == '__main__':
    s3(sys.argv[1], *map(int, sys.argv[2:]))
