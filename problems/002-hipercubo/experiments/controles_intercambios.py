"""Prueba las permutaciones, el rechazo de filas manipuladas y el mejor caso del ensayo."""

import sys
from itertools import combinations

from contraste_intercambios import contrastar
from intercambios import intercambiar
from mitades import comprobar
from verificar_intercambios import comprobar_bloques, mitad_permutada
from verificar_desplazamientos import leer_original


def par_solo_bajo(filas, original):
    # Fila del bloque 0 1, par sustituible y arista que solo está en la mitad baja, sin repetir extremos.
    interiores = mitad_permutada(original, 0, 1)
    for r, fila in enumerate(filas[:256]):
        t, pares = int(fila.split()[2]), fila.split()[4:]
        extremos = [set(map(int, par.split("-"))) for par in pares]
        libres = set(range(256)).difference(*extremos)
        for u, v in sorted(interiores):
            alto = tuple(sorted(((u + 1) ^ 2*t, (v + 1) ^ 2*t)))
            if u % 2 or v % 2 or alto in interiores:
                continue
            for q, par in enumerate(extremos):
                if {u // 2, v // 2} <= libres | par:
                    return r, q, f"{u // 2}-{v // 2}"
    raise ValueError("No hay arista de prueba")


def alteraciones(filas, original):
    i, j, t, mascara, *pares = filas[0].split()
    m = int(mascara, 16)
    x, y = map(int, pares[0].split("-"))
    libre = next(z for z in (x, y) if not m >> z & 1)
    quitado = next(z for z in range(256) if m >> z & 1 and z not in (x, y))
    # Negativa, con los mismos 256 bits bajos y el mismo recuento de unos en valor absoluto.
    k = next(k for k in range(256, 1024) if (2**k - m).bit_count() == m.bit_count())

    def primera(nueva):
        return [" ".join([i, j, t, f"{nueva:064x}", *pares]) + "\n", *filas[1:256]]

    orden = "Se esperaba 0 1 0"
    recuento = "Recuento incorrecto en 0 1 0"
    par = "Emparejamiento inválido en 0 1 0"
    for campo, valor, esperado, flujo in [
        (0, "1", "Intercambio incorrecto, se esperaba 0 1", orden),
        (2, "1", "Fila inválida en 0", orden),
        (3, "-1", "Máscara inválida en 0", recuento),
        (4, pares[1], "Extremos repetidos en 0", par),
        (4, "0-255", "Par no común en 0", par),
    ]:
        campos = filas[0].split()
        campos[campo] = valor
        yield f"campo {campo} con {valor}", [" ".join(campos), *filas[1:256]], esperado, flujo

    movida = (m | 1 << libre) ^ (1 << quitado)
    yield "puentes movidos", primera(movida), "Construcción inválida en 0", "Cuadrado transversal en 0 1 0"
    yield "máscara negativa con igual recuento", primera(m - 2**k), "Máscara inválida en 0", recuento
    otro = ["0 1" + fila[3:] for fila in filas[256:512]]
    yield "bloque 0 2 etiquetado como 0 1", otro, "Par no común en 0", par
    menos = [" ".join([i, j, t, mascara, *pares[1:]]), *filas[1:256]]
    yield "falta un par", menos, "Cota sin certificar en 0", recuento
    yield "falta una fila", filas[:255], "Se necesitan exactamente 256 filas", "Falta certificado en 0 1 255"
    r, q, arista = par_solo_bajo(filas, original)
    campos = filas[r].split()
    campos[4 + q] = arista
    bloque = [*filas[:r], " ".join(campos), *filas[r+1:256]]
    yield f"par {arista} solo abajo", bloque, f"Par no común en {r}", f"Emparejamiento inválido en 0 1 {r}"


def controles(filas, original, bloques=comprobar_bloques, contraste=contrastar):
    if len(filas) != 7168:
        raise ValueError(f"Se esperaban 7168 certificados y llegaron {len(filas)}")
    for nombre, bloque, esperado, flujo in alteraciones(filas, original):
        for prueba, pasos, motivo in ((bloques(iter(bloque), original), 1, esperado),
                                     (contraste(original, iter(bloque)), 256, flujo)):
            try:
                for _ in range(pasos):
                    next(prueba)
            except ValueError as error:
                if str(error) != motivo:
                    raise AssertionError(f"{nombre} · se esperaba {motivo}, llegó {error}") from error
            else:
                raise AssertionError(f"{nombre} · se aceptó la alteración")


if __name__ == "__main__":
    for i, j in combinations(range(8), 2):
        for x in range(256):
            y = intercambiar(x, i, j)
            for k in range(8):
                origen = j if k == i else i if k == j else k
                if (y >> k) & 1 != (x >> origen) & 1:
                    raise AssertionError((i, j, x))

    original = leer_original()
    filas = sys.stdin.readlines()
    controles(filas, original)
    (bits,) = [int(f.split()[3], 16) for f in filas if f.startswith("2 6 207 ")]
    interiores = mitad_permutada(original, 2, 6)
    mascara = 207 << 1
    grafo = [tuple(sorted((u ^ mascara, v ^ mascara))) if u % 2 else (u, v) for u, v in interiores]
    grafo.extend((2*x, 2*x+1) for x in range(256) if bits >> x & 1)
    comprobar(grafo, 1508)
    vecinos = [set() for _ in range(512)]
    for u, v in grafo:
        vecinos[u].add(v)
        vecinos[v].add(u)
    if any(len(a & b) > 1 for a, b in combinations(vecinos, 2)):
        raise AssertionError("Dos vecinos comunes")
    print("28 intercambios, 11 alteraciones y 130816 parejas del caso (2, 6, 207) comprobados")
