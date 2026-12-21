"""Una realización de los cruces de 26. La cota universal no usa esta búsqueda."""


def caminos(celdas, prefijo=()):
    # Las aristas del camino alternan coincidencias módulo 20 y 21.
    i = len(prefijo)
    if i == len(celdas):
        yield prefijo
        return
    for a in range(celdas[i] or 6, 61, 6):
        if all((a % m == x % m) == (j == i-1 and m == 20+j%2)
               for j, x in enumerate(prefijo) for m in (20, 21)):
            yield from caminos(celdas, prefijo+(a,))


def construir():
    # YXWUUVYX, YXW y XYV. El resto de etiquetas son individuales en P y Q.
    formas = ((2, 0, 3, 1, 1, 5, 2, 0), (2, 0, 3), (0, 2, 5))
    opciones = [tuple(caminos(cs)) for cs in formas]
    libres = [1, 2, 1, 2, 4, 2]
    nodos = 0

    def completar(i, p, q, lista):
        nonlocal nodos
        nodos += 1
        if nodos > 10000:
            raise RuntimeError("Límite de nodos alcanzado")
        if not p:
            return tuple(sorted(lista))
        if i < len(formas):
            ramas = (b for b in opciones[i] if all(x%20 in p and x%21 in q for x in b))
        else:
            candidatos = [x for x in range(1, 61) if x%20 in p and x%21 in q and libres[x%6]]
            # Cubrir primero el residuo con menos opciones.
            clases = ([x for x in candidatos if x%m == r]
                      for m, restos in ((20, p), (21, q)) for r in sorted(restos, reverse=True))
            ramas = ((x,) for x in min(clases, key=len))
        for b in ramas:
            if len(b) == 1:
                libres[b[0]%6] -= 1
            r = completar(i+1, p-{x%20 for x in b}, q-{x%21 for x in b}, lista+b)
            if r:
                return r
            if len(b) == 1:
                libres[b[0]%6] += 1

    resultado = completar(0, set(range(20)), set(range(21)), ())
    if not resultado:
        raise ValueError("No se pudo completar el patrón")
    return resultado, nodos


if __name__ == '__main__':
    print(*construir())
