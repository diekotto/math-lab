"""Calcular la carga por comienzo y paso, reflejando índices antes de sumar."""

from collections import Counter
from pathlib import Path
import sys


def errores(w):
    assert len(w) == 79 and set(w) <= set('0123456')
    return {(a+1, d) for d in range(1, 27) for a in range(79-3*d)
            if len(set(w[a:a+4*d:d])) < 3}


def revisar(archivo):
    carga = Counter()
    demanda = 0
    grupos = []
    for linea in archivo.read_text().splitlines():
        p, *palabras = linea.split()
        peso = int(p)
        assert peso > 0 and len(palabras) in (1, 3)
        fallos = list(map(errores, palabras))
        assert all(fallos)
        if len(palabras) == 3:
            assert not set.intersection(*fallos)
        demanda += 2 * peso * (1 if len(palabras) == 1 else 2)
        union = set.union(*fallos)
        for a, d in union:
            carga[a, d] += peso
            carga[80-a-3*d, d] += peso
        muestras = [f'⟨{peso}, {int(w)}, {claves(f)}⟩' for w, f in zip(palabras, fallos)]
        grupos.append(f'⟨{muestras[0]}, [{", ".join(muestras[1:])}], {claves(union)}⟩')
    b = max(carga.values())
    print(demanda, b, (demanda-1)//b)
    assert demanda > 470*b
    return '[' + ',\n   '.join(grupos) + ']'


def claves(fallos):
    return sorted(100*d+a for a, d in fallos)


if __name__ == '__main__':
    datos = revisar(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('ternas.txt'))
    if len(sys.argv) == 1:
        lean = Path(__file__).resolve().parents[1]/'lean/Erdos160/Ternas.lean'
        tabla = lean.read_text().split('def datos : List Grupo :=', 1)[1].split('theorem validos', 1)[0]
        assert tabla.strip() == datos
