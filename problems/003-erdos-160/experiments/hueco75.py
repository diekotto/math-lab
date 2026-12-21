"""Extensiones desde los lugares 5 a 79, con el 4 libre y una fila incidente."""

from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from recortes import obtener
from saltos import catalogo
from seis import normal
from tramos import ampliar, canon, cierre, compilar, ejecutar, leer, valida


def izquierdas(palabras, exigir):
    casos = {'.'+v for w in palabras for v in (w, w[::-1])}
    for sitio in (3, 2, 1):
        siguientes = set()
        for w in casos:
            for c in '0123456':
                if exigir and sitio == 3 and c == w[1] == w[2]:
                    continue
                v = c+w
                filas = (v[:4*h:h] for h in range(1, len(w)//3+1))
                if all('.' in f or len(set(f)) >= 3 for f in filas):
                    siguientes.add(v)
        casos = siguientes
        print(sitio, len(casos), flush=True)
    return casos


def recuperar(carpeta, previas):
    entradas = []
    for modo in range(4):
        opciones = ['-DCOBERTURA=79', '-DFILA_CUATRO', '-DIMPULSO', '-DFOCO=5']
        if modo % 2:
            opciones.append('-DINTERVALO_GLOBAL=16')
        if modo >= 2:
            opciones.append('-DDESVIO=5')
        exe = compilar(carpeta, 'buscar', *opciones)
        salida = ejecutar(exe, '1142837', '12130', '20500', '0', '17', 'marca', '4', '2', '5')
        for linea in salida.splitlines():
            _, f, w = linea.split()
            assert int(f) > 0 and w[3] == '7' and w.count('7') == 1
            entradas.append(w[4:])
    assert len(entradas) == 48520
    rec = compilar(carpeta, 'recortes')
    una = obtener(rec, entradas, 79, 7, 47, 1)
    assert len(una) == 11 and una <= set(catalogo())
    nuevas = obtener(rec, entradas, 75, 7, 42, 0)
    assert len(nuevas) == 390 and len(nuevas-previas) == 200
    return nuevas-previas


def comprobar(origen):
    previas = set(leer('tramos75')+Path(__file__).with_name('recortes75.txt').read_text().split())
    nuevas = set(Path(__file__).with_suffix('.txt').read_text().split())
    assert len(previas) == 1209 and len(nuevas) == 426 and not previas & nuevas
    assert all(len(w) == 75 and valida(w) and canon(w) == w for w in nuevas)
    todas = previas | nuevas
    tramos = {canon(w[i:i+53]) for w in todas for i in range(23)}
    assert len(tramos) == 6619 and all(len(set(v)) == 7 for v in tramos)
    unica, = izquierdas(todas, False)
    referencia = Path(__file__).with_name('grados.txt').read_text().splitlines()
    assert normal(unica) == normal(referencia[referencia.index('4 103')+1])
    assert unica[2] == unica[4] == unica[5] and not izquierdas(todas, True)
    grupo = nuevas
    for n, cuenta in enumerate((31, 3, 0, 0), 76):
        grupo = ampliar(grupo, 7)
        assert len(grupo) == cuenta and all(len(w) == n and valida(w) for w in grupo)
        print(n, len(grupo), flush=True)
    with TemporaryDirectory() as carpeta:
        inicio = recuperar(carpeta, previas) if origen else nuevas
        exe = compilar(carpeta, 'desigualdades', '-DGRADO', '-DENUMERAR')
        assert cierre(exe, inicio, 53) == nuevas


if __name__ == '__main__':
    if not __debug__ or sys.argv[1:] not in ([], ['origen']):
        raise SystemExit('Uso con aserciones: hueco75.py [origen]')
    comprobar(len(sys.argv) == 2)
