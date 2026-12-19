# Qué permiten las extensiones y los puentes

**Resultado comprobado.** En [extensiones](../proofs/extensiones.md) se fijan objetos distintos en las dos proposiciones. Al clasificar los máximos impares se fija una sola cara. Al permitir paridad transversal arbitraria y probar unicidad se fijan **las dos** de un óptimo impar. No se clasifica la igualdad para parejas arbitrarias de caras, ni se impone paridad a toda cara extrema de 682.

## Objeciones

- **Un vecino del cubo puede estar desconectado en el grafo.** De hecho las dos excepciones adyacentes de grado cuatro no están unidas. La prueba usa el signo negativo en este caso.
- **En el paso desde 1531 puede cambiar la cara fijada.** Si cambia, se invierte un vértice de grado interno cuatro y la otra excepción no cambia. Basta que la nueva cara siga teniendo sus excepciones a distancia mayor que uno.
- **Al quitar puentes pueden aparecer muchas alternativas.** Se usa el conjunto completo de vecinos comunes positivos de cada puente nuevo. La cota de norma permite signos negativos dentro de los puentes retirados y los tiene en cuenta al usar el cero con peso doble.
- **Una posición de dos grados siete también puede usar parejas reservadas.** Sí. No se la trata como si tuviera peso tres. La cota obliga a que se cambien las ocho posiciones unitarias. Queda el control específico de los trece torneos.

## Controles desde la raíz de la partida 002

```sh
python3 -B paper/extensions.py
python3 -B paper/central.py
```

El [primer control](../paper/extensions.py) vuelve a construir los seis ejemplos desde cada una de sus diez caras de 682. En cada uno de los 54 cortes de dimensión nueve comprueba la unicidad por caminos alternantes. Tras emparejar todos los sitios sin puente, elimina una posición si algún vecino queda fuera de las parejas del conjunto restante. Un conjunto con tantos vecinos como posiciones nunca pierde un elemento en este proceso, porque su emparejamiento cubría a todos sus vecinos. El conjunto que sobrevive es a su vez ajustado. En los 54 cortes no sobrevive ninguno.

El [segundo control](../paper/central.py) usa ecuaciones lineales enteras sobre signos y no lee los ejemplos. Se contrastó además el caso central con variables binarias de arista, sin usar la reducción a signos de vértice. Para reproducir ese contraste basta numerar las 2304 aristas, prohibir en cada cuadrado las ocho asignaciones de suma par y exigir el grado prescrito en cada vértice. Para grado $d$ se prohíbe todo subconjunto de $d+1$ presentes o de $10-d$ ausentes. Se fijan las ocho direcciones elegidas en el origen y los dos torneos inversos desde las hojas. Con Python 3.13 y PySAT 1.9.dev27, Glucose 4.2 descartó los trece casos. El resultado publicado en el repositorio depende del control de enteros, que no requiere instalar el solver.

### Contraste opcional con los ficheros locales

El código siguiente necesita los certificados locales de 17 a 20, ignorados en Git. No son necesarios para la demostración. La muestra contiene 44 caras de 682. Hay 27 con una extensión óptima impar de 1532, siete con dos y una con tres. Las diez restantes tienen máximo impar 1530. En los cortes de las propias caras reaparece una vez el [empate de doce cuadrados pares](2026-12-18-dos-mitades-impares.md#por-qué-queda-trabajo-en-la-ruta-a), en 18, con máscara 4 y posiciones 227 y 163. Esto no certifica que el barrido original sea exhaustivo.

```sh
PYTHONPATH=paper:experiments python3 -B - <<'PY'
from collections import Counter
from pathlib import Path
from extensions import BITS, exchange, extensions
from otras_mitades import cara
from verificar_desplazamientos import leer_original

b = cara(leer_original(), 0, 1)
counts = Counter()
for k in range(17, 21):
    path = Path(f"experiments/resultados_ruta_a/{k}/certificados.txt")
    for row in path.read_text().splitlines():
        face = b.copy()
        for v in map(int, row.split()[0].split(",")):
            face ^= {tuple(sorted((v, v ^ i))) for i in BITS[:-1]}
        if len(face) != 682:
            continue
        graphs = list(extensions(face, set(range(256)), BITS[:-1], 256))
        counts[len(graphs[0]), len(graphs)] += 1
        for bit in BITS[:-1]:
            if swap := exchange(face, BITS[:-1], bit):
                print(k, bit, swap)
        for g in graphs:
            if len(g) == 1532 and any(exchange(g, BITS, bit) for bit in BITS):
                raise ValueError("Empate en dimensión nueve")
print(counts)
PY
```
