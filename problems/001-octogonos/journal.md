# Diario · 17 de diciembre de 2026

## ¿Reproduce el modelo los diez casos conocidos?

La primera formulación usaba una disyunción por vértice. Con un hilo y cinco segundos por tamaño solo certificó los tres primeros óptimos. Al expresar las restricciones como sumas y activar la relajación lineal quedaron pendientes 8 y 10.

Para n par, numeramos norte, este, sur y oeste de 0 a 3. Coloreamos cada vértice según la paridad de fila + columna + dirección. Cada arista cambia de color, incluso al cruzar el borde. Las marcas de un color solo cubren vértices del otro. Desplazarse una celda intercambia los colores y conserva todas las aristas. Por eso podemos resolver una mitad y duplicar su mínimo. Para n impar el paso por el borde rompe el argumento.

En ambos casos podemos llevar una marca al norte del primer cuadrado mediante un giro y una traslación. En el caso par esta transformación conserva la clase de color si la marca elegida y su destino tienen el mismo color.

### Reproducción desde la raíz

Python 3.13.18, OR-Tools CP-SAT 9.15.6755, un hilo, cinco segundos por tamaño.

```bash
python3.13 -m venv /tmp/math-lab-001
/tmp/math-lab-001/bin/python -m pip install ortools==9.15.6755
/tmp/math-lab-001/bin/python problems/001-octogonos/experiments/reproducir.py
```

El solver devolvió `OPTIMAL` para los diez tamaños, con valores 2, 8, 12, 24, 35, 48, 68, 92, 108 y 138. Coinciden con [A394109](https://oeis.org/A394109). Esta prueba de referencia usa un solo solver y no incluye n = 11.

**Siguiente pregunta.** ¿Qué distancia hay entre la cota de 162 y la primera construcción que podamos verificar para 11 × 11?

## ¿Aguanta la reproducción un entorno y un modelo distintos?

Se fija la versión de Python en 3.15 y se configura el entorno en la carpeta del problema. OR-Tools 9.15.6755 no publica paquete para 3.15. La única versión instalable es 10.0.0rc1, una candidata a versión.

```bash
cd problems/001-octogonos
python3.15 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python experiments/reproducir.py
.venv/bin/python experiments/contraste.py
```

Python 3.15.3, OR-Tools 10.0.0rc1. `reproducir.py` devuelve `OPTIMAL` y los diez valores, con menos de un segundo por tamaño. `contraste.py` construye el grafo por distancias en el toro, sin la fórmula de vecinos, y comprueba que ambas construcciones coinciden y que todo vértice tiene grado tres. Resuelve el modelo sin el argumento de colores ni la marca fija, con los hilos por defecto, y verifica la cobertura de cada solución. Da los mismos diez valores en siete segundos en total. La fuerza bruta confirma n = 1 y n = 2.

**Qué queda probado.** Dos construcciones del grafo y dos modelos coinciden con la ficha para n = 1…10. Las cotas inferiores siguen dependiendo de un único solver, salvo n ≤ 2.

**Dudas abiertas.** Los atajos de `reproducir.py` ya no hacen falta para estos tamaños. Una versión candidata del solver no basta para defender el óptimo de n = 11.

## ¿Cuál es el mínimo en 11 × 11?

Partíamos de la cota 162. En 30 segundos, con cuatro hilos y una marca fija, CP-SAT encontró una construcción de 165 y dio cota inferior 164. Dos intentos directos de excluir 164 con restricciones de simetría y parejas terminaron en `UNKNOWN` tras 20 y 15 segundos. Esos intentos no demuestran la exclusión.

La primera fila del testigo permite construir todo el tablero por desplazamientos. En el patrón simplificado, 473 vértices tienen un vecino marcado y 11 tienen dos. La suma de coberturas es 495 = 3 × 165.

El cambio decisivo fue contar parejas vacías en lugar de elegir vértices. La [demostración](proofs/once.md) justifica por qué basta buscar 78 parejas vacías y cómo cerrar las filas al cruzar el borde.

Desde la carpeta del problema, con Python 3.15.3 y OR-Tools 10.0.0rc1 para el contraste:

```bash
.venv/bin/python -I -S experiments/once.py
.venv/bin/python experiments/contraste_once.py
```

La primera ejecución, sin paquetes externos, excluyó los 247 perfiles. CP-SAT generó el mismo conjunto y declaró los 247 inviables con el grafo geométrico. Ambos métodos aceptan el perfil de 165. También comprobamos que el verificador rechaza quitar la marca N del primer cuadrado, moverla al sur o sacarla del tablero.

**Resultado local.** El mínimo es 165 para la red definida. La revisión de la reducción matemática y la comprobación de novedad siguen abiertas.

**Siguiente pregunta.** ¿Podría una solución con dos marcas opuestas en un cuadrado escapar a nuestra reducción? Revisar ese paso antes de proponer el término a OEIS.

## 17 de diciembre de 2026 · ¿Se sostiene la auditoría?

La [segunda revisión interna](review/2026-12-17-contraste-auditoria.md) reproduce el mínimo 165 con el modelo directo sin parejas y con la enumeración. Se contrastaron además n = 8 y n = 9. La restricción n ≥ 3 del comentario sobre el intercambio es innecesaria y el número de trabajadores del solver es automático. Ninguna observación cambia el resultado para 11.

**Siguiente pregunta.** ¿Hay una referencia o propuesta previa para el término 11 fuera de la revisión pública 5 de A394109?

## 17 de diciembre de 2026 · ¿Estamos ya en el punto de Lean y de publicar?

La [tercera revisión](review/2026-12-17-tercera-revision.md) da por buena la segunda y añade dos comprobaciones. SCIP y HiGHS resuelven el modelo directo y dan 165 para n = 11, igual que CP-SAT. Sin el giro ni la traslación quedan 1815 perfiles y ninguno admite cierre.

**Qué queda probado.** Tres solvers de familias distintas y dos implementaciones de la enumeración coinciden en 165. La política de OEIS no exige Lean para añadir un término. Exige un autor humano que lo entienda y lo verifique.

**Dudas abiertas.** Lean no está instalado y el plan no estima el esfuerzo de formalizar la reducción. No hemos visto los borradores pendientes de A394109.

**Siguiente comprobación.** Repaso humano del modelo directo y de `directo_milp.py`. Después, decidir si Lean entra en esta partida o queda como reto aparte.

## 17 de diciembre de 2026 · ¿Se conocía el 165 bajo otro nombre?

La [búsqueda bibliográfica](literature.md) identifica nuestro tablero con el nanotoro romboidal $TRC_4C_8(R)[11,11]$. El resultado más cercano sobre dominación total usa una partición en grupos de seis, imposible con 484 vértices. No encontramos una referencia que determine el mínimo para este caso. La prioridad sigue abierta.

**Comprobación reproducible.** Desde esta carpeta, ejecutar `.venv/bin/python experiments/contraste_nanotoro.py`. Coinciden los vecinos de los 484 vértices y las 726 aristas con los modelos geométrico y por fórmula. Con la banda de 165 marcas, 473 vértices tienen un vecino marcado y 11 tienen dos. El recuento da $473+2\cdot11=495=3\cdot165$. La optimalidad depende de la [exclusión de 164](proofs/once.md).

**Siguiente comprobación.** Repasar a mano el modelo directo y seguir una hipotética solución de 164 marcas hasta su perfil y el cierre de la última fila. ¿Podría perderse alguna solución en el intercambio de parejas o al cerrar el toro?

## 17 de diciembre de 2026 · ¿Por qué bastan 165 y fallan 164?

La [revisión paso a paso](review/2026-12-17-paso-a-paso.md) sigue la cobertura de la primera fila, el intercambio de una marca doble y un perfil de 78 parejas vacías que cumple las desigualdades pero falla al colocar las parejas. Repetidos `once.py` y `sin_simetria.py`, quedan excluidos los 247 perfiles normalizados y los 1815 sin normalizar. El perfil de 165 sí cierra.

**Siguiente comprobación.** Repasar el ejemplo de la fila 0, reconstruir el intercambio y explicar por qué la vuelta exige las mismas columnas.

## 17 de diciembre de 2026 · ¿Aguanta el lema de intercambio tal como está escrito?

Se propuso y revisó el [lema de intercambio](proofs/once.md), válido para n ≥ 1. En el primer paso de cada conjunto con parejas dobles, [intercambio.py](experiments/intercambio.py) prueba todas las elecciones de pareja doble, de vértice retirado y de vértice añadido. Después sigue una sola trayectoria hasta eliminar las parejas dobles. En cada intercambio comprueba que el resultado domina, no tiene más marcas y tiene exactamente una pareja doble menos.

```bash
.venv/bin/python experiments/intercambio.py    # 30 s
```

**Qué queda probado.** Exhaustivo para n = 1 (11 conjuntos dominantes totales) y n = 2 (14 161). Para n = 3, 4, 5 y 11, 200 conjuntos al azar por tamaño, con hasta 207 parejas dobles, reducidos hasta cero sin ningún fallo. La demostración escrita no depende de este muestreo.

**Relleno aclarado.** Tras los intercambios, la solución $S$ deja $242-|S|$ parejas vacías. Al ocupar $164-|S|$ de ellas quedan exactamente 78.

**Siguiente comprobación.** Explicar por qué al cerrar las once filas deben coincidir las columnas de las dos filas iniciales, incluso si ya coinciden sus cantidades.

## 17 de diciembre de 2026 · ¿Qué pasa si solo coincide una fila al cerrar?

Se reconstruyeron las dos ventanas que cruzan el borde y se justificó por qué todo tablero válido vuelve al mismo par de conjuntos. El ejemplo inicial era hipotético. En la [revisión paso a paso](review/2026-12-17-paso-a-paso.md) queda un recorrido comprobado con 39 parejas vacías de cada orientación. Sus once pasos son válidos y recupera B₀, pero cambia B₁₀. Al cerrar queda descubierto S de la fila 10, columna 1.

**Siguiente comprobación.** ¿Se puede repetir el bloque de seis entradas de la banda y terminar con cinco, conservando la cobertura incluso al volver al principio?

## 18 de diciembre de 2026 · ¿Qué da el modelo directo de 12 a 17?

Presupuesto acordado: 10 minutos por tamaño y solver, en local. Python 3.15.3, OR-Tools 10.0.0rc1. Antes de lanzarlo, `familia.py` reprodujo 68 y 165 con los tres solvers.

```bash
for s in HIGHS GSCIP CP_SAT; do
  .venv/bin/python experiments/familia.py $s 12 13 14 15 16 17 > experiments/resultados/familia-$s.jsonl
done
.venv/bin/python experiments/bandas.py    # 1 min 20 s
```

Los tres procesos corrieron a la vez. Cada línea de [resultados](experiments/resultados/) guarda el estado, la cota inferior, el número de marcas y el testigo, con la cobertura comprobada en el propio script.

| n | Mejor solución | Mejor cota inferior | Estado |
|---|---|---|---|
| 12 | 192 | 192 | Óptimo con los tres solvers |
| 13 | 232 | 228 (HiGHS) | Sin cerrar |
| 14 | 272 | 265 (HiGHS) | Sin cerrar |
| 15 | 300 | 300 | Óptimo con los tres solvers |
| 16 | 350 | 345 (HiGHS) | Sin cerrar |
| 17 | 391 (CP-SAT y HiGHS) | 388 (HiGHS) | Sin cerrar |

[bandas.py](experiments/bandas.py) busca la mejor solución en la que cada fila es la anterior desplazada. Para n = 5, 11, 17 y 23 da 35, 165, 391 y 713, que es n(4n + 1)/3. No mejora 13, 14 ni 16, donde da 234, 280 y 352.

**Qué queda probado.** a(12) = 192 y a(15) = 300, los casos con n múltiplo de 3. Para n = 17 existe una solución de 391 y ningún solver encontró 390 en 10 minutos. Las cotas superiores valen por sus testigos. Las inferiores dependen de un solo solver.

**Dudas abiertas.** La conjetura para n = 6k + 5 no queda refutada ni demostrada: entre 388 y 391. Los valores de 13, 14 y 16 siguen sin determinar. El modelo directo deja de cerrar a partir de 13.

**Siguiente comprobación.** Para n par, resolver una sola clase de color, como hace `reproducir.py`, reduce el modelo a la mitad. Probarlo en 14 y 16 tras reproducir 8 y 10.

## 18 de diciembre de 2026 · ¿Cierra el modelo de media clase los tableros pares?

[mitad.py](experiments/mitad.py) resuelve una sola clase de color y duplica la solución bajándola una fila. Comprueba que el grafo es bipartito con ese coloreado y verifica la cobertura de la solución duplicada. Con HiGHS, SCIP y CP-SAT reproduce 8, 24, 48, 92 y 138 para n = 2, 4, 6, 8 y 10, en dos segundos como mucho.

Lanzado para n = 12, 14 y 16 con los tres solvers a la vez y 10 minutos por tamaño y solver.

```bash
for s in HIGHS GSCIP CP_SAT; do
  .venv/bin/python experiments/mitad.py $s 12 14 16 > experiments/resultados/mitad-$s.jsonl
done
```

**Resultado.** Salidas en `experiments/resultados/mitad-*.jsonl`, con la solución completa y su cobertura comprobada.

- n = 12: 192 con los tres solvers, en un segundo como mucho. Coincide con el modelo directo.
- n = 16: 350 óptimo con los tres solvers. HiGHS 23 s, CP-SAT 215 s, SCIP 271 s.
- n = 14: 272 óptimo solo con HiGHS, en 109 s. SCIP y CP-SAT encuentran 272 y agotan los 10 minutos con cota inferior de media clase 134, que da 268 para el tablero.

**Qué queda probado.** Para n par, las marcas de un color solo cubren vértices del otro y bajar una fila intercambia los colores. El mínimo es el doble del mínimo de media clase. Con esa reducción, a(16) = 350 tiene tres solvers de acuerdo y a(14) = 272 depende de un único solver.

**Dudas abiertas.** Falta una segunda confirmación de la cota inferior de 14. El exceso es 32 para n = 14, como sugería la serie 8, 20, 32 de n = 2, 8, 14. Para n = 16 es 26 y descarta la conjetura de 348. Los impares 13 y 17 siguen sin cerrar.

**Siguiente comprobación.** Repetir n = 14 con SCIP o CP-SAT y más tiempo, previo acuerdo del límite.

## 18 de diciembre de 2026 · Bronce en A394109

**Cierre de la exploración por ahora.** Se comprobaron los nueve testigos de `experiments/resultados/mitad-*.jsonl` con `grafo_formula`. En los tres tamaños, bajar una fila preserva las aristas, intercambia los colores y reproduce la segunda mitad de las marcas. Para 12, 14 y 16 se cubren todos los vértices con 192, 272 y 350 marcas respectivamente. En 14, SCIP registró 133,802… como cota de media clase y CP-SAT 134. Al redondear hacia arriba antes de duplicar, ambas dan 268. Solo HiGHS cierra 272. No se repitieron los cálculos largos.

**Objetivo activo.** Lograr que OEIS incorpore a(11) = 165. La [consulta editorial](literature.md#comprobación-editorial-del-18-de-diciembre-de-2026) confirmó que la revisión 5 llega a 10 y que no hay borradores públicos pendientes. No se ha enviado nada.

**Evidencia.** Se ejecutaron los comandos y el comprobador de bandas de la [nota interna](review/oeis.md) con Python 3.15.3. Para 11, la enumeración y CP-SAT excluyeron los mismos 247 perfiles y la variante sin simetrías excluyó los 1815. Para 12, las 192 marcas cubrieron los 576 vértices una vez cada uno. La ampliación puede incluir ambos términos consecutivos. Quedan fuera los posteriores por el hueco en 13.

**Siguiente comprobación.** Revisión personal de la nota por quien vaya a presentar la ampliación. Las búsquedas de 14 y 17 quedan en pausa.

## 18 de diciembre de 2026 · ¿Qué permite deducir un giro?

El [cuaderno](review/2026-12-18-octogonos-a-mano.md) demuestra la cobertura perfecta para los múltiplos de tres, incluido 12, y la cota superior para 6k + 5. La [prueba de 5 × 5](proofs/cinco.md) reúne los casos del cuaderno. Una fila con seis marcas o menos fuerza dos excesos horizontales en el tablero. Una columna con seis o menos fuerza dos verticales. Con 34 marcas solo hay dos excesos en total.

**Contraste.** Con [grafo_formula](experiments/contraste.py) se comprobaron las bandas de período tres en 3, 6, 9, 12 y 15 y las de 6k + 5 en 5, 11, 17, 23 y 29. En el ejemplo de 40 marcas de la sección 5, la celda (i, j) debe leer la entrada j − i módulo 5. Con j + i quedan descubiertos los dos vértices verticales de cada vacío. Se comprobó también que el giro (i, j, d) ↦ (j, 4 − i, d + 1 módulo 4) preserva todas las aristas del 5 × 5.

**Siguiente comprobación.** Repasar el giro en el lema de cinco y distinguirlo de la elección de orientación en la enumeración de once. La exclusión a mano de 164 sigue abierta y es independiente del objetivo de bronce.

## 18 de diciembre de 2026 · ¿Tienen que cerrar los excesos?

Se revisó e incorporó el [cierre del 5 × 5 por tres casos](review/2026-12-18-octogonos-a-mano.md#donde-lo-dejamos). En el tercero se deduce el reparto de verticales sin suponer que todas las celdas estén ocupadas.

Desde esta carpeta se ejecutó `.venv/bin/python -B experiments/fichas.py` con Python 3.15.3 y OR-Tools 10.0.0rc1. Un trabajador, máximo de 30 s por llamada a CP-SAT, sin muestreo. Se excluyeron 16 fichas en 5 y 31 en 7 y se enumeraron los 20 y 98 óptimos, respectivamente. El [cuaderno](review/2026-12-18-octogonos-a-mano.md#enumeración-completa-de-5-y-7) contiene los representantes y el criterio de vuelta.

**Contraste.** Se reconstruyeron las dos órbitas desde sus representantes. Se comprobaron 640 y 25 088 conjuntos distintos de marcas sin parejas dobles con el grafo geométrico. Al recorrer ciclos simples y sumar sus pasos en el plano, 40 y 0 conjuntos, respectivamente, presentaron una vuelta en los destinos de los excesos. La inversión de la última S de la primera fila deja intacta la cobertura y rompe la vuelta en las bandas de 5, 11, 17, 23 y 29. Solo se usa la optimalidad conocida de 5 y 11 para el contraejemplo.

**Siguiente comprobación.** Volver a la revisión humana de la propuesta de 165 y 192 para OEIS. La cota inferior de la familia sigue abierta y no condiciona esa ampliación.

## 18 de diciembre de 2026 · Pausa de la partida

Se aparcan la investigación y la vía editorial por el trabajo de validación que supone OEIS. Sin envío. Conservamos la [prueba de 165 para 11 × 11](proofs/once.md), la [prueba de 35 para 5 × 5](proofs/cinco.md) y la [construcción para 6k + 5](review/2026-12-18-octogonos-a-mano.md). La cota inferior general sigue abierta. No se repitieron los cálculos al pausar.

**Al retomar.** ¿Puede haber 390 marcas en 17 × 17? Las [salidas guardadas](experiments/resultados/) dejan el mínimo entre 388 y 391. Antes de ampliar el cálculo, buscar una restricción por filas que no presuponga una vuelta de los excesos. Cerrar 17 solo resolvería ese caso.

## 18 de diciembre de 2026 · ¿Basta el álgebra para excluir 164?

Entrada posterior a la pausa. No cambia la decisión sobre OEIS.

Se relajó el [modelo de fichas](review/2026-12-18-octogonos-a-mano.md#10-forman-siempre-los-excesos-una-línea-cerrada) permitiendo cantidades enteras de fichas, también negativas. Toda solución real es una solución con signo. La [nota](proofs/invariante.md) explica la reducción, el argumento de pesos y los controles.

```bash
.venv/bin/python -B experiments/invariante.py           # 20 s, condición exacta módulo 2967
.venv/bin/python -B experiments/invariante_primos.py    # 21 s, pesos módulo 23 y 43
.venv/bin/python -B experiments/estructura.py           # 5 s, comprobaciones del modelo de fichas
```

Python 3.15.3, OR-Tools 10.0.0rc1 y NumPy 2.5.5 del entorno. Las tres ejecuciones terminaron sin error.

**Resultado.** En 11 × 11 ningún conjunto de 2, 5 u 8 parejas libres es compatible con fichas enteras. Una solución de 164 marcas sin parejas dobles deja exactamente 8, luego a(11) ≥ 165. Esta exclusión no usa los perfiles ni el cierre de filas. Comparte con la [prueba principal](proofs/once.md) el lema de intercambio y las desigualdades de las parejas vacías.

**Dos implementaciones.** [invariante.py](experiments/invariante.py) invierte con fracciones exactas el operador que queda al eliminar B y comprueba una congruencia módulo D = 2967 = 3 · 23 · 43. [invariante_primos.py](experiments/invariante_primos.py) calcula por Gauss los pesos módulo 23 y 43 con suma cero en cada pieza, de dimensiones 8 y 4, y exige que los huecos sumen cero. Ambas trasladan un hueco al origen y cruzan tríos con cuartetos.

**Controles.** Los 5 y 11 huecos de la banda son compatibles y dejan de serlo al quitar uno. En 5 no hay conjuntos de 2 y sí de 5. En 7 los hay de 5, igual que al resolver la relajación con CP-SAT. En 11, con seis huecos y sin la parte módulo 3, las dos implementaciones devuelven los mismos 1593 conjuntos, que incluyen las 1401 parejas de piezas disjuntas esperadas. La segunda comprueba además que examina 2 · 137 085 620 cuartetos. Su primera versión repartía mal las casillas entre los dos lados y el control de las 1401 parejas lo detectó antes de dar ningún resultado por bueno.

**Otras comprobaciones de [estructura.py](experiments/estructura.py).** El modelo de fichas reproduce a(3)…a(12) con CP-SAT. Los patrones sin huecos son 6 para 3 y 9, 36 para 6 y 12 y ninguno para 4, 5 y 7, siempre con las A en diagonales rectas. El exceso mínimo dentro de k filas consecutivas es 0, 0, 1, 1, 5 para 5 y 0, 0, 1, 2, 2, 2, 8 para 7. Una cota fila a fila no puede dar n excesos.

**Dudas abiertas.** Todo el código es de esta sesión y del mismo autor. Falta la revisión humana de la reducción. CP-SAT no cerró la relajación entera en 11 en 240 s, con mejor valor 11 y cota 5. En 7 la relajación da 5 y el mínimo real es 8, así que el argumento no siempre es ajustado. Para 17, D = 2 · 3 · 101 · 409 y habría que excluir hasta 14 huecos, fuera del alcance de esta búsqueda. No se ha buscado bibliografía sobre este argumento en el grafo.

**Siguiente comprobación.** Al retomar, revisar a mano el lema de pesos y la tabla de piezas de la [nota](proofs/invariante.md). Después, buscar por qué menos de n huecos no pueden sumar cero cuando n = 6k + 5.
