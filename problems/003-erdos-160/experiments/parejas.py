"""Enumerar dos colores prescritos y comprobar las exclusiones de siete en 79."""

from hashlib import sha256
from itertools import combinations
from pathlib import Path
import sys
from subprocess import PIPE, Popen, check_output, run
from tempfile import TemporaryDirectory

from soportes import filas

raiz = Path(__file__).parent
perfiles = {
    (78, 17, 14): (8, '0b242cc9c9a3d4555ed6adbccd671fd3fc3f42c07b43ecb4d3b78ae02e6747b9'),
    (78, 16, 15): (467, '83796680ea7e251368efdbc331926f1240391d61cdcabd0d3efa208330cb45af'),
    (79, 17, 15): (0, sha256(b'').hexdigest()),
    (79, 16, 16): (4, 'b4ccef7464d68c650b67aea40600ebfbb04fb9e6af7aff11cd773985f7bc1e4a'),
    (79, 17, 14): (242, 'cdacec47579ccabd037ae149467b844c04b9ecb51d4175c6e4a82de89ff1cc3e'),
    (79, 16, 15): (4252, '907d2373a4749ba51c44e625e90c93e9b6227c5995279c8740c826c895c81964'),
}


def compilar(dir, nombre, *flags):
    run(['c++', '-std=c++20', '-O3', *flags, raiz/(nombre+'.cpp'), '-o', dir/nombre], check=True)
    return dir/nombre


def directo(n, a, b):
    fs = filas(n)
    todos = set(range(n))
    for xs in combinations(range(n), a):
        x = set(xs)
        if any(len(x & f) >= 3 for f in fs):
            continue
        for ys in combinations(todos - x, b):
            y = set(ys)
            if any(len(y & f) >= 3 or f <= x | y for f in fs):
                continue
            w = ''.join('6' if i in x else '5' if i in y else '.' for i in range(n))
            v = w.translate(str.maketrans('56', '65')) if a == b else w
            yield min(w, v, w[::-1], v[::-1])


def generar(dir, prefijo, n, a, b):
    gen = dir/(prefijo+'soportes')
    base = dir/f'{n}-{a}.txt'
    if not base.exists():
        with base.open('wb') as out:
            run([gen, str(n), str(a)], stdout=out, check=True)
    cmd = [dir/(prefijo+'parejas'), str(n), str(a), str(b)]
    if not prefijo:
        with base.open('rb') as src:
            sal = check_output(cmd, stdin=src, text=True)
    else:
        with Popen([gen, str(n), str(b)], stdout=PIPE) as p:
            sal = check_output([*cmd, base], stdin=p.stdout, text=True)
            assert p.wait() == 0
    return set(sal.splitlines())


def excluir(dir, prefijo, palabras, k):
    ruta = dir/'fijas.txt'
    ruta.write_text(''.join(w+'\n' for w in sorted(palabras)))
    if prefijo:
        out = check_output([dir/'independiente', ruta, str(k)], text=True)
    else:
        with ruta.open('rb') as src:
            out = check_output([dir/'desigualdades', '79', str(k)], stdin=src, text=True)
    print(out.strip(), flush=True)
    assert out.startswith(f'{len(palabras)} plantillas sin solución,')


def probar(dir, prefijo, completo):
    compilar(dir, prefijo+'soportes')
    compilar(dir, prefijo+'parejas')
    for n, a, b in [(8, 3, 2), (9, 3, 3), (10, 4, 3), (11, 4, 4), (12, 5, 4)]:
        assert generar(dir, prefijo, n, a, b) == set(directo(n, a, b))
    if not completo:
        return
    if prefijo:
        compilar(dir, 'independiente')
    else:
        compilar(dir, 'desigualdades', '-DGRADO')
    for (n, a, b), (cantidad, huella) in perfiles.items():
        print(n, a, b, flush=True)
        palabras = sorted(generar(dir, prefijo, n, a, b))
        print(len(palabras), 'representantes', flush=True)
        assert len(palabras) == cantidad
        assert sha256(''.join(w+'\n' for w in palabras).encode()).hexdigest() == huella
        if n == 79 and palabras:
            excluir(dir, prefijo, palabras, 7)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Son necesarias las comprobaciones de Python')
    assert sys.argv[1:] in ([], ['parejas'], ['contrastar-parejas'])
    for prefijo in ['', 'contrastar-']:
        if len(sys.argv) == 1 or sys.argv[1] == prefijo+'parejas':
            with TemporaryDirectory() as tmp:
                probar(Path(tmp), prefijo, len(sys.argv) == 2)
