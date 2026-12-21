"""Comprueba los certificados de los residuos ausentes. Solo enteros y biblioteca estándar."""

from itertools import combinations
from pathlib import Path


if not __debug__:
    raise RuntimeError("La verificación necesita las aserciones de Python. Ejecútala sin -O.")


def funcional(a, k, j):
    def lado(p, m):
        return 2 * sum(p[:m]) - sum(p[-1-i//2] for i in range(m))

    if j == 0:
        return 2 * (sum(a[:19]) - sum(a[19:28]))
    b = [a[-1] - x for x in reversed(a)]
    return j * lado(a, k) + k * lado(b, j)


def certificados():
    escala = 10**7
    pendientes = {(s-j, j) for s in (18, 19) for j in range(1, 10)} | {(18, 0)}
    for grupo in Path(__file__).with_suffix(".txt").read_text().strip().split("\n\n"):
        indices, *filas = grupo.splitlines()
        k, j = map(int, indices.split())
        pendientes.remove((k, j))
        objetivo = (587 - 2 * (757 if k + j == 19 else 775)) * k * j if j else -2985
        coef = [0] * 29
        total = 0
        for fila in filas:
            peso, codigo = fila.split()
            peso = int(peso)
            assert peso > 0 and len(codigo) == 29
            cantidad = 0
            for i, simbolo in enumerate(codigo):
                for r in range(i + 1, i + 1 + int(simbolo, 16)):
                    assert r < 29
                    cantidad += 1
                    coef[r] += peso
                    coef[i] -= peso
            total += peso * cantidad * (cantidad + 1) // 2

        cargas = []
        for i in range(28):
            escalon = [0] * (i+1) + [1] * (28-i)
            cargas.append(sum(coef[i+1:]) - escala * funcional(escalon, k, j))
        resto = total - 587 * max(0, *cargas) - escala * objetivo
        assert resto > 0
        yield k, j, len(filas), resto
    assert not pendientes


def control():
    casos = 0
    for m in range(3, 8):
        for interior in combinations(range(1, 19), m-2):
            a = (0,) + interior + (19,)
            if len({y-x for x, y in combinations(a, 2)}) != m*(m-1)//2:
                continue
            for x in a:
                b = set(a) - {x}
                dif = {v-u for u in b for v in b if v > u}
                for p in range(20, 40):
                    faltan = set(range(1, p)) - {d % p for d in dif} - {-d % p for d in dif}
                    r = {y for y in b if p - abs(y-x) in dif}
                    h = {(x-y) % p for y in b - r}
                    assert h <= faltan and len(h | {-d % p for d in h}) >= 2*len(h)-2
                    for izq in (True, False):
                        f = (lambda t: t) if izq else (lambda t: 19-t)
                        ys = sorted(f(y) for y in r if (y < x) == izq)
                        bs = sorted(map(f, b))
                        tops = [bs[-1-i//2] for i in range(len(ys))]
                        assert 2*sum(ys)+len(ys)*(p-f(x)) <= sum(tops)
                    casos += 1
    return casos


if __name__ == "__main__":
    linea = Path(__file__).with_name("reglas.txt").read_text().splitlines()[0]
    regla = list(map(int, linea.split(":")[1].split()))
    assert len(regla) == 28 and max(regla) - min(regla) == 585
    assert {(x-y) % 757 for x in regla for y in regla if x != y} == set(range(1, 757))
    datos = list(certificados())
    print(len(datos), sum(n for _, _, n, _ in datos), min(r for *_, r in datos))
    print(control())
