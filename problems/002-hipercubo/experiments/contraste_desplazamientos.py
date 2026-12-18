"""Recalcula los 256 máximos con flujo máximo y vecinos comunes.

No importa el generador, el verificador ni mitades.py.
"""

from collections import Counter, deque
from pathlib import Path


def unos(x):
    return bin(x).count("1")


def emparejamiento_maximo(aristas):
    # Dinic con capacidades unitarias. Fuente 256, sumidero 257, arcos de paridad par a impar.
    red = [[] for _ in range(258)]

    def arco(a, b):
        red[a].append([b, 1, len(red[b])])
        red[b].append([a, 0, len(red[a]) - 1])

    for x in range(256):
        if unos(x) % 2:
            arco(x, 257)
        else:
            arco(256, x)
    for a, b in aristas:
        if unos(a) % 2:
            a, b = b, a
        if unos(a) % 2 or not unos(b) % 2:
            raise ValueError((a, b))
        arco(a, b)

    flujo = 0
    while True:
        nivel = [-1] * 258
        nivel[256] = 0
        cola = deque([256])
        while cola:
            a = cola.popleft()
            for b, capacidad, _ in red[a]:
                if capacidad and nivel[b] < 0:
                    nivel[b] = nivel[a] + 1
                    cola.append(b)
        if nivel[257] < 0:
            return flujo
        siguiente = [0] * 258

        def empujar(a):
            if a == 257:
                return True
            while siguiente[a] < len(red[a]):
                arista = red[a][siguiente[a]]
                b = arista[0]
                if arista[1] and nivel[b] == nivel[a] + 1 and empujar(b):
                    arista[1] -= 1
                    red[b][arista[2]][1] += 1
                    return True
                siguiente[a] += 1
            return False

        while empujar(256):
            flujo += 1


def sin_cuadrados(vecinos):
    # Un cuadrado son dos vértices a distancia dos con dos vecinos comunes.
    for u in range(512):
        for i in range(9):
            for j in range(i + 1, 9):
                w = u ^ (1 << i) ^ (1 << j)
                if u < w and unos(vecinos[u] & vecinos[w]) > 1:
                    return False
    return True


def contrastar(aristas, filas):
    if len(aristas) != 1532 or len(set(aristas)) != 1532:
        raise ValueError("Se esperaban 1532 aristas distintas")
    for u, v in aristas:
        if not (0 <= u < v < 512 and unos(u ^ v) == 1):
            raise ValueError((u, v))
    baja = {(u >> 1, v >> 1) for u, v in aristas if u % 2 == v % 2 == 0}
    alta = {(u >> 1, v >> 1) for u, v in aristas if u % 2 == v % 2 == 1}
    if len(baja) != 682 or len(alta) != 682:
        raise ValueError("Mitades incompletas")
    if len(filas) != 256:
        raise ValueError("Se necesitan exactamente 256 filas")

    resultados = []
    for t, fila in enumerate(filas):
        numero, mascara, *campos = fila.split()
        puentes = int(mascara, 16)
        if int(numero) != t:
            raise ValueError(f"Fila inválida en {t}")
        if not 0 <= puentes < 2**256:
            raise ValueError(f"Máscara inválida en {t}")
        desplazada = {tuple(sorted((a ^ t, b ^ t))) for a, b in alta}
        comunes = baja & desplazada
        pares = [tuple(map(int, campo.split("-"))) for campo in campos]
        if not comunes.issuperset(pares):
            raise ValueError(f"Par no común en {t}")
        if len({x for par in pares for x in par}) != 2 * len(pares):
            raise ValueError(f"Extremos repetidos en {t}")
        if len(pares) + unos(puentes) != 256:
            raise ValueError(f"Cota sin certificar en {t}")

        vecinos = [0] * 512
        en_q9 = [(2*a, 2*b) for a, b in baja]
        en_q9 += [(2*a + 1, 2*b + 1) for a, b in desplazada]
        en_q9 += [(2*x, 2*x + 1) for x in range(256) if puentes >> x & 1]
        for u, v in en_q9:
            vecinos[u] |= 1 << v
            vecinos[v] |= 1 << u
        if sum(map(unos, vecinos)) != 2 * (1364 + unos(puentes)) or not sin_cuadrados(vecinos):
            raise ValueError(f"Construcción inválida en {t}")
        m = emparejamiento_maximo(comunes)
        if len(pares) != m:
            raise ValueError(f"El certificado {t} no coincide con el flujo máximo {m}")
        resultados.append((256 - m, len(comunes)))
    return resultados


if __name__ == "__main__":
    raiz = Path(__file__).parent
    lineas = (raiz / "bil812/edges_q9_1532.txt").read_text().splitlines()
    aristas = [tuple(map(int, linea.split())) for linea in lineas]
    resultados = contrastar(aristas, (raiz / "desplazamientos.txt").read_text().splitlines())
    print("Máximo de puentes → número de desplazamientos",
          dict(sorted(Counter(p for p, _ in resultados).items())))
    print("Identidad", resultados[0][0], "puentes y", resultados[0][1], "aristas comunes")
    comunes = [c for _, c in resultados[1:]]
    print("Mejor sin la identidad", max(p for p, _ in resultados[1:]),
          "· aristas comunes entre", min(comunes), "y", max(comunes))
