"""Límite con cinco colores en 26 marcas y testigos comunes en 79."""

from hashlib import sha256
from pathlib import Path
from subprocess import PIPE, run
from tempfile import TemporaryDirectory, TemporaryFile
import sys

from dobles import compilar
from seis import ampliar, canon, valida

base = Path(__file__).parent
huella63 = '9fbb6e9809b02140995330ab51a2106911a3b0f987ac15ebcb67350e7f8a83fe'


def ubicaciones(n, m):
    for d in range(1, (n-1)//(m-1)+1):
        for i in range(n-(m-1)*d):
            yield d, i


def comprobar():
    listas = (base/'escalas26.txt').read_text().split()
    assert len(listas) == len(set(listas)) == 26
    for w, paso in zip(listas, [1]*22+[2]*4, strict=True):
        assert len(w) == 66 and set(w) == set('0123456') and w == canon(w) and valida(w)
        assert [d for d, i in ubicaciones(66, 26) if len(set(w[i:i+26*d:d])) <= 5] == [paso]
    assert not ampliar(listas, 7)
    for m, k, total in [(17, 4, 156), (26, 5, 87)]:
        patron, *datos = (base/f'patron{m}.txt').read_text().split()
        assert len(patron) == m and set(patron) == set('01234'[:k])
        assert len(datos) == total
        for (d, i), w in zip(ubicaciones(79, m), datos, strict=True):
            assert len(w) == 79 and set(w) == set('01234567') and valida(w)
            assert w[i:i+m*d:d] == patron
        print(patron, total, flush=True)
    return listas


def recorrido(carpeta, programa, n, d, cantidad):
    libres = n-1-25*d
    with TemporaryFile('w+') as entrada:
        if programa == 'desigualdades':
            exe = compilar(carpeta, programa, '-DCENTRAR', '-DENUMERAR')
            colocar = compilar(carpeta, 'colocar')
            with TemporaryFile() as palabras:
                run([exe, '26', '5'], input='.'*26+'\n', text=True, stdout=palabras, check=True)
                palabras.seek(0)
                salida = run([colocar, str(n), '26', str(d)], stdin=palabras,
                             stdout=entrada, stderr=PIPE, text=True, check=True)
                assert salida.stderr.strip() == f'2002574 palabras, {cantidad} plantillas'
            comando = [exe, str(n), '7']
        else:
            cantidad = libres//2+1
            marcas = ('.'*(d-1)).join('*'*26)
            for i in range(cantidad):
                print('.'*i+marcas+'.'*(libres-i), file=entrada)
            comando = [compilar(carpeta, programa, f'-DLONGITUD={n}', '-DPALETA=5')]
        entrada.seek(0)
        salida = run(comando, stdin=entrada, text=True, capture_output=True, check=True)
        assert salida.stderr.startswith(f'{cantidad} plantillas, ')
    palabras = salida.stdout.split()
    assert all(len(w) == n and set(w) == set('0123456') and valida(w) for w in palabras)
    clases = set(map(canon, palabras))
    print(n, d, salida.stderr.strip(), len(palabras), len(clases), flush=True)
    return clases


def revisar(programa, listas):
    with TemporaryDirectory() as carpeta:
        assert recorrido(carpeta, programa, 66, 1, 2570680) == set(listas[:22])
        clases = recorrido(carpeta, programa, 63, 2, 3001156)
        assert len(clases) == 548
        assert sha256(''.join(x+'\n' for x in sorted(clases)).encode()).hexdigest() == huella63
        for cuenta in (106, 17, 4):
            clases = ampliar(clases, 7)
            assert len(clases) == cuenta
        assert clases == set(listas[22:])
        assert not recorrido(carpeta, programa, 76, 3, 1001550)


if __name__ == '__main__':
    if not __debug__ or sys.argv[1:] not in ([], ['desigualdades'], ['opuestos']):
        raise SystemExit('Uso con aserciones: escalas26.py [desigualdades | opuestos]')
    datos = comprobar()
    if sys.argv[1:]:
        revisar(sys.argv[1], datos)
