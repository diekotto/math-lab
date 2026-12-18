"""Contrasta la cobertura en todas las caras Q4 y verifica cada certificado en Q9."""

from itertools import combinations
from pathlib import Path

from contraste_desplazamientos import emparejamiento_maximo
from verificar_desplazamientos import leer_original


def barrido(cubo, alta):
    # Cada bit representa una arista. Dos cambios sobre la misma arista se cancelan.
    inicial = 0
    cambios = [0] * 256
    for i, (x, y) in enumerate(sorted(cubo)):
        if (x, y) in alta:
            inicial |= 1 << i
        cambios[x] |= 1 << i
        cambios[y] |= 1 << i

    encontrados = set()
    for fijos in combinations(range(8), 4):
        caras = {}
        for x in range(256):
            clave = tuple(x >> i & 1 for i in fijos)
            caras.setdefault(clave, []).append(x)
        for cara in caras.values():
            for a, b, c, d, e, f, g, h in combinations(cara, 8):
                corte = (cambios[a] ^ cambios[b] ^ cambios[c] ^ cambios[d] ^
                         cambios[e] ^ cambios[f] ^ cambios[g] ^ cambios[h])
                if (inicial ^ corte).bit_count() == 682:
                    encontrados.add((a, b, c, d, e, f, g, h))
    return encontrados


def verificar(fila, cubo, baja, alta, cantidad=8):
    vertices, mascara, *campos = fila.split()
    t = tuple(map(int, vertices.split(",")))
    if len(t) != cantidad or t != tuple(sorted(set(t))) or not 0 <= t[0] < t[-1] < 256:
        raise ValueError("Cambio inválido")
    nueva = {(x, y) for x, y in cubo if ((x, y) in alta) ^ (x in t) ^ (y in t)}
    comunes = baja & nueva
    pares = [tuple(map(int, campo.split("-"))) for campo in campos]
    if not comunes.issuperset(pares) or len({x for p in pares for x in p}) != 2 * len(pares):
        raise ValueError("Emparejamiento inválido")
    bits = int(mascara, 16)
    if not 0 <= bits < 2**256 or bits.bit_count() + len(pares) != 256:
        raise ValueError("Cota sin certificar")
    if len(pares) != emparejamiento_maximo(comunes):
        raise ValueError("Discrepancia con el flujo")

    grafo = {(2*x, 2*y) for x, y in baja} | {(2*x+1, 2*y+1) for x, y in nueva}
    grafo.update((2*x, 2*x+1) for x in range(256) if bits >> x & 1)
    if len(nueva) != 682 or len(grafo) != 1364 + bits.bit_count():
        raise ValueError("Tamaño incorrecto")
    vecinos = [set() for _ in range(512)]
    for x, y in grafo:
        if not 0 <= x < y < 512 or (x ^ y).bit_count() != 1:
            raise ValueError((x, y))
        vecinos[x].add(y)
        vecinos[y].add(x)
    if any(len(a & b) > 1 for a, b in combinations(vecinos, 2)):
        raise ValueError("Cuadrado completo")
    print(t, "· pares, puentes y aristas", len(pares), bits.bit_count(), len(grafo))
    return t


if __name__ == "__main__":
    original = leer_original()
    baja, alta = ({(x//2, y//2) for x, y in original if x % 2 == y % 2 == v} for v in (0, 1))
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    filas = Path(__file__).with_name("corte_ocho.txt").read_text().splitlines()
    certificados = [verificar(fila, cubo, baja, alta) for fila in filas]
    if certificados != sorted(barrido(cubo, alta)):
        raise SystemExit("Los certificados no coinciden con el barrido de las caras Q4")
    print("Cambios distintos que conservan 682 aristas", len(certificados))
