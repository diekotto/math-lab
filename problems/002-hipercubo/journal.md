# Diario · Romper todos los cuadrados

## 18 de diciembre de 2026 · ¿Basta con cambiar los puentes?

Abrimos la [partida G](README.md). La [revisión de fuentes](literature.md) deja como objetivo pasar de 1532 a 1533 o certificar que es imposible. Primera prueba local limitada a la lista de Bil812 y sus nueve cortes, sin búsqueda de otras configuraciones.

Desde esta carpeta con Python 3.15.3, sin dependencias ni azar, ejecutamos

```bash
python3 experiments/mitades.py
python3 experiments/contraste.py
```

[El primer programa](experiments/mitades.py) verifica 1532 aristas válidas distintas. De los 4608 cuadrados, 784 tienen un lado y 3824 tienen tres. En cada corte, baja y alta corresponden al bit fijo en 0 y 1. Numeramos desde el bit menos significativo. Los pares son aristas comunes disjuntas en extremos.

| Bit | Baja | Alta | Comunes | Pares | Puentes presentes y máximos |
|---:|---:|---:|---:|---:|---:|
| 0 | 682 | 682 | 430 | 88 | 168 |
| 1 | 680 | 682 | 450 | 86 | 170 |
| 2 | 682 | 680 | 414 | 86 | 170 |
| 3 | 682 | 680 | 432 | 86 | 170 |
| 4 | 682 | 676 | 410 | 82 | 174 |
| 5 | 680 | 682 | 418 | 86 | 170 |
| 6 | 680 | 682 | 424 | 86 | 170 |
| 7 | 682 | 680 | 416 | 86 | 170 |
| 8 | 682 | 680 | 430 | 86 | 170 |

En cada fila, pares y puentes suman 256. Por el [argumento de los pares disjuntos](proofs/mitades.md), los puentes ya son óptimos para esas mitades en su posición actual. Esta conclusión no depende de la cota de Zhou. El primer programa tardó unos 0,02 s en local.

[El contraste](experiments/contraste.py) calcula por fuerza bruta la cubierta mínima de cada uno de los 4096 subgrafos de $Q_3$ y la compara con el emparejamiento. En $Q_9$ revisa las 130816 parejas de vértices. Ninguna tiene dos vecinos comunes, que formarían un cuadrado. Recuenta los cortes por adyacencia. El verificador rechaza una lista incompleta, una repetición, una arista que cambia dos bits y una sustitución que crea seis cuadrados.

**Límite.** Solo hemos analizado una construcción. No hay mejora, exclusión global ni verificación en Lean. Para conseguir 169 puentes en el corte 0 hay que romper al menos uno de los 88 pares sin que aparezca otro emparejamiento igual de grande. [Próxima comprobación](roadmap.md#2-recolocar-una-mitad).

## 18 de diciembre de 2026 · ¿Puede el núcleo de Lean comprobar las 1532 sin `native_decide`?

[Palomar](https://palomar-registry.org/how-to-submit) solo admite `propext`, `Classical.choice` y `Quot.sound`. Rechaza `Lean.ofReduceBool`, el axioma que introduce `native_decide`. Leídas hoy sus páginas «About» y «How to submit», sin los documentos de política enlazados en GitHub. Antes de buscar una arista más conviene saber si un testigo se puede comprobar solo con el núcleo.

Lean no estaba instalado. Se instaló `elan` 4.5.0 con Homebrew y Lean 4.37.1 como versión estable. El [proyecto](lean/) fija esa versión y no depende de Mathlib.

```bash
../001-octogonos/.venv/bin/python experiments/generar_lean.py    # reescribe lean/Hipercubo/Aristas.lean
cd lean && lake clean && lake build                              # 2 s
```

[El generador](experiments/generar_lean.py) verifica la lista de Bil812 con `comprobar` y escribe las 1532 aristas ordenadas y nueve máscaras, una por dirección. [Comprobacion.lean](lean/Hipercubo/Comprobacion.lean) prueba cinco igualdades booleanas con `decide +kernel`.

| Teorema | Qué comprueba |
|---|---|
| `longitud` | La lista tiene 1532 pares |
| `formada` | Cada par es (menor, mayor), por debajo de 512 y difiere en un bit |
| `ordenada` | El orden es estrictamente creciente, luego no hay repeticiones |
| `coherentes` | Las nueve máscaras calculadas en Lean a partir de la lista coinciden con las generadas |
| `libre` | Ninguno de los 36 × 128 cuadrados tiene sus cuatro lados en las máscaras |

**Resultado.** El núcleo acepta los cinco en 1,2 s. `#print axioms` muestra `propext` y `Classical.choice` como máximo. No aparecen `Lean.ofReduceBool` ni `sorryAx`. El teorema `control` comprueba que al añadir la arista entre 0 y 8 la misma función devuelve falso.

**Primer intento descartado.** Buscar cada lado con `List.contains` en la lista de 1532 pares no terminó en ocho minutos y se interrumpió. Las máscaras evitan unos 28 millones de comparaciones.

**Qué no está probado.** Son comprobaciones booleanas sobre nuestras definiciones. Falta un enunciado en términos de grafos y la prueba de que `sinCuadrados` equivale a no contener ciclos de longitud cuatro. Tampoco hemos adaptado el proyecto al formato de Palomar ni probado sus núcleos independientes. No hemos compilado la prueba de Bil812.

**Revisión interna.** La [prueba con los bits 0 y 3 intercambiados](review/2026-12-18-lean.md) dejó al descubierto que el control depende del testigo. El generador también fija la procedencia y el tamaño. Conviene corregir ambos antes de reutilizarlos y dejar el enunciado general en términos de grafos para cuando tengamos un candidato de 1533.

## 18 de diciembre de 2026 · Cambiar de testigo

Reproducimos el fallo de `control` en la versión revisada en `55454d7`. Ahora [el control](lean/Hipercubo/Comprobacion.lean) comprueba un cuadrado fijo que llega al vértice 511. El nuevo teorema `listaLibre` deduce de `coherentes` y `libre` que el comprobador acepta las máscaras reconstruidas directamente de la lista.

Para repetir la prueba desde esta carpeta en una copia temporal, preparar `permutado.txt` con el [intercambio de bits de la revisión](review/2026-12-18-lean.md). Cada ejecución del generador sustituye `lean/Hipercubo/Aristas.lean`. Sin argumentos recupera el original de Bil812 byte a byte.

```bash
set -euo pipefail
python3 experiments/generar_lean.py permutado.txt 1532
(cd lean && lake build)
python3 experiments/generar_lean.py
(cd lean && lake build)
```

En Lean 4.37.1 los dos testigos pasan los siete teoremas. `longitud` no usa axiomas y los demás solo usan `propext` y `Classical.choice`. El generador rechazó la lista con tamaño esperado 1533, una lista incompleta, una arista repetida en sentido inverso, una diagonal y un cuadrado completo. Conservó el archivo anterior en todos esos casos.

Al quitar una arista y pedir 1531 al generador, falló únicamente `longitud` en Lean. En la copia temporal pasó al ajustar explícitamente ese teorema a 1531. El proyecto conserva el objetivo de comprobación de 1532. Siguen pendientes el vínculo formal con la definición de ciclo y la [búsqueda de 169 puentes](roadmap.md#2-recolocar-una-mitad).

## 18 de diciembre de 2026 · Pausa de la partida

Sigue abierta [la pregunta de las 1533 aristas](README.md#qué-sabemos-y-cómo-se-gana). Hemos reproducido las 1532 de Bil812 y verificado en Lean las comprobaciones sobre esa lista. En los nueve cortes de ese ejemplo, manteniendo fijas las mitades, [los puentes ya son óptimos](proofs/mitades.md). Esto solo descarta cambiar los puentes en esos cortes.

Al retomar, [probar los 256 desplazamientos por XOR de la mitad alta del corte 0](roadmap.md#2-recolocar-una-mitad). Las dos mitades tienen 682 aristas cada una. Buscamos pasar de 168 a 169 puentes. La búsqueda queda pendiente.
