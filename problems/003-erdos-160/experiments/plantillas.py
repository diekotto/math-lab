import json
from itertools import combinations
from pathlib import Path
from sys import argv


datos = json.loads(Path(__file__).with_name('casos.json').read_text())


def interiores():
    yield 'Canli', datos['canli']
    lista = datos['publicada']
    for cuarto in '03':
        base = lista[:3] + cuarto + lista[4:-1]
        yield f'prefijo-{cuarto}', base
        for ultimo in '06':
            yield f'sufijo-{cuarto}{ultimo}', base[1:] + ultimo


def fijar(lista, cuantos):
    for grupo in combinations('0123456', cuantos):
        print(''.join(c if c in grupo else '.' for c in lista))


def ventanas(lista, largo):
    for a in range(len(lista) + 1 - largo):
        for b in range(80 - largo):
            print('.' * b + lista[a:a + largo] + '.' * (79 - b - largo))


def separar(lista, cambios):
    for grupo in combinations('0123456', 3):
        mascara = ''.join('A' if c in grupo else 'B' for c in lista)
        for mover in combinations(range(len(lista)), cambios):
            salida = list(mascara)
            for i in mover:
                salida[i] = 'B' if mascara[i] == 'A' else 'A'
            print(('7' if len(lista) == 78 else '') + ''.join(salida))


if __name__ == '__main__':
    if argv[1] in ('ventanas', 'separar'):
        funcion = ventanas if argv[1] == 'ventanas' else separar
        funcion(datos[argv[2]], int(argv[3]))
    elif argv[1] in ('casi', 'otra'):
        fijar(datos[argv[1]], int(argv[2]))
    elif argv[1] == 'control':
        print(''.join('.' if c in '037' else c for c in '7' + datos['publicada']))
    else:
        for _, lista in interiores():
            fijar('.' + lista + '.', int(argv[1]))
