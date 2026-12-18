"""Lee los certificados de los 28 intercambios en orden y resume cada bloque verificado."""

import sys
from collections import Counter
from hashlib import sha256
from itertools import islice

from verificar_desplazamientos import leer_original, verificar


def mitad_permutada(original, i, j):
    # En nueve bits escritos de izquierda a derecha, el índice 8 es el bit del corte.
    def imagen(u):
        bits = list(f"{u:09b}")
        bits[7-i], bits[7-j] = bits[7-j], bits[7-i]
        return int("".join(bits), 2)

    grafo = {(u, v) for u, v in original if u % 2 == v % 2 == 0}
    grafo.update(tuple(sorted((imagen(u), imagen(v))))
                 for u, v in original if u % 2 == v % 2 == 1)
    return grafo


def comprobar_bloques(lineas, original):
    for i in range(7):
        for j in range(i+1, 8):
            bloque = list(islice(lineas, 256))
            prefijo = f"{i} {j} "
            if any(not fila.startswith(prefijo) for fila in bloque):
                raise ValueError(f"Intercambio incorrecto, se esperaba {i} {j}")
            filas = [fila[len(prefijo):] for fila in bloque]
            maximos = verificar(filas, mitad_permutada(original, i, j))
            huella = sha256("".join(bloque).encode()).hexdigest()
            yield i, j, maximos, huella
    if next(lineas, None) is not None:
        raise ValueError("Sobran certificados")


if __name__ == "__main__":
    original = leer_original()
    print("i", "j", "máximo", "mejores máscaras", "puentes:frecuencia", "SHA-256", sep="\t")
    for i, j, maximos, huella in comprobar_bloques(sys.stdin, original):
        mejor = max(maximos)
        mascaras = ",".join(str(t) for t, n in enumerate(maximos) if n == mejor)
        recuento = " ".join(f"{n}:{k}" for n, k in sorted(Counter(maximos).items()))
        print(i, j, mejor, mascaras, recuento, huella, sep="\t")
