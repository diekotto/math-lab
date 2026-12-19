**Pregunta lateral.** ¿Contiene el catálogo publicado por Minamoto al menos un representante de cada órbita de subgrafos de $Q_7$ sin cuadrados completos y con 304 aristas? [El autor deja abierta la cobertura](https://github.com/minamominamoto/c4free-hypercube/blob/main/c4free_hypercube_v5.tex#L3312-L3319). Hay al menos cuatro órbitas ausentes.

# Cuatro ejemplos fuera del catálogo

**19 de diciembre de 2026 · Nivel 1 · En pausa.** Surgieron al buscar piezas intercambiables para la [ruta A](construir-1533.md). Los dos grafos de nueve dimensiones usados aquí siguen en 1532.

Tomamos la [construcción de 320 cuadrados pares](../proofs/testigo-320.md) con dos valores de la máscara del corte en $Q_4$, primero `0x5C3A` y luego `0xFCC0`. La máscara tiene 16 bits, uno por cada vértice de $Q_4$. En cada grafo fijamos el bit 4 a uno y el bit $j$ a cero, numerando desde cero. El [programa](../experiments/caras_304.py) comprueba ambos grafos de nueve dimensiones y cuenta los lados en los 672 cuadrados de cada cara.

| Máscara | $j$ | Aristas | Un lado | Dos lados | Tres lados | Aristas por dirección, ordenadas |
|---|---:|---:|---:|---:|---:|---|
| `0x5C3A` | 5 | 304 | 48 | 96 | 528 | 40, 44, 44, 44, 44, 44, 44 |
| `0x5C3A` | 7 | 304 | 48 | 96 | 528 | 40, 42, 42, 42, 46, 46, 46 |
| `0xFCC0` | 5 | 304 | 60 | 72 | 540 | 40, 44, 44, 44, 44, 44, 44 |
| `0xFCC0` | 7 | 304 | 60 | 72 | 540 | 40, 42, 42, 42, 46, 46, 46 |

Un automorfismo de $Q_7$ permuta los cuadrados y las direcciones. En efecto, dos aristas están en la misma dirección si se puede pasar de una a otra por una cadena de lados opuestos de cuadrados del cubo. Por tanto el número de cuadrados con un número par de lados y la lista ordenada de tamaños por dirección son invariantes. Las cuatro filas son distintas por estos dos datos.

En los 19 866 grafos del catálogo el recuento de cuadrados pares es el siguiente.

| Cuadrados pares | 0 | 6 | 12 | 18 | 24 | 114 | 120 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Grafos | 389 | 2541 | 5936 | 6295 | 2541 | 116 | 2048 |

No aparecen 72 ni 96. Esto basta para separar los cuatro ejemplos de todas las entradas, sin usar la asignación del censo. Si se toma el recuento de 180 órbitas de Minamoto, se deducen **al menos 184** en total. Quedan pendientes el número exacto y la novedad del resultado.

## Reproducción

Con Python 3.15.3 y las tres partes del [catálogo original](https://github.com/minamominamoto/c4free-hypercube) en una carpeta externa, desde el directorio del problema, ejecutar

~~~sh
python3 -B experiments/caras_304.py /ruta/al/catalogo/q7_edges_304.jsonl.part{1,2,3}
~~~

El programa valida las [tres huellas SHA-256](https://github.com/minamominamoto/c4free-hypercube/blob/main/ORIGINAL_DATA_SHA256SUMS.txt) y acumula por XOR las máscaras de cuadrados incidentes en cada arista. Cada bit encendido al terminar representa un cuadrado impar. En un segundo cálculo contamos directamente los lados por intersección con cada cuadrado. Coincidieron los dos histogramas y ninguna entrada contenía un cuadrado completo.
