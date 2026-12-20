"""Comprobar el catálogo de seis colores y sus ampliaciones por ambos lados."""

import sys
from itertools import product
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

base = Path(__file__).parent
colores = '0123456'


def normal(w):
    nombres = {}
    return ''.join(nombres.setdefault(c, str(len(nombres))) for c in w)


def canon(w):
    return min(normal(w), normal(w[::-1]))


def valida(w):
    return all(len(set(w[i:i+4*d:d])) >= 3 for d in range(1, (len(w)-1)//3+1)
               for i in range(len(w)-3*d))


def ampliar(particiones, k):
    nuevas = set()
    for w in particiones:
        for v in (w, w[::-1]):
            for x in colores[:k]:
                if all(len({x, v[-d], v[-2*d], v[-3*d]}) >= 3 for d in range(1, len(v)//3+1)):
                    nuevas.add(canon(v+x))
    return nuevas


def centros(w=''):
    if len(w) == 11:
        if w <= normal(w[::-1]):
            yield w
        return
    for x in colores[:min(len(set(w))+1, 6)]:
        if all(len({x, w[-d], w[-2*d], w[-3*d]}) >= 3 for d in range(1, len(w)//3+1)):
            yield from centros(w+x)


def por_centros(exe):
    bloques = set(centros())
    assert len(bloques) == 41218
    todos = check_output([exe, '11', '6'], input='.'*11+'\n', text=True).splitlines()
    assert len(todos) == len(set(map(normal, todos)))
    assert set(map(normal, todos)) == bloques | {normal(w[::-1]) for w in bloques}
    lado = '.'*21
    datos = ''.join(lado+w+lado+'\n' for w in sorted(bloques))
    sol = check_output([exe, '53', '6'], input=datos, text=True).splitlines()
    assert all(w[21:32] in bloques for w in sol)
    assert len(sol) == len(set(map(normal, sol)))
    return sorted({normal(v) for w in sol for v in (w, w[::-1])})


def enumerar(carpeta, nombre, n, k):
    exe = Path(carpeta)/nombre
    opciones = ['-DENUMERAR', '-DGRADO'] if nombre == 'desigualdades' else [f'-DENUMERAR={n}']
    run(['c++', '-O3', '-std=c++20', '-Wall', '-Wextra', *opciones,
         base/(nombre+'.cpp'), '-o', exe], check=True)
    if nombre == 'desigualdades':
        if n == 53:
            return por_centros(exe)
        salida = check_output([exe, str(n), str(k)], input='.'*n+'\n', text=True)
    else:
        salida = check_output([exe, str(k)], text=True)
    return salida.splitlines()


def verificar(listas, n, k):
    assert all(len(w) == n and set(w) == set(colores[:k]) and valida(w) for w in listas)
    orientadas = {normal(w) for w in listas}
    assert len(orientadas) == len(listas)
    assert orientadas == {normal(w[::-1]) for w in listas}
    if n == 12:
        assert orientadas == {normal(w) for w in product('012', repeat=12) if valida(w)}
    grupos = {canon(w) for w in listas}
    assert not ampliar(grupos, k)
    return grupos


def capas(listas, k):
    resultado = []
    while listas:
        assert all(valida(w) for w in listas)
        resultado.append(listas)
        listas = ampliar(listas, k+1)
    return resultado


def por_extremos(semillas, k):
    """Fijar primero todo lo añadido por la izquierda, luego solo crecer a la derecha."""
    resultado = set()

    def recorre(w, izquierda):
        resultado.add(canon(w))
        for x in colores[:k+1]:
            for izq in ([False, True] if izquierda else [False]):
                v = x+w if izq else w+x
                if all(len({v[i], v[(2*i+j)//3], v[(i+2*j)//3], v[j]}) >= 3
                       for i, j in ((0, h) if izq else (len(w)-h, len(w))
                                    for h in range(3, len(v), 3))):
                    recorre(v, izq)

    for w in semillas:
        recorre(w, True)
    return resultado


def catalogo():
    fuente = (base.parent/'lean/Erdos160/Seis.lean').read_text()
    tabla = fuente.split('def datos : List Nat :=', 1)[1].split(']', 1)[0].split('[', 1)[1]
    palabras = [str(int(s)).zfill(53) for s in tabla.split(',')]
    assert len(palabras) == 198 and palabras == sorted(set(map(normal, palabras)))
    return palabras


def comprobar(listas, n, k):
    grupos = verificar(listas, n, k)
    sucesion = capas(grupos, k)
    assert set.union(*sucesion) == por_extremos(grupos, k)
    cantidades = list(map(len, sucesion))
    assert cantidades == {3: [1, 1, 1], 4: [3, 1, 1], 5: [5, 10, 7],
                           6: [99, 61, 49, 6, 2, 1]}[k]
    for j, capa in enumerate(sucesion):
        for w in capa:
            assert len(w) == n+j and sum(len(set(w[i:i+n])) <= k for i in range(j+1)) == 1
    print(k, 'colores en', n, 'posiciones', len(listas), 'particiones')
    print('Clases con un color adicional desde', n, cantidades, flush=True)
    if k == 6:
        assert sorted(map(normal, listas)) == catalogo()
        assert sucesion[-1] == {'0120034542132526645363115414223635664135311262462356241451'}
        centrales = {canon(w[21:32]) for w in grupos}
        assert len(centrales) == 8
        for centro in sorted(centrales):
            semillas = {w for w in grupos if canon(w[21:32]) == centro}
            print(centro, list(map(len, capas(semillas, k))))


if __name__ == '__main__':
    if not __debug__ or sys.argv[1:] not in ([], ['desigualdades'], ['auditar']):
        raise SystemExit('Ejecutar con aserciones. Opcionalmente elegir desigualdades o auditar')
    if len(sys.argv) == 1:
        comprobar(catalogo(), 53, 6)
    else:
        with TemporaryDirectory() as carpeta:
            for k, n in enumerate((12, 22, 35, 53), 3):
                comprobar(enumerar(carpeta, sys.argv[1], n, k), n, k)
