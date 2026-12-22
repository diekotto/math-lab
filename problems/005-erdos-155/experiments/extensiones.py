"""Ejecuta una parte de las extensiones y comprueba dos caminos positivos."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic

from triangulos import certificado, sidon

INICIO = monotonic()
RAIZ = Path(__file__).parent
FILAS = (RAIZ/"triangulos.txt").read_text()
TESTIGOS = (
    ((0, 2, 31, 56, 69, 132, 143, 187, 215, 221, 229, 245),
     (0, 1, 41, 60, 107, 122, 125, 158, 168, 175, 195, 207), 294),
    ((0, 1, 64, 71, 96, 124, 189, 266, 275, 286, 296, 304, 388, 394, 434, 546),
     (0, 2, 89, 101, 136, 163, 167, 246, 283, 302, 307, 350, 383, 456, 500, 514), 0),
)


def ejecutar(programa, n, d, tope, parte=0, partes=1, testigo=None):
    inicio = monotonic()
    args = [programa, n, d, tope, parte, partes]
    if testigo:
        args.append(testigo)
    salida = subprocess.run(list(map(str, args)), input=FILAS, check=True, text=True,
                            stdout=subprocess.PIPE, timeout=INICIO+1650-inicio)
    datos = list(map(int, salida.stdout.split()))
    assert datos[:5] == args[1:6] and len(datos) == 2*n
    inicios, *nodos, soluciones = datos[5:]
    assert nodos[0] == len(range(parte, inicios, partes))
    assert nodos[-1] == soluciones == int(bool(testigo))
    print(salida.stdout.strip(), round(monotonic()-inicio, 2), "s", flush=True)


def control(programa, a, b, tope):
    sidon(a, b)
    assert a[-1] > b[-1] and a[1] < a[-1]-a[-2] and b[1] < b[-1]-b[-2]
    if tope:
        restar = (0, 0, 124, 122, 73, 71, 37, 35, 14, 12, 2, 0)
        assert {a[1], b[1]} == {1, 2}
        for i, x in enumerate(a):
            for j, y in enumerate(b[:len(a)-i]):
                assert x+y <= tope-restar[i+j]
    ejecutar(programa, len(a), a[-1], tope, testigo=" ".join(map(str, a+b)))


if __name__ == "__main__":
    nombre, *entrada = sys.argv[1:]
    assert nombre in ("extensiones", "contraste_extensiones") and len(entrada) in (0, 3, 5)
    with TemporaryDirectory() as carpeta:
        programa = Path(carpeta)/nombre
        subprocess.run(["c++", "-std=c++20", "-O3", "-mcpu=native", "-Wall", "-Wextra",
                        "-Werror", "-pedantic", RAIZ/(nombre+".cpp"), "-o", programa],
                       check=True, timeout=60)
        if entrada:
            certificado(FILAS.splitlines()[int(entrada[0])-11])
            ejecutar(programa, *map(int, entrada))
        else:
            for testigo in TESTIGOS:
                control(programa, *testigo)
