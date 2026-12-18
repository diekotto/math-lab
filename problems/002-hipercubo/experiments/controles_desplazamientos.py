"""Controles de los desplazamientos: certificados alterados y puentes en el cubo de dimensión tres."""

from itertools import combinations
from pathlib import Path

from contraste_desplazamientos import contrastar
from desplazamientos import puentes_optimos
from mitades import emparejar
from verificar_desplazamientos import verificar


def alteraciones(filas):
    def campos(t):
        numero, mascara, *pares = filas[t].split()
        return numero, int(mascara, 16), pares

    def fila(numero, mascara, pares):
        return f"{numero} {mascara:064x} " + " ".join(pares)

    def cambiar(t, nueva):
        copia = list(filas)
        copia[t] = nueva
        return copia

    n, m, p = campos(0)
    x, y = map(int, p[0].split("-"))
    sin_puente = next(z for z in (x, y) if not m >> z & 1)
    con_puente = next(z for z in range(256) if m >> z & 1 and z not in (x, y))
    extra = m | (1 << sin_puente)
    yield "falta una fila", "Se necesitan exactamente 256 filas", filas[:-1]
    yield "máscara repetida", "Fila inválida en 5", cambiar(5, filas[4])
    # 35-99 existe solo en la mitad baja y no toca los demás pares.
    yield "par no común", "Par no común en 0", cambiar(0, fila(n, m, ["35-99"] + p[1:]))
    yield "par repetido", "Extremos repetidos en 0", cambiar(0, fila(n, m, [p[1]] + p[1:]))
    yield "falta un par", "Cota sin certificar en 0", cambiar(0, fila(n, m, p[1:]))
    yield "169 puentes", "Construcción inválida en 0", cambiar(0, fila(n, extra, p[1:]))
    yield "puentes movidos", "Construcción inválida en 0", cambiar(0, fila(n, extra ^ (1 << con_puente), p))
    yield "par inverso", "Par no común en 0", cambiar(0, fila(n, m, [f"{y}-{x}"] + p[1:]))
    yield "identidad en otra fila", "Par no común en 7", cambiar(7, fila(7, m, p))
    yield "bit 256", "Máscara inválida en 0", cambiar(0, fila(n, m | (1 << 256), p))
    # Conserva los 256 bits bajos y el recuento de 168 unos de la identidad.
    yield "máscara negativa", "Máscara inválida en 0", cambiar(0, fila(n, m - (1 << 335), p))


def puentes_en_q3():
    # Los 4096 subgrafos de Q3 dentro de Q8, con los demás vértices aislados.
    aristas = [(u, u | 1 << i) for u in range(8) for i in range(3) if not u >> i & 1]
    for k in range(13):
        for comunes in combinations(aristas, k):
            pares = emparejar(comunes)
            puentes = puentes_optimos(comunes, pares)
            if len(puentes) != 256 - len(pares) or any(u in puentes and v in puentes for u, v in comunes):
                raise ValueError(comunes)


if __name__ == "__main__":
    raiz = Path(__file__).parent
    lineas = (raiz / "bil812/edges_q9_1532.txt").read_text().splitlines()
    aristas = [tuple(map(int, linea.split())) for linea in lineas]
    original = set(aristas)
    filas = (raiz / "desplazamientos.txt").read_text().splitlines()
    if verificar(filas, original) != [p for p, _ in contrastar(aristas, filas)]:
        raise SystemExit("Los máximos difieren")

    for nombre, esperado, alteradas in alteraciones(filas):
        for funcion, args in ((verificar, (alteradas, original)), (contrastar, (aristas, alteradas))):
            try:
                funcion(*args)
            except ValueError as error:
                if str(error) != esperado:
                    raise AssertionError(f"{funcion.__name__} · {nombre} · se esperaba {esperado}") from error
            else:
                raise AssertionError(f"{funcion.__name__} acepta la alteración: {nombre}")
        print("Rechazado por ambos ·", nombre, "·", esperado)

    puentes_en_q3()
    print("Puentes óptimos e independientes en los 4096 subgrafos de Q3")
