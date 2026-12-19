"""Comprueba la exclusión de cinco direcciones de proofs/cinco.md."""

from argparse import ArgumentParser
from itertools import combinations
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

ESCALA = 100_000
BITS = (1, 2, 4, 8, 16)
ARISTAS = [(x, x+i) for x in range(32) for i in BITS if not x & i]
CUADRADOS = []
for p, (i, j) in enumerate(combinations(BITS, 2)):
    bases = [x for x in range(32) if not x & (i | j)]
    for k, x in enumerate(bases):
        vertices = (x, x+i, x+i+j, x+j)
        lados = list(zip(vertices, vertices[1:] + vertices[:1]))
        CUADRADOS.append((p, k, i | j, vertices, [tuple(sorted(e)) for e in lados]))

AUSENCIAS = [[tuple(i for i in range(4) if m >> i & 1)
              for m in range(1, 16) if m.bit_count() % 2 != par] for par in (0, 1)]
DIRECCIONES = [[i for i in BITS if i & m] for m in range(32)]


def cota(patron, precios):
    if len(patron) != 10 or len(precios) != 832:
        raise ValueError("Tamaño incorrecto de patrón o certificado")
    if any(not 0 <= t < 256 or t.bit_count() > 2 for t in patron):
        raise ValueError("Más de dos cuadrados por pareja o posición inválida")
    beta = precios[:32]
    mixto = [{} for _ in range(32)]
    lineal = [{} for _ in range(32)]
    esquina = [{} for _ in range(32)]
    for n, (x, y) in enumerate(ARISTAS):
        i = x ^ y
        mixto[x][i] = mixto[y][i] = precios[32+n]
        lineal[x][i] = precios[112+n]
        lineal[y][i] = -precios[112+n]

    suma = 0
    for n, (p, k, par, vertices, lados) in enumerate(CUADRADOS):
        c = precios[192+4*n:196+4*n]
        a = precios[512+4*n:516+4*n]
        for j, (x, y) in enumerate(lados):
            lineal[x][x ^ y] -= c[j]
            lineal[y][x ^ y] -= c[j]
            esquina[vertices[j]][par] = a[j]
        opciones = AUSENCIAS[(patron[p] >> k) & 1]
        suma += min(sum(2*c[j] - (a[j] if (j-1) % 4 in s else 0) for j in s)
                    for s in opciones)

    for v in range(32):
        b = beta[v]
        inicio = ESCALA + sum(mixto[v].values())
        minimo = None
        for r in DIRECCIONES:
            base = ESCALA * (len(r)-1)
            t = inicio
            for i in r:
                base += lineal[v][i]
                t -= 2*mixto[v][i]
                for j in r:
                    if i < j:
                        base += esquina[v][i | j]
            # Mínimo de b*(w²-1)+t*w para |w| = 0, 1 o 2.
            valor = base + min(-b, -abs(t), 3*b - 2*abs(t))
            if minimo is None or valor < minimo:
                minimo = valor
        suma += minimo
    return 16*suma


def verificar(patrones, certificados):
    total = 0
    minimo = None
    for linea, fila in zip(patrones, certificados, strict=True):
        patron = tuple(map(int, linea.split()))
        valor = cota(patron, list(map(int, fila.split())))
        if valor <= 6*ESCALA:
            raise ValueError(f"Certificado insuficiente para {patron} · {valor} <= {6*ESCALA}")
        if minimo is None or valor < minimo:
            minimo = valor
        total += 1
    if total != 4759:
        raise ValueError(f"Se recibieron {total} clases, se esperaban 4759")
    print(f"{total} certificados · mínimo {minimo}/{ESCALA} > 6")


def main():
    opciones = ArgumentParser(description=__doc__)
    modo = opciones.add_mutually_exclusive_group()
    modo.add_argument("--leer", type=Path, help="verificar los enteros guardados sin optimizar")
    modo.add_argument("--guardar", type=Path, help="conservar los enteros tras verificarlos")
    args = opciones.parse_args()
    origen = Path(__file__).resolve().parent
    with TemporaryDirectory(dir=origen) as directorio:
        tmp = Path(directorio)
        for nombre in (["patrones"] if args.leer else ["patrones", "coeficientes"]):
            subprocess.run(["c++", "-std=c++20", "-O3", origen / f"{nombre}_cinco.cpp",
                            "-o", tmp / nombre], check=True)
        with (tmp / "lista").open("w+") as lista:
            subprocess.run([tmp / "patrones"], stdout=lista, check=True)
            lista.seek(0)
            patrones = lista.readlines()
            lista.seek(0)
            if args.leer:
                with args.leer.open() as filas:
                    verificar(patrones, filas)
                return
            with (tmp / "enteros").open("w+") as filas:
                subprocess.run([tmp / "coeficientes"], stdin=lista, stdout=filas, check=True)
                filas.seek(0)
                verificar(patrones, filas)
                if args.guardar:
                    filas.seek(0)
                    args.guardar.write_text(filas.read())


if __name__ == "__main__":
    main()
