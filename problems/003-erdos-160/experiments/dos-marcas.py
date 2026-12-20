"""Recortar y ampliar intervalos en que un color tiene exactamente dos posiciones."""

import sys
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from dobles import compilar, ejecutar
from marca import huella
from seis import centros, normal, valida

# Distancias inclusivas y comienzo, desde cero, del bloque de once cifras.
casos = [(1, 8, 11), (9, 18, 12), (19, 26, 15), (27, 38, 28)]
contraste = {1: 13, 9: 10, 19: 13, 27: 26}
cuentas = {1: [48501, 15548, 2975, 278, 24, 0], 9: [127, 2, 0], 19: [0], 27: [0]}
firmas = {
    1: '93ae673c277a2c814450ec19eb643bdb9a9106948347e6e69fbafd5203d184d4',
    9: 'ceeb20ae08dbc42518cc485b0f81adb209cd99e5de99552f46f864e78f610bea',
}


def plantilla(d, h):
    a = (79-h)//2
    return '.'*a+'6'+'.'*(d-1)+'?'*(h-d+1)+'.'*(20-h+d)


def cubrir():
    for i in range(21, 60):
        for j in range(i+1, 60):
            a, b = max(i-1, 79-j), min(i-1, 79-j)
            (d, h, k), = [c for c in casos if c[0] <= j-i <= c[1]]
            p = plantilla(d, h)
            t = p.index('6')
            assert t <= a and p[t+j-i] == '?' and len(p)-1-t-(j-i) <= b
            assert p[k:k+11] == '.'*11


def resolver(exe, n, k, entradas):
    args = [exe, str(k)] if exe.name == 'auditar' else [exe, str(n), str(k)]
    r = run(args, input='\n'.join(entradas)+'\n',
            capture_output=True, text=True, check=True)
    total, _, nodos, _ = r.stderr.split()
    assert int(total) == len(entradas)
    return r.stdout.splitlines(), int(nodos)


def control(exe):
    for p in ('.3??...?.', '3.??.?...', '....3????', '.?3......'):
        n = len(p)
        ref = set()
        for v in product('012', repeat=n-2):
            for i, c in enumerate(p):
                if c != '?':
                    continue
                it = iter(v)
                w = ''.join('3' if j == i or b == '3' else next(it) for j, b in enumerate(p))
                if valida(w):
                    ref.add(normal(w))
        palabras, _ = resolver(exe, n, 4, [p])
        assert len(palabras) == len(ref) and set(map(normal, palabras)) == ref
    cubrir()


def clave(w):
    tabla = {}
    return ''.join('6' if c == '6' else tabla.setdefault(c, str(len(tabla))) for c in w)


def ampliar(centros):
    siguientes = set()
    for w in centros:
        for v in (w, w[::-1]):
            for x in '012345':
                if all(len({x, v[-d], v[-2*d], v[-3*d]}) >= 3 for d in range(1, len(v)//3+1)):
                    siguientes.add(min(clave(v+x), clave(x+v[::-1])))
    return siguientes


def por_pares(centros):
    siguientes = set()
    for w in centros:
        for u in (w, w[::-1]):
            n = len(u)
            for x in '012345':
                v = x+u
                for j in range(3, n+1, 3):
                    a, b, c = v[j//3], v[2*j//3], v[j]
                    if (a == b)+(a == c)+(b == c)+(x == a)+(x == b)+(x == c) > 1:
                        break
                else:
                    siguientes.add(min(clave(v), clave(v[::-1])))
    return siguientes


def verificar(exe, d, p, k, palabras):
    if d not in firmas:
        assert not palabras
        return
    if exe.name == 'auditar':
        # Reproducir la numeración original solo en los bloques que sí tienen extensión.
        centros_usados = sorted({normal(w[k:k+11]) for w in palabras})
        permutadas = [p[:k]+u+p[k+11:] for u in centros_usados]
        primeras, _ = resolver(exe.with_name('desigualdades'), len(p), 7, permutadas)
        assert sorted(map(clave, primeras)) == sorted(map(clave, palabras))
        palabras = primeras
    assert huella(palabras) == firmas[d]


def auditar(carpeta, n):
    return compilar(carpeta, 'auditar', f'-DENUMERAR={n}', '-DPLANTILLAS', '-DDOS_MARCAS')


def medir(carpeta, principal, segundo):
    bloques = sorted({u for w in centros() for u in (w, normal(w[::-1]))})
    assert len(bloques) == 82101
    if segundo:
        ref = compilar(carpeta, 'auditar', '-DENUMERAR=11')
        assert sorted(map(normal, ejecutar(ref, '6').splitlines())) == bloques

    with ThreadPoolExecutor(max_workers=4 if segundo else 3) as pool:
        for d, h, k in casos:
            p = plantilla(d, h)
            i = contraste[d] if segundo else k
            assert p[i:i+11] == '.'*11
            exe = auditar(carpeta, len(p)) if segundo else principal

            def calcular(j):
                entradas = [p[:i]+w+p[i+11:] for w in bloques[j::96]]
                return resolver(exe, len(p), 7, entradas)

            total, palabras = 0, []
            for j, (w, n) in enumerate(pool.map(calcular, range(96))):
                palabras.extend(w)
                total += n
                if j % 24 == 23:
                    print(d, h, j+1, total, len(palabras), flush=True)
            verificar(exe, d, p, k, palabras)
            print(d, h, 'huella', huella(map(clave, palabras)), flush=True)
            if len(sys.argv) == 3 and palabras:
                destino = Path(sys.argv[2])/f'marcas-{d}.txt'
                destino.write_text(''.join(w+'\n' for w in sorted(map(clave, palabras))))
            formas = set()
            for w in palabras:
                assert len(w) == len(p) and w.count('6') == 2 and valida(w)
                assert w[p.index('6')] == '6' and d <= w.rindex('6')-w.index('6') <= h
                formas.add(min(clave(w), clave(w[::-1])))
            for n, cuenta in enumerate(cuentas[d], len(p)):
                print(d, h, n, len(formas), flush=True)
                assert len(formas) == cuenta
                if formas:
                    formas = por_pares(formas) if segundo else ampliar(formas)


def liberar(carpeta):
    from marca import capas, extremos
    datos = [
        (1, '5908053a3cae63a3a0c8beb50b76c3412d330b2d711b970b889afde1da88bf32',
         [48501, 57306, 50009, 29676, 10509, 3109, 652, 164, 55, 5]),
        (9, 'a6def2e854f1717186ff5a456f6d739eb7a5751929674a80f5bca16986e179b0',
         [127, 112, 64, 1]),
    ]
    for d, firma, totales in datos:
        palabras = (Path(carpeta)/f'marcas-{d}.txt').read_text().split()
        assert huella(palabras) == firma
        grupos = list(capas(palabras, '0123456'))
        assert list(map(len, grupos)) == totales
        assert set.union(*grupos) == extremos(palabras, '0123456')
        print(d, totales, flush=True)
        for w in sorted(grupos[-1]):
            assert valida(w)
            print(w)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    if len(sys.argv) == 3 and sys.argv[1] == 'liberar':
        liberar(sys.argv[2])
        raise SystemExit
    with TemporaryDirectory() as carpeta:
        exe = compilar(carpeta, 'desigualdades', '-DDOS_MARCAS', '-DENUMERAR')
        assert len(sys.argv) in (2, 3) and sys.argv[1] in ('control', 'desigualdades', 'auditar')
        control(exe)
        control(auditar(carpeta, 9))
        if sys.argv[1] != 'control':
            medir(carpeta, exe, sys.argv[1] == 'auditar')
