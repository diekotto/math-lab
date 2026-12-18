"""Desactiva en memoria cada comprobación de los dos programas y exige que algún control lo note."""

from pathlib import Path

from controles_desplazamientos import alteraciones

MENSAJES = [
    "Se necesitan exactamente 256 filas",
    "Fila inválida en",
    "Máscara inválida en",
    "Par no común en",
    "Extremos repetidos en",
    "Cota sin certificar en",
    "Construcción inválida en",
]


def sin_comprobacion(ruta, funcion, mensaje):
    lineas = ruta.read_text().splitlines()
    (i,) = [k for k, linea in enumerate(lineas) if "raise ValueError" in linea and mensaje in linea]
    condicion = lineas[i - 1]
    if not condicion.lstrip().startswith("if "):
        raise ValueError(f"No encuentro la condición de «{mensaje}» en {ruta.name}")
    lineas[i - 1] = condicion[:len(condicion) - len(condicion.lstrip())] + "if False:"
    espacio = {"__name__": ruta.stem}
    exec(compile("\n".join(lineas), str(ruta), "exec"), espacio)
    return espacio[funcion]


def detecciones(llamar, filas):
    for nombre, esperado, alteradas in alteraciones(filas):
        try:
            llamar(alteradas)
        except ValueError as error:
            if str(error) != esperado:
                yield f"{nombre} → {error}"
        else:
            yield f"{nombre} → aceptada"


if __name__ == "__main__":
    raiz = Path(__file__).parent
    lineas = (raiz / "bil812/edges_q9_1532.txt").read_text().splitlines()
    aristas = [tuple(map(int, linea.split())) for linea in lineas]
    original = set(aristas)
    filas = (raiz / "desplazamientos.txt").read_text().splitlines()

    for archivo, funcion in (("verificar_desplazamientos.py", "verificar"),
                             ("contraste_desplazamientos.py", "contrastar")):
        for mensaje in MENSAJES:
            mutada = sin_comprobacion(raiz / archivo, funcion, mensaje)
            if funcion == "verificar":
                llamar = lambda alteradas: mutada(alteradas, original)
            else:
                llamar = lambda alteradas: mutada(aristas, alteradas)
            notadas = list(detecciones(llamar, filas))
            if not notadas:
                raise SystemExit(f"Ningún control nota que {funcion} omite «{mensaje}»")
            print(f"{funcion} sin «{mensaje}» · " + " · ".join(notadas))
