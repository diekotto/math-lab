"""Certifica el máximo de puentes del corte 0 para cada desplazamiento XOR."""

from collections import defaultdict
from pathlib import Path

from mitades import comprobar, emparejar


def puentes_optimos(comunes, pares):
    # Desde los libres de paridad par, intercambiar cada impar alcanzado por su pareja.
    vecinos = defaultdict(set)
    for u, v in comunes:
        vecinos[u].add(v)
        vecinos[v].add(u)
    pareja = dict(pares)
    pareja.update((v, u) for u, v in pares)
    impares = {x for x in range(256) if x.bit_count() % 2}
    pendientes = set(range(256)) - impares - pareja.keys()
    puentes = impares | pendientes
    while pendientes:
        u = pendientes.pop()
        for v in vecinos[u] & puentes:
            puentes.remove(v)
            puentes.add(pareja[v])
            pendientes.add(pareja[v])
    return puentes


def generar(aristas):
    comprobar(aristas)
    baja = {(u >> 1, v >> 1) for u, v in aristas if u % 2 == v % 2 == 0}
    alta = {(u >> 1, v >> 1) for u, v in aristas if u % 2 == v % 2 == 1}
    for t, puentes, pares in desplazar(baja, alta):
        yield certificado(t, puentes, pares)


def desplazar(baja, alta):
    for t in range(256):
        desplazada = {tuple(sorted((u ^ t, v ^ t))) for u, v in alta}
        comunes = baja & desplazada
        pares = emparejar(comunes)
        yield t, puentes_optimos(comunes, pares), pares


def certificado(t, puentes, pares):
    mascara = sum(1 << x for x in puentes)
    return f"{t} {mascara:064x} " + " ".join(f"{u}-{v}" for u, v in sorted(pares))


if __name__ == "__main__":
    ruta = Path(__file__).parent / "bil812/edges_q9_1532.txt"
    aristas = [tuple(map(int, linea.split())) for linea in ruta.read_text().splitlines()]
    for fila in generar(aristas):
        print(fila)
