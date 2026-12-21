"""Grado mínimo de una obstrucción en cada posición mediante transversales."""

from pathlib import Path
import sys


def cubre(familia, presupuesto):
    vistos = {}

    def resolver(resto, quedan):
        if not resto:
            return True
        if quedan <= vistos.get(resto, 0):
            return False
        # Cada conjunto disjunto del acumulado necesita una fila distinta.
        usados = necesarios = 0
        for m in resto:
            if not usados & m:
                usados |= m
                necesarios += 1
                if necesarios > quedan:
                    return False
        opciones = resto[0]
        while opciones:
            fila = opciones & -opciones
            opciones -= fila
            if resolver(tuple(m for m in resto if not m & fila), quedan-1):
                return True
        vistos[resto] = quedan
        return False

    return resolver(tuple(familia), presupuesto)


def revisar(t, filas_elegidas, palabras):
    filas = [(100*d+a, range(a, a+4*d, d)) for d in range(1, 27) for a in range(1, 80-3*d)]
    externas = [f for _, f in filas if t not in f]
    internas = [(k, f) for k, f in filas if t in f]
    assert palabras and filas_elegidas and filas_elegidas <= {k for k, _ in internas}
    corte = sum(1 << i for i, (k, _) in enumerate(internas) if k in filas_elegidas)
    fallos = set()
    for w in palabras:
        assert len(w) == 79 and w[t-1] == '.' and w.count('.') == 1 and set(w) <= set('.0123456')
        assert all(len({w[j-1] for j in f}) >= 3 for f in externas)
        vecinos = [{w[j-1] for j in f if j != t} for _, f in internas]
        for c in '0123456':
            m = sum(1 << i for i, v in enumerate(vecinos) if len(v | {c}) < 3)
            assert m & corte
            fallos.add(m)

    minimos = []
    for m in sorted(fallos, key=lambda x: (x.bit_count(), x)):
        if all(m & v != v for v in minimos):
            minimos.append(m)
    k = len(filas_elegidas)
    assert not cubre(minimos, k-1)
    return len(internas), len(minimos), k


def comprobar(archivo):
    grupos = []
    for linea in archivo.read_text().splitlines():
        if ' ' in linea:
            t, codigos = linea.split()
            assert int(t) == len(grupos)+1
            grupos.append((int(t), set(map(int, codigos.split(','))), []))
        else:
            grupos[-1][2].append(linea)
    assert len(grupos) == 40
    for t, corte, palabras in grupos:
        r, m, k = revisar(t, corte, palabras)
        print(t, len(palabras), r, m, k, flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con aserciones habilitadas.')
    comprobar(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('grados.txt'))
