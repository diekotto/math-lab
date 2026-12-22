"""Reanuda los lotes de un diámetro sin superar 25 minutos por ejecución."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic

if not __debug__:
    raise RuntimeError("Ejecutar sin -O.")


def leer(linea, parametros):
    valores = tuple(map(int, linea.split()))
    largo, falta, h1, h2, lote, total, perfiles, ramas, cubiertas = valores[:9]
    assert (largo, falta, h1, h2, total) == parametros
    assert 0 <= lote < total and perfiles > 0
    assert cubiertas == len(range(lote, ramas, total))
    assert len(valores) == 16 and min(valores) >= 0
    return lote, valores


def guardar(archivo, cabecera, filas):
    texto = cabecera + "\n" + "".join(" ".join(map(str, filas[i])) + "\n" for i in sorted(filas))
    tmp = archivo.with_suffix(".tmp")
    tmp.write_text(texto)
    tmp.replace(archivo)


def resumen(filas):
    cuentas = {v[6:8] for v in filas.values()}
    assert len(cuentas) == 1
    perfiles, ramas = cuentas.pop()
    sumas = [sum(v[i] for v in filas.values()) for i in range(8, 16)]
    sumas[-1] %= 2**64
    print(len(filas), "lotes,", perfiles, "perfiles,", sumas[0], "de", ramas, "ramas,", *sumas[1:])
    if len(filas) == filas[min(filas)][5]:
        assert sumas[0] == ramas


def ejecutar(nombre, largo, h1, h2, total, procesos):
    inicio = monotonic()
    assert 1 <= procesos <= 10 and 1 <= total <= 65536
    raiz = Path(__file__).parent
    programa = raiz / (nombre + ".cpp")
    cabecera = "# " + programa.name + " " + sha256(programa.read_bytes()).hexdigest()
    parametros = largo, largo+1, h1, h2, total
    destino = raiz / "resultados" / f"{nombre}-{largo}-{h1}-{h2}-{total}.txt"
    destino.parent.mkdir(exist_ok=True)
    filas = {}
    if destino.exists():
        primera, *resto = destino.read_text().splitlines()
        assert primera == cabecera
        filas = dict(leer(v, parametros) for v in resto)
        assert len(filas) == len(resto)
    if len(filas) == total:
        resumen(filas)
        return
    with TemporaryDirectory() as directorio:
        binario = Path(directorio) / nombre
        subprocess.run(["c++", "-std=c++20", "-mcpu=native", "-O3", "-Wall", "-Wextra",
                        "-Werror", "-pedantic", programa, "-o", binario], check=True, timeout=60)

        def calcular(i):
            quedan = inicio + 1480 - monotonic()
            if quedan < 120:
                return None
            args = [largo, largo+1, h1, h2, i, total]
            try:
                resultado = subprocess.run([binario, *map(str, args)], check=True,
                                           stdout=subprocess.PIPE, text=True, timeout=quedan)
            except subprocess.TimeoutExpired:
                print("Lote pendiente por límite de tiempo", i, flush=True)
                return None
            lote, datos = leer(resultado.stdout, parametros)
            assert lote == i
            return lote, datos

        with ThreadPoolExecutor(procesos) as grupo:
            pendientes = [grupo.submit(calcular, i) for i in range(total) if i not in filas]
            try:
                for tarea in as_completed(pendientes):
                    resultado = tarea.result()
                    if resultado is not None:
                        lote, valores = resultado
                        filas[lote] = valores
                        guardar(destino, cabecera, filas)
                        if len(filas) % 16 == 0 or len(filas) <= procesos:
                            print(len(filas), "/", total, "en", round(monotonic()-inicio, 1), "s", flush=True)
            finally:
                for tarea in pendientes:
                    tarea.cancel()
    if filas:
        resumen(filas)
    if len(filas) != total:
        print("Recorrido parcial. Repetir el comando para continuar.")


if __name__ == "__main__":
    ejecutar(sys.argv[1], *map(int, sys.argv[2:]))
