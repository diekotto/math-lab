"""Compara cuatro caras de Q7 con los tres ficheros de Minamoto, en orden."""

import json
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

from contraste_cuadrados_impares import cuadrados, lados
from intercambios_681 import verificar_vecinos
from mitades import comprobar
from otras_mitades import cara
from testigo_320 import construir

HUELLAS = (
    "c6ab51d185047b2352406e88d498d9d606a1afadd6cdd1809791e3fc8d2b8c34",
    "bf67e1b6c8779688787f6c919eceeea593855e333ff8199a15e84bd39050f791",
    "b3b8fc36d71a17c2c47bfc60baf7f561d884fef73b362db31189669ff177afb6",
)


def ejemplos():
    g = construir()
    for mascara in (0x5C3A, 0xFCC0):
        m = mascara ^ 0x5C3A
        cambio = {(x, x ^ b) for x in range(512) for b in (1, 2, 4, 8)
                  if not x & b and ((x >> 4) ^ 1).bit_count() <= 1
                  and ((m >> (x % 16)) ^ (m >> ((x ^ b) % 16))) & 1}
        h = g ^ cambio
        comprobar(h)
        verificar_vecinos(h)
        for j in (5, 7):
            a = cara(cara(h, j, 0), 4, 1)
            c = lados(a, 7)
            if len(a) != 304 or set(c) != {1, 2, 3}:
                raise ValueError((mascara, j, len(a), c))
            yield c[2], tuple(sorted(Counter(u ^ v for u, v in a).values()))


def catalogo(rutas):
    incidencias = {}
    for k, cuadrado in enumerate(cuadrados(7)):
        for lado in cuadrado:
            incidencias[lado] = incidencias.get(lado, 0) | (1 << k)
    histograma = Counter()
    for ruta, huella in zip(rutas, HUELLAS, strict=True):
        datos = Path(ruta).read_bytes()
        if sha256(datos).hexdigest() != huella:
            raise ValueError(f"La huella de {ruta} difiere de la publicada")
        for fila in datos.splitlines():
            impares = 0
            for u, v in json.loads(fila)["edges"]:
                impares ^= incidencias[u, v]
            histograma[672 - impares.bit_count()] += 1
    return histograma


if __name__ == "__main__":
    firmas = set(ejemplos())
    histograma = catalogo(sys.argv[1:])
    if len(firmas) != 4 or histograma.total() != 19866 or any(histograma[p] for p, _ in firmas):
        raise ValueError((firmas, histograma))
    print(sorted(firmas))
    print(sorted(histograma.items()))
