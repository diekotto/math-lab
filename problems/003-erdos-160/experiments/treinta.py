"""Dos recuentos y dos pruebas de extensión para las parejas de suma 30."""

from hashlib import sha256
from pathlib import Path
from subprocess import PIPE, Popen, check_output, run
import sys
from tempfile import TemporaryDirectory

from parejas import compilar, directo

datos = {
    16: (1399585, 'd7918b99b4a100ec281722f94ebd7996fa49bdf25eac06980832cbeee1baa191'),
    15: (1850303, 'd29f89287697daec8b6852b1d126f4793f109e3f204a0f9d0b2531c361e633d9'),
}


def control(d):
    for gen, cruce in [('soportes', 'pares-filas'), ('contrastar-soportes', 'contrastar-parejas')]:
        programa = compilar(d, gen)
        cruzar = compilar(d, cruce)
        for n, k in [(8, 3), (9, 3), (10, 4), (12, 4), (13, 5), (14, 5), (15, 5)]:
            entrada = check_output([programa, str(n), str(k)])
            salida = check_output([cruzar, str(n), str(k)], input=entrada)
            assert set(salida.decode().splitlines()) == set(directo(n, k, k))


def verificar(fichero, k):
    cantidad, firma = datos[k]
    h = sha256()
    i = 0
    with fichero.open('rb') as f:
        for i, fila in enumerate(f, 1):
            h.update(fila)
    assert h.hexdigest() == firma and i == cantidad
    print(cantidad, 'representantes, huella correcta', flush=True)


def generar(d, k, ruta, alternativo):
    gen = compilar(d, 'contrastar-soportes' if alternativo else 'soportes')
    cruce = 'contrastar-parejas' if alternativo else 'pares-filas' if k == 15 else 'parejas'
    cmd = [compilar(d, cruce), '79', str(k)]
    base = d/'conjuntos'
    with base.open('wb') as out:
        run([gen, '79', str(k)], stdout=out, check=True)
    temporal = d/'parejas.txt'
    with temporal.open('wb') as out:
        if k == 16 and alternativo:
            with Popen([gen, '79', '14'], stdout=PIPE) as p:
                run([*cmd, '14', base], stdin=p.stdout, stdout=out, check=True)
                assert p.wait() == 0
        else:
            if k == 16:
                cmd.append('14')
            with base.open('rb') as f:
                run(cmd, stdin=f, stdout=out, check=True)
    with ruta.open('xb') as out:
        run(['sort', '-u', temporal], stdout=out, env={'LC_ALL': 'C'}, check=True)
    verificar(ruta, k)


def completar(d, k, ruta, alternativo):
    verificar(ruta, k)
    n = datos[k][0]
    if not alternativo:
        programa = compilar(d, 'desigualdades', '-DGRADO')
        with ruta.open('rb') as f:
            s = check_output([programa, '79', '7'], stdin=f, text=True)
        print(s.strip())
        assert s.startswith(f'{n} plantillas sin solución,')
        return
    programa = compilar(d, 'independiente')
    archivos = [d/'par', d/'impar']
    with ruta.open('rb') as f, archivos[0].open('wb') as a, archivos[1].open('wb') as b:
        for i, linea in enumerate(f, 1):
            (b if i % 2 else a).write(linea)
    procesos = [Popen([programa, f, '7'], stdout=PIPE, text=True) for f in archivos]
    for i, p in enumerate(procesos):
        s = p.communicate()[0]
        print(s.strip(), flush=True)
        assert p.returncode == 0 and s.startswith(f'{(n+i)//2} plantillas sin solución,')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    with TemporaryDirectory() as nombre:
        d = Path(nombre)
        if len(sys.argv) == 1:
            control(d)
        else:
            modo, clase, archivo = sys.argv[1:]
            k = int(clase)
            assert k in datos
            if modo in ['orden', 'cruce']:
                generar(d, k, Path(archivo), modo == 'cruce')
            else:
                assert modo in ['desigualdades', 'independiente']
                completar(d, k, Path(archivo), modo == 'independiente')
