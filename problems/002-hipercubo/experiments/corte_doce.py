"""Enumera extensiones y grafos bipartitos de doce vértices, y certifica los puentes."""

import sys
from collections import Counter
from itertools import chain, combinations, permutations, product
from pathlib import Path

from corte_delta import delta
from desplazamientos import certificado, puentes_optimos
from mitades import emparejar
from otras_mitades import cara
from verificar_desplazamientos import leer_original


def formas(n, tamano=12):
    # Cada grupo es el vecindario en X de un vértice de Y.
    def completar(grupos, opciones):
        faltan = tamano-n-len(grupos)
        if not faltan:
            yield grupos
            return
        for i in range(len(opciones)-faltan+1):
            g = opciones[i]
            # Al llegar a las parejas, todas las restantes son compatibles entre sí.
            if len(g) == 2:
                for pares in combinations(opciones[i:], faltan):
                    yield grupos + pares
                return
            resto = [h for h in opciones[i+1:] if len(g & h) < 2]
            yield from completar(grupos + (g,), resto)

    opciones = [frozenset(g) for k in range(n, 1, -1) for g in combinations(range(n), k)]
    vistas = set()
    for grupos in completar((), opciones):
        grados = [0]*n
        for g in grupos:
            for x in g:
                grados[x] += 1
        # Ordenar X por grado deja solo las permutaciones dentro de cada bloque.
        if grados[-1] < 2 or grados != sorted(grados, reverse=True) or frozenset(grupos) in vistas:
            continue
        bloques = [[x for x in range(n) if grados[x] == d] for d in sorted(set(grados), reverse=True)]
        for orden in product(*(permutations(b) for b in bloques)):
            perm = list(chain.from_iterable(orden))
            vistas.add(frozenset(frozenset(perm[x] for x in g) for g in grupos))
        yield grupos


def colocar(grupos, vecinos, tamano=12):
    n = tamano-len(grupos)
    adj = [set() for _ in range(tamano)]
    for y, grupo in enumerate(grupos, n):
        for x in grupo:
            adj[y].add(x)
            adj[x].add(y)

    # Colocar primero los vértices con más vecinos ya fijados.
    orden = []
    anteriores = []
    while len(orden) < tamano:
        x = max(set(range(tamano)) - set(orden),
                key=lambda v: (len(adj[v].intersection(orden)), len(adj[v])))
        anteriores.append(adj[x].intersection(orden))
        orden.append(x)

    imagen = {}

    def visitar(k, margen):
        if k == tamano:
            yield frozenset(imagen.values())
            return
        x = orden[k]
        fijados = anteriores[k]
        opciones = set.intersection(*(vecinos[imagen[y]] for y in fijados)) if fijados else range(256)
        for v in opciones:
            exceso = len(vecinos[v])-5
            if exceso > margen or exceso+2 > len(adj[x]) or v in imagen.values():
                continue
            if any(u not in adj[x] and z in vecinos[v] for u, z in imagen.items()):
                continue
            # Contar cada arista ausente al colocar el segundo extremo.
            ausentes = [u for u, z in imagen.items() if u not in adj[x] and (v ^ z).bit_count() == 1]
            coste = exceso + len(ausentes)
            if coste > margen or coste+2 > len(adj[x]) or any(len(adj[u]) == 2 for u in ausentes):
                continue
            imagen[x] = v
            yield from visitar(k+1, margen-coste)
            del imagen[x]

    yield from visitar(0, sum(map(len, grupos))-tamano)


def extensiones(archivo="corte_once.txt"):
    filas = Path(__file__).with_name(archivo).read_text().splitlines()
    for fila in filas:
        base = frozenset(map(int, fila.split()[0].split(",")))
        for v in set(range(256)) - base:
            yield base | {v}


def generar(tamano, archivo, distintas, bases=3, filtro=None):
    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    vecinos = [set() for _ in range(256)]
    for x, y in alta:
        vecinos[x].add(y)
        vecinos[y].add(x)
    if min(map(len, vecinos)) < 5:
        raise ValueError("Grado mínimo insuficiente")

    frecuencia = Counter(extensiones(archivo))
    if frecuencia.total() != bases*(257-tamano) or len(frecuencia) != distintas:
        raise ValueError(f"Se esperaban {distintas} extensiones distintas")
    casos = dict.fromkeys(frecuencia, "Extensión")
    for n in range(5, tamano//2+1):
        lista = list(formas(n, tamano))
        posibles = list(filter(filtro, lista)) if filtro else lista
        otros = {t for g in posibles for t in colocar(g, vecinos, tamano)} - casos.keys()
        print((n, tamano-n), "· formas, probadas y adicionales",
              len(lista), len(posibles), len(otros), file=sys.stderr)
        casos.update(dict.fromkeys(otros, "Adicional"))

    conteo = Counter()
    for t in sorted(casos, key=sorted):
        if len(t) != tamano:
            raise ValueError(t)
        nueva = alta ^ delta(cubo, t)
        impares = sum(x.bit_count() % 2 for x in t)
        conteo[casos[t], min(impares, tamano-impares), len(nueva)] += 1
        if len(nueva) > 682:
            raise ValueError(t)
        if len(nueva) == 682:
            comunes = baja & nueva
            pares = emparejar(comunes)
            puentes = puentes_optimos(comunes, pares)
            print(certificado(",".join(map(str, sorted(t))), puentes, pares))
    print("Origen, lado menor y aristas", dict(sorted(conteo.items())), file=sys.stderr)


if __name__ == "__main__":
    generar(12, "corte_once.txt", 734)
