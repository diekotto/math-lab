"""Límites de longitud en 79 con cinco colores locales y ocho o nueve globales."""

from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import gzip

from dobles import compilar
from escalas18 import moldes
from prescripciones import margenes
from seis import canon, normal, valida

base = Path(__file__).parent

# Comienzos desde cero, hasta inversión.
inicios = {
    (8, 32, 1): set(range(5)),
    (8, 31, 1): set(range(7)) | {11, 12, 13},
    (8, 30, 1): set(range(25)),
    (8, 31, 2): set(range(10)),
    (8, 27, 3): {0},
    (9, 32, 1): set(range(24)),
    (9, 35, 2): set(range(6)),
}


def testigos():
    vistos = {z: set() for z in inicios}
    for linea in (base/'cinco79.txt').read_text().splitlines():
        datos = linea.split()
        k, m, d, i = map(int, datos[:4])
        w = datos[4]
        assert len(w) == 79 and set(w) <= set('012345678'[:k]) and valida(w)
        assert i+(m-1)*d < 79 and len(set(w[i:i+m*d:d])) <= 5
        vistos[k, m, d].add(i)
    assert vistos == inicios


def palabras(carpeta, exe, m, cantidad):
    a = run([exe, str(m), '5'], input='.'*m+'\n', text=True, capture_output=True, check=True)
    b = compilar(carpeta, 'opuestos', f'-DLONGITUD={m}', '-DPALETA=5')
    r = run([b], input='*'*m+'\n', text=True, capture_output=True, check=True)
    xs = sorted(map(normal, a.stdout.split()))
    assert a.stderr.startswith('1 plantillas, ') and r.stderr.startswith('1 plantillas, ')
    assert len(set(xs)) == len(xs) == cantidad and xs == sorted(map(normal, r.stdout.split()))
    return xs


def comprobar():
    testigos()
    with gzip.open(base/'vetos28.txt.gz', 'rt') as f:
        vetos = f.read().split()
    assert len(vetos) == 1140
    for x in vetos:
        w = x.replace('.', '')
        d = 1 if x.strip('.')[1] != '.' else 2
        assert len(x) == 79 and 1 <= d <= 2 and x.strip('.') == ('.'*(d-1)).join(w)
    with TemporaryDirectory() as carpeta:
        exe = compilar(carpeta, 'desigualdades', '-DENUMERAR', '-DCENTRAR')
        for m, cantidad in [(29, 70529), (30, 27622), (31, 6694), (32, 1306), (33, 360), (36, 0)]:
            xs = palabras(carpeta, exe, m, cantidad)
            if m in (29, 30):
                candidatos = {x for x in xs if x == canon(x) and margenes(x) == (79, 79)}
                assert len(candidatos) == (920 if m == 29 else 220)
                assert {x.replace('.', '') for x in vetos if len(x)-x.count('.') == m} == candidatos
            if m in (31, 32, 33):
                for d in ([1, 2] if m == 32 else [1]):
                    ts = list(moldes(79, d, xs))
                    assert len(ts) == {(31, 1): 441, (32, 1): 216, (32, 2): 1309, (33, 1): 0}[m, d]
                    permitidos = inicios.get((8, m, d), set())
                    vetos.extend(x for x in ts if len(x)-len(x.lstrip('.')) not in permitidos)
            print(m, cantidad, len(vetos), flush=True)
        ruta = Path(carpeta)/'vetos'
        ruta.write_text(''.join(x+'\n' for x in vetos))
        a = compilar(carpeta, 'desigualdades', '-DCENTRAR')
        b = compilar(carpeta, 'independiente', '-DCENTRAR')
        for cmd in ([a, '79', '8'], [b, ruta, '8']):
            with ruta.open() as entrada:
                r = run(cmd, stdin=entrada, text=True, capture_output=True, check=True)
            assert r.stdout.startswith(f'{len(vetos)} plantillas sin solución, ')
            print(cmd[0].name, r.stdout.strip(), flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones')
    comprobar()
