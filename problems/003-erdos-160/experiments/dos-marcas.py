"""Recortar y ampliar intervalos en que un color tiene una o dos posiciones."""

import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from dobles import compilar, ejecutar
from marca import capas, extremos, huella, huella_marca
from seis import centros, normal, valida

firma53 = '751d6abf6a2cc05209e2a0e41a6585fd0e00d73fb68f9c5e800d4879108ac67e'

# Distancias, marca, longitud, inicios de los dos bloques y cuentas al ampliar.
# Todas las posiciones empiezan en uno.
casos = {
    79: [
        (1, 8, 36, 57, 12, 14, [48501, 15548, 2975, 278, 24, 0]),
        (9, 18, 31, 60, 13, 11, [127, 2, 0]),
        (19, 26, 27, 66, 16, 14, [0]),
        (27, 38, 21, 68, 29, 27, [0]),
    ],
    71: [
        (32, 33, 20, 71, 26, 29, [0]),
        (26, 26, 23, 71, 26, 29, [0]),
        (20, 21, 26, 71, 28, 30, [0]),
        (18, 18, 27, 71, 30, 33, [0]),
        (12, 13, 30, 71, 15, 18, [0]),
        (8, 8, 32, 71, 15, 18, [0]),
        (2, 3, 35, 71, 16, 19, [0]),
        (9, 10, 43, 70, 21, 24, [0]),
    ],
    73: [
        (1, 14, 45, 60, 19, 22, [0]),
        (4, 8, 33, 60, 14, 12, [164, 55, 0]),
        (14, 24, 28, 61, 11, 13, [2, 1, 0]),
        (22, 32, 24, 65, 27, 25, [0]),
        (34, 44, 15, 67, 23, 26, [0]),
    ],
}

# Longitud y primera marca. Huella tras renombrar y ampliaciones con todos los colores.
libres = {
    (57, 36): ('5908053a3cae63a3a0c8beb50b76c3412d330b2d711b970b889afde1da88bf32',
               [48501, 57306, 50009, 29676, 10509, 3109, 652, 164, 55, 5]),
    (60, 31): ('a6def2e854f1717186ff5a456f6d739eb7a5751929674a80f5bca16986e179b0',
               [127, 112, 64, 1]),
    (60, 33): ('16f9cc8530a4cde78ca6fc91718549d1dd6481b3fe04d5c4efb2ba7d0d12610e',
               [164, 175, 67, 17, 4]),
    (61, 28): ('0899ee9e71961335ff25dd2521c44110d670dc197db3841b27cc398b733d9e7b',
               [2, 3, 2]),
}


def plantilla(d, h, t, n):
    assert 1 <= d <= h and 1 <= t <= n-h
    return '.'*(t-1)+'6'+'.'*(d-1)+'?'*(h-d+1)+'.'*(n-t-h)


def cubrir():
    for longitud in casos:
        recortes = [r for m, grupo in casos.items() if m >= longitud for r in grupo]
        tramo = 53 if longitud == 71 else 59
        for d, h, t, n, k1, k2, cuentas in recortes:
            p = plantilla(d, h, t, n)
            assert all(p[k-1:k+10] == '.'*11 for k in (k1, k2))
            assert cuentas[-1] == 0 and n+len(cuentas)-1 <= longitud
        for i in range(longitud-tramo+1, tramo+1):
            for j in range(i+1, tramo+1):
                a, b = max(i-1, longitud-j), min(i-1, longitud-j)
                assert any(d <= j-i <= h and t-1 <= a and n-t-(j-i) <= b
                           for d, h, t, n, *_ in recortes)


def resolver(exe, n, k, entradas):
    args = [exe, str(k)] if exe.name == 'auditar' else [exe, str(n), str(k)]
    r = run(args, input='\n'.join(entradas)+'\n',
            capture_output=True, text=True, check=True)
    total, _, nodos, _ = r.stderr.split()
    assert int(total) == len(entradas)
    return r.stdout.splitlines(), int(nodos)


def control(exe):
    for p in ('.3??...?.', '3.??.?...', '....3????', '.?3......',
              '....?????', '?........', '??..??.??'):
        n = len(p)
        ref = set()
        for v in product('012', repeat=n-1-p.count('3')):
            for i, c in enumerate(p):
                if c != '?':
                    continue
                it = iter(v)
                w = ''.join('3' if j == i or b == '3' else next(it) for j, b in enumerate(p))
                if valida(w):
                    ref.add(clave(w, '3'))
        palabras, _ = resolver(exe, n, 4, [p])
        assert len(palabras) == len(ref) and {clave(w, '3') for w in palabras} == ref
    cubrir()


def clave(w, marca='6'):
    tabla = {}
    return ''.join(marca if c == marca else tabla.setdefault(c, str(len(tabla))) for c in w)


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


def archivo(carpeta, longitud, d):
    nombre = 'marcas' if longitud == 79 else 'tramo'
    return Path(carpeta)/f'{nombre}-{d}.txt'


def auditar(carpeta, n):
    return compilar(carpeta, 'auditar', f'-DENUMERAR={n}', '-DPLANTILLAS', '-DDOS_MARCAS')


def medir(carpeta, principal, segundo, longitud, destino):
    bloques = sorted({u for w in centros() for u in (w, normal(w[::-1]))})
    assert len(bloques) == 82101
    if segundo:
        ref = compilar(carpeta, 'auditar', '-DENUMERAR=11')
        assert sorted(map(normal, ejecutar(ref, '6').splitlines())) == bloques
    if longitud == 53:
        unica(carpeta, principal, segundo, bloques, destino)
        return
    with ThreadPoolExecutor(max_workers={79: 3, 73: 4, 71: 7}[longitud]+int(segundo)) as pool:
        for d, h, t, n, k1, k2, cuentas in casos[longitud]:
            p = plantilla(d, h, t, n)
            k = (k2 if segundo else k1)-1
            exe = auditar(carpeta, n) if segundo else principal

            def calcular(j):
                entradas = [p[:k]+w+p[k+11:] for w in bloques[j::96]]
                return resolver(exe, n, 7, entradas)

            total, palabras = 0, []
            for j, (w, num) in enumerate(pool.map(calcular, range(96))):
                palabras.extend(w)
                total += num
                if j % 24 == 23:
                    print(d, h, j+1, total, len(palabras), flush=True)
            assert len(palabras) == cuentas[0], palabras[:3]
            if palabras:
                texto = ''.join(w+'\n' for w in sorted(map(clave, palabras)))
                assert huella(texto.split()) == libres[n, t][0]
                if destino:
                    ruta = archivo(destino, longitud, d)
                    if ruta.exists():
                        assert ruta.read_text() == texto
                    else:
                        ruta.write_text(texto)
            formas = set()
            for w in palabras:
                assert len(w) == n and w.count('6') == 2 and valida(w)
                assert w[t-1] == '6' and d <= w.rindex('6')-w.index('6') <= h
                formas.add(min(clave(w), clave(w[::-1])))
            for m, cuenta in enumerate(cuentas, n):
                print(d, h, m, len(formas), flush=True)
                assert len(formas) == cuenta
                if formas:
                    formas = por_pares(formas) if segundo else ampliar(formas)


def unica(carpeta, principal, segundo, bloques, destino):
    p = '.'*26+'?'*27
    k = 13 if segundo else 12
    exe = auditar(carpeta, 53) if segundo else principal

    def calcular(j):
        entradas = [p[:k]+w+p[k+11:] for w in bloques[j::144]]
        return resolver(exe, 53, 7, entradas)

    total, palabras = 0, []
    with ThreadPoolExecutor(max_workers=6) as pool:
        for j, (parte, num) in enumerate(pool.map(calcular, range(144)), 1):
            assert all(len(w) == 53 and w.count('6') == 1 and w.index('6') >= 26 for w in parte)
            palabras.extend(map(clave, parte))
            total += num
            if j % 12 == 0:
                print(j, total, len(palabras), flush=True)
    palabras.sort()
    assert all(a != b for a, b in zip(palabras, palabras[1:]))
    assert len(palabras) == 1195625
    assert huella(palabras) == firma53
    assert huella(w for w in palabras if w[35] == '6') == huella_marca
    print(firma53, flush=True)
    if destino:
        ruta = Path(destino)/'unica53.txt'
        texto = ''.join(w+'\n' for w in palabras)
        if ruta.exists():
            assert ruta.read_text() == texto
        else:
            ruta.write_text(texto)


def liberar53(carpeta):
    texto = (Path(carpeta)/'unica53.txt').read_text()
    inicial = texto.split()
    assert huella(inicial) == firma53
    assert huella(w for w in inicial if w[35] == '6') == huella_marca
    centrales = [w for w in inicial if w[26] == '6']
    assert len(centrales) == 108636 and sum(w == clave(w[::-1]) for w in centrales) == 50
    minimos = Counter(min(w.count(c) for c in '012345') for w in inicial)
    assert minimos == {4: 2, 5: 510, 6: 38508, 7: 527334, 8: 629271}
    for w in inicial:
        if any(w.count(c) == 4 for c in '012345'):
            assert valida(w) and w[31] == '6' and w[16]+w[17]+w[24]+w[30] == '5555'
            print(w, flush=True)
    cuentas = [1141332, 1502405, 1380214, 827387, 461721, 172327, 64562,
               23999, 7551, 2460, 635, 103, 4]
    for n, (grupo, total) in enumerate(zip(capas(inicial, '0123456'), cuentas, strict=True), 53):
        assert len(grupo) == total
        print(n, total, flush=True)
    assert all(valida(w) and any(w[i:i+53].count(c) == 1 for c in set(w) for i in range(13))
               for w in grupo)
    with TemporaryDirectory() as tmp:
        exe = compilar(tmp, 'recortes')
        for n, esperadas in [(65, grupo), (66, set())]:
            r = run([exe, str(n), '7', '53', '0'], input=texto, text=True, capture_output=True, check=True)
            assert r.stderr.startswith('1195625 entradas 1195625 tramos 1141332 clases ')
            assert sorted(r.stdout.splitlines()) == sorted('0 '+w for w in esperadas)
    print(*sorted(grupo), sep='\n')


def liberar(carpeta, longitud):
    if longitud == 53:
        liberar53(carpeta)
        return
    for d, _, t, n, *resto in casos[longitud]:
        if (n, t) not in libres:
            continue
        firma, totales = libres[n, t]
        palabras = archivo(carpeta, longitud, d).read_text().split()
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
    accion, *args = sys.argv[1:]
    longitud = int(args.pop(0)) if args and args[0] in ('53', '71', '73', '79') else 79
    assert len(args) <= 1
    if accion == 'liberar':
        liberar(args[0], longitud)
        raise SystemExit
    assert accion in ('control', 'desigualdades', 'auditar')
    with TemporaryDirectory() as carpeta:
        exe = compilar(carpeta, 'desigualdades', '-DDOS_MARCAS', '-DENUMERAR')
        control(exe)
        control(auditar(carpeta, 9))
        if accion != 'control':
            medir(carpeta, exe, accion == 'auditar', longitud, args[0] if args else None)
