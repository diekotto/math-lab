"""Comprueba el lema de intercambio de proofs/once.md siguiendo su texto al pie de la letra."""
import itertools
import random

from contraste import grafo_formula


def pareja(v):
    i, j, d = v
    return frozenset({v, (i, j, (d + 2) % 4)})


def otra_pareja(v):
    i, j, d = v
    return {(i, j, (d + 1) % 4), (i, j, (d + 3) % 4)}


def domina(grafo, marcas, salvo=None):
    return all(grafo[v] & marcas for v in grafo if v != salvo)


def dobles(marcas):
    return {pareja(v) for v in marcas if pareja(v) <= marcas}


def comprobar_lema(grafo, t, todas=True):
    """Prueba las elecciones de pareja doble, de v y de x. Devuelve el último T'."""
    resultado = None
    parejas = dobles(t)
    for doble in parejas if todas else [min(parejas, key=sorted)]:
        for v in doble:
            (u,) = grafo[v] - otra_pareja(v)
            t1 = t - {v}
            assert domina(grafo, t1, salvo=u), "queda descubierto un vértice distinto de u"
            if grafo[u] & t1:
                candidatos = [t1]
            else:
                assert not otra_pareja(u) & t1, "un vecino interior de u estaba marcado"
                candidatos = [t1 | {x} for x in otra_pareja(u)]
            for nuevo in candidatos:
                assert domina(grafo, nuevo), "T' no es dominante total"
                assert len(nuevo) <= len(t), "T' tiene más marcas"
                assert len(dobles(nuevo)) == len(dobles(t)) - 1, "d no baja exactamente en uno"
                resultado = nuevo
    return resultado


def sin_dobles(grafo, t):
    # Todas las elecciones en el primer paso y una sola en los siguientes.
    pasos = len(dobles(t))
    for paso in range(pasos):
        t = comprobar_lema(grafo, t, todas=paso == 0)
    assert not dobles(t) and domina(grafo, t)
    return t


def al_azar(grafo, generador, densidad):
    t = {v for v in grafo if generador.random() < densidad}
    for v in sorted(grafo):
        if not grafo[v] & t:
            t.add(generador.choice(sorted(grafo[v])))
    return frozenset(t)


if __name__ == "__main__":
    for n in (1, 2):
        grafo = grafo_formula(n)
        vertices = sorted(grafo)
        total = con_dobles = 0
        for k in range(len(vertices) + 1):
            for eleccion in itertools.combinations(vertices, k):
                t = frozenset(eleccion)
                if domina(grafo, t):
                    total += 1
                    if dobles(t):
                        con_dobles += 1
                        assert len(sin_dobles(grafo, t)) <= len(t)
        print(f"n={n}: {total} conjuntos dominantes totales, {con_dobles} con parejas dobles, lema comprobado en todos")

    generador = random.Random(20261217)
    for n in (3, 4, 5, 11):
        grafo = grafo_formula(n)
        maximo = 0
        for densidad in (0.3, 0.5, 0.7, 0.9):
            for _ in range(50):
                t = al_azar(grafo, generador, densidad)
                maximo = max(maximo, len(dobles(t)))
                assert len(sin_dobles(grafo, t)) <= len(t)
        print(f"n={n}: 200 conjuntos al azar con hasta {maximo} parejas dobles, lema comprobado en todos")
