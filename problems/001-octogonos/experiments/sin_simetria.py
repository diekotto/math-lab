"""Exclusión de 164 sin usar el giro ni la traslación: todos los perfiles, sin normalizar."""
import revisar_cierre

N = 11
VACIAS = 78


def perfiles_sin_normalizar():
    # Recursión de once.perfiles sin fila mínima al principio ni tope de 39 horizontales.
    def completar(b, a, holgura):
        p, q = b[-2:]
        opciones = range(N - p + 1) if len(b) < N else [b[len(b) - N]]
        for r in opciones:
            for k in range(min((N - q) // 2, N - p - r) + 1):
                resto = holgura - (N - 2*k - q) - (N - p - k - r)
                if resto < 0:
                    continue
                if len(b) == N + 1:
                    if resto == 0:
                        yield (k,) + a, b[:-1]
                else:
                    yield from completar(b + (r,), a + (k,), resto)

    for x in range(N + 1):
        for y in range(N + 1):
            yield from completar((x, y), (), 2*N*N - 3*VACIAS)


if __name__ == "__main__":
    todos = set(perfiles_sin_normalizar())
    # revisar() toma los perfiles de esta variable de módulo.
    revisar_cierre.perfiles = lambda n, marcas: todos
    excluidos = revisar_cierre.revisar(N, 164, ((4,) * N, (3,) * N))
    print(f"{len(todos)} perfiles sin normalizar, {excluidos} excluidos")
    if excluidos != len(todos):
        raise ValueError("Quedan perfiles sin excluir")
