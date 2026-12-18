"""Ruta A en el corte 0 de Bil812. Un bloque por tamaño y mínimo de T."""

import argparse
import fcntl
import json
import signal
import subprocess
import sys
import traceback
from collections import Counter
from contextlib import redirect_stdout
from datetime import datetime
from hashlib import sha256
from io import StringIO
from itertools import combinations
from math import comb
from os import fsync
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic

from corte_delta import delta
from desplazamientos import certificado, puentes_optimos
from mitades import comprobar, emparejar
from otras_mitades import cara
from verificar_corte_ocho import verificar
from verificar_desplazamientos import leer_original

RAIZ = Path(__file__).resolve().parent
SALIDA = RAIZ / "resultados_ruta_a"
BASES = (("ocho", 1), (None, 0), ("diez", 2), ("once", 3), ("doce", 3),
         ("trece", 6), ("catorce", 7), ("quince", 4), ("dieciseis", 4))
VERTICES = frozenset(range(256))


def repartos(k):
    return [f"{i}+{k-i}" for i in range(1, k//2+1) if k-i <= comb(i, 2)]


def posiciones(fila):
    return frozenset(map(int, fila.split()[0].split(",")))


def extensiones(bases):
    return {t | {v} for t in bases for v in VERTICES - t}


def separadas(k, historia):
    # Dos partes sin aristas del cubo entre ellas. Una parte puede ser ya disconexa.
    for i in range(8, k//2+1):
        for a in historia[i]:
            entorno = a | {x ^ (1 << bit) for x in a for bit in range(8)}
            for b in historia[k-i]:
                if entorno.isdisjoint(b):
                    yield a | b


def guardar(ruta, texto):
    temporal = ruta.with_suffix(ruta.suffix + ".tmp")
    with temporal.open("w") as f:
        f.write(texto)
        f.flush()
        fsync(f.fileno())
    temporal.replace(ruta)


def bloque(ruta, calcular):
    # Una salida parcial nunca sustituye al último bloque confirmado.
    def firma(datos):
        return sha256(f"Bil812-v1/{ruta.parent.name}/{ruta.name}/{datos}".encode()).hexdigest()

    if ruta.exists():
        sello, separador, datos = ruta.read_text().partition("\n")
        if not separador or sello != firma(datos):
            raise ValueError(f"Bloque dañado. Aparta solo {ruta} para repetirlo")
        return json.loads(datos)
    resultado = calcular()
    datos = json.dumps(resultado, sort_keys=True)
    guardar(ruta, firma(datos) + "\n" + datos)
    return resultado


def conexos(programa, k, minimo, segundos):
    with (RAIZ / "bil812/edges_q9_1532.txt").open() as entrada:
        salida = subprocess.check_output([programa, str(k), str(minimo)], stdin=entrada,
                                         stderr=subprocess.PIPE, text=True, timeout=segundos)
    filas = salida.splitlines()
    if not filas or filas[-1] != f"fin {k} {minimo} {len(filas)-1}":
        raise ValueError("Barrido incompleto o de otro bloque")
    vistos = set()
    for fila in filas[:-1]:
        valores = fila.split()
        t = frozenset(map(int, valores))
        if len(valores) != k or len(t) != k or min(t) != minimo or not t <= VERTICES or t in vistos:
            raise ValueError(f"Salida inválida del barrido: {fila}")
        vistos.add(t)
        yield t


def evaluar(k, grupos, cubo, baja, alta):
    filas = []
    conteo = Counter()
    for origen, conjuntos in grupos:
        for t in conjuntos:
            nueva = alta ^ delta(cubo, t)
            p = sum(v.bit_count() % 2 for v in t)
            i = min(p, k-p)
            conteo[f"{origen} {i}+{k-i} {len(nueva)}"] += 1
            if len(nueva) > 682:
                raise ValueError(f"Revisar mitad de {len(nueva)} aristas en {sorted(t)}")
            if len(nueva) == 682:
                comunes = baja & nueva
                pares = emparejar(comunes)
                fila = certificado(",".join(map(str, sorted(t))), puentes_optimos(comunes, pares), pares)
                with redirect_stdout(StringIO()):
                    verificar(fila, cubo, baja, alta, k)
                filas.append(fila)
    return {"filas": filas, "conteo": dict(conteo)}


def objetivo(fila, cubo, baja, alta, salida):
    mascara = int(fila.split()[1], 16)
    if mascara.bit_count() < 169:
        return False
    nueva = alta ^ delta(cubo, posiciones(fila))
    grafo = {(2*x, 2*y) for x, y in baja} | {(2*x+1, 2*y+1) for x, y in nueva}
    grafo.update((2*x, 2*x+1) for x in VERTICES if mascara >> x & 1)
    comprobar(grafo, 1364 + mascara.bit_count())
    guardar(salida / "objetivo.txt", "".join(f"{x} {y}\n" for x, y in sorted(grafo)))
    guardar(salida / "objetivo.cert", fila + "\n")
    registrar(f"Objetivo alcanzado con {len(grafo)} aristas en {salida}")
    return True


def registrar(mensaje):
    with (SALIDA / "progreso.log").open("a") as log:
        print(datetime.now().astimezone().isoformat(), mensaje, file=log)
    print(mensaje, flush=True)


def buscar(args, programa, limite):
    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    historia = {}
    for k, (nombre, cantidad) in enumerate(BASES, 8):
        filas = (RAIZ / f"corte_{nombre}.txt").read_text().splitlines() if nombre else []
        with redirect_stdout(StringIO()):
            historia[k] = {frozenset(verificar(f, cubo, baja, alta, k)) for f in filas}
        if len(historia[k]) != cantidad or len(filas) != cantidad:
            raise ValueError(f"Faltan certificados de {k} vértices")

    for k in range(17, args.hasta+1):
        carpeta = SALIDA / str(k)
        carpeta.mkdir(exist_ok=True)
        registrar(f"k={k} · {' / '.join(repartos(k))}")
        filas = []
        conteo = Counter()
        inicio = monotonic()
        # El mínimo no puede superar 256-k si aún deben caber k posiciones.
        for m in range(-1, 257-k):
            nombre = "previos" if m == -1 else f"{m:03}"
            ruta = carpeta / f"{nombre}.bloque"
            if limite is not None and monotonic() >= limite:
                registrar(f"Pausa por tiempo antes de {ruta}. Repite el comando para continuar.")
                return

            def calcular():
                if m == -1:
                    previos = extensiones(historia[k-1])
                    otros = set(separadas(k, historia)) - previos
                    grupos = [("extensiones", previos), ("uniones", otros)]
                else:
                    restante = None if limite is None else max(0, limite-monotonic())
                    grupos = [("conexos", conexos(programa, k, m, restante))]
                return evaluar(k, grupos, cubo, baja, alta)

            try:
                datos = bloque(ruta, calcular)
                conteo.update(datos["conteo"])
                for fila in datos["filas"]:
                    if objetivo(fila, cubo, baja, alta, SALIDA):
                        return
                    filas.append(fila)
            except subprocess.TimeoutExpired:
                registrar(f"Pausa por tiempo en {ruta}. Se repetirá solo el bloque incompleto.")
                return
            except Exception as error:
                raise RuntimeError(f"k={k}, bloque {nombre}: {error}") from error
            if m >= 0 and m % 20 == 0:
                registrar(f"k={k} · mínimo {m}/{256-k} · {len(filas)} certificados")

        historia[k] = {posiciones(f) for f in filas}
        if len(historia[k]) != len(filas):
            raise ValueError(f"Certificado repetido en k={k}")
        filas.sort(key=lambda f: sorted(posiciones(f)))
        mejor = max((int(f.split()[1], 16).bit_count() for f in filas), default=None)
        resumen = {"k": k, "conteo": dict(conteo), "certificados": len(filas), "puentes": mejor}
        guardar(carpeta / "certificados.txt", "".join(f + "\n" for f in filas))
        guardar(carpeta / "resumen.json", json.dumps(resumen, indent=2, sort_keys=True) + "\n")
        registrar(f"k={k} completo · {len(filas)} certificados · máximo {mejor} · "
                  f"{monotonic()-inicio:.1f} s en esta sesión")


def ejecutar(args):
    # La orden de planificación no escribe archivos ni compila.
    if args.plan:
        for k in range(17, args.hasta+1):
            print(f"k={k} · {257-k} mínimos · {' / '.join(repartos(k))}")
        bases = (RAIZ / "corte_dieciseis.txt").read_text().splitlines()
        print("Extensiones distintas de 17:", len(extensiones(map(posiciones, bases))))
        return

    SALIDA.mkdir(parents=True, exist_ok=True)
    with (SALIDA / ".lock").open("a") as fichero, TemporaryDirectory(dir=SALIDA, prefix="motor-") as tmp:
        try:
            fcntl.flock(fichero, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            raise RuntimeError("Ya hay un proceso de la ruta A en este directorio") from error
        programa = Path(tmp) / "barrido"
        fuente = RAIZ / "barrido_dieciseis.cpp"
        registrar(f"Inicio · hasta {args.hasta} · minutos {args.minutos or 'sin límite'}")
        with (SALIDA / "compilacion.log").open("a") as log:
            print(datetime.now().astimezone().isoformat(), file=log, flush=True)
            try:
                subprocess.run(["c++", "-std=c++17", "-O3", fuente, "-o", programa],
                               stdout=log, stderr=subprocess.STDOUT, check=True)
            except subprocess.CalledProcessError as error:
                raise RuntimeError("Falló la compilación. Consulta compilacion.log") from error
        limite = monotonic() + 60*args.minutos if args.minutos else None
        buscar(args, programa, limite)


def avisar(error):
    fecha = datetime.now().astimezone().isoformat(timespec="seconds")
    causa = error.__cause__ or error
    ruta = SALIDA / "errores.log"
    print(f"ERROR ruta A [{fecha}] {type(causa).__name__}: {error}", file=sys.stderr)
    try:
        with ruta.open("a") as archivo:
            print(fecha, traceback.format_exc(), sep="\n", file=archivo)
            if isinstance(causa, subprocess.CalledProcessError) and causa.stderr:
                print(causa.stderr, file=archivo)
        print(f"Detalle en {ruta}. Corrige la causa y repite el comando.", file=sys.stderr)
    except OSError as fallo:
        print(f"No se pudo guardar el diagnóstico en {ruta}: {fallo}", file=sys.stderr)


def pausar(signum, frame):
    raise KeyboardInterrupt


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--hasta", required=True, type=int, help="último tamaño, entre 17 y 128")
    cli.add_argument("--minutos", type=int, help="presupuesto por ejecución tras compilar")
    cli.add_argument("--plan", action="store_true", help="mostrar los repartos sin iniciar la búsqueda")
    args = cli.parse_args()
    if not 17 <= args.hasta <= 128 or (args.minutos is not None and args.minutos < 1):
        cli.error("Se requiere 17 <= --hasta <= 128 y --minutos positivo")
    signal.signal(signal.SIGTERM, pausar)
    try:
        ejecutar(args)
    except KeyboardInterrupt:
        print("Pausa solicitada. Repite el comando para continuar.", file=sys.stderr)
        sys.exit(130)
    except Exception as error:
        if args.plan:
            print(f"ERROR al preparar el plan: {error}", file=sys.stderr)
        else:
            avisar(error)
        sys.exit(1)
