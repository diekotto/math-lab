"""Verifica los certificados en Q9 sin ejecutar el algoritmo de emparejamiento."""

from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path


def verificar(filas, original):
    if len(filas) != 256:
        raise ValueError("Se necesitan exactamente 256 filas")
    cuadrados = []
    for i, j in combinations(range(9), 2):
        a, b = 1 << i, 1 << j
        for u in range(512):
            if not u & (a | b):
                cuadrados.append({(u, u+a), (u, u+b), (u+a, u+a+b), (u+b, u+a+b)})

    maximos = []
    for t, fila in enumerate(filas):
        numero, mascara, *pares = fila.split()
        bits = int(mascara, 16)
        if int(numero) != t:
            raise ValueError(f"Fila inválida en {t}")
        if not 0 <= bits < 2**256:
            raise ValueError(f"Máscara inválida en {t}")

        # En la lista original, el vecino de 2*x en la mitad alta es 2*(x XOR t)+1.
        opuesto = 2*t + 1
        usados = set()
        for par in pares:
            x, y = map(int, par.split("-"))
            u, v = 2*x, 2*y
            if (u, v) not in original or tuple(sorted((u ^ opuesto, v ^ opuesto))) not in original:
                raise ValueError(f"Par no común en {t}")
            usados.update((u, v))
        if len(usados) != 2*len(pares):
            raise ValueError(f"Extremos repetidos en {t}")
        if bits.bit_count() + len(pares) != 256:
            raise ValueError(f"Cota sin certificar en {t}")

        # Recolocar la mitad impar para comprobar los cuadrados en el cubo ordinario.
        grafo = {(u, v) for u, v in original if u % 2 == v % 2 == 0}
        grafo.update(tuple(sorted((u ^ (2*t), v ^ (2*t))))
                     for u, v in original if u % 2 == v % 2 == 1)
        grafo.update((2*x, 2*x+1) for x in range(256) if bits & (1 << x))
        if len(grafo) != 1364 + bits.bit_count() or any(c <= grafo for c in cuadrados):
            raise ValueError(f"Construcción inválida en {t}")
        maximos.append(bits.bit_count())
    return maximos


def leer_original():
    datos = (Path(__file__).parent / "bil812/edges_q9_1532.txt").read_bytes()
    if sha256(datos).hexdigest() != "88a2a3b414126043547fb30fda18729a44a238bc5b5a2ea9889a5b18351b6d1d":
        raise ValueError("La lista de Bil812 ha cambiado")
    return {tuple(map(int, linea.split())) for linea in datos.splitlines()}


if __name__ == "__main__":
    raiz = Path(__file__).parent
    original = leer_original()
    maximos = verificar((raiz / "desplazamientos.txt").read_text().splitlines(), original)
    print("Máximo de puentes → número de desplazamientos", dict(sorted(Counter(maximos).items())))
    print("Identidad", maximos[0])
    mejor = max(maximos[1:])
    print("Mejor sin la identidad", mejor, "con", [t for t in range(1, 256) if maximos[t] == mejor])
