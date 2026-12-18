"""Contraste independiente de proofs/cuadrados-impares.md. No importa otros scripts."""

from collections import Counter
from itertools import combinations, combinations_with_replacement
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
TABLA_F = {1: 0, 2: 1, 3: 2, 4: 3, 5: 4, 6: 6, 7: 8, 8: 10, 9: 11}


def leer(ruta):
    return [tuple(map(int, fila.split())) for fila in ruta.read_text().splitlines()]


def cuadrados(n):
    for i, j in combinations(range(n), 2):
        a, b = 1 << i, 1 << j
        for u in range(1 << n):
            if not u & (a | b):
                yield (u, u+a), (u, u+b), (u+a, u+a+b), (u+b, u+a+b)


def lados(aristas, n):
    return Counter(sum(lado in aristas for lado in c) for c in cuadrados(n))


def testigo(nombre, lista):
    aristas = set(lista)
    m = len(aristas)
    assert m == len(lista) == 1532
    assert all(0 <= u < v < 512 and (u ^ v).bit_count() == 1 for u, v in aristas)
    conteo = lados(aristas, 9)
    assert set(conteo) == {1, 3} and conteo.total() == 4608, conteo

    # Matriz de signos por filas.
    h = {v: {} for v in range(512)}
    for v in range(512):
        for bit in range(9):
            w = v ^ (1 << bit)
            h[v][w] = 1 if (min(v, w), max(v, w)) in aristas else -1
    for v in range(512):
        fila = Counter()
        for w, s in h[v].items():
            for z, t in h[w].items():
                fila[z] += s*t
        assert {z: c for z, c in fila.items() if c} == {v: 9}

    y = [6 - sum(s == 1 for s in h[v].values()) for v in range(512)]
    assert all(sum(s*y[w] for w, s in h[v].items()) == -3*y[v] for v in range(512))
    assert sum(y) == 2*(1536-m) and sum(z*z for z in y) == 6*(1536-m)

    print(f"{nombre}: {m} aristas, lados por cuadrado {dict(sorted(conteo.items()))}, "
          f"H^2=9I, Hy=-3y, |y|^2={sum(z*z for z in y)}")
    print("  bit cara aristas suma_u a forma")
    for bit in range(9):
        for valor in (0, 1):
            cara = [v for v in range(512) if (v >> bit & 1) == valor]
            interiores = [(v, w) for v in cara for w in h[v] if v < w and (v ^ w) != 1 << bit]
            e = sum(h[v][w] == 1 for v, w in interiores)
            a = sum(y[v]**2 for v in cara)
            forma = 3*a + 2*sum(h[v][w]*y[v]*y[w] for v, w in interiores)
            # La identidad no depende del tamaño de la cara.
            assert forma == 1536-m
            print(f"  {bit} {valor} {e} {sum(y[v] for v in cara)} {a} {forma}")


def peso_maximo(px, py):
    """Máximo de la suma de productos en un grafo bipartito sin cuadrados."""
    mascaras = [(sum(px[i] for i in range(len(px)) if k >> i & 1), k) for k in range(1 << len(px))]
    mejor = 0

    def colocar(i, usadas, total, desde):
        nonlocal mejor
        if i == len(py):
            mejor = max(mejor, total)
            return
        # Vértices de igual peso en orden no decreciente de máscara.
        inicio = desde if i and py[i] == py[i-1] else 0
        for indice in range(inicio, len(mascaras)):
            suma, k = mascaras[indice]
            if all((k & otra).bit_count() <= 1 for otra in usadas):
                colocar(i+1, usadas + [k], total + py[i]*suma, indice)

    colocar(0, [], 0, 0)
    return mejor


def w_maximo(pesos):
    repartos = {(tuple(sorted(pesos[i] for i in x)),
                 tuple(sorted(pesos[i] for i in range(len(pesos)) if i not in x)))
                for p in range(len(pesos)//2 + 1) for x in combinations(range(len(pesos)), p)}
    return max(max(peso_maximo(x, y), peso_maximo(y, x)) for x, y in repartos)


def cotas():
    # Todo subgrafo del cubo sin cuadrados es bipartito y dos vértices comparten a lo sumo un vecino.
    print("Tabla F frente al máximo exacto bipartito sin cuadrados")
    for r, f in TABLA_F.items():
        exacto = w_maximo((1,)*r)
        assert exacto <= f
        print(f"  r={r} F={f} exacto={exacto}")

    print("Cota inferior de la forma, 3a-2W, por patrón de pesos")
    minimo = None
    for a in range(1, 10):
        for doses in range(a//4 + 1):
            for treses in range((a - 4*doses)//9 + 1):
                pesos = (3,)*treses + (2,)*doses + (1,)*(a - 4*doses - 9*treses)
                cota = 3*a - 2*w_maximo(pesos)
                print(f"  a={a} pesos={pesos} cota={cota}")
                if a >= 2:
                    minimo = cota if minimo is None else min(minimo, cota)
    assert minimo == 4
    print("  mínimo para 2 <= a <= 9:", minimo)


def certificados(original):
    aristas = set(original)
    baja = {(u >> 1, v >> 1) for u, v in aristas if not u & 1 and not v & 1}
    alta = {(u >> 1, v >> 1) for u, v in aristas if u & 1 and v & 1}
    puentes = {u >> 1 for u, v in aristas if u ^ v == 1}
    cubo = [(x, x ^ (1 << b)) for x in range(256) for b in range(8) if not x >> b & 1]
    assert len(baja) == len(alta) == 682 and len(puentes) == 168

    rutas = sorted(RAIZ.glob("corte_*.txt")) + sorted(RAIZ.glob("resultados_ruta_a/*/certificados.txt"))
    resumen = {}
    vistos = set()
    for ruta in rutas:
        for fila in ruta.read_text().splitlines():
            posiciones, mascara, *pares = fila.split()
            t = frozenset(map(int, posiciones.split(",")))
            assert t not in vistos
            vistos.add(t)
            elegidos = {x for x in range(256) if int(mascara, 16) >> x & 1}
            nueva = alta ^ {(x, z) for x, z in cubo if (x in t) != (z in t)}
            assert len(nueva) == 682 and set(lados(nueva, 8)) == {1, 3}

            # Color de cada posición. Cambia al cruzar una arista donde las mitades coinciden.
            color = {0: 0}
            pila = [0]
            while pila:
                x = pila.pop()
                for b in range(8):
                    z = x ^ (1 << b)
                    par = (min(x, z), max(x, z))
                    c = color[x] ^ 1 ^ (par in baja) ^ (par in nueva)
                    if z not in color:
                        color[z] = c
                        pila.append(z)
                    assert color[z] == c
            clases = [{x for x in range(256) if color[x] == c} for c in (0, 1)]
            assert elegidos in clases and len(elegidos) == max(map(len, clases))
            assert elegidos == puentes ^ t

            comunes = baja & nueva
            extremos = [int(x) for par in pares for x in par.split("-")]
            assert all(tuple(sorted(map(int, par.split("-")))) in comunes for par in pares)
            assert len(set(extremos)) == 2*len(pares) and len(pares) + len(elegidos) == 256

            total = ({(2*x, 2*z) for x, z in baja} | {(2*x+1, 2*z+1) for x, z in nueva}
                     | {(2*x, 2*x+1) for x in elegidos})
            assert set(lados(total, 9)) == {1, 3}
            grupo = "1-16" if len(t) <= 16 else str(len(t))
            cuenta, mejor = resumen.get(grupo, (0, 0))
            resumen[grupo] = cuenta + 1, max(mejor, len(elegidos))

    print(f"Certificados: {len(vistos)} filas de {len(rutas)} archivos. Puentes = color mayor = "
          "máximo certificado por pares, paridad impar en los 4608 cuadrados")
    for grupo, (cuenta, mejor) in resumen.items():
        print(f"  tamaño {grupo}: {cuenta} filas, mejor {mejor} puentes")


if __name__ == "__main__":
    bil812 = leer(RAIZ / "bil812/edges_q9_1532.txt")
    testigo("Bil812", bil812)
    testigo("Testigo de dieciséis", leer(RAIZ / "testigo_dieciseis.txt"))
    cotas()
    certificados(bil812)
