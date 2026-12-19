"""Elige a la vez el exterior y los enlaces. Las podas usan solo enteros."""

from collections import Counter

from scipy.optimize import linprog
from scipy.sparse import csr_matrix

from capas_605 import CUBO, ENLACES, FUERA, ampliar
from contraste_cuadrados_impares import cuadrados
from cruzar_682 import aristas, pasos
from intercambios_681 import verificar_vecinos
from mitades import comprobar
from puentes_169 import inicio


def nivel(x):
    return ((x >> 4) ^ 1).bit_count()


CENTRO = {e for e in CUBO if {nivel(v) for v in e} == {0, 1}}
FRANJA = {e for e in CUBO if {nivel(v) for v in e} == {3, 4}}
CAPAS = {e for e in CUBO if max(map(nivel, e)) <= 1} - CENTRO


def reconstruir(g):
    if (len(CENTRO), len(FRANJA), len(CAPAS)) != (80, 320, 192):
        raise ValueError("Partición incorrecta")
    if not CENTRO <= g or len(g & CAPAS) != 128:
        raise ValueError("No se alcanza la cota de las seis capas")
    # Con los 80 enlaces, las seis capas horizontales suman a lo sumo 128.
    fijas = CENTRO | (g & FRANJA)
    libres = CUBO - CENTRO - FRANJA - CAPAS
    h = buscar(fijas, libres, 1533 - 128)
    if h is not None:
        raise ValueError(f"Queda por completar un candidato con {len(h)} aristas fuera de las seis capas")


def zona(ciclo, i):
    g = ciclo[i]
    b = g & FUERA
    grados = Counter(v for e in g for v in e)
    centros = {v for v in range(512) if grados[v] != 6}
    entorno = centros | {v for e in FUERA if centros.intersection(e) for v in e}
    cerca = {e for e in FUERA if entorno.intersection(e)}
    cambios = set().union(*(b ^ h for h in ampliar(b)))
    for k in (-3, -2, -1, 1, 2, 3):
        cambios |= b ^ (ciclo[(i + k) % len(ciclo)] & FUERA)
    return cerca | cambios


def pesos(filas, libres):
    indice = {e: i for i, e in enumerate(sorted(libres))}
    pares = [(i, indice[e]) for i, f in enumerate(filas) for e in sorted(f)]
    matriz = csr_matrix(([-1] * len(pares), tuple(zip(*pares))), shape=(len(filas), len(libres)))
    r = linprog([1] * len(libres), matriz, [-1] * len(filas), bounds=(0, 1), method="highs-ds")
    if not r.success:
        raise RuntimeError(r.message)
    # El optimizador solo propone pesos. Cualquier lista de enteros no negativos vale.
    escala = 10**6
    p = [max(0, round(-float(v) * escala)) for v in r.ineqlin.marginals]
    coste = dict.fromkeys(libres, escala)
    for f, w in zip(filas, p, strict=True):
        for e in f:
            coste[e] -= w
    return escala, p, coste


def buscar(fijas, libres, meta=1533):
    posibles = fijas | libres
    filas = [set(q) & libres for q in cuadrados(9) if posibles.issuperset(q)]
    if not all(filas):
        raise ValueError("Cuadrado en las aristas fijas")
    limite = len(posibles) - meta
    escala, p, coste = pesos(filas, libres)
    margen = limite * escala - sum(p) - sum(min(v, 0) for v in coste.values())
    if margen < 0:
        return None
    reglas = [(f, w > margen) for f, w in zip(filas, p)]
    nodos = 0

    def completar(quitar, guardar, pendientes):
        nonlocal nodos
        nodos += 1
        if nodos > 2000:
            raise RuntimeError("Límite de nodos, búsqueda inconclusa")
        while True:
            tam = len(quitar) + len(guardar)
            resto = []
            for f, exacta in pendientes:
                bajas = f & quitar
                if bajas:
                    if exacta:
                        if len(bajas) > 1:
                            return None
                        guardar.update(f - bajas)
                    continue
                disponibles = f - guardar
                if not disponibles:
                    return None
                if len(disponibles) == 1:
                    quitar.update(disponibles)
                else:
                    resto.append((disponibles, exacta))
            if len(quitar) > limite:
                return None
            if not resto:
                return posibles - quitar
            pendientes = resto
            if tam == len(quitar) + len(guardar):
                break
        cuenta = Counter(e for f, exacta in resto for e in f if exacta)
        e = max(cuenta, key=lambda a: (cuenta[a], a)) if cuenta else min(resto[0][0])
        return (completar(quitar.copy(), guardar | {e}, resto)
                or completar(quitar | {e}, guardar.copy(), resto))

    return completar({e for e, v in coste.items() if v < -margen},
                     {e for e, v in coste.items() if v > margen}, reglas)


def representantes(ciclo):
    simetrias = [
        ((0, 1, 2, 3, 5, 6, 8, 4, 7), 63, 24, 1),
        ((1, 0, 2, 3, 4, 7, 8, 5, 6), 4, 8, -1),
    ]
    for ejes, t, paso, signo in simetrias:
        p = [t ^ sum(((x >> i) & 1) << j for i, j in enumerate(ejes)) for x in range(512)]
        if any(nivel(x) != nivel(p[x]) for x in range(512)):
            raise ValueError("La simetría no conserva los niveles")
        for i, g in enumerate(ciclo):
            h = {tuple(sorted((p[x], p[y]))) for x, y in g}
            if h != ciclo[(paso + signo * i) % len(ciclo)]:
                raise ValueError("La simetría no conserva la sucesión")
    return sorted({min(i % 24, (8 - i) % 24) for i in range(len(ciclo))})


if __name__ == "__main__":
    ciclo = [aristas(m) for m, _ in pasos(inicio())]
    if len(ciclo) != 240:
        raise ValueError("Longitud de ciclo inesperada")
    nivel4 = ENLACES | {e for e in CUBO if any(nivel(x) == 4 for x in e)}
    for i in representantes(ciclo):
        g = ciclo[i]
        control = buscar(g - ENLACES, ENLACES, 1532)
        if control != g:
            raise ValueError(f"No se recuperan los 320 enlaces de la posición {i}")
        comprobar(control)
        verificar_vecinos(control)
        local = ENLACES | zona(ciclo, i)
        for libres in (local, nivel4):
            fijas = g - libres
            h = buscar(fijas, libres)
            if h is not None:
                if len(h) < 1533 or not fijas <= h <= fijas | libres:
                    raise ValueError("Candidato incompatible con el objetivo")
                comprobar(h, len(h))
                verificar_vecinos(h)
                for x, y in sorted(h):
                    print(x, y)
                raise SystemExit
        reconstruir(g)
        print("Posición", i, "zona local", len(local), "nivel 4 y enlaces", len(nivel4),
              "y reconstrucción por niveles, máximo 1532", flush=True)
