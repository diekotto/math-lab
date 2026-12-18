"""Enumera extensiones y grafos bipartitos de doce vértices, y certifica los puentes."""

import sys
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path

from corte_delta import delta
from desplazamientos import certificado, puentes_optimos
from mitades import emparejar
from otras_mitades import cara
from verificar_desplazamientos import leer_original


def formas(n):
    # Cada grupo es el vecindario en X de un vértice de Y.
    def completar(grupos, opciones):
        if len(grupos) == 12-n:
            if all(sum(x in g for g in grupos) >= 2 for x in range(n)):
                yield grupos
            return
        faltan = 12-n-len(grupos)
        for i in range(len(opciones)-faltan+1):
            g = opciones[i]
            resto = [h for h in opciones[i+1:] if len(g & h) < 2]
            yield from completar(grupos + [g], resto)

    opciones = [frozenset(g) for k in range(2, n+1) for g in combinations(range(n), k)]
    vistas = set()
    for grupos in completar([], opciones):
        if frozenset(grupos) in vistas:
            continue
        for perm in permutations(range(n)):
            vistas.add(frozenset(frozenset(perm[x] for x in g) for g in grupos))
        yield grupos


def colocar(grupos, vecinos):
    n = 12-len(grupos)
    adj = [set() for _ in range(12)]
    for y, grupo in enumerate(grupos, n):
        for x in grupo:
            adj[y].add(x)
            adj[x].add(y)

    # Colocar primero los vértices con más vecinos ya fijados.
    orden = []
    anteriores = []
    while len(orden) < 12:
        x = max(set(range(12)) - set(orden),
                key=lambda v: (len(adj[v].intersection(orden)), len(adj[v])))
        anteriores.append(adj[x].intersection(orden))
        orden.append(x)

    imagen = {}

    def visitar(k, margen):
        if k == 12:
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

    yield from visitar(0, sum(map(len, grupos))-12)


def extensiones():
    filas = Path(__file__).with_name("corte_once.txt").read_text().splitlines()
    for fila in filas:
        base = frozenset(map(int, fila.split()[0].split(",")))
        for v in set(range(256)) - base:
            yield base | {v}


if __name__ == "__main__":
    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    vecinos = [set() for _ in range(256)]
    for x, y in alta:
        vecinos[x].add(y)
        vecinos[y].add(x)
    if min(map(len, vecinos)) < 5:
        raise ValueError("Grado mínimo insuficiente")

    frecuencia = Counter(extensiones())
    if frecuencia.total() != 735 or len(frecuencia) != 734:
        raise ValueError("Se esperaban 734 extensiones distintas")
    casos = dict.fromkeys(frecuencia, "Extensión")
    for n in (5, 6):
        lista = list(formas(n))
        otros = {t for g in lista for t in colocar(g, vecinos)} - casos.keys()
        print((n, 12-n), "· formas y candidatos adicionales", len(lista), len(otros), file=sys.stderr)
        casos.update(dict.fromkeys(otros, "Adicional"))

    conteo = Counter()
    for t in sorted(casos, key=sorted):
        if len(t) != 12:
            raise ValueError(t)
        nueva = alta ^ delta(cubo, t)
        impares = sum(x.bit_count() % 2 for x in t)
        conteo[casos[t], min(impares, 12-impares), len(nueva)] += 1
        if len(nueva) > 682:
            raise ValueError(t)
        if len(nueva) == 682:
            comunes = baja & nueva
            pares = emparejar(comunes)
            puentes = puentes_optimos(comunes, pares)
            print(certificado(",".join(map(str, sorted(t))), puentes, pares))
    print("Origen, lado menor y aristas", dict(sorted(conteo.items())), file=sys.stderr)
