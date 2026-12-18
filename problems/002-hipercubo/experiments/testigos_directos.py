"""Dos certificados compactos de la búsqueda directa. No ejecuta la búsqueda."""

from collections import Counter

from contraste_rigidez import contraste
from controles_corte_dieciseis import ciclos_seis
from mitades import comprobar


def cubo(n):
    return [(x, x + (1 << i)) for x in range(1 << n) for i in range(n) if not x >> i & 1]


def dos_cortes_de_172():
    signos = int(
        "8cda71cf20f360708ec8f70634828f0002d39f0d9d2ff73943df232d8307ca9f"
        "e070872037280cbe088e17889d077d280698ff8ff8fdd353280c71c23f2c128c", 16)
    return {(x, y) for x, y in cubo(9)
            if ((x & ((x ^ y)-1)).bit_count() ^ (signos >> x) ^ (signos >> y)) & 1 == 0}


def giro(x):
    return (x & ~7) | ((x & 3) << 1) | ((x >> 2) & 1)


def tres_coordenadas():
    capas = (
        0xdd17ed2d7e23fa49db2dd164515fffa5db1ac3ffb2d94b5a,
        0xd7ecf2f6d1dcf5fec6fa7e9baee71fbdede73cfc6faff6ad,
        0x7edf36feeda3b9fecf933ece73bdfca7f6abe7df86f93f7a,
        0xbbe0fd950fde45abb46cdcb38fe7875c0f55f9ffdb87e08d,
    )
    enlaces = {
        (0, 1): 0x9fcffef7ffe97e7f,
        (3, 7): 0xe7e7dfbfdfaffa7f,
        (1, 3): 0x9669699669969669,
        (1, 5): 0x6996966996696996,
    }
    grafo = {(8*x+i, 8*y+i) for j, (x, y) in enumerate(cubo(6))
             for i in range(8) if capas[i.bit_count()] >> j & 1}
    for (i, j), mascara in enlaces.items():
        for _ in range(3):
            grafo.update((8*x+i, 8*x+j) for x in range(64) if mascara >> x & 1)
            i, j = giro(i), giro(j)
    return grafo


if __name__ == "__main__":
    grafo = dos_cortes_de_172()
    contraste(grafo)
    cortes = sorted(Counter(x ^ y for x, y in grafo).values())
    if cortes != [168]+[170]*6+[172]*2 or ciclos_seis(grafo) != 7726:
        raise ValueError("Falló el certificado de 1532")
    print("1532 aristas con dos cortes de 172 y 7726 ciclos de seis")
    simetrico = tres_coordenadas()
    if {(giro(x), giro(y)) for x, y in simetrico} != simetrico:
        raise ValueError("El giro no conserva el ejemplo")
    lados = comprobar(simetrico, 1524)
    if lados != {1: 546, 2: 540, 3: 3522}:
        raise ValueError(lados)
    print("1524 aristas con simetría de giro y 540 cuadrados pares")
