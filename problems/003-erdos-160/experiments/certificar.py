"""Convertir las cinco tablas de extensiones en una prueba para el núcleo de Lean."""

from collections import defaultdict
from pathlib import Path
import gzip
import sys

from prescripciones import admisible, escalones, margenes, patrones, plantillas


def adicional(w, x, y):
    # Primer paso de una terna nueva al añadir c por la derecha.
    opciones = []
    m = len(w)
    for c in '0123':
        if admisible(w, c):
            t = min((h for h in range(1, m//2+1) if w[-2*h] == w[-h] == c), default=80)
            opciones.append((t, c))
    t, c = max(opciones, default=(0, '0'))
    # Más allá de este tope las decisiones son idénticas para todos los márgenes.
    return (min(t, max(y, (m+x+3)//3)) if y else 0), c


def ubicaciones(m, x, y, h, g):
    for k, (tope, *_) in escalones.items():
        for d in range(1, (1 if m == 1 else (tope-1)//(m-1))+1):
            ancho = 1+(m-1)*d
            a, b = (x+1)*d-1, (y+1)*d-1
            libre = min(tope-ancho, a+b)
            for i in range(max(0, libre-b), min(a, libre//2)+1):
                j = libre-i
                izq = 1 <= i//d <= h and j//d < 3*h-m
                der = 1 <= j//d <= g and i//d < 3*g-m
                if libre+ancho < tope or not (izq or der):
                    yield k, d, i, j


def catalogo(archivos):
    datos = {}
    for (k, (n, *resto)), ruta in zip(escalones.items(), archivos, strict=True):
        with gzip.open(ruta, 'rt') as f:
            for (t, _), linea in zip(plantillas(n), f, strict=True):
                datos[k, t] = linea.rstrip('\n')
    assert len(datos) == 401901
    return datos


def testigo(datos, w, k, d, i, j):
    t = '.'*i + ('.'*(d-1)).join(w) + '.'*j
    if (k, t) in datos:
        return datos[k, t]
    # En el centro el archivo solo contiene una de las dos orientaciones.
    assert i == j
    z = {}
    rev = ''.join(z.setdefault(c, str(len(z))) for c in w[::-1])
    for c in '0123':
        z.setdefault(c, str(len(z)))
    v = datos[k, '.'*i + ('.'*(d-1)).join(rev) + '.'*j]
    return v[::-1].translate(str.maketrans({y: x for x, y in z.items()}))


def planos(palabras):
    bloques = [bytearray() for _ in range(3)]
    for w in palabras:
        a = b = c = 0
        for dig in reversed(w):
            z = ord(dig)-48
            a = a*2 + (z & 1)
            b = b*2 + ((z >> 1) & 1)
            c = c*2 + (z >> 2)
        for bloque, valor in zip(bloques, (a, b, c)):
            bloque += valor.to_bytes(10, 'little')
    valores = (int.from_bytes(b, 'little') for b in bloques)
    return '⟨'+','.join(f'bits% "{v:x}"' if v > 999 else str(v) for v in valores)+'⟩'


cabecera = """set_option Elab.async false
set_option maxHeartbeats 90000000
set_option maxRecDepth 8192
namespace Erdos160.Cierre
open Erdos160.Planos Erdos160.Prescripciones
"""
fin = 'end Erdos160.Cierre\n'
prueba = '(by decide +kernel)'


def grupo(f, m, num, perfil, elementos, datos):
    palabras, izq, der = zip(*elementos)
    clave = ','.join(map(str, perfil))
    contenido = ','.join(map(planos, (palabras, izq, der)))
    print(f'def g{num} : Grupo := ⟨⟨{clave}⟩,{len(palabras)},{contenido}⟩', file=f)
    sitios = list(ubicaciones(m, *perfil))
    partes = []
    for inicio in range(0, len(sitios), 13):
        nombre = f'v{num}_{inicio}'
        partes.append(nombre)
        lote = sitios[inicio:inicio+13]
        listas = [planos(testigo(datos, w, *t) for w in palabras) for t in lote]
        print(f'def {nombre} : Parte {m} g{num} := parte {m} g{num}\n  {lote}', file=f)
        print('  ['+',\n  '.join(listas)+f'] {prueba} {prueba}', file=f)
    print(f'theorem c{num} : Correcto {m} g{num} := reunir ['+
          ','.join(partes)+f'] {prueba} {prueba}', file=f)
    print(f'def b{num} : Certificado {m} := ⟨g{num},c{num},rfl,by decide +kernel⟩', file=f)
    return len(sitios)


def hojas(ruta, niveles, datos):
    indices, modulos = {}, []
    num = filas = casos = 0
    for a, b in [(1, 11), (12, 12), (13, 13), (14, 14), (15, 15), (16, 16), (17, len(niveles))]:
        modulos.append(f'Hoja{a}')
        with (ruta/f'Hoja{a}.lean').open('w') as f:
            print('import Literales\n'+cabecera, file=f)
            for m in range(a, b+1):
                grupos = defaultdict(list)
                for w in niveles[m]:
                    x, y = margenes(w)
                    h, c = adicional(w[::-1], y, x)
                    g, z = adicional(w, x, y)
                    grupos[x, y, h, g].append((w, c, z))
                for perfil, elementos in sorted(grupos.items()):
                    n = grupo(f, m, num, perfil, elementos, datos)
                    for i, (w, _, _) in enumerate(elementos):
                        indices[w] = f'(b{num},{i})'
                    filas += n
                    casos += n*len(elementos)
                    num += 1
            print(fin, file=f)
    print(len(indices), num, filas, casos, file=sys.stderr)
    assert (len(indices), num, filas, casos) == (37774, 896, 13786, 446930)
    return modulos, indices


def nodos(f, palabras, nombre):
    valores = ','.join(f'({int(w, 4)},{len(set(w))})' for w in palabras)
    print(f'def z{nombre} : List Erdos160.Escalas.Nodo := [{valores}]', file=f)


def etapa(f, palabras, indices, nombre, siguiente):
    nodos(f, palabras, nombre)
    referencias = ','.join(indices[w] for w in palabras)
    print(f'theorem e{nombre} : Etapa {len(palabras[0])} z{nombre} := avanzarLista\n'
          f'  [{referencias}]\n  {prueba} {prueba} {siguiente}', file=f)


def cobertura(ruta, niveles, indices, modulos):
    # Dividir por los 144 prefijos de siete marcas limita la memoria de Lean.
    ramas = defaultdict(lambda: defaultdict(list))
    for m in range(7, len(niveles)+1):
        for w in niveles[m]:
            ramas[w[:7]][m].append(w)
    assert len(ramas) == 144
    capas = [f'Capa{i}' for i in range(6)]
    for j, capa in enumerate(capas):
        with (ruta/f'{capa}.lean').open('w') as f:
            print(''.join(f'import {u}\n' for u in modulos)+cabecera, file=f)
            for i in range(j, len(ramas), len(capas)):
                rama = ramas[niveles[7][i]]
                sig = f'(vacia {max(rama)+1})'
                for m, palabras in reversed(rama.items()):
                    etapa(f, palabras, indices, f'{m}_{i}', sig)
                    sig = f'e{m}_{i}'
            print(fin, file=f)
    with (ruta/'Total.lean').open('w') as f:
        print(''.join(f'import {c}\n' for c in capas)+cabecera, file=f)
        nodos(f, niveles[7], '7')
        partes = ','.join(f'⟨z7_{i},e7_{i}⟩' for i in range(len(ramas)))
        print(f'theorem e7 : Etapa 7 z7 := juntar [{partes}] {prueba}', file=f)
        for m in range(6, 0, -1):
            etapa(f, niveles[m], indices, str(m), f'e{m+1}')
        print(conclusiones, file=f)
    return capas


conclusiones = """theorem origen : Inicio := e1

theorem cobertura : Completo := completo origen

theorem intervalos {n k : Nat} (hn : 0 < n) (hu : n ≤ 79) :
    Uniforme n k ↔ minimo n ≤ k := universal cobertura hn hu

theorem prolongar {p : Nat → Nat} {m d l r : Nat} (hm : 0 < m) (hd : 0 < d)
    (hn : largo m d l r ≤ 79) (hp : Erdos160.Escalas.Colores p m) :
    (Extiende p m d l r 8 ↔ Erdos160.Escalas.Interior p m ∧ Bordes p m (l/d) (r/d)) ∧
    ((∃ k, Extiende p m d l r k) ↔ Extiende p m d l r 8) :=
  Erdos160.Prescripciones.ocho cobertura hm hd hn hp

theorem maximo {p : Nat → Nat} {m d l r k : Nat} (hp : Erdos160.Escalas.Colores p m)
    (hm : 0 < m) (hd : 0 < d) (hn : largo m d l r = 79)
    (he : Extiende p m d l r k) : m ≤ 20 := veinte origen hp hm hd hn he

#print axioms intervalos
#print axioms prolongar
#print axioms maximo
#print axioms alcanza
end Erdos160.Cierre
"""


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 7:
        raise SystemExit('Uso con aserciones: certificar.py directorio tablas4.gz ... tablas8.gz')
    destino = Path(sys.argv[1])
    niveles = dict(enumerate(patrones(), 1))
    modulos, indices = hojas(destino, niveles, catalogo(sys.argv[2:]))
    capas = cobertura(destino, niveles, indices, modulos)
    print(*modulos, *capas, 'Total', sep='\n')
