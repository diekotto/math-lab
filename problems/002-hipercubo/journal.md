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

## 18 de diciembre de 2026 · Los 256 desplazamientos

**Ruta A · ¿Caben 169 puentes al desplazar la mitad alta del corte 0?** El máximo es 168 y solo se alcanza en la posición original. Las mejores máscaras no nulas son 117 y 121, con 138 puentes. Se han comprobado las 256 posiciones sin podas, con libertad para volver a elegir todos los puentes.

| Máximo de puentes | Máscaras | Total de aristas |
|---:|---:|---:|
| 168 | 1 | 1532 |
| 138 | 2 | 1502 |
| 136 | 10 | 1500 |
| 134 | 12 | 1498 |
| 132 | 42 | 1496 |
| 130 | 66 | 1494 |
| 128 | 123 | 1492 |

**Reproducción.** Desde esta carpeta, Python 3.15.3, biblioteca estándar, sin azar. El primer comando regenera los certificados y compara los bytes con los guardados. El segundo los verifica sin importar el generador ni calcular emparejamientos. En local tardaron unos 0,14 y 0,18 segundos respectivamente.

```bash
set -euo pipefail
python3 experiments/desplazamientos.py | cmp - experiments/desplazamientos.txt
python3 experiments/verificar_desplazamientos.py
```

**Cómo se calcula.** Al quitar el bit 0, cada mitad tiene vértices de 0 a 255. Para cada máscara $t$, el [generador](experiments/desplazamientos.py) aplica $x \mapsto x \oplus t$ a la mitad alta y empareja aristas comunes. Para elegir los puentes parte de los vértices de paridad impar y añade los de paridad par sin pareja. Cada vez que alcanza un vecino impar desde un par añadido, sustituye ese impar por su pareja. El certificado permite comprobar directamente el resultado.

**Cómo se audita.** Cada [fila](experiments/desplazamientos.txt) contiene la máscara decimal, los puentes como entero hexadecimal (bit $x$ para la posición $x$) y las aristas comunes disjuntas en formato `x-y`. El [verificador](experiments/verificar_desplazamientos.py) fija la lista original por SHA-256. Para cada par busca los dos lados en las coordenadas originales. Al extremo bajo $2x$ le corresponde el alto $2(x \oplus t)+1$. Comprueba que los pares no comparten extremos, reconstruye el grafo desplazado y revisa sus 4608 cuadrados. Si hay $m$ pares, a lo sumo caben $256-m$ puentes. En cada fila se exhiben exactamente esos puentes. [Prueba del criterio](proofs/mitades.md#con-las-mitades-fijas).

**Controles.** Se contrastó la elección de puentes en los 4096 subgrafos de un cubo de dimensión tres con los demás vértices aislados. El verificador rechazó seis alteraciones por separado. Faltaba una fila, se repetía una máscara, un par no era común, se repetía un par, faltaba un par o los puentes cerraban un cuadrado pese a conservar el recuento.

**Nivel 1 · Comprobada para esta familia.** Cualquier desplazamiento distinto de cero deja el total en 1502 aristas o menos. Esto deja abiertas las permutaciones de direcciones y otras parejas de mitades. La exclusión es local y no se ha establecido novedad. [Siguiente ensayo de la ruta A](roadmap.md#2-recolocar-una-mitad).

## 18 de diciembre de 2026 · Revisión de los 256 desplazamientos

¿Resiste el ensayo anterior un cálculo hecho de otra manera? Sí. La [revisión](review/2026-12-18-desplazamientos.md) reproduce los certificados byte a byte y los contrasta con un [programa independiente](experiments/contraste_desplazamientos.py) que usa flujo máximo y vecinos comunes. Coinciden las 256 filas. [Los controles](experiments/controles_desplazamientos.py) exigen que ambos programas rechacen once alteraciones por el motivo esperado y comprueban los puentes en los 4096 subgrafos de $Q_3$.

```bash
python3 experiments/contraste_desplazamientos.py    # 1,1 s
python3 experiments/controles_desplazamientos.py    # 1,5 s
```

El nivel 1 se mantiene con el mismo alcance. Son 256 de las 10 321 920 transformaciones relativas de una pareja de mitades. [Corregimos los controles](review/2026-12-18-desplazamientos.md#controles-de-regresión) y separamos el coste de generación del de verificación. La [siguiente jugada](roadmap.md#2-recolocar-una-mitad) no cambia.

## 18 de diciembre de 2026 · Segunda revisión de los desplazamientos

¿Son ciertas las correcciones de `eb1aafb`? Sí. La [segunda revisión](review/2026-12-18-desplazamientos.md#segunda-revisión--commit-eb1aafb) reproduce la máscara negativa y los pares de prueba. [omisiones_desplazamientos.py](experiments/omisiones_desplazamientos.py) desactiva por separado siete comprobaciones de cada programa y confirma que los controles notan las catorce omisiones.

```bash
python3 experiments/omisiones_desplazamientos.py    # 7,4 s
```

Sin cambios en el resultado ni en su alcance. La [siguiente jugada](roadmap.md#2-recolocar-una-mitad) no cambia.

## 18 de diciembre de 2026 · Los 28 intercambios

**Ruta A · ¿Caben 169 puentes al intercambiar dos direcciones de la mitad alta y desplazarla?** No. De las 7168 posiciones, una sola alcanza 144 puentes. Intercambia los bits 2 y 6 y después aplica XOR con 207. Conserva $682+682+144=1508$ aristas. El emparejamiento de 112 aristas comunes disjuntas certifica que no cabe otro puente en esa posición.

| Máximo de puentes | 128 | 130 | 132 | 134 | 136 | 138 | 140 | 142 | 144 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Posiciones | 2821 | 2740 | 1189 | 296 | 95 | 18 | 6 | 2 | 1 |

**Cobertura.** Quitamos el bit 0 del corte y numeramos los ocho restantes desde el menos significativo. Para cada $0 \le i < j < 8$ y cada $0 \le t < 256$, aplicamos $P_{ij}(x) \oplus t$ a los dos extremos de cada arista de la mitad alta. Elegimos los puentes de nuevo. El [generador](experiments/intercambios.py) debía parar al alcanzar 169 o agotar el dominio. Terminó los 28 bloques de 256 sin podas. Las traslaciones sin intercambio se comprobaron aparte.

**Evidencia.** El [resumen por intercambio](experiments/intercambios.tsv) conserva los máximos, las máscaras que los alcanzan, el histograma y el SHA-256 de cada bloque. Los certificados completos se regeneran en el mismo orden y con el [formato anterior](#18-de-diciembre-de-2026--los-256-desplazamientos), precedido por los índices de los dos bits. Dos ejecuciones dieron archivos idénticos.

Desde esta carpeta con Python 3.15.3 y la biblioteca estándar, sin azar, la generación tardó 3,2 s, la verificación 3,6 s y el contraste por flujo 6,1 s.

```bash
set -euo pipefail
datos="$(mktemp)"
trap 'rm -f "$datos"' EXIT
python3 experiments/intercambios.py > "$datos"
python3 experiments/verificar_intercambios.py < "$datos" | cmp - experiments/intercambios.tsv
python3 experiments/contraste_intercambios.py < "$datos"
python3 experiments/controles_intercambios.py < "$datos"
```

El [verificador](experiments/verificar_intercambios.py) permuta las coordenadas en cadenas de nueve bits y comprueba los pares y los 4608 cuadrados de cada construcción. El [contraste](experiments/contraste_intercambios.py) busca los lados comunes en la mitad alta original mediante la inversa $P_{ij}(x \oplus t)$ y calcula el flujo máximo. Coinciden fila por fila. Según la nota de aquella sesión, un primer intento de contraste transformaba también los puentes antiguos y produjo una arista inválida (3, 4). No se conservó el código de ese intento. Se descartó y se repitió el cálculo completo usando solo las aristas internas y los puentes nuevos.

Los [controles](experiments/controles_intercambios.py) revisan las imágenes de los 256 vértices para cada intercambio y comprueban que ambos programas rechazan cinco alteraciones. En el mejor caso, ninguna de las 130816 parejas tiene dos vecinos comunes.

**Nivel 1 · Exclusión local.** Entre las 7424 transformaciones probadas de esta pareja, solo la identidad conserva 1532 aristas. Siguen abiertas otras permutaciones y otras parejas. No se ha establecido novedad. [Próxima comparación](roadmap.md#2-recolocar-una-mitad).

## 18 de diciembre de 2026 · Otras ocho mitades

**Ruta A · ¿Alguna de las otras ocho caras de 682 admite 169 puentes con la mitad baja del corte 0?** El máximo entre las 2048 posiciones es 141. Se alcanza una sola vez, al fijar el bit 2 en cero y aplicar XOR con 2 tras borrar ese bit. El certificado muestra 115 aristas comunes disjuntas y 141 puentes compatibles. El total es $682+682+141=1505$.

| Bit fijo en la cara elegida | Valor | Máximo de puentes | Máscaras que lo alcanzan |
|---:|---:|---:|---|
| 1 | 1 | 137 | 4, 62 |
| 2 | 0 | 141 | 2 |
| 3 | 0 | 137 | 0 |
| 4 | 0 | 135 | 14, 61, 146, 154 |
| 5 | 1 | 137 | 30 |
| 6 | 1 | 137 | 14 |
| 7 | 0 | 135 | 103, 121, 144, 213, 236, 241, 247 |
| 8 | 0 | 135 | 28, 187, 203 |

El [generador](experiments/otras_mitades.py) elige en cada corte la única cara de 682, conserva el orden de los bits libres y aplica las 256 máscaras. Se vuelven a elegir todos los puentes. No apareció el criterio de parada de 169 y se agotaron los ocho bloques. El ensayo anterior de intercambios alcanzaba 144 puentes y la posición original de Bil812, 168.

**Reproducción.** Python 3.15.3, biblioteca estándar, un proceso local por paso y sin azar. Desde esta carpeta, la generación tardó 0,95 s, la verificación 1,06 s y el contraste 2,31 s. Dos ejecuciones dieron certificados idénticos. El [resumen](experiments/otras_mitades.tsv) conserva las frecuencias y el SHA-256 de cada bloque. Cada fila de certificados empieza por el bit fijo y su valor, seguidos del [formato de los desplazamientos](#18-de-diciembre-de-2026--los-256-desplazamientos).

```bash
set -euo pipefail
datos="$(mktemp)"
trap 'rm -f "$datos"' EXIT
python3 experiments/otras_mitades.py > "$datos"
python3 experiments/verificar_otras_mitades.py < "$datos" | cmp - experiments/otras_mitades.tsv
python3 experiments/contraste_otras_mitades.py < "$datos"
python3 experiments/controles_otras_mitades.py < "$datos"
```

El [verificador](experiments/verificar_otras_mitades.py) numera por orden creciente los vértices de cada cara, comprueba los pares y revisa los 4608 cuadrados. El [contraste](experiments/contraste_otras_mitades.py) invierte el desplazamiento, reinserta el bit fijo y calcula el flujo máximo. Coinciden en las 2048 filas. Los [controles](experiments/controles_otras_mitades.py) revisan las 18 proyecciones y seis alteraciones. Reconstruyen el mejor caso con dos colores y comprueban que ninguna de las 130816 parejas tiene dos vecinos comunes.

**Nivel 1 · Comprobada para esta muestra.** En todas las posiciones, el mayor de [dos grupos de puentes compatibles](proofs/mitades.md#dos-grupos-de-puentes-compatibles) alcanzó el óptimo certificado. Ambos grupos tienen tamaño impar por la paridad de las aristas en cada dirección. Si alguno llega a 169, tendremos una construcción. Que ambos queden por debajo solo descarta la posición si además se justifica una cota superior. La novedad queda por estudiar. [Próximo ensayo](roadmap.md#2-recolocar-una-mitad).

## 18 de diciembre de 2026 · Variar el corte

**Ruta A · ¿Podemos modificar localmente la mitad alta de Bil812 sin perder sus 682 aristas?** La [revisión de los intercambios](review/2026-12-18-intercambios.md) propuso escribir $B=A\triangle\delta S$ y cambiar algunos vértices de $S$. La [prueba](proofs/mitades.md#el-corte-entre-las-dos-mitades) justifica la representación y excluye todos los cambios de uno a siete vértices que conserven 682. La clave para seis y siete es que un ciclo de seis lados en la mitad obliga a que falte una cuerda del cubo.

**Datos.** En el corte 0, tomando $0\in S$, hay 120 vértices en $S$, 504 aristas en el corte, 430 comunes y 88 pares en un emparejamiento máximo. En cada mitad hay 301 cuadrados con un lado y 1491 con tres. Al cambiar un vértice, quedan 680 aristas en 174 casos, 678 en 80 y 676 en dos.

**Reproducción.** Python 3.15.3, biblioteca estándar, sin azar. El [programa](experiments/corte_delta.py) reconstruye el corte, contrasta sus 1024 posibles aristas y comprueba los 256 cambios individuales. Como control de la prueba examina los 4096 subgrafos de $Q_3$. En los 128 con todas las caras impares comprueba la desigualdad interna para los conjuntos de seis y siete vértices. La demostración cubre también un séptimo vértice fuera del subcubo.

```bash
python3 experiments/corte_delta.py
```

**Auditoría.** Repetidos los 256 desplazamientos, los 7168 intercambios y las 2048 posiciones de las otras caras. Se mantienen los máximos. Los nuevos controles detectan [las 13 omisiones ensayadas](review/2026-12-18-intercambios.md#corrección-y-segunda-comprobación).

**Alcance.** Resultado local con prueba escrita y datos comprobados en Python. Lean sigue comprobando el testigo de 1532. Quedan abiertas la novedad y la posibilidad de compensar pérdidas interiores con más puentes. [Siguiente jugada](roadmap.md#2-recolocar-una-mitad) · Caracterizar los cambios de ocho vértices que podrían conservar las 682 aristas antes de ampliar la búsqueda.

## 18 de diciembre de 2026 · Ocho vértices

**Ruta A · ¿Hay un cambio de ocho vértices que conserve 682 aristas en la mitad alta y admita 169 puentes con la baja original?** No. Un solo conjunto conserva 682 y su máximo es **160 puentes**. Con la numeración de ocho bits tras quitar el bit 0, es $T=\{48,49,52,53,60,61,180,181\}$.

**Qué cambia.** Tres cuadrados comparten la arista ausente 52–53. Sus lados opuestos son 48–49, 60–61 y 180–181. El corte $\delta T$ retira 22 aristas y añade 22. Las comunes pasan de 430 a 432. Al quitar exactamente los ocho puentes de $T$ del ejemplo original quedan 160 compatibles. Los 96 pares comunes disjuntos obligan a omitir al menos 96 de los 256 puentes en cualquier recolocación. El óptimo baja de 1532 a 1524 aristas.

**Cobertura.** La [reducción a dos formas](proofs/mitades.md#cambios-de-ocho-vértices) evita recorrer los 409 663 695 276 000 subconjuntos de ocho vértices. El [generador](experiments/corte_ocho.py) encontró tres ciclos de longitud ocho entre los vértices de grado cinco. Los tres tienen cuerdas en el cubo. Solo apareció una terna de cuadrados válida. El [barrido por caras](experiments/verificar_corte_ocho.py) encontró el mismo conjunto sin aplicar esos filtros. La muestra de 16 caras tardó 0,05 s. El límite local fueron las 1120 caras, unas 3,5 s estimadas. Se agotaron las 14 414 400 pruebas en 3,3 s con un proceso local.

**Reproducción.** Python 3.15.3, biblioteca estándar, sin azar. Cada fila del [certificado](experiments/corte_ocho.txt) empieza con los ocho vértices ordenados separados por comas. Siguen la máscara hexadecimal de puentes y los pares del emparejamiento.

```bash
set -euo pipefail
python3 experiments/corte_delta.py
python3 experiments/corte_ocho.py | cmp - experiments/corte_ocho.txt
python3 experiments/verificar_corte_ocho.py
python3 experiments/controles_corte_ocho.py
```

El verificador contrasta el emparejamiento por flujo y revisa las 130816 parejas de vértices de la construcción en nueve bits. Los [controles](experiments/controles_corte_ocho.py) reconstruyen las 1524 aristas desde Bil812, comprueban los 4608 cuadrados, prueban un ciclo inducido sintético y exigen rechazar seis alteraciones por el motivo previsto. [Objeciones y alcance](review/2026-12-18-corte-ocho.md).

**Exclusión local.** No se han descartado cambios que pierdan aristas interiores y las compensen con puentes. Tampoco se ha establecido novedad ni formalizado este resultado en Lean. [Siguiente jugada](roadmap.md#2-recolocar-una-mitad) · Deducir qué restricciones sobreviven con nueve vértices, distinguiendo los conjuntos que contienen el cambio de ocho ya conocido.

## 18 de diciembre de 2026 · Nueve vértices

**Ruta A · ¿Puede un cambio de nueve vértices conservar 682 aristas en la mitad alta y admitir 169 puentes?** Ninguno conserva 682. El [máximo exacto de la mitad alta](proofs/mitades.md#cambios-de-nueve-vértices) es **680**. Lo alcanza, por ejemplo, $T=\{0,48,49,52,53,60,61,180,181\}$. Comprobados sus 1792 cuadrados, 308 tienen un lado y 1484 tienen tres.

**Cómo cubrimos el dominio.** Si un vértice tiene a lo sumo un vecino dentro del conjunto por aristas presentes, quitarlo del cambio no empeora el tamaño. Bastó extender el único cambio de ocho que conservaba 682. De sus 248 extensiones, 166 dejan 680, 80 dejan 678 y dos dejan 676.

Con grado interno mínimo dos, las dos paridades se reparten cuatro y cinco. Los cinco vértices del lado mayor definen cinco parejas distintas del menor. Dos triángulos entre esas parejas obligan a que falten dos aristas internas del cubo. La [enumeración](experiments/corte_nueve.py) da 17 045 conjuntos. El [contraste](experiments/contraste_corte_nueve.py) recupera exactamente los mismos al recorrer las 1120 caras de dimensión cuatro. Son 12 812 800 selecciones contando repeticiones. [Límites y controles](review/2026-12-18-corte-nueve.md).

**Reproducción.** Python 3.15.3, biblioteca estándar, sin azar, un proceso local. Repetir primero el ensayo de ocho para comprobar su unicidad. La muestra inicial de 16 caras tardó 0,19 s, unos 13 s estimados para las 1120. Paramos al agotar las caras. La enumeración por parejas y extensiones tardó 0,86 s y el contraste 9,36 s.

```bash
set -euo pipefail
python3 experiments/corte_delta.py
python3 experiments/corte_ocho.py | cmp - experiments/corte_ocho.txt
python3 experiments/verificar_corte_ocho.py
python3 experiments/controles_corte_ocho.py
python3 experiments/corte_nueve.py
python3 experiments/contraste_corte_nueve.py
```

**Alcance.** Prueba escrita y cómputo local sobre la lista de Bil812. Pendientes la formalización y la novedad. Con una mitad de 680 necesitaríamos 171 puentes. El ensayo no optimiza los puentes para todos los cambios que pierden aristas. [Siguiente jugada](roadmap.md#2-recolocar-una-mitad) · Clasificar los cambios de diez vértices que podrían conservar 682.

## 18 de diciembre de 2026 · Diez vértices

**Ruta A · ¿Conserva algún cambio de diez vértices las 682 aristas de la mitad alta y permite 169 puentes?** El reparto 4 + 6 queda descartado. En el reparto 5 + 5 hay exactamente dos cambios que conservan 682. Ambos son ciclos inducidos en el cubo. El mejor admite 160 puentes.

| Vértices de $T$ tras quitar el bit 0 | Comunes | Pares disjuntos | Máximo de puentes | Total |
|---|---:|---:|---:|---:|
| 11, 15, 26, 27, 130, 134, 135, 143, 146, 154 | 434 | 98 | 158 | 1522 |
| 68, 72, 74, 76, 193, 195, 196, 197, 202, 203 | 432 | 96 | 160 | 1524 |

Cada corte quita 30 aristas y añade 30. En el primer caso basta retirar los diez puentes en $T$. En el segundo, retirar nueve y añadir el de 202. Los [certificados](experiments/corte_diez.txt) contienen el conjunto ordenado, la máscara hexadecimal de puentes y los pares que impiden mejorar cada resultado.

**Cobertura.** La [prueba](proofs/mitades.md#cambios-de-diez-vértices) usa el máximo de nueve para exigir grado interno mínimo dos. En 4 + 6, los ciclos de seis necesitarían cuerdas incompatibles con los grados. En 5 + 5, el [generador](experiments/corte_diez.py) encontró 25 ciclos de diez sobre vértices de grado cinco. Doce dejan 676 aristas, seis dejan 678, cinco dejan 680 y dos conservan 682. Las otras dos formas permitidas no aparecieron.

El [contraste](experiments/verificar_corte_diez.py) parte de ciclos y añade caminos, sin suponer la clasificación por formas. Con grado interno mínimo dos y exceso de grados $s\le2$ encontró cero conjuntos de reparto 4 + 6 y 18 111 de reparto 5 + 5. Solo dos mantienen 682 y coinciden con la tabla. El flujo máximo coincide con los pares. Los [controles](experiments/controles_corte_diez.py) reconstruyen ambas listas en nueve bits y comprueban los 4608 cuadrados de cada una. [Revisión y alcance](review/2026-12-18-corte-diez.md).

**Reproducción.** Python 3.15.3, biblioteca estándar, sin azar. Repetir primero el [ensayo de nueve](#18-de-diciembre-de-2026--nueve-vértices). Una muestra de ocho vértices iniciales del contraste tardó 0,26 s, unos 8 s estimados para los 256. Se agotaron los ciclos y sus extensiones hasta diez vértices, con un proceso local. El generador tardó 0,05 s y el contraste 1,47 s.

```bash
set -euo pipefail
python3 experiments/corte_diez.py | cmp - experiments/corte_diez.txt
python3 experiments/verificar_corte_diez.py
python3 experiments/controles_corte_diez.py
```

**Exclusión local.** No se ha descartado compensar pérdidas interiores con más puentes. La prueba escrita y los cálculos no establecen novedad y no se han formalizado en Lean. [Siguiente jugada](roadmap.md#2-recolocar-una-mitad) · Separar las extensiones de estos dos cambios del resto de conjuntos de once vértices.

## 18 de diciembre de 2026 · Once vértices

**Ruta A · ¿Puede un cambio de once vértices conservar 682 aristas en la mitad alta y admitir 169 puentes?** Solo tres cambios conservan 682. Los tres admiten exactamente **159 puentes**, para un total de **1523 aristas**. Son extensiones de los [dos ciclos de diez](#18-de-diciembre-de-2026--diez-vértices), numerados en el orden de la tabla anterior.

| Ciclo | Vértice añadido | Vecino en el ciclo | Aristas comunes | Pares disjuntos | Puentes |
|---|---:|---:|---:|---:|---:|
| 1 | 207 | 143 | 433 | 97 | 159 |
| 2 | 132 | 196 | 431 | 97 | 159 |
| 2 | 133 | 197 | 433 | 97 | 159 |

**Las 492 extensiones.** En la mitad alta ya cambiada, añadir un vértice conserva el tamaño si su grado es cuatro. El [generador](experiments/corte_once.py) invierte el corte completo. El [contraste](experiments/verificar_corte_once.py) recupera los dos ciclos desde la lista original y calcula los grados exteriores. Los resultados coinciden.

| Ciclo | 676 aristas | 678 | 680 | 682 | Total |
|---|---:|---:|---:|---:|---:|
| 1 | 1 | 83 | 161 | 1 | 246 |
| 2 | 0 | 86 | 158 | 2 | 246 |

**Reparto 5 + 6.** También las tres extensiones válidas tienen este reparto, pero el vértice añadido solo tiene un vecino en el conjunto por aristas presentes de la mitad original. Fuera de las extensiones, la [prueba](proofs/mitades.md#cambios-de-once-vértices) exige grado interno mínimo dos. Quedan tres caminos de longitud cuatro entre los mismos extremos. Entre los ocho conjuntos generados por esa forma y los grados necesarios, cinco dejan 676 aristas, uno deja 678 y dos dejan 680. El contraste por extensión de ciclos cubre 15 960 conjuntos de grado interno mínimo dos y exceso hasta dos. Ninguno supera 680.

**Certificación.** Cada cambio válido quita 33 aristas interiores y añade 33. Al invertir las once posiciones de puente indicadas respecto a Bil812 se retiran diez y se gana una. Los [certificados](experiments/corte_once.txt) dan el conjunto ordenado, la máscara hexadecimal de puentes y los 97 pares que impiden mejorar la construcción. El flujo coincide. Los [controles](experiments/controles_corte_once.py) revisan los 4608 cuadrados de cada testigo. [Revisión y alcance](review/2026-12-18-corte-once.md).

**Reproducción.** Python 3.15.3, biblioteca estándar, sin azar. Repetir primero el [ensayo de diez](#18-de-diciembre-de-2026--diez-vértices). Una muestra de ocho vértices iniciales del contraste de once tardó 0,69 s, unos 22 s estimados para los 256. Se agotaron los caminos hasta once vértices y las extensiones con un proceso local. El generador tardó 0,05 s y el contraste completo, incluido el recálculo de diez, 4,23 s.

```bash
set -euo pipefail
python3 experiments/corte_once.py | cmp - experiments/corte_once.txt
python3 experiments/verificar_corte_once.py
python3 experiments/controles_corte_once.py
```

**Exclusión local.** No excluye cambios que pierdan aristas interiores y las compensen con puentes. Quedan pendientes la formalización en Lean y el estudio de novedad. [Siguiente jugada](roadmap.md#2-recolocar-una-mitad) · Con doce vértices, separar las 734 extensiones distintas de los demás casos de reparto 5 + 7 o 6 + 6.

## 18 de diciembre de 2026 · Doce vértices

**Ruta A · ¿Puede un cambio de doce vértices conservar 682 aristas en la mitad alta y admitir 169 puentes?** Los tres cambios que conservan 682 tienen reparto 6 + 6. Dos son extensiones de los [cambios de once](#18-de-diciembre-de-2026--once-vértices). El mejor es un conjunto distinto que admite exactamente **160 puentes**.

| Origen | Vértices tras quitar el bit 0 | Comunes | Pares disjuntos | Puentes | Total |
|---|---|---:|---:|---:|---:|
| Tres caminos | 6, 36, 37, 38, 69, 70, 71, 78, 101, 108, 109, 110 | 435 | 96 | 160 | 1524 |
| Primera fila de once + 223 | 11, 15, 26, 27, 130, 134, 135, 143, 146, 154, 207, 223 | 434 | 98 | 158 | 1522 |
| Tercera fila de once + 149 | 68, 72, 74, 76, 133, 149, 193, 195, 196, 197, 202, 203 | 434 | 98 | 158 | 1522 |

En el primer caso, tres caminos de longitudes 3, 5 y 5 unen 70 con 101. Cambiar el corte retira 35 aristas interiores y añade 35. Basta quitar diez puentes del ejemplo original y añadir los de 78 y 101. Los 96 pares comunes del [certificado](experiments/corte_doce.txt) impiden colocar uno más, incluso eligiendo todos de nuevo.

**Las extensiones.** Se probaron las 735 elecciones. La que añade 132 y 133 al segundo ciclo de diez se repite y deja 680 aristas. El contraste por grados exteriores coincide con la inversión directa del corte.

| Reparto | 676 aristas | 678 | 680 | 682 | Distintas |
|---|---:|---:|---:|---:|---:|
| 5 + 7 | 0 | 129 | 237 | 0 | 366 |
| 6 + 6 | 1 | 123 | 242 | 2 | 368 |

**Fuera de las extensiones.** La [prueba](proofs/mitades.md#cambios-de-doce-vértices) descarta 5 + 7 por las cuerdas de los ciclos de seis. El [generador](experiments/corte_doce.py) prueba cinco formas en 5 + 7 y treinta en 6 + 6. El [contraste](experiments/verificar_corte_doce.py) extiende ciclos sin usar esa clasificación. Revisó 846 conjuntos en 5 + 7 y 32 853 en 6 + 6. Recuperó el mismo candidato adicional. Los dos recorridos se unen por conjunto de vértices, sin sumar sus recuentos. [Revisión y controles](review/2026-12-18-corte-doce.md).

**Reproducción.** Python 3.15.3 y biblioteca estándar, sin azar. Repetir primero el [ensayo de once](#18-de-diciembre-de-2026--once-vértices). Una muestra del contraste con ocho vértices iniciales tardó 0,84 s, unos 27 s estimados para 256. Con un proceso local agotamos las extensiones, las formas y los ciclos hasta doce vértices. El generador tardó 5,83 s y el contraste 6,88 s.

```bash
set -euo pipefail
python3 experiments/corte_doce.py | cmp - experiments/corte_doce.txt
python3 experiments/verificar_corte_doce.py
python3 experiments/controles_corte_doce.py
```

**Exclusión local.** No se ha descartado ganar puentes a costa de aristas interiores. La prueba escrita y los cálculos no establecen novedad y no se han formalizado en Lean. [Siguiente jugada](roadmap.md#2-recolocar-una-mitad) · Con trece vértices, probar las 732 extensiones distintas y estudiar los repartos 5 + 8 y 6 + 7.

## 18 de diciembre de 2026 · Trece vértices

**Ruta A · ¿Puede un cambio de trece vértices conservar 682 aristas en la mitad alta y admitir 169 puentes?** Seis cambios conservan 682. Todos tienen reparto 6 + 7. Cuatro admiten 159 puentes y dos admiten 157. El mejor total es **1523 aristas**.

| Origen en el orden de los [certificados de doce](experiments/corte_doce.txt) | Aristas comunes | Pares disjuntos | Máximo de puentes | Total |
|---|---:|---:|---:|---:|
| Primera fila + 34 | 436 | 97 | 159 | 1523 |
| Primera fila + 97 | 436 | 97 | 159 | 1523 |
| Segunda fila + 95 | 433 | 99 | 157 | 1521 |
| Nuevo conjunto con mínimo 67 | 428 | 97 | 159 | 1523 |
| Tercera fila + 157 | 433 | 99 | 157 | 1521 |
| Nuevo conjunto con mínimo 82 | 434 | 97 | 159 | 1523 |

Los dos conjuntos adicionales son $\{67,68,69,71,72,74,75,76,98,99,194,202,226\}$ y $\{82,86,144,176,208,210,212,214,218,222,240,242,244\}$. En el primero la intersección baja de 430 a 428 aristas, pero el emparejamiento máximo sube de 88 a 97. Reducir el número de aristas comunes no basta para ganar puentes.

**Las 732 extensiones distintas.** La [generación por inversión del corte](experiments/corte_trece.py) y el [contraste por grados exteriores](experiments/verificar_corte_trece.py) coinciden.

| Fila de doce | 678 aristas | 680 | 682 | Extensiones |
|---|---:|---:|---:|---:|
| Primera | 85 | 157 | 2 | 244 |
| Segunda | 85 | 158 | 1 | 244 |
| Tercera | 85 | 158 | 1 | 244 |

**Los demás conjuntos.** La [prueba](proofs/mitades.md#cambios-de-trece-vértices) descarta 5 + 8. Para 6 + 7, cualquier solución fuera de las extensiones tiene exactamente un vértice de grado seis en la mitad alta original y los demás de grado cinco. El generador examinó tres formas en 5 + 8 y 54 en 6 + 7 sin usar esa última restricción. El contraste por ciclos recorrió 2120 conjuntos, todos de reparto 6 + 7, y recuperó los mismos dos candidatos adicionales.

**Reproducción.** Python 3.15.3 y biblioteca estándar, sin azar. Repetir primero el [ensayo de doce](#18-de-diciembre-de-2026--doce-vértices). Las tres primeras formas de 6 + 7 tardaron 0,35 s y el contraste desde ocho vértices iniciales tardó 0,09 s. Se agotaron las 57 formas y los 256 inicios con un proceso local. El generador tardó 12,19 s y el contraste 0,75 s.

```bash
set -euo pipefail
python3 experiments/corte_trece.py | cmp - experiments/corte_trece.txt
python3 experiments/verificar_corte_trece.py
python3 experiments/controles_corte_trece.py
```

**Certificación y alcance.** Los [seis certificados](experiments/corte_trece.txt) contienen las posiciones, la máscara de puentes y los pares que impiden mejorarla. El flujo coincide. Los [controles](experiments/controles_corte_trece.py) reconstruyen cada grafo desde Bil812 y revisan sus 4608 cuadrados. [Revisión interna](review/2026-12-18-corte-trece.md). Quedan abiertas la novedad, la formalización en Lean y la posibilidad de compensar pérdidas interiores con más puentes. [Siguiente jugada](roadmap.md#2-recolocar-una-mitad) · Con catorce vértices hay 1457 extensiones distintas y tres repartos que estudiar.

## 18 de diciembre de 2026 · Catorce vértices

**Pregunta.** Con la mitad baja del corte 0 de Bil812 fija, ¿podemos cambiar catorce posiciones de $\delta S$, conservar 682 aristas en la mitad alta y conseguir 169 puentes para alcanzar 1533?

**Resultado.** Solo siete cambios conservan 682 y ninguno mejora el tamaño interior. Cinco admiten 158 puentes y dos admiten 156. El mejor total es 1522. Todas las soluciones son extensiones de los [seis cambios de trece](experiments/corte_trece.txt). Los [certificados de catorce](experiments/corte_catorce.txt) siguen este orden.

| Fila de trece y posición añadida | Reparto | Aristas comunes | Pares disjuntos | Máximo de puentes | Total |
|---|---|---:|---:|---:|---:|
| 1 + 97 o 2 + 34 | 7 + 7 | 437 | 98 | 158 | 1522 |
| 3 + 94 | 7 + 7 | 432 | 100 | 156 | 1520 |
| 4 + 192 | 6 + 8 | 427 | 98 | 158 | 1522 |
| 4 + 196 | 7 + 7 | 429 | 98 | 158 | 1522 |
| 5 + 156 | 7 + 7 | 430 | 100 | 156 | 1520 |
| 6 + 194 | 6 + 8 | 435 | 98 | 158 | 1522 |
| 6 + 243 | 7 + 7 | 435 | 98 | 158 | 1522 |

**Cobertura.** Seis filas por 243 posiciones dan 1458 intentos. El único duplicado figura en la primera fila de la tabla. El [generador](experiments/corte_catorce.py) cuenta aristas tras invertir el corte. El [contraste](experiments/verificar_corte_catorce.py) calcula los grados exteriores y busca además conjuntos conexos que cumplan la condición local. La [prueba de cobertura](proofs/mitades.md#cambios-de-catorce-vértices) explica por qué basta. Las últimas dos columnas cuentan solo los conjuntos que pasan ese filtro fuera de las extensiones.

| Reparto | Extensiones con 678 | Con 680 | Con 682 | Otros con 678 | Otros con 680 |
|---|---:|---:|---:|---:|---:|
| 5 + 9 | 0 | 0 | 0 | 0 | 0 |
| 6 + 8 | 257 | 467 | 2 | 21 | 6 |
| 7 + 7 | 251 | 475 | 5 | 35 | 72 |
| Total | 508 | 942 | 7 | 56 | 78 |

**Coste y reproducción.** Python 3.15.3 y biblioteca estándar, sin azar. Repetir primero el [ensayo de trece](#18-de-diciembre-de-2026--trece-vértices). Generar las 273 formas de 7 + 7 tardó 2,4 s. El primer intento de colocarlas sin filtrar las cuerdas alcanzó el límite local de 150 s tras completar 5 + 9 y 6 + 8. Al exigir una elección compatible de cuerdas quedaron 87 de las 334 formas. Con el mismo límite por recorrido, un proceso completó la generación en 54,9 s. El contraste por grados tardó 21,9 s.

```bash
set -euo pipefail
python3 experiments/corte_catorce.py | cmp - experiments/corte_catorce.txt
python3 experiments/verificar_corte_catorce.py
python3 experiments/controles_corte_catorce.py
```

**Alcance.** Los [controles](experiments/controles_corte_catorce.py) reconstruyen los siete grafos desde Bil812. La [revisión interna](review/2026-12-18-corte-catorce.md) detalla las comprobaciones. Es una clasificación computacional local. Siguen abiertas la compensación de pérdidas interiores con más puentes, la formalización y la novedad.

**[Siguiente jugada](roadmap.md#2-recolocar-una-mitad).** Para quince vértices, las siete filas anteriores dan $7\cdot242=1694$ intentos. Las filas 3 y 4 comparten una extensión y las filas 6 y 7 otra. Probar las 1692 distintas y los repartos 5 + 10, 6 + 9 y 7 + 8.

## 18 de diciembre de 2026 · Quince vértices

**Pregunta.** Con la mitad baja del corte 0 de Bil812 fija, ¿podemos cambiar quince posiciones de $\delta S$, conservar 682 aristas en la mitad alta y conseguir los 169 puentes necesarios para llegar a 1533?

**Resultado.** Exactamente cuatro cambios conservan 682 y ninguno aumenta el tamaño interior. Todos tienen reparto 7 + 8 y admiten 157 puentes, para un total de 1521 aristas. En el orden de los [certificados de quince](experiments/corte_quince.txt), cada uno procede de las [filas de catorce](experiments/corte_catorce.txt) indicadas.

| Fila de catorce y posición añadida | Aristas comunes | Pares disjuntos | Máximo de puentes |
|---|---:|---:|---:|
| 2 + 30 | 434 | 99 | 157 |
| 4 + 132 | 428 | 99 | 157 |
| 3 + 193 | 428 | 99 | 157 |
| 6 + 243 o 7 + 194 | 436 | 99 | 157 |

**Extensiones.** Hay 1694 intentos y dos duplicados. Añadir 196 a la fila 3 o 192 a la fila 4 da el mismo conjunto con 680 aristas. La otra coincidencia figura en la última fila de la tabla. El [generador](experiments/corte_quince.py) invierte el corte y el [contraste](experiments/verificar_corte_quince.py) usa el grado tras cada cambio de catorce.

| Reparto | 676 aristas | 678 | 680 | 682 | Extensiones distintas |
|---|---:|---:|---:|---:|---:|
| 5 + 10 | 0 | 0 | 0 | 0 | 0 |
| 6 + 9 | 0 | 86 | 154 | 0 | 240 |
| 7 + 8 | 1 | 500 | 947 | 4 | 1452 |
| Total | 1 | 586 | 1101 | 4 | 1692 |

**Fuera de las extensiones.** La [prueba de cobertura](proofs/mitades.md#cambios-de-quince-vértices) descarta 5 + 10 y reduce 6 + 9 a dos formas con seis vecinos de un mismo centro. El [control directo](experiments/controles_corte_quince.py) desde los 256 centros recupera ocho selecciones que cumplen la condición local y pierden cuatro o seis aristas. En 7 + 8, de 691 formas, 108 admiten cuerdas compatibles. Ninguna permite conservar 682. El contraste por grados encuentra los mismos recuentos en 6 + 9 y otros 103 conjuntos en 7 + 8, todos con pérdidas.

**Coste y reproducción.** Python 3.15.3 y biblioteca estándar, sin azar. Repetir primero el [ensayo de catorce](#18-de-diciembre-de-2026--catorce-vértices). Las seis formas de muestra de 7 + 8 tardaron entre 0,12 y 0,61 s cada una. Dos muestras de ocho mínimos del contraste tardaron 7,15 y 2,30 s. Con un límite local de 150 s por recorrido, un proceso completó la generación en 63,34 s y el contraste en 63,55 s.

```bash
set -euo pipefail
python3 experiments/corte_quince.py | cmp - experiments/corte_quince.txt
python3 experiments/verificar_corte_quince.py
python3 experiments/controles_corte_quince.py
```

**Alcance.** La [revisión interna](review/2026-12-18-corte-quince.md) recoge los controles de cobertura y de los cuatro grafos reconstruidos. El resultado computacional solo cubre la mitad alta del corte 0 con al menos 682 aristas. Quedan abiertas la compensación de pérdidas con puentes, la verificación formal y la novedad.

**[Siguiente jugada](roadmap.md#2-recolocar-una-mitad).** Para dieciséis vértices, las cuatro filas dan $4\cdot241=964$ extensiones distintas. Ningún par comparte más de trece posiciones. Estudiar los repartos 6 + 10, 7 + 9 y 8 + 8, midiendo primero el coste del último.

## 18 de diciembre de 2026 · Dieciséis vértices

**Pregunta.** Con la mitad baja del corte 0 de Bil812 fija, ¿podemos cambiar dieciséis posiciones de $\delta S$, mantener 682 aristas en la mitad alta y conseguir 169 puentes para alcanzar 1533?

**Resultado.** Cuatro cambios conservan 682 y ninguno aumenta el tamaño interior. Por primera vez entre los cambios de una a dieciséis posiciones, uno recupera los 168 puentes. Da un [segundo testigo de 1532](experiments/testigo_dieciseis.txt) sin cuadrados. El original tiene 7736 ciclos simples de seis y este tiene 7733. Así obtenemos dos grafos no isomorfos. Quedan abiertas la pregunta de las 1533 y la novedad de esta pareja.

| Origen en el orden de los [certificados](experiments/corte_dieciseis.txt) | Reparto | Comunes | Pares disjuntos | Máximo de puentes | Total |
|---|---|---:|---:|---:|---:|
| Fila 1 de quince + 62 | 8 + 8 | 435 | 100 | 156 | 1520 |
| Fila 3 de quince + 195 | 7 + 9 | 429 | 100 | 156 | 1520 |
| Conjunto adicional con mínimo 67 | 8 + 8 | 429 | 100 | 156 | 1520 |
| Vecinos de 198 y 206 en el cubo de ocho bits | 8 + 8 | 438 | 88 | 168 | 1532 |

**Construcción directa.** El último cambio invierte las aristas con exactamente un extremo en la unión de los vecindarios de 397 y 413 dentro de la mitad impar de $Q_9$. Entran 50 aristas y salen 50. La [prueba del tamaño y del no isomorfismo](proofs/mitades.md#un-segundo-testigo-de-1532) es independiente de la clasificación de los cambios. Los nueve cortes del segundo testigo ya usan todos sus puentes posibles, respectivamente 168, 170, 170, 170, 174, 170, 170, 170 y 170.

**Cobertura.** Las cuatro [filas de quince](experiments/corte_quince.txt) dan 964 extensiones distintas. Se calcularon sus tamaños por inversión del corte y por grados exteriores. Para los demás cambios basta exigir conexión y grado final de al menos cinco en las posiciones cambiadas. El [barrido por vecinos](experiments/barrido_dieciseis.cpp) y el [contraste por grados](experiments/verificar_corte_dieciseis.py) devolvieron los mismos 377 conjuntos antes de filtrar por tamaño. La [prueba de cobertura](proofs/mitades.md#cobertura-de-los-cambios-de-dieciséis) explica las dos podas.

| Dominio | Reparto | 676 aristas | 678 | 680 | 682 | Total |
|---|---|---:|---:|---:|---:|---:|
| Extensiones | 6 + 10 | 0 | 0 | 0 | 0 | 0 |
| Extensiones | 7 + 9 | 0 | 170 | 309 | 1 | 480 |
| Extensiones | 8 + 8 | 1 | 162 | 320 | 1 | 484 |
| Condición local | 6 + 10 | 0 | 0 | 0 | 0 | 0 |
| Condición local | 7 + 9 | 0 | 58 | 14 | 0 | 72 |
| Condición local | 8 + 8 | 0 | 148 | 155 | 2 | 305 |

**Coste.** Python 3.15.3 y Apple Clang 21.0.0 con C++17, sin azar. Las primeras veinte formas de 8 + 8 tardaron 2,13 s solo en generarse. Optamos por recorrer directamente los conjuntos. En ocho mínimos de muestra, las máscaras de bits redujeron el contraste de 6,47 s a 3,60 s. El barrido en anchura tardó 1,68 s para el mínimo cero. Con un límite de 150 s por recorrido local, la generación completa tardó 14,65 s incluida la compilación, y el contraste 115,30 s.

**Reproducción desde la carpeta del problema.** La construcción directa solo necesita Python. Para repetir la clasificación, comprobar primero el [caso de quince](#18-de-diciembre-de-2026--quince-vértices). El generador invoca el compilador local mediante `c++ -std=c++17 -O3` y descarta el binario temporal.

```bash
set -euo pipefail
python3 experiments/testigo_dieciseis.py | cmp - experiments/testigo_dieciseis.txt
python3 experiments/corte_dieciseis.py | cmp - experiments/corte_dieciseis.txt
python3 experiments/verificar_corte_dieciseis.py
python3 experiments/controles_corte_dieciseis.py
```

**Lean.** En una copia temporal se generó la lista del segundo testigo y se compilaron los siete teoremas de [Comprobacion.lean](lean/Hipercubo/Comprobacion.lean) con Lean 4.37.1. El proyecto de trabajo sigue apuntando a Bil812.

```bash
set -euo pipefail
tmp="$(mktemp -d)"
mkdir -p "$tmp/lean"
cp -R experiments "$tmp/"
cp -R lean/Hipercubo lean/Hipercubo.lean lean/lean-toolchain lean/lakefile.toml lean/lake-manifest.json "$tmp/lean/"
cd "$tmp"
python3 experiments/generar_lean.py experiments/testigo_dieciseis.txt 1532
cd lean
lake build
```

El núcleo acepta la longitud, los extremos, el orden, la coherencia de las máscaras y la ausencia de cuadrados según el predicado implementado. El recuento de ciclos, el no isomorfismo y la cobertura del barrido se justifican fuera de Lean. [Revisión interna](review/2026-12-18-corte-dieciseis.md).

**[Siguiente jugada](roadmap.md#2-recolocar-una-mitad).** En diecisiete posiciones hay $4\cdot240-1=959$ extensiones distintas. Las filas 2 y 3 comparten la unión al añadir 203 o 75 respectivamente. Estudiar los repartos 6 + 11, 7 + 10 y 8 + 9. El segundo testigo queda disponible como otra base para buscar 1533.

## 18 de diciembre de 2026 · Preparación del barrido desatendido

¿Podemos deducir los repartos y continuar automáticamente entre tamaños? Se ha preparado un [ejecutor por bloques](experiments/ruta_a.md) que separa extensiones, uniones y conjuntos conexos. Guarda resultados por tamaño y mínimo y se detiene ante un error. La terminal muestra un mensaje copiable y el repositorio conserva el diagnóstico.

Antes de la petición de preparar sin ejecutar, una prueba temporal del motor con tamaño 16 y mínimo cero devolvió 22 conjuntos. Después, una ejecución local hasta 25 registró el cierre de 17 con cinco certificados y un máximo de 159 puentes, e inició 18. Es una salida preliminar pendiente de contraste independiente. Los bloques y registros locales quedan fuera de Git. La [siguiente jugada](roadmap.md#2-recolocar-una-mitad) incluye revisar los [controles de reanudación](experiments/test_ruta_a.py).

## 18 de diciembre de 2026 · Límite de los cuadrados impares

¿Merece la pena llegar a 25? Barrido detenido al iniciar 20. En los registros locales de 17, 18 y 19 figuran respectivamente 5, 12 y 15 certificados, máximos de 159, 158 y 157 puentes y tiempos de 20,5, 60,0 y 182,7 segundos. La cobertura de esos tres tamaños está pendiente de contraste independiente.

En las 62 filas distintas de `experiments/corte_*.txt` y `experiments/resultados_ruta_a/{17,18,19}/certificados.txt` se comprobó que la máscara de puentes es la original XOR la de los vértices cambiados. Los pares de cada fila son aristas comunes disjuntas y su número completa 256 con el de puentes. La elección mantiene la paridad de cada cuadrado. En la lista de Bil812 hay 784 cuadrados con un lado y 3824 con tres.

La [prueba de la cota 1532 para cuadrados impares](proofs/cuadrados-impares.md) es independiente del barrido. Se recalcularon las cotas de la tabla y, para cada partición de 2 a 9 en cuadrados positivos, se sumaron los mayores productos de pesos hasta el límite de aristas de la tabla. El mínimo de la cota inferior fue 4. En ambos testigos de 1532 se comprobó $Hy=-3y$, $\|y\|^2=24$ y el valor 4 de la forma cuadrática en las 18 caras. Pendiente de revisión independiente, sin asignar nivel ni alegar novedad. [Marinari, Parisi y Ritort, p. 4](https://arxiv.org/pdf/cond-mat/9410089#page=4) describen una diferencia de cuatro unidades en dimensión nueve entre la cota y el valor alcanzado. Falta contrastar los trabajos posteriores.

**Siguiente comprobación.** Revisar la prueba y el criterio de puentes mixtos antes de ampliar el cálculo. La paridad de los cuadrados transversales puede cambiar al mezclar colores. El barrido optimiza todos los puentes para cada pareja que alcanza, pero restringe ambas mitades.

## 18 de diciembre de 2026 · Revisión de los cuadrados impares

¿Es correcta y nueva la [cota de 1532 con cuadrados impares](proofs/cuadrados-impares.md)? Correcta, según una [revisión independiente](review/2026-12-18-cuadrados-impares.md) que rederivó cada paso. **No es nueva.** Es el teorema 1.4 de [Wang, arXiv:2611.14906](https://arxiv.org/abs/2611.14906), del 11 de noviembre de 2026, con el mismo esqueleto de vector propio entero y división en mitades.

El [contraste](experiments/contraste_cuadrados_impares.py) confirma las identidades en los dos testigos, recalcula las cotas con máximos exactos y verifica las 62 filas de certificados. En todas, el color mayor da una elección óptima de puentes. Un [recocido](experiments/recocido_cuadrados_impares.py) independiente de la lista de Bil812 alcanza 1532 en una de ocho semillas y nunca lo supera.

**Nivel.** 1, comprobada, como reproducción de un resultado conocido con una variante de la prueba. Sin aportación propia acreditada. Marinari, Parisi y Ritort obtuvieron 1532 por recocido y no lo proponían como óptimo.

**Dudas abiertas.** Cobertura del barrido en 17 a 19. Dependencia del máximo general de 682 en $Q_8$, que no hemos reproducido. Si Wang o Minamoto describen los óptimos, para valorar el segundo testigo.

**Siguiente comprobación.** Decidir entre estudiar los puentes mixtos, plantear la búsqueda directa de 1533 sin paridad o formalizar $F_9=772$ en Lean. El barrido sigue en pausa.

## 18 de diciembre de 2026 · Dos empates con puentes mixtos

¿Es único el máximo en las 62 filas disponibles? El [contraste de la revisión](review/2026-12-18-contraste-cuadrados-impares.md) confirma 60 óptimos únicos y dos empates. En catorce se puede sustituir 188 por 156 y en diecinueve, 118 por 119. Ambas mezclas rompen la paridad impar sin ganar aristas. Nivel 1 para los dos ejemplos reproducibles desde la lista de Bil812. La cobertura de 17 a 19 sigue pendiente. Se repitió el recocido completo en 325,73 s. Solo la semilla 6 llegó a 1532.

**Siguiente comprobación.** Estudiar cuándo se puede [ganar en lugar de empatar](proofs/cuadrados-impares.md#4-consecuencia-para-los-puentes) al tomar puentes del color menor. El barrido sigue en pausa al iniciar 20.

## 18 de diciembre de 2026 · Veinte vértices

¿Aparece una mejora al cambiar veinte posiciones? La ejecución local terminó en 550,2 s y quedó en pausa al iniciar 21. No se reanudó. Se contrastaron los sellos de los 238 bloques, la unión de sus filas y el archivo local `20/certificados.txt` de SHA-256 `e2c1373392e2633b14c12bc362dd61478a014cf59b814991c4b926845057afc1`. Hay diez extensiones, una unión y dos cambios conexos adicionales con 682 aristas. Seis admiten 154 puentes, cuatro admiten 152, dos admiten 150 y uno admite 156.

Con Python 3.15.3, `python3 -B experiments/contraste_cuadrados_impares.py` dio 75 filas en doce archivos. Para cada fila de veinte se aplicó además [verificar](experiments/verificar_corte_ocho.py#L34) con cantidad 20 y el [criterio de caminos alternantes](review/2026-12-18-contraste-cuadrados-impares.md#dos-empates-al-mezclar-colores). En las trece el óptimo es único. Nivel 1 para los máximos de estas parejas fijas con sus archivos locales. Falta contrastar la exhaustividad de 17 a 20.

**Siguiente comprobación.** Seguir el [plan de la ruta A](rutas/construir-1533.md#plan-de-ataque--18-de-diciembre-de-2026) y buscar condiciones de mejora que valgan a cualquier distancia.

## 18 de diciembre de 2026 · Dos mitades con cuadrados impares

¿Basta mezclar puentes? La [prueba](proofs/dos-mitades-impares.md) da como máximo 1532 si existe una dirección con ambas mitades de cuadrados impares. Permite cualquier número de aristas internas, cualquier mezcla de puentes y cualquier distancia al corte. Queda cerrada la hipótesis 6, incluso si se pierden aristas. Nivel 1 por prueba escrita y [revisión interna](review/2026-12-18-dos-mitades-impares.md), bajo la cota general de Zhou y colaboradores para $Q_8$. Novedad pendiente. El [contraste](experiments/contraste_dos_mitades.py) reproduce las identidades en 72 configuraciones.

**Siguiente comprobación.** Buscar una pareja con cuadrados pares en al menos una mitad. La revisión conserva una cara de 682 que cumple esa condición. No hace falta seguir aumentando el tamaño de los cambios de corte.

## 18 de diciembre de 2026 · Prueba sin la cota general de ocho dimensiones

¿Depende la exclusión de los certificados de Zhou y colaboradores? En la [versión revisada](proofs/dos-mitades-impares.md#4-reducción-a-dos-estrellas-iguales) los soportes restantes se reducen a una estrella con cuatro hojas. Los productos de signos por caminos de tres pasos fuerzan una suma que debería valer a la vez cero y menos cuatro. Solo necesitamos la cota para cuadrados impares, con [demostración elemental](proofs/cuadrados-impares.md). La [segunda lectura](review/2026-12-18-dos-mitades-impares.md#segunda-lectura-de-los-casos-de-tamaño-total-diez) revisa las condiciones de la reducción. Nivel 1. No se ha establecido prioridad.

El control `python3 -B experiments/contraste_dos_mitades.py` comprueba además la alternancia y los términos de borde en 144 mitades. Durante la exploración se usaron modelos locales de programación lineal y SAT para sugerir patrones. La prueba final no usa sus respuestas.

**Siguiente comprobación.** Acotar qué configuraciones de cuadrados pares podrían quedar en una construcción de 1533 fuera de esta familia.

## 18 de diciembre de 2026 · Rigidez de los óptimos impares

¿Se puede ganar una arista saliendo de la familia impar mediante pocos cambios? La [prueba de rigidez](proofs/rigidez-1532.md) caracteriza los grados de todos los óptimos impares de 1532 y excluye quitar hasta cuatro aristas para añadir una más, aunque el resultado tenga cuadrados pares en cualquier cara. Es una cota inferior de once cambios de arista, distinta del tamaño del conjunto de vértices de un corte. Nivel 1, con [revisión interna](review/2026-12-18-rigidez.md). Novedad pendiente.

Con Python 3.15.3, `python3 -B experiments/contraste_rigidez.py` identifica los centros 412–413 y 396–397 en los dos testigos, un corte de 168, siete de 170 y uno de 174 en ambos, y seis y cinco aristas ausentes con solo tres cuadrados que bloquear, respectivamente. Comprueba los tamaños de las listas y qué retiradas pueden compartir.

**Siguiente comprobación.** Buscar una construcción o una restricción que se aplique a grafos alejados de los óptimos impares. Queda abierta la existencia de 1533.

## 19 de diciembre de 2026 · Búsqueda directa y giro

¿Se puede mejorar sin partir de cortes de un testigo? Se ensayó cubrir los cuadrados directamente con aristas ausentes. Un primer prototipo provisional descontaba mal las retiradas al cambiar de objetivo. Se descartaron sus salidas y se corrigió el recuento. Los [certificados compactos](experiments/testigos_directos.py) permiten reconstruir los resultados sin repetir la heurística, con `python3 -B experiments/testigos_directos.py` desde el problema. No se usa un fallo de búsqueda como exclusión.

- En una prueba de 400 000 intercambios como máximo, semilla 12, se alcanzaron 1532 aristas con dos cortes de 172. Esta distribución ya se daba en el [segundo ejemplo de Bil812](literature.md#datos-de-partida). Los dos ejemplos de Bil812 tienen 7736 y 7708 ciclos de seis, el de dieciséis tiene 7733 y el nuevo 7726. Se comprobó cada cifra con [dos métodos](experiments/controles_corte_dieciseis.py#L16). Son cuatro grafos no isomorfos. Nivel 1, sin atribuir prioridad.
- Con la semilla 10 apareció un grafo de 1524 con 540 cuadrados pares y simetría al rotar tres coordenadas. La terna original de bits 0, 2 y 5 se ha trasladado a los tres bits bajos. Se comprobó la invariancia sobre las aristas.

**Resultado.** La [prueba del giro](proofs/giro-tres-coordenadas.md) excluye 1533 para esta simetría con cualquier paridad. Nivel 1 con [revisión interna](review/2026-12-19-giro.md) y control de las cotas enteras mediante `python3 -B experiments/contraste_giro.py`. Usa la cota general de Zhou y colaboradores. No se ha comprobado la prioridad del resultado.

**Siguiente comprobación.** Estudiar qué se conserva de la prueba cuando las tres posiciones exteriores de cada trío se pueden elegir por separado. Sin simetría, un solo enlace ausente ya puede impedir que se cierre un cuadrado. El barrido de cortes sigue parado.

## 19 de diciembre de 2026 · Manuscrito de las tres restricciones

¿Se sostienen las tres pruebas en una versión autocontenida salvo la cota externa de 682 para el giro? El [manuscrito](paper/nine-cube.tex) obtiene la exclusión de las dos caras con una [identidad directa](proofs/dos-mitades-impares.md#variante-directa-sin-extensiones-auxiliares). La transformación del vector de norma cuadrada 13 produce otro de norma cuadrada cinco con forma tres, que la cuenta de pesos descarta. Así la cota de Wang para cuadrados impares también se deduce de la prueba. Se contrastó la identidad directa en las 72 configuraciones anteriores.

**Reproducción del [paquete](paper/README.md).** Desde un directorio vacío con solo el contenido del ZIP se obtuvieron 7736, 7708 y 7726 ciclos con Python 3.15.3. Compilaron Lean 4.37.1 y el manuscrito de diez páginas con Tectonic 0.17. El texto extraído del PDF coincidió con el original. [Giro.cota](lean/Hipercubo/Giro.lean) cierra solo las desigualdades enteras del giro, con `propext`, `Classical.choice` y `Quot.sound`. Se mantiene el nivel 1. No se envió nada. Pendientes la revisión humana, la novedad y la decisión editorial.

**Siguiente comprobación.** En la ruta A, estudiar las ternas sin imponer el giro. El objetivo sigue siendo una respuesta para las 1533 aristas.

## 19 de diciembre de 2026 · Grados sin simetría

¿Qué queda al permitir elecciones independientes en las capas? Falla la cuenta del hexágono porque ya no hay que tomar tríos completos. Sí se puede estudiar cada cuadrado vacío con sus siete traslados en tres dimensiones. La [prueba de grados](proofs/grados.md) da al menos 448 vértices de grado seis con 1533 aristas y al menos 470 con 1534. Es una restricción general. No usa la clasificación de las caras de ocho ni requiere que los cuadrados tengan paridad impar.

**Nivel 1.** [Revisión interna](review/2026-12-19-grados.md), [156 156 etiquetas con fracciones](experiments/contraste_grados.py) en menos de un segundo y [tablas reducidas en Lean](lean/Hipercubo/Grados.lean). La prueba de reparto es manual. La búsqueda bibliográfica y el manuscrito para este resultado siguen pendientes de revisión.

**Siguiente comprobación.** Deducir qué restricciones imponen esos grados en las direcciones y en los cuadrados con dos lados adyacentes. La identidad de la suma de cuadrados no los cuenta.

## 19 de diciembre de 2026 · Direcciones de los cuadrados pares

¿Pueden concentrarse los cuadrados pares en pocas direcciones? [Hacen falta al menos cinco](proofs/direcciones.md). Si usasen cuatro, el patrón se repetiría en 32 bloques. Dos cuentas elementales en cuatro y cinco dimensiones darían a la vez como máximo 14 cuadrados vacíos y como mínimo 16. Para garantizar las 169 aristas de cada dirección se usa la cota general de Zhou y colaboradores.

**Nivel 1.** [Revisión interna](review/2026-12-19-direcciones.md). El [contraste](experiments/contraste_direcciones.py) en Python confirma las cotas 22 y 26 en 20 608 bloques y verifica la cuenta de bolas con hasta siete centros. La novedad queda pendiente.

**Siguiente comprobación.** Al pasar a cinco direcciones cada pareja puede tener dos cuadrados pares por bloque. Un ensayo local de patrones en cinco bits confirmó que los recuentos por dirección dejan varias alternativas. No se usa ese ensayo como certificado de cobertura.

## 19 de diciembre de 2026 · Cambiar las salidas de una cara

¿Permitir cuadrados pares que usen las nueve direcciones ya basta para escapar de las restricciones? Si cada pareja da a lo sumo uno dentro del bloque de direcciones implicadas, [una corrección en una cara](proofs/salidas.md) vuelve impares todos los cuadrados. La cuenta de grados y la ecuación de signos lejos de esa cara excluyen 1533. Esto incluye cambiar cualquier subconjunto de las aristas incidentes en un único vértice, aunque el grafo impar del que se parte tenga menos de 1532 aristas.

**Nivel 1.** [Revisión interna](review/2026-12-19-salidas.md) y [control de las tablas](experiments/contraste_salidas.py) con Python. Durante la revisión se detectó una posible duplicación de la cota de los vecinos en la tercera línea. El argumento de los signos con diferencia tres la corrige. Quedan pendientes la revisión de novedad y la verificación externa.

**Siguiente comprobación.** En un candidato tiene que haber cuadrados pares paralelos en posiciones distintas incluso dentro de un bloque. Estudiar cómo se pueden distribuir los cuadrados con dos lados adyacentes, que no afectan directamente a la suma de las desviaciones cuadráticas.

## 19 de diciembre de 2026 · Seis direcciones como mínimo

¿Puede haber 1533 aristas si los cuadrados pares usan cinco direcciones? [No](proofs/cinco.md). Se clasificó la posición de los cuadrados pares en un bloque de cinco bits. Para cada patrón, dos identidades de las columnas verticales permiten sumar desigualdades locales. Cada clase da una cota estrictamente mayor que seis para la suma de las desviaciones de grado.

**Nivel 1.** El [control independiente de los coeficientes](experiments/contraste_cinco.py) se ejecuta con `python3 -B experiments/contraste_cinco.py`. Las 4758 clases cubren 16 533 088 patrones. El mínimo entero fue 735 952 frente a 600 000. La [auditoría](review/2026-12-19-cinco.md) documenta la corrección del prototipo y el contraste de cobertura sin normalizar distancias. La dependencia externa es la cota de Zhou y colaboradores en dimensión ocho. La prioridad sigue pendiente.

**Siguiente comprobación.** Investigar si se pueden controlar los términos mixtos cuando las columnas contienen cuadrados pares. La clasificación de patrones en cinco direcciones ya no basta y no se extrapola su coste a seis o más.

## 19 de diciembre de 2026 · Conservar dos direcciones

¿Puede ganarse una arista dejando intactos dos conjuntos de aristas elegidas por dirección? Al estudiar configuraciones con cuadrados pares entre dos grupos de coordenadas apareció una inversión sin pérdida. En los óptimos impares con una dirección de 174 aristas se puede [invertir el corte exterior al entorno de un cuadrado](proofs/dos-direcciones.md#1-inversión-para-cualquier-óptimo-impar-con-una-dirección-de-174). Aplicado a los grafos de 7736 y 7733 ciclos de seis, produce otros de 7737 y 7742. Hay al menos seis clases distintas de grafos de 1532.

**Nivel 1.** Para cada uno de los seis testigos y sus imágenes por simetrías del cubo hay que quitar aristas en al menos ocho direcciones para mejorar. La [prueba por cargas de cuadrados](proofs/dos-direcciones.md) también determina los empates con dos direcciones conservadas. Se comprobaron los 212 casos ordinarios y cuatro ramas excepcionales con `python3 -B paper/pairs.py` en cuatro segundos. [Revisión interna](review/2026-12-19-dos-direcciones.md). No se ha establecido la novedad.

**Siguiente comprobación.** En un candidato de 1533 tomar una dirección de 169 o 170 aristas. Al menos una cara tiene 682. Estudiar las restricciones de la otra cara sin suponer la coincidencia con ninguno de los seis ejemplos.

## 19 de diciembre de 2026 · Todos los impares de 1531

¿Da más libertad partir de una arista menos? [Todo grafo impar de 1531](proofs/rigidez-1531.md) tiene un único vértice de grado cuatro. Invertir sus nueve aristas da el único óptimo impar del que procede por este cambio. El mismo lema sobre soportes módulo tres recupera la cota de Wang y la rigidez en 1532.

**Nivel 1.** Prueba matemática y [contraste](review/2026-12-19-1531.md) mediante `python3 -B paper/levels.py`. En 84 inversiones se recuperó la lista inicial. Falta establecer la novedad.

**Siguiente comprobación.** Usar la clasificación para limitar las modificaciones que pueden ganar desde un grafo impar cualquiera. Mantener el estudio de las caras de 682 con cuadrados pares.

## 19 de diciembre de 2026 · Al menos 32 cuadrados pares

¿Cuánto debe alejarse de la paridad impar una mejora de 1532? [Necesita al menos 32 cuadrados pares](proofs/treinta-y-dos.md) y al menos seis aristas de diferencia con cualquier referencia impar. Un patrón con hasta treinta se corrige con seis cambios. En el caso límite la geometría fuerza tres cambios con un extremo común incluso al descartar uno de los seis. En la vuelta desde la referencia se usan los grados excepcionales de 1531 y 1532.

**Nivel 1.** Prueba matemática sin la cota externa de 682. La [revisión](review/2026-12-19-treinta-y-dos.md) incluye el contraste de la tabla con `python3 -B experiments/contraste_treinta_y_dos.py`. La prueba excluye también añadir cualquier número de aristas sin retirar ninguna a un grafo impar de grado mínimo al menos tres. Novedad pendiente.

**Siguiente comprobación.** En las caras de 682 estudiar qué ocurre cuando todos sus cuadrados pares tienen una dirección común y cómo afecta a los puentes.

## 19 de diciembre de 2026 · Manuscrito de cuadrados pares

**Nivel 1.** El [manuscrito revisado](paper/README.md) reúne las restricciones generales, las pruebas de las familias especiales y las seis construcciones. El apéndice trata cuatro direcciones sin enumeración de patrones. Para la prueba conjunta de hasta cinco direcciones se añadió al enumerador la única clase con cuatro, de modo que la lista completa pasa de 4758 a 4759 clases. Se conservaron en el paquete los coeficientes enteros para comprobarlos sin volver a optimizar.

Se extrajo el ZIP en una carpeta limpia. Pasaron los controles del [paquete](paper/README.md#reproducción), incluida la lectura independiente de los enteros, los 13 trabajos del proyecto Lean y la compilación del PDF de 20 páginas. No se verificaron en Lean las reducciones combinatorias generales. Queda la revisión humana, la novedad y cualquier decisión de publicación. La pregunta de 1533 permanece abierta.

**Siguiente comprobación.** En una cara de 682 con los cuadrados pares en un corte común, comparar las dos extensiones impares y medir las desviaciones de grado que puede admitir el candidato.

## 19 de diciembre de 2026 · Cuándo una cara se prolonga hasta 1532

**Nivel 1.** Una [cara impar de 682](proofs/extensiones.md) se prolonga a un óptimo impar de 1532 exactamente cuando sus dos grados excepcionales están en posiciones vecinas. En la muestra de 17 a 20 hay 34 de estas caras y diez cuyo máximo impar es 1530. En todo óptimo impar de 1532 los puentes son únicos dadas las dos caras, incluso admitiendo cuadrados transversales pares. La [revisión](review/2026-12-19-extensiones.md) describe la prueba asistida para el caso de trece torneos y el contraste por emparejamiento. En dimensión ocho hay un intercambio posible y reaparece el ejemplo de 682 con doce cuadrados pares.

**Siguiente comprobación.** En una cara extrema con cuadrados pares, acotar los grados y los cambios de puente cuando las dos subcaras de un corte son impares. Quedan abiertas las parejas generales de la ruta A.

## 19 de diciembre de 2026 · Doce y catorce cuadrados pares en una cara de 682

**Nivel 1.** Con [hasta catorce cuadrados pares](proofs/caras.md) solo caben cero, doce o catorce. El último caso procede de añadir dos aristas a un grafo impar de 680. El [control](review/2026-12-19-caras.md) incluye ejemplos con y sin una dirección común a todos los cuadrados pares. Al conservar la cara opuesta de su referencia de 1532, los cuatro casos dan entre 1530 y 1531. Por separado, si una dirección toca todos los cuadrados pares de una cara de 682, hay a lo sumo dos grados excepcionales aunque el número de cuadrados pares sea grande.

**Siguiente comprobación.** En un corte de 169 puentes, permitir cambios simultáneos de las dos caras y estudiar cuánto obliga la cercanía a dos referencias impares. Quedan fuera de la clasificación las caras con más de catorce cuadrados pares.

## 19 de diciembre de 2026 · Los dos lados del corte pueden cambiar

**Nivel 1.** Dos caras de 682, cada una con hasta catorce cuadrados pares, [admiten como máximo 168 puentes](proofs/169.md). En el reparto 682 y 681, gastar uno de los 170 puentes reduce al caso anterior si tampoco se supera el umbral en la cara menor. Por tanto cada corte mínimo de un candidato de 1533 necesita una cara de 682 con al menos dieciséis cuadrados pares o una de 681 con al menos quince. Esto cubre las cuatro construcciones anteriores contra cualquier otra cara de la misma clase. No se ha excluido el caso general.

La [revisión](review/2026-12-19-169.md) contrasta las tablas de pesos con dos normalizaciones diferentes y separa el cierre en Lean de la demostración combinatoria.

**Siguiente comprobación.** Buscar o descartar estructuras de 682 y 681 fuera de estas clases. Comprobar si la reducción se puede extender sin enumerar parejas de caras.

## 19 de diciembre de 2026 · Reproducción del corte mínimo

En la [versión ampliada para revisión](paper/README.md), la sección 6 demuestra la reducción a más de catorce cuadrados pares en una de las caras del corte mínimo. El segundo apéndice trata las extensiones y la unicidad de los puentes. Se volvieron a extraer los materiales en un directorio vacío y pasaron los controles del paquete, los quince trabajos de Lean y la compilación del PDF de 27 páginas. Se mantiene el nivel 1. Novedad y revisión humana pendientes.

**Siguiente comprobación.** En dimensión ocho, separar los cambios que siguen dentro de las caras ya descartadas de aquellos que permiten más de catorce cuadrados pares.

## 19 de diciembre de 2026 · Una cara con veinte cuadrados pares

**Nivel 1.** Construida una cara de 682 que solo tiene grados cinco y seis. Los veinte cuadrados pares son dieciocho con lados adyacentes y dos con lados opuestos. [Clasificación y prueba](proofs/veinte.md) para todas las caras de 682 con hasta veinte. Siguen sin bastar dos de ellas para 169 puentes. En la otra distribución de un corte mínimo se ha excluido también el caso de quince en la cara de 681. La [revisión](review/2026-12-19-veinte.md) distingue la exploración con SAT, la comprobación exhaustiva local y la prueba de compatibilidad.

**Siguiente comprobación.** Buscar una restricción que se aplique a cambios de tamaño arbitrario aprovechando la posición de las caras en varios cortes a la vez. Sigue abierta la existencia de 1533.

## 19 de diciembre de 2026 · Siete caras de una vez

**Nivel 1.** [Siete direcciones con una cara impar en cada una](proofs/siete-caras.md) descartan 1533 sin exigir ningún tamaño para las caras. En particular, en un candidato cada cuadrado debe tener otro disjunto de paridad par. La [auditoría](review/2026-12-19-siete-caras.md) incluye el recorrido de 24 321 referencias locales y la comprobación de las identidades en doce grafos.

**Siguiente comprobación.** Estudiar el caso de seis direcciones y buscar una forma de limitar la masa exterior con independencia del número de caras impares. Quedan fuera del argumento los grafos donde ambas caras de muchas direcciones tengan cuadrados pares.

**Extensión del mismo día, nivel 1.** Se ha descartado incluso que todos los cuadrados pares toquen [una familia de cuadrados a distancia mutua al menos tres](proofs/siete-caras.md#6-varios-cuadrados-separados). El cálculo de la tabla local se comparte con el caso de uno solo. El argumento controla el posible solapamiento entre las capas de distintos cuadrados.

## 19 de diciembre de 2026 · Reproducción de las dos nuevas restricciones

El [manuscrito](paper/README.md) incorpora las restricciones de los cortes de 169 y 170 puentes en la sección 6 y la de los cuadrados separados en la sección 7. Desde una extracción limpia pasaron los programas del archivo, la comprobación de los 4759 certificados, las quince tareas de Lean y la compilación del PDF de 32 páginas. Sigue en nivel 1. No se ha realizado ningún envío.

**Siguiente comprobación.** Buscar una restricción que se aplique a configuraciones con muchos cuadrados pares, incluidas las que no están confinadas cerca de una cara.

## 19 de diciembre de 2026 · Cuántos cuadrados pares se compensan

**Nivel 1.** Al sumar los signos de los caminos de dos pasos, cada cuadrado par aporta una unidad con signo en cada esquina. [Con 1533 aristas, la suma de valores absolutos en cada clase de paridad es al menos ocho](proofs/compensacion.md). Con 1534 es al menos doce. Una [construcción de 1528 con 320 cuadrados pares](review/2026-12-19-compensacion.md) da cero en cada vértice. La prueba combina los vecinos únicos del soporte módulo tres de las desviaciones de grado con la cota de 682 por cara. Se comprobaron los signos directamente en los cuadrados y el lema de vecinos en las cinco primeras dimensiones.

**Siguiente comprobación.** Relacionar el desequilibrio con los grados en las aristas ausentes. La descomposición en cuatro caras impares de dimensión siete deja margen en la primera desigualdad de normas. Falta aprovechar la compatibilidad de los puentes.

## 19 de diciembre de 2026 · Los grados siete, ocho y nueve

**Nivel 1.** Una arista ausente desde un grado siete que solo tenga vecinos elegidos de grado al menos seis satura 28 ternas al contar estrellas en el otro extremo. [La cuenta](proofs/grados-altos.md) fuerza un grado inferior a seis en tres pasos o un cuadrado de lados opuestos junto a un vecino. El [control de radio dos](review/2026-12-19-grados-altos.md) demuestra que la distancia importa. Se obtuvo el argumento al investigar 323 casos exploratorios y se eliminó la dependencia del cálculo.

**Con 1534 aristas** no hay grado nueve por el excedente no utilizable en el reparto entre cuadrados. Un grado ocho requiere más cuadrados vacíos que de lados opuestos. Si no hay ninguno de esos dos tipos quedan solo los perfiles $(0,8,500,4)$ y $(1,5,503,3)$, contando grados cuatro a siete. Son restricciones y no ejemplos.

**Siguiente comprobación.** Relacionar las posiciones de estos grados con las caras de 682 que se necesitan en varias direcciones a la vez. Sigue abierta la mejora de 1532.

**Línea lateral.** Se anotó la [traslación de peso tres](rutas/side-quest-traslacion-tres.md). Dos solucionadores devuelven insatisfacible en 206 casos con la hipótesis adicional de que no haya cuadrados vacíos ni de lados opuestos. No se ha certificado aparte la refutación. Para extenderla habría que sustituir el argumento que localiza una bola con pocos grados excepcionales. La siguiente jugada general se mantiene.

**Manuscrito.** Se incorporaron [las pruebas de grados altos y de compensación](paper/local.tex) y sus dos controles a la [entrega reproducible](paper/README.md). Al extraer el ZIP en un directorio nuevo pasaron los controles, las 15 tareas de Lean y la compilación del PDF de 36 páginas. El ensayo lateral de simetría no interviene en las pruebas. Nivel 1, con la pregunta general pendiente.

## 19 de diciembre de 2026 · Proyecciones binarias

**Nivel 1.** Con 1534 aristas y $Z-O\le1$ los cuadrados pares usan al menos ocho direcciones. Si $Z\le O$, una dirección en la que todos los cuadrados sean impares tiene 172 aristas y empareja en el cubo los vértices de grado impar. El [argumento](proofs/proyecciones.md) aplica la adyacencia binaria a los puentes. Se obtiene una palabra en el núcleo de la misma adyacencia. Las palabras de peso doce sitúan todos los defectos en los vecinos de dos centros, incompatible con la distribución por caras cuando la norma es doce.

**Contraste.** [Revisión independiente de los recuentos](review/2026-12-19-proyecciones.md) sobre 1 792 858 soportes normalizados, diez perfiles y las identidades en 108 cortes. La demostración no requiere cómputo. Queda estudiar las proyecciones con 1533, donde los recuentos de direcciones inactivas son impares.

## 19 de diciembre de 2026 · Siete direcciones con 1533

**Nivel 1.** Si los cuadrados vacíos no exceden a los de dos lados opuestos, con 1533 aristas los cuadrados pares usan al menos siete direcciones. El [argumento](proofs/siete-direcciones.md) combina la proyección binaria con una identidad matricial para los signos en columnas de ocho vértices. La identidad proviene de la simetría de un producto con la traspuesta. Las direcciones restantes pueden tener cuadrados de cualquier tipo.

**Comprobaciones.** [Verificador entero](paper/wedge.py) y [segundo cálculo](review/2026-12-19-siete-direcciones.md) por matrices. Sobreviven once parejas de correcciones. Diez contradicen la cota de 682 en caras de ocho bits y la restante contradice un grado siete. Pendiente tratar los casos con más cuadrados vacíos y el caso de menos direcciones inactivas.

**Reproducción.** Se añadió la [sección de las proyecciones](paper/projection.tex) al manuscrito, con los dos verificadores en el [paquete de revisión](paper/README.md). Al extraerlo en un directorio nuevo se reprodujeron las pruebas de cálculo, los 4759 certificados, las 15 tareas de Lean y la compilación del PDF de 39 páginas. La sección de proyecciones se comprueba por razonamiento matemático y, en el caso de 1533, por la tabla de matrices. No está formalizada en Lean.

## 19 de diciembre de 2026 · Simetrías con vértices fijos

**Nivel 1.** Quedan excluidas [todas las involuciones con algún vértice fijo, las traslaciones de peso uno o dos y el giro de siete bits](proofs/simetrias-fijas.md) para cualquier mejora de 1532. La última exclusión cuantifica el excedente del reparto de grados en los dos cuadrados fijos. Las pruebas no necesitan búsqueda. [Revisión y contraste de órbitas](review/2026-12-19-simetrias-fijas.md).

**Alcance.** Con una simetría de orden dos que incluya desplazamientos sin puntos fijos hay que revisar qué aristas pueden intercambiar extremos. Quedan por estudiar las órbitas de un giro de cinco bits y, en general, los candidatos sin simetría. No se ha ampliado el barrido de cortes.

## 19 de diciembre de 2026 · Las referencias de 1530

**Nivel 1.** La [clasificación de los grafos impares de 1530](proofs/rigidez-1530.md) da tres tipos. Una doble inversión desde un único óptimo de 1532, dos grados nueve o dos grados ocho a distancia tres obtenidos del caso anterior. El argumento nuevo excluye dos soportes unitarios de dieciocho puntos por un recuento de caminos positivos de longitud tres.

**Consecuencia en las caras.** Con dos excepciones de grado cuatro a distancia tres, cinco o siete en una cara impar de 682, el máximo impar de la extensión es 1530 y hay respectivamente cuatro, una o una extensiones. [Contraste con seis óptimos y cuatro testigos del tercer nivel](review/2026-12-19-1530.md). La comprobación de las extensiones usa los vectores módulo tres y cabe en unos segundos. No cubre la elección arbitraria de una cara opuesta con cuadrados pares.

## 19 de diciembre de 2026 · Cuarenta cuadrados pares

**Nivel 1.** Usando la estructura del nivel 1531 se [descartan siete cambios o menos desde cualquier grafo impar](proofs/ocho-cambios.md), sin limitar el número de cuadrados pares. Combinando la distancia, las correcciones y el teorema de los cuadrados separados, [hacen falta al menos 40 cuadrados pares](proofs/cuarenta.md). El nuevo recuento usa grados y vecinos comunes en el grafo de los cambios. [Revisión y control de tablas](review/2026-12-19-cuarenta.md).

**Siguiente comprobación.** En las referencias de 1530 una mejora necesita al menos tres retiradas. Estudiar si las listas admiten esa frontera o si deben ser más. Las cotas superiores e inferiores generales siguen en 1534 y 1532.

**Reproducción.** [Manuscrito y paquete](paper/README.md) actualizados con el límite de cuarenta y la clasificación de 1530. En un directorio nuevo se reprodujeron los controles de los ejemplos, los 4759 certificados, las quince tareas de Lean y la compilación del PDF de 45 páginas. Las dos pruebas nuevas son argumentos matemáticos en el texto, con las dependencias de cálculo que se detallan en él.

## 19 de diciembre de 2026 · Tres retiradas

**Nivel 1.** Una mejora a 1533 desde un grafo impar de 1530 o de 1531 [requiere al menos cuatro retiradas](proofs/tres-retiradas.md). La prueba usa las coincidencias que pueden tener las listas de cuadrados que cerraría cada adición. A partir de 1530 hacen falta también siete adiciones y desde 1531 seis. [Control directo en 929 referencias](review/2026-12-19-tres-retiradas.md), independiente del argumento sobre las coincidencias.

**Siguiente comprobación.** Las exclusiones locales siguen dejando fuera a los candidatos alejados de toda referencia impar. Volver a las condiciones de las caras extremas sin limitar por adelantado el tamaño del cambio.

## 19 de diciembre de 2026 · Dos direcciones frente a siete

**Nivel 1.** Si todos los cuadrados pares tienen dos lados contiguos y usan una de dos direcciones verticales y una de las otras siete horizontales, [no caben 1534](proofs/diagonales.md). Se proyectan los grados impares por las dos diagonales de cada columna y se suman los desequilibrios de los cuadrados pares en ella. Con 1534 se necesitarían dos grupos de tres parejas incompatibles con la suma de grados en las aristas verticales. [Revisión y contrastes](review/2026-12-19-diagonales.md).

**Para 1533** queda una bola de radio uno en una proyección diagonal y la otra vacía. La identidad de las filas horizontales obliga a tener desviaciones en cada diagonal y en cada paridad horizontal. Estudiar la distribución de las diez unidades de norma además de las ocho exigidas por la bola. Las demás distribuciones de cuadrados pares siguen abiertas.

## 19 de diciembre de 2026 · La bola de ocho puntos

**Nivel 1.** En la partición de dos direcciones frente a siete, [también quedan excluidas 1533](proofs/diagonales.md#6-la-bola-de-ocho-puntos) si todos los cuadrados pares tienen dos lados contiguos y cruzan los dos grupos. Las sumas por mitad dejan una congruencia módulo seis. Al repartir la norma sobrante, los cinco incrementos deben cubrir las siete direcciones. [Dos enumeraciones con órdenes distintos](review/2026-12-19-diagonales.md#la-bola-y-el-caso-de-1533) descartan los perfiles, en torno a uno y cuatro segundos respectivamente.

**Siguiente comprobación.** Examinar qué restricciones de las sumas por mitad sobreviven sin la partición. La respuesta para un grafo general de 1533 sigue abierta.

## 19 de diciembre de 2026 · Seis direcciones horizontales

**Nivel 1.** Si todos los cuadrados pares tienen dos lados contiguos elegidos, con 1534 [no bastan tres direcciones para tocarlos todos](proofs/seis-horizontales.md). La suma por columna funciona aunque haya cuadrados pares dentro de ella. Entre 50 313 distribuciones de norma queda una sola forma para las seis columnas marcadas. Las condiciones de grado y de signos en su entorno son contradictorias. [Certificado local y revisión](review/2026-12-19-seis-horizontales.md).

**Siguiente comprobación.** En 1533 con dos direcciones que tocan todos los cuadrados pares de lados contiguos, permitir también cuadrados pares entre esas dos direcciones. La proyección de la columna completa sobrevive, pero se pierde la condición separada de cada diagonal.

## 19 de diciembre de 2026 · Volver a construir 1533

**Revisión del rumbo.** La última jugada propuesta preguntaba por otra exclusión parcial. Las restricciones ya verificadas se conservan en [B](rutas/descartar-1534.md) y [C](rutas/descartar-1533.md#resultados-parciales). El ensayo de [dos direcciones](rutas/side-quest-dos-direcciones.md) se interrumpe con casos pendientes. El mejor testigo sigue en 1532.

**Plan de A.** Construir parejas de caras y recuperar sus puentes. La [fórmula del emparejamiento](proofs/mitades.md#con-las-mitades-fijas) mide el resultado por el tamaño del grafo reconstruido. El barrido por cambios de corte conserva dos caras impares a cualquier distancia. Para salir de esa familia, probar primero caras de 681 obtenidas por intercambio de aristas que no puedan volver a 682 mediante una sola adición. Comprobar si con la cara opuesta se consiguen los 170 puentes.

## 19 de diciembre de 2026 · Parejas con una cara de 681

**Pregunta.** ¿Podemos obtener 170 puentes al emparejar caras de 681 con las de 682 de los dos testigos con dos cortes de 172? El [ensayo](experiments/intercambios_681.py) parte del corte de 168 de [Bil812](experiments/bil812/q9b_spin_6.txt) y del [otro testigo](experiments/testigos_directos.py). Invertir las ocho aristas de un vértice de grado cuatro conserva el tamaño y la paridad de cada cuadrado. Repetimos mientras aparezcan caras distintas, en ambas mitades. En una de ellas añadimos una arista que completaría dos cuadrados y retiramos un lado de cada uno. Exigimos que cada ausencia cierre un cuadrado al reponerla.

**Nivel 1, ensayo local.** Con `python3 -B experiments/intercambios_681.py` desde esta carpeta, Python 3.15.3, se reproducen 77 caras maximales de 681 con al menos 17 cuadrados pares. Entre las 616 parejas, siete alcanzan 167 puentes y ninguna más. En la primera se conserva la cara baja del bit 1 de Bil812. Tras borrar el bit, en la alta se invierte el vértice 8, se añade $(8,9)$ y se retiran $(8,10)$ y $(9,73)$. El programa imprime los puentes y 89 aristas comunes disjuntas. Se comprueban los 4608 cuadrados de cada reconstrucción y los vecinos comunes de los siete mejores grafos. Cada uno tiene **1530** aristas y veinte cuadrados pares.

**Límite del ensayo.** Los conjuntos de puentes devueltos dan a lo sumo 38 cuadrados pares en los grafos reconstruidos. El emparejamiento certifica el tamaño máximo de cada conjunto de puentes, sin afirmar unicidad ni acotar la paridad de otras elecciones. La próxima construcción variará las aristas de ambas caras y de los puentes con el objetivo de alcanzar 1533 y [al menos cuarenta cuadrados pares](proofs/cuarenta.md).

## 19 de diciembre de 2026 · 1532 con 320 cuadrados pares

**Nivel 1.** La [construcción](proofs/testigo-320.md) y la [lista](experiments/testigo_320.txt) alcanzan 1532. Es el primer empate de esta búsqueda con cuadrados pares en **todas** las caras de dimensión ocho. La [cota inferior conocida](literature.md#pregunta-y-cotas) sigue igual.

**Cómo salió.** Tomamos el patrón de cuadrados pares de una cara de 680 del [ejemplo de 1528](paper/balance.py). Al buscar una cara de 682, impusimos paridad impar en los demás cuadrados, un lado de cada dirección en los pares, y grados cinco o seis salvo hasta dos cuatros o sietes. Una consulta de satisfacibilidad con CaDiCaL 1.9.5 mediante python-sat 1.9.dev27 dio una cara de 682 con 192 cuadrados pares. La extensión del bit 8 coloca los puentes en los 170 grados bajos y modifica la cara opuesta en 64 aristas. El certificado permite prescindir por completo del solucionador.

**Contrastes.** Coinciden la extensión por una cara y el cambio en seis capas. La lista tiene 624 cuadrados con un lado, 320 con dos contiguos y 3664 con tres. Ninguna pareja de vértices tiene más de un vecino común. Lean 4.37.1 verificó la lista y las máscaras en una copia limpia con los siete controles de `Hipercubo.Comprobacion` y únicamente `propext` y `Classical.choice` entre los axiomas declarados. En el corte 2 los 88 pares disjuntos certifican 168 puentes. Cada cara tiene 682 aristas y 120 cuadrados pares. En los nueve cortes se alcanza el máximo para la pareja dada.

**Siguiente comprobación.** En esta lista `paper/balance.py` da compensación cero en cada vértice. Variar las capas para conseguir [desequilibrio](proofs/compensacion.md) y una arista más. La condición de victoria sigue en 1533.

## 19 de diciembre de 2026 · 169 puentes y dos conflictos

**Pregunta.** ¿Podemos ganar un puente en una pareja de caras de 682 con cuadrados pares? Las variaciones por capas volvieron a dar empates en 1532 con compensación cero. Buscamos entonces un cambio que deje elegir 169 puentes y medimos su coste interior.

**Construcción.** En el [testigo de 320](proofs/testigo-320.md) invertimos las aristas del corte de los vértices 109, 301, 333, 381, 364, 365, 367 y 493. El nuevo punto de partida tiene 1532 aristas. Al borrar el bit 3, las dos caras tienen 682 aristas, 414 comunes y 88 comunes disjuntas. De las 88 posiciones sin puente, las dos con menos vecinos entre los puentes en el grafo común son 53 y 189. La primera tiene vecinos 49 y 181. La segunda tiene 181 y 188.

Retiramos el puente 181 y colocamos los de 53 y 189. Quedan dos conflictos, $(49,53)$ y $(188,189)$. Para cada uno elegimos en qué cara quitar su copia. Esto produce cuatro grafos de 1531 aristas. Si quitamos una en cada cara, las caras tienen 681 aristas y 127 cuadrados pares cada una. La [masa del desequilibrio](proofs/compensacion.md) vale 24 en cada paridad. Se cumple esa condición necesaria para mejorar, pero faltan dos aristas.

**Nivel 1.** Con Python 3.15.3, ejecutar `python3 -B experiments/puentes_169.py` desde esta carpeta. El [programa](experiments/puentes_169.py) comprueba los 4608 cuadrados, los vecinos comunes y el emparejamiento de 87 aristas frente a 169 puentes. En las dos parejas de 681, cada cara admite una sola adición. Al reponer cualquiera de ellas o las dos, los nuevos emparejamientos certifican un máximo de 168 puentes. La mejor reconstrucción sigue en 1532. Esto solo mide adiciones directas a estas parejas.

**Siguiente comprobación.** Reconstruir ambas caras permitiendo sustituciones interiores. Con los 169 puentes prefijados, cada arista entre dos posiciones de puente puede aparecer en una cara como máximo. Verificar el total resultante antes de conservar un candidato.

## 19 de diciembre de 2026 · Definición formal de la ruta A

**Pregunta.** ¿Qué prueba exactamente el validador para una lista cualquiera? La [proposición abierta](lean/Hipercubo/Solucion.lean) es `RutaA := ∃ E, EsSolucion 1533 E`. El tamaño es un mínimo y el grafo se define mediante pares sin repetir en el cubo. La ausencia de ciclos simples de cuatro vértices se enuncia con la relación simétrica de adyacencia.

**Nivel 1.** Para listas en orden estricto, `caracterizacion` prueba la equivalencia del validador con esa definición para cualquier umbral. La [revisión y los controles](review/2026-12-19-solucion.md) cubren la lista de Bil812, la de dieciséis y la de 320 cuadrados pares. Las tres dan 1532. Lean rechaza el recuento inflado a 1533 y cuatro listas defectuosas. El resultado depende solo de los axiomas habituales declarados en la revisión. Queda por comparar la formalización con otras existentes.

**Estado de la construcción.** Los ensayos de reconstrucción con los 169 puentes no han mejorado el ejemplo de 1531. El máximo acreditado para la ruta sigue en 1532. Ninguno de estos ensayos establece el óptimo global. La próxima comprobación es construir a la vez dos caras y sus puentes permitiendo cambiar las posiciones que provocaban los dos conflictos. El objetivo sigue siendo una lista que satisfaga `EsSolucion 1533`.

## 19 de diciembre de 2026 · Piezas de siete dimensiones

**Ruta A.** ¿Permite intercambiar una cara de siete dimensiones y sus enlaces alcanzar 1533? Los intentos con representantes del catálogo de Minamoto y tres caras fijas no mejoraron 1532. Son exploratorios. La siguiente comprobación es construir la cara y sus dos conjuntos de enlaces a la vez sin restringir la cara a ese catálogo.

**Resultado lateral de nivel 1.** Dos grafos de 1532 contienen [cuatro caras de 304 en órbitas ausentes del catálogo](rutas/side-quest-caras-304.md). La comprobación cubre las 19 866 entradas. Es independiente del número de órbitas comunicado por el autor. El estudio en siete dimensiones queda aparcado.

## 19 de diciembre de 2026 · Cruce de 525 caras de 682

**Pregunta.** ¿Podemos elegir dos de estas caras y colocarlas de manera que admitan 169 puentes? El [generador](experiments/cruzar_682.py) usa la lista de Bil812 y cinco variaciones del [cambio en seis capas](proofs/testigo-320.md#un-cambio-en-seis-capas). En los dos vértices adyacentes de grado ocho se elige el de mayor índice. Se invierte el corte de ese centro y sus siete vecinos elegidos de grado cinco. Se pierden siete aristas en el centro y una por hoja al sumar las inversiones individuales, pero las siete interiores se conservaron y hay que devolver catorce. El centro y su anterior vecino por la única ausencia son la siguiente pareja. En estos ejemplos la lista vuelve al comienzo tras ocho pasos en un caso y 240 en los demás.

Tras mover un centro al origen, ordenamos los ejes por incidencias a cada distancia y deshacemos empates con los grados y el índice original. Conservamos la menor lista sobre los dos centros. Verificamos los 4608 cuadrados de cada una de las 57 listas distintas. De sus cortes extraemos 426 caras de 682 con una normalización similar. El origen se elige entre los grados distintos de cinco y seis. Una sola ronda de añadir una arista bloqueada por un único cuadrado y quitar otro lado de ese cuadrado da 99 caras más. Estas cifras cuentan listas normalizadas y pueden incluir isomorfismos.

**Filtros del [cruce](experiments/cruzar_682.cpp).** Para cada pareja sin orden, incluida la repetición, permitimos permutar ocho bits y trasladar por XOR. Basta conservar las colocaciones compatibles con 1533, pues si hubiera más de 169 puentes se podrían quitar los sobrantes.

- En cada eje la suma debe alcanzar 169 por la [cota de 682](proofs/mitades.md#qué-mitades-merece-la-pena-buscar). Si ni siquiera emparejar los recuentos menores con los mayores lo permite, los $k$ menores de una cara no tienen $k$ compañeros suficientes en la otra para algún $k$.
- Marcamos en cada cara los vértices de grado al menos seis. Cada posición con marcas distintas fuerza un vértice de grado final distinto de seis, con puente o sin él. Hay [a lo sumo 64](proofs/grados.md). Agrupar por marcas y recuentos solo comparte estos dos filtros.
- En la intersección se buscan caminos aumentantes hasta encontrar 89 pares o agotar el lado de paridad par. A partir de 89 no se puede ni empatar. Para cada resultado menor, Python reconstruye las caras, los puentes y el [certificado de optimalidad](proofs/mitades.md#con-las-mitades-fijas). Contrasta también los 4608 cuadrados y los vecinos comunes.

**Nivel 1, ensayo local.** 222 grupos, 16 521 986 colocaciones tras los filtros y 57 con 88 pares. Ninguna con 87 o menos. Se reconstruyen 57 grafos de 1532, sin afirmar que sean todos los empates posibles. En cada uno, al retirar por separado cada arista del emparejamiento todavía existen 88 pares. Quitar una arista ajena al emparejamiento también los conserva. Por tanto, en **esas 57 colocaciones**, quitar dos aristas interiores y añadir una deja al menos 87 pares y a lo sumo 169 puentes. Harían falta 170.

Reproducción desde la carpeta del problema, en un núcleo local con Python 3.15.3 y Apple Clang 21.0.0. La ejecución completa tardó 33 segundos. El cruce tiene un límite de 60 segundos. Cada fila indica los dos índices desde cero, las discrepancias de grado, el tamaño del emparejamiento, la traslación y las imágenes de los ocho ejes de la segunda cara.

~~~sh
mkdir -p experiments/resultados_ruta_a/cruces
cd experiments
c++ -std=c++20 -O3 -Wall -Wextra -Wpedantic cruzar_682.cpp -o resultados_ruta_a/cruces/cruzar
python3 -B cruzar_682.py resultados_ruta_a/cruces/cruzar
~~~

**Siguiente comprobación.** Construir directamente la segunda cara a partir de las restricciones de los puentes y de la primera, sin exigir que esté entre las 525. Los umbrales de la [ruta A](rutas/construir-1533.md) siguen pendientes.

## 19 de diciembre de 2026 · Certificado exacto de la ruta A

**Nivel 1.** ¿Limitarse a listas ordenadas de 1533 aristas deja fuera alguna solución? [`extraer` y `rutaA_iff`](lean/Hipercubo/Solucion.lean) demuestran que toda solución de al menos 1533 da un certificado de ese tamaño exacto y que todo certificado aceptado da una solución. Esta vez el enunciado de la equivalencia no presupone que la lista inicial esté ordenada. Se repitieron los [tres controles en limpio y el rechazo de la declaración falsa](review/2026-12-19-solucion.md#reproducción-del-19-de-diciembre-de-2026) con Lean 4.37.1. Ambos teoremas usan solo `propext`, `Classical.choice` y `Quot.sound`.

**Estado.** La condición de victoria está formalizada. El máximo construido sigue en 1532. Seguimos buscando dos caras con suficientes puentes en una misma colocación.

## 19 de diciembre de 2026 · Construir caras desde siete dimensiones

**Pregunta.** ¿Podemos obtener las dos caras de la ruta A con suficientes puentes si elegimos primero una pieza de siete dimensiones? Fijadas una cara $F$ y las posiciones $S$ de sus puentes, la opuesta debe omitir $F[S]$, las aristas de $F$ con ambos extremos en $S$. En las demás posiciones basta romper cada cuadrado que siga completo. Para alcanzar 1533 desde 682 hay que dejar 682 aristas en la cara opuesta con 169 puentes, o 681 con 170.

**Construcción comprobada, nivel 1.** El [archivo de datos](experiments/levantar_682.txt) da 82 caras de 682, de las que 57 llevan además una extensión concreta de 1532. El [programa](experiments/levantar_682.py) comprueba las caras, los 4608 cuadrados y los vecinos comunes de las extensiones y contrasta sus puentes con un emparejamiento. En las 57 se alcanza el máximo para esas caras en esa posición. Son 43 sumas de 682 + 680 + 170 y 3 de 682 + 678 + 172 sin cuadrados pares, más 11 de 682 + 680 + 170 con 240 cuadrados pares.

Cada fila tiene cuatro enteros hexadecimales, con un guion en el último campo si solo guardamos la cara. Numeramos desde cero las aristas $(u,v)$ con $u<v$ en orden lexicográfico, y los bits desde el menos significativo.

1. Los dos primeros campos seleccionan dos grafos en $Q_7$. El primero tiene 304 aristas. El tercero indica sus puentes por vértice. Al unirlos sale una cara de 682.
2. En la cara de 682 normalizada por [`etiqueta`](experiments/cruzar_682.py), elegimos puentes en todos los vértices de grado a lo sumo cinco. Copiamos la cara en el corte de esos vértices y la complementamos en el resto. El último campo indica qué aristas de $Q_8$ hay que invertir en esa copia antes de unirla. El cero deja intacta la copia.
3. Tras normalizar las 57 listas de nueve dimensiones quedan 54. Sus cortes aportan 445 caras de 682 adicionales. Junto con las [525 de partida](#19-de-diciembre-de-2026--cruce-de-525-caras-de-682) y las 82 nuevas tenemos **1052 caras de 682 en órbitas distintas del cubo**.

**Cómo distinguir las órbitas.** Para cada origen de grado distinto de cinco y seis, en cada eje contamos los vértices que tienen elegida la arista de ese eje por distancia al origen y grado. Solo usamos los orígenes donde los ocho perfiles son distintos. Los llevamos a cero, ordenamos los ejes por esos perfiles y tomamos la menor lista de máscaras de incidencia. Una simetría del cubo permuta los orígenes admisibles y sus ejes, de modo que deja invariante esa lista mínima. Todas las caras tienen algún origen admisible y las 1052 listas mínimas son distintas. No se afirma que sean todas las órbitas posibles.

**Reproducción.** Desde la carpeta del problema ejecutar `python3 -B experiments/levantar_682.py` con Python 3.15.3, sin dependencias externas. Tardó tres segundos. En un contraste separado se recorrieron los pares de vecinos de cada vértice de las 1052 caras y ningún par se repitió dentro de una cara. Se reprodujo el mismo representante tras permutar ejes y trasladar por XOR en 151 caras. Las 82 de la primera etapa tienen 0, 12, 14, 144, 156 o 206 cuadrados pares, con frecuencias respectivas 52, 13, 1, 11, 4 y 1.

**Procedencia.** Las primeras 68 filas parten de subcaras de las 525 iniciales. En las últimas 14 el primer grafo procede de las entradas 35, 113, 114, 144 y 163 de la primera parte del [catálogo de Minamoto](rutas/side-quest-caras-304.md#reproducción), contando desde uno. Corresponden a las filas 69–71, 72–77, 78, 79 y 80–82. Para descubrir las caras se usó CaDiCaL 1.9.5 mediante python-sat 1.9.dev27, con grados cinco y seis salvo dos excepciones, sin cuadrados vacíos ni de lados opuestos. Para completar la cara opuesta se minimizó con HiGHS el número de aristas que romperían los cuadrados restantes. Las listas guardadas permiten verificar los resultados sin confiar en esos métodos.

**Alcance de las búsquedas.** Los ensayos de unión por una subcara común de siete dimensiones, de cambio de enlaces y de cruces con las nuevas caras volvieron a dar como máximo 1532. En una muestra de caras de 681 obtenidas por dos bajas y un alta, restringida a ejes de al menos 170 aristas y a lo sumo 18 discrepancias de grado, se alcanzaron 167 puentes. Son exploraciones sin certificado de cobertura. No se ha cruzado exhaustivamente la colección de 1052 y tampoco se ha clasificado el conjunto de caras de 682.

**Siguiente comprobación.** En las extensiones guardadas se eligen todos los puentes por grado. Variar esa elección al construir la cara opuesta, empezando por la cara de 206 cuadrados pares de la primera fila. Medir el total del grafo y conservar una lista si supera 1532.

## 19 de diciembre de 2026 · La cara de 206 y el falso 1533

**Pregunta.** ¿Qué se gana al variar los puentes de la primera de las [82 caras](#19-de-diciembre-de-2026--construir-caras-desde-siete-dimensiones)? Partimos de las posiciones de grado a lo sumo cinco. Quitamos 0, 1, 2 y 4 y añadimos 32, 64 y 128. Con esos 169 puentes construimos una cara opuesta de 679. Al cambiar las aristas de cinco vértices pares (0, 12, 264, 394 y 396) recuperamos 1532.

| Grafo | Corte por el bit 8 | Mínimo entre los nueve ejes | Cuadrados de dos lados |
|---|---:|---:|---:|
| Inicial | 682 + 679 + 169 = 1530 | 168 | 354 |
| Tras cinco cambios de estrella | 682 + 680 + 170 = 1532 | 168 | 320 |

El segundo grafo ya estaba en el [banco de partida](experiments/cruzar_682.py), tras permutar y trasladar los vértices. El [verificador](experiments/estrellas_206.py) lo reconstruye y deshace las siete altas y cinco bajas para obtener el primero. Comprueba los 4608 cuadrados, los vecinos comunes, la cara de origen y el máximo de puentes para cada pareja fija.

**Por qué apareció 1533.** Cada arista pertenece a un único extremo de paridad par. En cada uno de esos vértices $x$ elegimos una estrella, el conjunto $D_x$ de direcciones que usamos. Un cuadrado se completa si sus dos extremos pares eligen ambos las dos direcciones del cuadrado. Permitimos cambiar las estrellas de los 78 vértices pares a distancia cero o dos de alguno de los centros 0, 264 y 270. El resto de las estrellas pares fija 1068 aristas.

La relajación lineal reparte la elección de cada vértice entre varias estrellas. Las filas F del [certificado](experiments/estrellas_206.txt) dan el vértice y dos máscaras de nueve bits, cada una con peso $1/2$. En 58 vértices son distintas. Su suma de grados esperados es 1533 contando las aristas fijas. Para cada cuadrado la suma de las probabilidades de elegir sus dos direcciones en los extremos pares es a lo sumo uno. Pero **17 caras de dimensión tres** dan una suma mayor que uno para la elección de sus tres direcciones. Dos estrellas completas de una misma paridad en esa cara cerrarían un cuadrado, por la [cuenta de estrellas](proofs/grados-altos.md#1-estrellas-cerca-de-un-vértice). Es imposible realizar esa mezcla.

**Máximo exacto con esas estrellas fijas, nivel 1.** Las filas P indican los dos extremos pares de un cuadrado y un peso entero positivo. Las C indican el vértice mínimo de una cara de dimensión tres, la máscara de sus direcciones y el peso. Cada figura cobra su peso a cada estrella libre que elija todas sus direcciones dentro de la figura. En un grafo válido puede cobrarlo una sola vez como máximo.

En cada vértice libre $x$ enumeramos las 512 máscaras y descartamos las que cerrarían un cuadrado con una estrella fija. Quedan 13 604 opciones entre todos los vértices. Sea $B_x$ el máximo de $48|D_x|$ menos los pesos cobrados a esa estrella. Al sumar y devolver como máximo una vez cada peso resulta

$$48|E|\le 48\cdot1068+\sum_x B_x+\sum p=48\cdot1068+18482+3790=48\cdot1532.$$

La segunda fila de la tabla alcanza la cota. Para mejorar hay que cambiar al menos una de las otras 178 estrellas pares de este grafo. Esta prueba local no se aplica a una construcción arbitraria.

**Reproducción.** Ejecutar `python3 -B experiments/estrellas_206.py` desde la carpeta del problema. Solo requiere la biblioteca estándar de Python. Se comprobó con 3.15.3 y se rechazaron ocho alteraciones de los datos, incluida la supresión de los nueve pesos de caras tridimensionales. Los puntos y pesos se obtuvieron por programación lineal con HiGHS. La comprobación de la cota usa enteros.

**Siguiente comprobación.** En todo grafo de 1533 cada eje tiene al menos 169 aristas por la [cota en ocho dimensiones](proofs/mitades.md#qué-mitades-merece-la-pena-buscar). Las 57 extensiones anteriores tienen un eje con 168. Los cuatro [grafos de 1531](experiments/puentes_169.py) ya tienen al menos 169 en cada uno. Reconstruir en torno a estos últimos imponiendo los nueve mínimos durante la búsqueda.

## 19 de diciembre de 2026 · Construir desde las dos regiones de 256 vértices

**Pregunta.** ¿Podemos conservar al menos 169 aristas en cada eje y alcanzar 1533 sin fijar las dos caras de un corte? Ese mínimo es necesario porque las dos caras de cualquier eje tienen [a lo sumo 682 aristas cada una](proofs/mitades.md#qué-mitades-merece-la-pena-buscar). En los 57 ejemplos de la [construcción desde siete dimensiones](#19-de-diciembre-de-2026--construir-caras-desde-siete-dimensiones) hay un eje con 168.

### Estrellas compatibles

El [generador](experiments/mezclar_estrellas.py) recorre las 240 posiciones del [ciclo que parte del ejemplo de 320](experiments/puentes_169.py) conservando las etiquetas. En 90 posiciones, dos vértices sin puente del eje mínimo tienen solo dos conflictos cada uno y comparten un vecino con puente. En cada posición podemos añadir uno de sus puentes o añadir ambos retirando el común. Quedan dos conflictos. Al eliminar en cada uno una de las dos copias de su arista interior salen cuatro grafos por elección.

**Nivel 1.** Hay 1080 listas distintas de 1531 aristas. Las cuatro anteriores están incluidas. En 720 hay dos ejes de 169 y en 360 hay uno. Todas alcanzan al menos 169 en cada eje. Se verificaron los 4608 cuadrados de cada lista y se contrastaron aparte por pares de vecinos. Contamos grafos etiquetados. Pueden coincidir tras una simetría.

En cada vértice permitimos elegir cualquier estrella observada allí en los 1320 grafos. Hay 8808 opciones sumadas sobre los 512 vértices. Un literal por arista exige que ambos extremos coincidan y una cláusula por cuadrado impide completarlo. Para contar aristas se usa la suma de grados en cada paridad. Si la estrella elegida tiene grado $d$ y el máximo ofrecido es $D$, se activan $D-d$ unidades de coste. Se limita la suma a la de los máximos menos el objetivo. Se exigen también los nueve mínimos.

El control recupera 1531. CaDiCaL devuelve insatisfacible para 1533. Es evidencia experimental restringida a esas opciones. No se ha certificado la traza negativa. Reproducir con `python -B experiments/mezclar_estrellas.py` desde la carpeta del problema en un entorno con Python 3.13.18 y `python-sat==1.9.dev27`. Se usó CaDiCaL 1.9.5 con un límite de 40 000 conflictos por llamada y parada explícita si el resultado queda sin decidir. El ensayo tardó seis segundos.

### La parte compartida

En la numeración de `inicio()` escribimos $v=x+16(y\mathbin{\mathrm{xor}}1)$, con $0\le x<16$ y $0\le y<32$. Cada $y$ da una capa $Q_4$ y su nivel es el peso de Hamming de $y$. El interior son los niveles 0, 1 y 2. El exterior son los niveles 3, 4 y 5. Hay 480 enlaces posibles entre los niveles 2 y 3. En el programa de estrellas el bit 3 se traslada al final para comparar las cuatro listas antiguas.

| Listas | Interior | Enlaces | Exterior | Total |
|---:|---:|---:|---:|---:|
| 240 | 608 | 320 | 604 | 1532 |
| 1080 | 608 | 320 | 603 | 1531 |
| Objetivo si conservamos las dos primeras cifras | 608 | 320 | 605 | 1533 |

Las **mismas 608 aristas** están fijas en todas las listas. Las 96 estrellas de niveles 0 y 1 son idénticas. Cada uno de los 160 vértices de nivel 2 conserva sus aristas interiores y elige dos de sus tres enlaces al exterior. La mezcla de estrellas también hereda estas restricciones.

**Por qué cambiar solo el interior no gana.** Para cada uno de los 240 conjuntos de enlaces del ciclo, 608 es el máximo interior. La prueba utiliza dos cuentas.

1. Toda capa tiene a lo sumo 24 aristas por los 24 cuadrados con tres lados como máximo y tres cuadrados por arista. En la capa central sea $h$ su tamaño y en una vecina $b$. Si $h\le8$, el centro, sus cinco vecinas y los enlaces entre ellas suman a lo sumo $8+5(24+16)=208$. Si $h>8$, hay al menos $h+b-32$ aristas comunes entre el centro y cada vecina. Para cada arista común debe faltar algún enlace en uno de sus extremos. Una ausencia cubre a lo sumo cuatro. Luego las seis capas con sus enlaces suman a lo sumo $h+5(16+24-(h+24-32)/4)=210-h/4<208$, usando que la expresión crece con $b$.
2. Las diez capas de nivel 2 aportan a lo sumo 240 aristas. De cada vértice de nivel 1 salen cuatro posibles aristas hacia el 2. El [control de la frontera](experiments/capas_605.py) comprueba en cada terna que hay dos que cerrarían un cuadrado con los enlaces fijados hacia el nivel 3. Por tanto caben como máximo dos por vértice. Se llega a $208+240+80\cdot2=608$.

### Construcciones con 605 en el exterior

**Nivel 1.** El [segundo programa](experiments/capas_605.py) conserva el interior y libera **los 480 enlaces**. Las 240 partes exteriores de 604 carecen de alta directa. Para quitar una arista y poner dos, cada alta debe completar por sí sola un único cuadrado exterior y las dos deben compartir la baja. Si completase dos, estos solo compartirían la propia alta. Tras comprobar todos los cuadrados exteriores de cada cambio, quedan 780 intercambios que llegan a 605, contados por posición de partida.

En 240 falta el mínimo de 169 en alguno de los cuatro ejes de $x$, que ningún enlace puede aumentar. En el resto, cada cuadrado mixto con sus dos lados internos elegidos impide elegir juntos sus dos enlaces. Se agrupan los enlaces en parejas incompatibles sin reutilizar ninguno. El programa comprueba cada pareja reconstruyendo directamente sus cuatro vértices, incluso cuando los enlaces son contiguos. No hace falta que el emparejamiento sea máximo.

| Intercambios | Parejas disjuntas verificadas | Enlaces a lo sumo |
|---:|---:|---:|
| 420 | 163 | 317 |
| 60 | 164 | 316 |
| 60 | 166 | 314 |

El control sobre el grafo inicial da 160 pares y los 320 enlaces existentes alcanzan esa cota. Reproducir con `python3 -B experiments/capas_605.py` desde la carpeta del problema, Python 3.15.3 y biblioteca estándar. Tardó dos segundos.

**Alcance.** Se ha comprobado el intercambio de una baja y dos altas desde esos exteriores con el interior común. Los ensayos exploratorios cambiando las capas de ambos lados y la orientación de sus enlaces tampoco mejoraron 1532. No se atribuye cobertura a estos últimos.

**Siguiente comprobación.** Construir el exterior junto con los enlaces, dejando que varíen sus dos recuentos. Con el interior de 608 hacen falta **925 entre ambos**. Usar las parejas incompatibles para guiar la elección de las aristas exteriores antes de fijarlas. Una construcción directa de 1533 sigue siendo suficiente.

## 19 de diciembre de 2026 · Elegir a la vez el exterior y los enlaces

**Objetivo.** Con las [608 aristas interiores](#la-parte-compartida) se necesitan 925 entre exterior y enlaces. El [buscador](experiments/ensamblar_925.py) deja libres los 480 enlaces sin exigir un reparto concreto. El máximo conjunto es **924** en cada una de las 240 zonas descritas aquí. El resultado depende de qué aristas exteriores se conservan.

### Qué se permite cambiar

Numeramos las 240 posiciones del ciclo desde cero. En cada posición, además de los enlaces, permitimos cambiar cualquier combinación de las aristas exteriores de estos tres grupos, incluidas las ausentes.

1. Las incidentes en un vértice de grado distinto de seis en el grafo de partida o en cualquiera de sus vecinos en el cubo exterior.
2. Las que difieren respecto de cualquiera de las tres posiciones anteriores o posteriores, contando cíclicamente.
3. Las que cambian en alguno de los [intercambios de una baja y dos altas](#construcciones-con-605-en-el-exterior) de esa posición.

La unión contiene entre 362 y 493 aristas exteriores. Las restantes se mantienen tal como estaban. No se impone el mínimo de 169 por eje. Tampoco se utiliza la cota externa de 682.

### Dos simetrías

La permutación de ejes con imágenes $(0,1,2,3,5,6,8,4,7)$ seguida de XOR con 63 lleva la posición $i$ a $i+24$. La de imágenes $(1,0,2,3,4,7,8,5,6)$ seguida de XOR con 4 la lleva a $8-i$. El programa comprueba las dos identidades en las 240 listas y comprueba que las simetrías preservan la partición. Conservan los grados, las vecindades y los intercambios. También conservan, en orden directo o inverso, las tres posiciones a cada lado. Basta tomar el menor entre los residuos de $i$ y $8-i$ módulo 24. Quedan 13 casos.

### Por qué las podas son exactas

Sean $F$ las aristas elegidas que quedan fijas, $L$ las libres y $K=|F|+|L|-1533$. Buscamos a lo sumo $K$ bajas en $L$. Para cada cuadrado contenido en $F\cup L$ formamos una fila $q$ con sus lados libres. Una elección es válida si quita por lo menos un elemento de cada fila.

Para cada fila el optimizador propone un peso entero no negativo $p_q$ tras redondear. Sea $D=10^6$ y $c_e=D-\sum_{q\ni e}p_q$. Para cualquier conjunto $R$ de bajas,

$$D|R|=\sum_q p_q+\sum_{e\in R}c_e+\sum_q p_q(|R\cap q|-1).$$

En una solución, la última suma es no negativa. Tomamos como margen

$$M=DK-\sum_q p_q-\sum_{e\in L}\min(0,c_e).$$

Si es negativo no cabe una solución. Si $c_e>M$ hay que conservar la arista y si $c_e<-M$ hay que quitarla. Cuando $p_q>M$ hay que quitar **exactamente** un elemento de la fila. Cualquier incumplimiento gastaría más que el margen. El argumento vale para cualquier elección de pesos no negativos, con independencia de la precisión del optimizador.

Se propagan las elecciones forzadas. Una fila aún sin baja obliga a quitar su última opción, y una fila exacta con una baja obliga a conservar las demás. Si sigue habiendo elecciones, se prueban ambas posibilidades de una arista. La búsqueda falla de forma explícita si supera 2000 nodos en una posición. Ningún caso alcanzó el límite.

**Reproducción y alcance, nivel 1.** Ejecutar `python -B experiments/ensamblar_925.py` desde la carpeta del problema con Python 3.13.18 y SciPy 1.18.1. Tardó dos segundos. Para los 13 representantes, al fijar los dos lados y dejar libres los 480 enlaces, se recuperaron los 320 originales y se verificaron los cuadrados y los vecinos comunes. Al liberar también las aristas exteriores indicadas, ningún caso alcanzó 925. El control de 924 acredita que se alcanza la cota local.

En un contraste separado se verificaron las imágenes de las 240 zonas bajo ambas simetrías. En $Q_3$ se comparó la búsqueda con los 4096 subconjuntos de aristas. Se usaron 64 elecciones de aristas fijas y libres, con los umbrales del óptimo y del óptimo más uno, y pesos del optimizador, nulos o aleatorios con semilla 1533. Coincidieron los 384 controles.

**Qué queda.** Toda mejora que conserve las 608 aristas interiores tiene que cambiar, respecto de cada posición, alguna arista exterior fuera de su zona. Esto explica por qué recolocar solo los enlaces o reparar el entorno de los grados excepcionales no basta en este banco. La pregunta general sigue abierta. La siguiente construcción debe permitir cambios alejados de esos vértices sin volver al barrido por tamaño.

## 19 de diciembre de 2026 · Dónde cambiar el grafo

**Pregunta.** ¿Se puede llegar a 1533 reconstruyendo el grafo lejos de los vértices de grado excepcional? El mejor ejemplo sigue en 1532. Hemos localizado dos conjuntos de aristas que importa cambiar y probado una combinación de exteriores distantes.

### Cuatrocientas decisiones

Usamos la [partición por niveles](#la-parte-compartida). Escribimos cada vértice como $x+16(y\mathbin{\mathrm{xor}}1)$ con $x$ de cuatro bits e $y$ de cinco. El nivel es el peso de $y$. Una capa horizontal, con $y$ fijo, es una copia de $Q_4$.

**Resultado local, nivel 1.** Tomemos cualquiera de las 240 posiciones del ciclo. El máximo sigue siendo **1532** si se cumplen estas dos condiciones a la vez.

- Se conservan los 80 enlaces entre los niveles 0 y 1.
- Entre los niveles 3 y 4 se mantiene el patrón de la posición elegida. Son 320 decisiones de presencia o ausencia, con 236 o 240 aristas presentes.

Las **1904 decisiones restantes** pueden cambiar simultáneamente. En particular se permiten cambios en el interior que antes manteníamos fijo. Para mejorar hay que omitir algún enlace del primer grupo o usar un patrón del segundo grupo distinto de **todos** los del ciclo. Esto no impone un patrón concreto a una solución general.

**Prueba.** Las seis capas horizontales de niveles 0 y 1 contienen 192 aristas posibles y aportan como máximo 128. Cada capa de $Q_4$ aporta como máximo 24 por recuento de cuadrados. Si la central aporta $h$, ninguna vecina puede repetir una de esas $h$ aristas, pues estarían presentes los dos enlaces correspondientes al centro. Por tanto el total es a lo sumo

$$h+5\min(24,32-h)\le128.$$

El máximo de la expresión se alcanza en $h=8$. Retiramos del problema las 192 aristas de esas seis capas, permitiendo incluso que se ignoren las restricciones que imponían sobre el resto. Para llegar a 1533 habría que conseguir al menos **1405** con las 400 decisiones fijadas y $1904-192=1712$ aristas libres.

La función `reconstruir` del [buscador](experiments/ensamblar_925.py) verifica que esto es imposible con los [pesos enteros](#por-qué-las-podas-son-exactas). Las dos simetrías conservan el nivel de cada vértice. Vuelven a bastar los 13 representantes. En un contraste se regeneraron los cuadrados a partir de los pares de bits y se volvieron a sumar los pesos. En los 13 casos el límite superior antes de redondear hacia abajo estaba entre $1404+67/10^6$ y $1404+91/10^6$. Las listas de partida alcanzan 1404 más las 128 de las seis capas.

### Combinar exteriores distantes

En otro ensayo mantuvimos las 608 aristas interiores y dejamos libres los 480 enlaces. Para cada uno de los 13 índices de partida $i$ elegimos el exterior $j$ con mayor diferencia simétrica respecto de $i$ y el $k$ que maximiza la suma de las diferencias respecto de $i,j$. En los empates elegimos siempre el primer índice del ciclo. Dadas las tres listas exteriores $A,B,C$, se conserva su intersección y se elige libremente cualquier otra arista de su unión. El dominio incluye la mezcla de la primera pareja.

**Resultado local, nivel 1.** Las 13 ternas dan un máximo de 1532. La elección de desempate no se transporta por simetría. No hemos cubierto todas las parejas ni todas las ternas.

El [programa](experiments/mezclar_exteriores.py) vuelve a pedir pesos después de cada bifurcación. En la [identidad de las bajas](#por-qué-las-podas-son-exactas), cada arista ya decidida contribuye con su coste si se quita y con cero si se conserva. Para las demás se usa el mínimo entre cero y su coste. Las dos ramas se prueban siempre que esa cota entera no baste y quede una elección fraccionaria. Una fila sin baja posible también permite descartar la rama. Una propuesta entera se comprueba directamente. El programa interrumpe con error si una terna supera 256 nodos. Ninguna llegó al límite. Se contrastaron además los dos umbrales del óptimo y del óptimo más uno en 64 problemas de $Q_3$ por fuerza bruta.

**Reproducción.** Desde la carpeta del problema con Python 3.13.18, SciPy 1.18.1 y, para las ternas, highspy 1.16.1. Las dos comprobaciones tardaron unos 6 y 14 segundos respectivamente.

~~~sh
python -B experiments/ensamblar_925.py
python -B experiments/mezclar_exteriores.py
~~~

### Intento con un patrón distinto

Se dejaron libres las 1120 aristas que tocan el nivel 3. Cada una pertenece a una de las diez capas de ese nivel o sale de ella. Quedan 480 cuadrados que relacionan dos capas distintas mediante caminos de dos pasos entre los niveles 2 y 4. Optimizar por separado las capas puede completar esos cuadrados al unirlas.

En la posición 3 se probó a cambiar también la orientación de las conexiones entre 1 y 2. Para cada pareja de bits $i<j$ de los cinco de $y$, se elige en cada $x$ cuál de los dos conjuntos unitarios se conecta con la pareja. Para $x$ de peso par se elige $i$ si vale uno el bit correspondiente de la máscara en orden lexicográfico, empezando por el menos significativo. Para peso impar se invierte la elección. La máscara inicial es 313. Con 298 y 697 la relajación lineal con los límites por capa y el mínimo de 169 por eje superó 1533 con decisiones fraccionarias. Las propuestas enteras obtenidas por capas completaban cuadrados. Es un ensayo exploratorio inconcluso y no se toma su resultado como cota.

### Cambiar los enlaces y el nivel 4

**Nivel 1.** Dejamos libres las 480 aristas entre los niveles 2 y 3 y todas las que tocan el nivel 4. Hay 320 entre el 3 y el 4, 160 dentro del 4 y 80 del 4 al 5. Las 1040 decisiones se toman conjuntamente. El resto del grafo se conserva. El máximo vuelve a ser **1532** en cada posición. El [mismo programa](experiments/ensamblar_925.py) verifica los 13 representantes con las dos simetrías anteriores. Esta vez las 320 decisiones entre 3 y 4 son libres, pero se mantienen fijas las aristas horizontales del nivel 3. Los dos resultados tienen hipótesis distintas.

**Bloqueo.** Al liberar además las 320 aristas horizontales del nivel 3, quedan fijas las 608 del interior y, en las posiciones 0 y 3, las 22 de la última capa. Harían falta **903 de las 1360** aristas restantes. La relajación lineal deja un margen de unas 70 aristas por encima del objetivo. Dos sondeos de 1,5 segundos agotaron su límite sin decidir. Tampoco produjo un testigo la mezcla exploratoria de direcciones completas de los grafos de 1531 y 1532, incluidas algunas traslaciones. No se atribuye cobertura a estos ensayos.

**Siguiente construcción.** Obtener elecciones compatibles para los niveles 3 y 4 aprovechando que las dos capas que comparten un cuadrado entre los niveles 2 y 4 no pueden completar a la vez los dos caminos de longitud dos. El buscador ya comprueba esos cuadrados. Falta aprovecharlos para elegir juntas las capas sin recorrer todas sus combinaciones. Prolongar el barrido de cortes no ayuda. La meta sigue siendo una sola lista de 1533 que pase el [verificador de la ruta A](review/2026-12-19-solucion.md).

## 19 de diciembre de 2026 · Pausa de la ruta A

Pausa por decisión del jugador. La pregunta sigue abierta. El [mejor testigo comprobado](proofs/testigo-320.md) tiene 1532 aristas. El [último ensayo](#cambiar-los-enlaces-y-el-nivel-4) mantuvo ese máximo en las 240 posiciones con las capas del nivel 3 fijas.

**Al retomar la [ruta A](rutas/construir-1533.md)**, elegir conjuntamente los niveles 3 y 4. En la posición 3 quedan 630 aristas fijas y buscamos 903 de las 1360 restantes sin completar cuadrados. El [barrido por cortes](proofs/dos-mitades-impares.md) queda cerrado para este objetivo.

## 19 de diciembre de 2026 · Recocido con giros por bloques

**Pregunta.** ¿Aparece 1533 en una búsqueda que no parta del ciclo de 240 posiciones? Revisión de la ruta A sin reanudar la partida. Es evidencia experimental sin cobertura. No acredita ningún nivel.

**Dos ensayos descartados.** Una codificación SAT directa de la [jugada pendiente](#cambiar-los-enlaces-y-el-nivel-4), con una cláusula por cuadrado y un totalizador, no recuperó el control de 1532 en 200 000 conflictos. Un recocido que añade una arista y retira un lado de cada cuadrado que completaría se queda entre 1502 y 1511 desde el grafo vacío. Desde los testigos casi todos sus movimientos se rechazan, porque una arista ausente suele completar varios cuadrados. No se conservan esos programas.

**Giros por bloques.** El [recocido](experiments/recocido_bloques.cpp) invierte en un vértice las aristas de un bloque de direcciones y rechaza el giro si completa un cuadrado. Con el bloque de nueve recorre la familia impar. Con bloques 4 y 5 puede hacer pares los cuadrados mixtos, como en el [testigo de 320](proofs/testigo-320.md). Se pueden combinar particiones.

- Desde el grafo impar de referencia, con $3\cdot10^9$ giros por semilla, cinco de diez semillas llegan a 1532 en un minuto. Usaban las particiones 9+4,5 en dos casos, 9+5,4, 9+2,7 y 9+1,8. Los cinco grafos tienen todos los cuadrados impares, 3824 con tres lados y 784 con uno. Las otras cinco se quedan por debajo.
- Desde el testigo de 320, el de dieciséis y el segundo archivo de Bil812, ocho ejecuciones de $3{,}2\cdot10^9$ giros con particiones 9+4,5, 4,5, 9+3,6, 9+2,7 y 9+4,5 con aristas sueltas no superan 1532.

**Reproducción.** Apple Clang 21.0.0, un núcleo por ejecución, entre 60 y 100 segundos cada una.

~~~sh
cd experiments
c++ -std=c++20 -O3 recocido_bloques.cpp -o resultados_ruta_a/recocido/bloques
resultados_ruta_a/recocido/bloques 22 3000000000 1.0 0.2 1 1532 9+4,5 > lista.txt
resultados_ruta_a/recocido/bloques 41 400000000 0.45 0.2 8 1533 9+4,5 testigo_320.txt
~~~

**Lectura.** La búsqueda sin ancla vuelve a la familia impar aunque disponga de movimientos mixtos. En dimensión ocho el máximo general y el impar coinciden en 682 según las [fuentes](literature.md#pregunta-y-cotas). No excluye 1533. La partida sigue en pausa con la misma siguiente jugada, pendiente de decidir si conviene cambiar de ruta.

## 19 de diciembre de 2026 · De construir a descartar

**Decisión del jugador.** La partida 002 se reanuda por la [ruta C](rutas/descartar-1533.md#plan). La [ruta A](rutas/construir-1533.md#por-qué-queda-parada) queda en pausa con su [punto de reanudación](#19-de-diciembre-de-2026--pausa-de-la-ruta-a) intacto.

**Motivo.** Las búsquedas exactas de A están ancladas al ciclo de 240 posiciones y devuelven 1532 al liberar 1040 y 1904 decisiones. La jugada pendiente, con 1360, tiene unas 70 aristas de margen lineal y el SAT directo no recuperó el control. El [recocido sin ancla](#19-de-diciembre-de-2026--recocido-con-giros-por-bloques) vuelve a la familia impar. Nada de esto prueba que 1533 sea imposible. Solo indica que seguir ampliando la misma zona tiene poco rendimiento.

**Dependencia detectada.** La cota de 1534 y las partes del manuscrito que usan el máximo de 682 descansan en un [preprint cuyos certificados no hemos reproducido](literature.md#pregunta-y-cotas). Reproducirlos es la primera jugada de C y también protege lo ya escrito.

**Plan.** Reproducir 682, escribir el reparto de ocho dimensiones, llevarlo a nueve con pesos enteros, cerrar los dos casos del corte y auditar. Cada paso tiene su comprobación y la condición para volver a A en la [hoja de la ruta](rutas/descartar-1533.md#plan).

**Siguiente comprobación.** Descargar los certificados, fijar versión y huellas y decir qué prueba cada archivo antes de escribir el verificador.

**Primera lectura del material, sin reproducir.** Descargada la [revisión `5c6602d`](https://github.com/zhelizhou/hypercube-c4/tree/5c6602d6d6c331430b7bce9039a95e26c64b5636) del 16 de diciembre de 2026, 89 MB, en una carpeta temporal fuera del repositorio. Leídos el README, el índice de verificación y las instrucciones de dimensión ocho. No se ha ejecutado nada.

- La prueba de 682 combina seis maximizaciones enteras de precios locales sobre 90 179 parejas, el lema 5.2, con ocho refutaciones DRAT para los lemas 5.5 a 5.7. Los lemas 5.1, 5.3, 5.4 y 5.8 son argumentos escritos. El propio índice advierte que los registros no equivalen a una revisión independiente.
- Solo aporta un grafo de 682, con 301 cuadrados de un lado y 1491 de tres. En lo leído no hay enumeración ni clasificación de las caras de 682. El caso finito por parejas del paso 4 no sale de este material.
- La reproducción pide Linux o WSL con GCC y herramientas GNU y usa el `drat-trim` incluido. En este equipo hace falta un contenedor. Antes de ejecutar hay que leer `verify.py` y `analytic/compact/replay.sh` y medir una refutación para estimar el total.
- Llevar el reparto a nueve dimensiones exige entender la sección 5 y el apéndice B. No basta con cambiar la dimensión en un programa lineal.

## 19 de diciembre de 2026 · Pausa de la partida 002

El jugador confirma que el hipercubo queda en pausa. [1532 aristas están comprobadas](proofs/testigo-320.md). Sigue abierto si caben 1533. Conservamos el [punto de reanudación de A](#19-de-diciembre-de-2026--pausa-de-la-ruta-a) y la [primera lectura del material de Zhou y colaboradores](#19-de-diciembre-de-2026--de-construir-a-descartar) en la ruta C.

Al [retomar C](roadmap.md#al-retomar--descartar-1533), leer `verify.py` y `analytic/compact/replay.sh` de la revisión `5c6602d` antes de medir una refutación. Los certificados de 682 siguen sin reproducir.
