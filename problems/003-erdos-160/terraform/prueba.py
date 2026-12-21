"""Ejecutar desde terraform/ con el binario runs/ramas ya compilado."""
from pathlib import Path
from time import monotonic
import json
import os
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'experiments'))
from buscar import buscar, repartir, recorrer
from seis import canon, catalogo

os.chdir('runs')
if not __debug__:
    raise SystemExit('Ejecutar con aserciones')


def control(n, k, profundidad, limite, total):
    soluciones = []
    nodos = 0
    fin = monotonic()+300
    for i in range(total):
        estado = repartir(n, k, profundidad, i, total)
        if i == 0:
            inicio = estado['nodos']
            estado = buscar(n, k, estado, 2, fin, lambda e: True, limite, intervalo=0)
            assert estado['nodos'] > inicio and estado['pendientes']
            estado = json.loads(json.dumps(estado))
        estado = buscar(n, k, estado, 4, fin, lambda e: False, limite)
        assert not estado['pendientes']
        soluciones.extend(map(canon, estado['listas']))
        nodos += estado['nodos']
    print(n, nodos, len(soluciones), flush=True)
    return nodos, sorted(soluciones)


for n in (33, 34):
    nodos, pendientes, listas = recorrer(n, 5, ['-'])
    assert not pendientes
    assert control(n, 5, 6, 1000, 6) == (nodos, sorted(map(canon, listas)))
if sys.argv[1:] == ['53']:
    nodos, listas = control(53, 6, 8, 2_000_000, 6)
    assert nodos == 246_163_909 and listas == sorted(set(map(canon, catalogo())))


def control_s3():
    from contextlib import redirect_stdout
    from io import StringIO
    from tempfile import TemporaryDirectory
    from unittest.mock import patch
    from buscar import s3
    from recoger import resumen

    objetos = {}

    def simular(servicio, accion, *args):
        if accion == 'list-objects-v2':
            return json.dumps({'Contents': [{'Key': k} for k in objetos]})
        assert servicio == 's3' and accion == 'cp'
        origen, destino = args
        if origen.startswith('s3://'):
            Path(destino).write_bytes(objetos[origen.split('/', 3)[3]])
        else:
            objetos[destino.split('/', 3)[3]] = Path(origen).read_bytes()

    base = Path.cwd()
    with TemporaryDirectory() as carpeta, patch('buscar.aws', simular), redirect_stdout(StringIO()):
        os.chdir(carpeta)
        try:
            Path('ramas').symlink_to(base/'ramas')
            s3('test', 0, 1, 0)
            with patch('buscar.repartir', side_effect=AssertionError):
                s3('test', 0, 1, 0)
            resumen(Path('.'), 1)
            Path('testigo.txt').write_text('0'*79)
            try:
                resumen(Path('.'), 1)
            except ValueError as exc:
                assert str(exc) == 'Testigo inválido'
            else:
                raise AssertionError('Se aceptó una lista monocroma')
        finally:
            os.chdir(base)


control_s3()
print('S3 simulado, recuperación y rechazo del falso testigo verificados')
