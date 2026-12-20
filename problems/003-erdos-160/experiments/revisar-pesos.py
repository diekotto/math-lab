import re
from pathlib import Path
from sys import argv, stdin


def comprobar(datos):
    if not __debug__:
        raise RuntimeError('Ejecutar Python con las aserciones activas')
    filas = [(i, i+d, i+2*d, i+3*d)
             for d in range(1, 27) for i in range(79 - 3*d)]
    assert len(filas) == 1001
    totales = dict.fromkeys(filas, 0)
    suma = 0
    for peso, palabra in datos:
        w = palabra.zfill(79)
        peso = int(peso)
        assert peso > 0 and len(w) == 79 and set(w) <= set('0123456')
        suma += 2*peso
        for a, b, c, d in filas:
            if len({w[a], w[b], w[c], w[d]}) < 3:
                totales[a, b, c, d] += peso
                totales[78-d, 78-c, 78-b, 78-a] += peso
    maximo = max(totales.values())
    assert suma > 451*maximo
    print(suma, maximo, (suma-1)//maximo, 'filas de carga máxima',
          sum(n == maximo for n in totales.values()))
    return suma, maximo


if __name__ == '__main__':
    if argv[1:] == ['-']:
        comprobar(linea.split() for linea in stdin)
    else:
        fuente = Path(__file__).resolve().parents[1] / 'lean/Erdos160/Subfamilias.lean'
        ruta = Path(argv[1]) if len(argv) > 1 else fuente
        datos = re.findall(r'⟨(\d+), (\d+),', ruta.read_text())
        assert len(datos) == 384
        resultado = comprobar(datos)
        assert resultado == (112760, 250)
