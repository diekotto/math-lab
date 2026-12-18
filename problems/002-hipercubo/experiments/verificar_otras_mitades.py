"""Reconstruye cada cara por orden de vértices y verifica los 2048 certificados."""

import sys
from collections import Counter
from hashlib import sha256
from itertools import islice

from verificar_desplazamientos import leer_original, verificar


def comprobar_bloques(lineas, original):
    baja = {(u, v) for u, v in original if u % 2 == v % 2 == 0}
    for i in range(1, 9):
        caras = []
        for valor in (0, 1):
            vertices = [x for x in range(512) if int(f"{x:09b}"[8-i]) == valor]
            imagen = {x: 2*k + 1 for k, x in enumerate(vertices)}
            caras.append({(imagen[u], imagen[v]) for u, v in original if u in imagen and v in imagen})
        (v,) = [k for k in (0, 1) if len(caras[k]) == 682]
        bloque = list(islice(lineas, 256))
        prefijo = f"{i} {v} "
        if any(not fila.startswith(prefijo) for fila in bloque):
            raise ValueError(f"Se esperaba la cara {i} {v}")
        maximos = verificar([fila[len(prefijo):] for fila in bloque], baja | caras[v])
        yield i, v, maximos, sha256("".join(bloque).encode()).hexdigest()
    if next(lineas, None) is not None:
        raise ValueError("Sobran certificados")


if __name__ == "__main__":
    print("bit", "valor", "máximo", "mejores máscaras", "puentes:frecuencia", "SHA-256", sep="\t")
    for i, v, maximos, huella in comprobar_bloques(sys.stdin, leer_original()):
        mejor = max(maximos)
        mascaras = ",".join(str(t) for t, n in enumerate(maximos) if n == mejor)
        recuento = " ".join(f"{n}:{k}" for n, k in sorted(Counter(maximos).items()))
        print(i, v, mejor, mascaras, recuento, huella, sep="\t")
