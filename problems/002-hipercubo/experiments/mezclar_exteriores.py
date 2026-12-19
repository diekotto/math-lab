"""Combina tres exteriores distantes y vuelve a elegir los 480 enlaces."""

from highspy import Highs, HighsModelStatus, kHighsInf
from scipy.sparse import csr_matrix

from capas_605 import ENLACES, FUERA
from contraste_cuadrados_impares import cuadrados
from cruzar_682 import aristas, pasos
from ensamblar_925 import representantes
from intercambios_681 import verificar_vecinos
from mitades import comprobar
from puentes_169 import inicio


def combinar(fijas, libres, meta=1533):
    posibles = fijas | libres
    lista = sorted(libres)
    indice = {e: i for i, e in enumerate(lista)}
    filas = [[indice[e] for e in q if e in libres] for q in cuadrados(9) if posibles.issuperset(q)]
    if not filas:
        return posibles if len(posibles) >= meta else None
    if not all(filas):
        raise ValueError("Cuadrado en las aristas fijas")
    n, m = len(lista), len(filas)
    pares = [(i, j) for i, f in enumerate(filas) for j in f]
    a = csr_matrix(([1] * len(pares), tuple(zip(*pares))), shape=(m, n))
    h = Highs()
    h.setOptionValue("output_flag", False)
    h.setOptionValue("threads", 1)
    h.setOptionValue("solver", "simplex")
    h.addCols(n, [1] * n, [0] * n, [1] * n, 0, [], [], [])
    h.addRows(m, [1] * m, [kHighsInf] * m, a.nnz, a.indptr, a.indices, a.data)
    elegidas = {}
    nodos = 0

    def rama():
        nonlocal nodos
        nodos += 1
        if nodos > 256:
            raise RuntimeError("Límite de nodos, búsqueda inconclusa")
        h.run()
        if h.getModelStatus() != HighsModelStatus.kOptimal:
            if any(all(elegidas.get(j) == 0 for j in f) for f in filas):
                return None
            raise RuntimeError("No se pudo proponer una ramificación")
        sol = h.getSolution()
        d = 10**6
        p = [max(0, round(d * v)) for v in sol.row_dual]
        coste = [d] * n
        frecuencia = [2] * n
        for f, w in zip(filas, p, strict=True):
            for j in f:
                coste[j] -= w
                frecuencia[j] += 1 + (w > 0)
        minimo = sum(p) + sum(v * elegidas.get(j, int(v < 0)) for j, v in enumerate(coste))
        if minimo > d * (len(posibles) - meta):
            return None
        x = sol.col_value
        opciones = [j for j in range(n) if j not in elegidas and 1e-6 < x[j] < 1 - 1e-6]
        if not opciones:
            grafo = fijas | {e for e, v in zip(lista, x, strict=True) if v < 0.5}
            if len(grafo) < meta or any(all(lista[j] in grafo for j in f) for f in filas):
                raise RuntimeError("Solución fraccionaria sin certificar")
            return grafo
        j = max(opciones, key=lambda r: frecuencia[r] * min(x[r], 1 - x[r]))
        for b in (1, 0) if x[j] > 0.5 else (0, 1):
            elegidas[j] = b
            h.changeColBounds(j, b, b)
            g = rama()
            if g is not None:
                return g
        del elegidas[j]
        h.changeColBounds(j, 0, 1)
        return None

    return rama()


if __name__ == "__main__":
    ciclo = [aristas(m) for m, _ in pasos(inicio())]
    regiones = [g & FUERA for g in ciclo]
    interior = ciclo[0] - FUERA - ENLACES
    if len(ciclo) != 240 or any(g - FUERA - ENLACES != interior for g in ciclo):
        raise ValueError("El ciclo no tiene el interior esperado")
    for i in representantes(ciclo):
        control = combinar(ciclo[i] - ENLACES, ENLACES, 1532)
        if control != ciclo[i]:
            raise ValueError(f"No se recuperan los 320 enlaces de la posición {i}")
        comprobar(control)
        verificar_vecinos(control)
        a = regiones[i]
        j = max(range(240), key=lambda r: len(a ^ regiones[r]))
        b = regiones[j]
        k = max(range(240), key=lambda r: len(a ^ regiones[r]) + len(b ^ regiones[r]))
        c = regiones[k]
        fijas = interior | (a & b & c)
        libres = ENLACES | ((a | b | c) - fijas)
        g = combinar(fijas, libres)
        if g is not None:
            comprobar(g, len(g))
            verificar_vecinos(g)
            for x, y in sorted(g):
                print(x, y)
            break
        print("Terna", i, j, k, "aristas libres", len(libres), "máximo 1532", flush=True)
