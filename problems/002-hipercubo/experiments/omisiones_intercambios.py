"""Comprueba los certificados completos y desactiva cada control por turno en memoria."""

import sys
from pathlib import Path
from types import FunctionType

from controles_intercambios import controles
from contraste_intercambios import contrastar
from omisiones_desplazamientos import MENSAJES, sin_comprobacion
from verificar_desplazamientos import leer_original
from verificar_intercambios import comprobar_bloques

CONTRASTE = ["Falta certificado", "Se esperaba", "Emparejamiento inválido", "Recuento incorrecto", "Cuadrado transversal"]
BLOQUES = ["Intercambio incorrecto"]


if __name__ == "__main__":
    raiz = Path(__file__).parent
    original = leer_original()
    filas = sys.stdin.readlines()

    if len(filas) != 7168:
        raise SystemExit(f"Se esperaban 7168 certificados y llegaron {len(filas)}")
    maximos = [m for _, _, bloque, _ in comprobar_bloques(iter(filas), original) for m in bloque]
    if len(maximos) != len(filas) or maximos != list(contrastar(original, iter(filas))):
        raise SystemExit("Los máximos difieren o faltan certificados")
    controles(filas, original)
    print("7168 certificados válidos y 11 alteraciones rechazadas por la causa prevista")

    mutaciones = []
    for mensaje in CONTRASTE:
        mutada = sin_comprobacion(raiz / "contraste_intercambios.py", "contrastar", mensaje)
        mutaciones.append((f"contraste sin «{mensaje}»", comprobar_bloques, mutada))
    for mensaje in BLOQUES:
        mutada = sin_comprobacion(raiz / "verificar_intercambios.py", "comprobar_bloques", mensaje)
        mutaciones.append((f"bloques sin «{mensaje}»", mutada, contrastar))
    for mensaje in MENSAJES:
        verificar = sin_comprobacion(raiz / "verificar_desplazamientos.py", "verificar", mensaje)
        mutada = FunctionType(comprobar_bloques.__code__, {**comprobar_bloques.__globals__, "verificar": verificar})
        mutaciones.append((f"verificador sin «{mensaje}»", mutada, contrastar))

    for nombre, bloques, contraste in mutaciones:
        try:
            controles(filas, original, bloques, contraste)
        except AssertionError as error:
            print(f"{nombre} · {error}")
        else:
            raise SystemExit(f"Omisión sin detectar · {nombre}")

    extra = filas + [filas[0]]
    for nombre, prueba, pasos in (("bloques", comprobar_bloques(iter(extra), original), 28),
                                  ("contraste", contrastar(original, iter(extra)), 7168)):
        for _ in range(pasos):
            next(prueba)
        try:
            next(prueba, None)
        except ValueError as error:
            if str(error) != "Sobran certificados":
                raise
            print(f"Fila sobrante · {nombre}: {error}")
        else:
            raise SystemExit(f"{nombre} acepta una fila sobrante")
