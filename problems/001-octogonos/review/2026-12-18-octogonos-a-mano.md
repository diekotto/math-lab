# Octógonos con lápiz y papel

Cuaderno del 18 de diciembre de 2026 · [Partida 001](../README.md) · [Hoja de ruta](../roadmap.md)

**¿Podemos demostrar a mano que el mínimo para 11 × 11 es 165?** Para ganar hacen falta dos cosas. Hay que colocar 165 marcas que cubran todo el tablero y demostrar que con 164 es imposible. Si se pudiera con menos de 164, bastaría añadir marcas hasta llegar a 164. Añadir marcas nunca destruye una cobertura.

La [prueba del repositorio](../proofs/once.md) resuelve la segunda parte por enumeración. Aquí buscamos un argumento que se pueda comprobar sobre el papel. El 3 × 3 nos enseñó a construir y el 5 × 5 nos sirve para aprender a descartar configuraciones.

| Pregunta | Hasta dónde llegamos a mano |
|---|---|
| ¿Cuándo podemos cubrir cada vértice exactamente una vez? | Si y solo si el lado es múltiplo de 3. |
| ¿Por qué bastan 192 marcas en 12 × 12? | Tenemos dos construcciones óptimas, de períodos 6 y 3. |
| ¿Por qué bastan 35 en 5 × 5 y 165 en 11 × 11? | Una misma construcción sirve para todo lado de la forma $6k+5$. |
| ¿Por qué no bastan 34 en 5 × 5? | El [cierre por tres casos](#donde-lo-dejamos) descarta 34 incluso con cuadrados vacíos. |
| ¿Por qué no bastan 164 en 11 × 11? | Sigue pendiente una exclusión a mano. |

## 1. Qué estamos marcando

En cada celda de una cuadrícula de $n\times n$ dibujamos un cuadrado girado. Sus cuatro esquinas son **vértices** y las líneas que los unen son **aristas**. Dos vértices son vecinos si una arista los une directamente. El hueco central de este dibujo tiene ocho lados.

```text
       N             N
      / \           / \
     O   E─────────O   E
      \ /           \ /
       S             S
       │             │
       N             N
      / \           / \
     O   E─────────O   E
      \ /           \ /
       S             S
```

Conectamos también los bordes opuestos, como en el Pac-Man. Al salir por la derecha volvemos por la izquierda de la misma fila. Al salir por arriba volvemos por abajo de la misma columna. Esta geometría se llama **toro**.

Cada vértice tiene tres vecinos. Dos están en su propio cuadrado y el tercero se obtiene siguiendo la dirección del vértice.

| Vértice | Vecinos interiores | Tercer vecino |
|---|---|---|
| N | O y E | S del cuadrado de arriba |
| E | N y S | O del de la derecha |
| S | E y O | N del de abajo |
| O | N y S | E del de la izquierda |

La vuelta se da al terminar el tablero entero. En una columna de tres cuadrados las uniones son S₁–N₂, S₂–N₃ y S₃–N₁. En 1 × 1 el único cuadrado se conecta consigo mismo por las dos diagonales. El cruce de las diagonales no añade un vértice. En ese caso hacen falta dos marcas y bastan dos cualesquiera.

**Regla de dominación total.** Todo vértice, incluso uno marcado, debe tener al menos un vecino marcado. Buscamos el menor número de marcas, que llamaremos $a(n)$.

Escribimos `NE` si marcamos N y E, `∅` si el cuadrado queda vacío y `?` si aún no hemos decidido. En los dibujos de 5 × 5, `A3.E` es el vértice este de la tercera celda de la fila A. Una letra en la celda indica una marca, nunca el mero hecho de estar cubierta.

### La primera trampa

Un punto negro cubre a sus vecinos. Para saber quién cubre al punto negro hay que mirar cuáles de esos vecinos también son negros.

```text
         NS                 NE
          ●                  ●
         / \                / \
        O   E              O   ●
         \ /                \ /
          ●                  S
```

Comparemos los dibujos en un tablero de lado al menos dos, dejando sin marcar el resto.

- En `NS`, las dos cubren O y E. Además, una cubre al S superior y la otra al N inferior. Seis coberturas alcanzan solo cuatro vértices distintos y las marcas quedan descubiertas.
- En `NE`, las marcas se cubren mutuamente y cubren también O y S. Hacia fuera cubren el S superior y el O derecho. Son seis vértices distintos.

La misma diferencia aparece entre `EO` y cualquier pareja contigua. Marcar E y O en todos los cuadrados funciona, pero duplica la cobertura de todos los N y S. En 12 × 12 gastaría 288 marcas.

## 2. Cómo contar sin engañarnos

Hay $4n^2$ vértices. Cada marca aporta tres coberturas. Con $m$ marcas y $u$ vértices aún descubiertos, el exceso sobre los vértices que sí hemos alcanzado es

$$e=3m-(4n^2-u).$$

Cuando hablamos de «solapamientos» contamos **coberturas sobrantes**. Un vértice cubierto dos veces aporta una y uno cubierto tres veces aporta dos. No se pueden restar los $4n^2$ vértices sin comprobar antes si queda alguno descubierto.

Para cualquier solución, $u=0$ y

$$a(n)\geq\left\lceil\frac{4n^2}{3}\right\rceil.$$

En 12 × 12 hay 576 vértices. Con 191 marcas tendríamos como máximo 573 vértices cubiertos. Con 192 disponemos de 576 coberturas. **Si todos están cubiertos, cada uno lo está exactamente una vez.** Si uno recibiera dos, a otro le faltaría una. Es el mismo reparto que dar 576 caramelos a 576 niños.

Llamaremos **perfecta** a una cobertura en la que cada vértice tiene exactamente un vecino marcado. Una solución puede ser óptima sin ser perfecta.

## 3. Cómo apareció el bloque de seis

Si en 12 × 12 repartimos 192 marcas poniendo una o dos por cuadrado, usamos primero 144 y nos quedan 48. Eso da 48 cuadrados con dos marcas y 96 con una. Es una elección para construir un ejemplo. Más adelante permitiremos cuadrados vacíos.

| Única marca | Cubre dentro | Qué hace falta desde fuera |
|---|---|---|
| E u O | N y S | Una E a la izquierda y una O a la derecha |
| N o S | E y O | Una S arriba y una N abajo |

Alternar `E O E O` falla en la unión de `O` con `E`. Los dos extremos que se miran están sin marcar y ninguno tiene otra marca vecina. En cambio, en `NE E O SO` los dos cuadrados centrales reciben justo la ayuda que necesitan. El primero y el último se cubren internamente.

Desde `SO` podemos continuar hacia abajo. Su S cubre al N del cuadrado siguiente. Colocando `S` y luego `N` se cubren las dos marcas entre sí. Falta cubrir el S del último cuadrado, y para eso sirve volver a `NE`.

```text
NE ── E ── O ── SO
                │
                S
                │
                N
                │
                NE
```

Para encajar todas las escaleras escribimos la secuencia en la primera fila y desplazamos cada fila una posición a la izquierda, con vuelta.

```text
NE   E   O  SO   S   N
 E   O  SO   S   N  NE
 O  SO   S   N  NE   E
SO   S   N  NE   E   O
 S   N  NE   E   O  SO
 N  NE   E   O  SO   S
```

**¿Por qué bastan seis comprobaciones?** Al movernos a la derecha o abajo avanzamos una entrada en la secuencia. A la izquierda o arriba retrocedemos una. Si numeramos desde cero, la posición de la celda $(i,j)$ es el resto de dividir $i+j$ entre 6. Toda aparición de una misma posición tiene los mismos tipos de vecinos en las mismas direcciones.

| Posición | Arriba e izquierda | Abajo y derecha | Cómo cubrimos el cuadrado |
|---|---|---|---|
| NE | N | E | Las dos marcas contiguas cubren los cuatro vértices. |
| E | NE | O | E cubre N y S. Llegan E por la izquierda y O por la derecha. |
| O | E | SO | O cubre N y S. Llegan E por la izquierda y O por la derecha. |
| SO | O | S | Las dos marcas contiguas cubren los cuatro vértices. |
| S | SO | N | S cubre E y O. Llegan S desde arriba y N desde abajo. |
| N | S | NE | N cubre E y O. Llegan S desde arriba y N desde abajo. |

**¿Y los bordes?** Si el lado es múltiplo de seis, dar una vuelta completa suma un número entero de períodos en cualquiera de las direcciones. En la esquina inferior derecha del dibujo, S tiene SO arriba y a la izquierda, N abajo y a la derecha. Es el mismo entorno que el de cualquier S interior.

Cada seis cuadrados usan ocho marcas. En 12 × 12 son dos bloques por fila, 16 marcas por fila y 192 en total. Hemos alcanzado la cota inferior. El mismo argumento funciona para $6,12,18,\ldots$ ¿Es también necesario que el lado sea múltiplo de seis?

## 4. El 3 × 3 cambia la respuesta

Para una cobertura perfecta debe cumplirse $3m=4n^2$. Agrupemos filas de tres en tres y después columnas de tres en tres en la parte que queda. Cada grupo retirado tiene un número de cuadrados divisible entre tres.

- Si $n$ es múltiplo de tres, no queda nada.
- Si sobra una fila y una columna, queda un cuadrado.
- Si sobran dos filas y dos columnas, quedan cuatro cuadrados. Al retirar tres sobra uno.

En los dos últimos casos, los cuatro vértices del cuadrado sobrante dejan resto uno al dividir entre tres. Así que **es necesario que el lado sea múltiplo de tres**. Este recuento no dice dónde quedará un defecto en un dibujo concreto.

### La idea que faltaba era dejar casillas vacías

En 3 × 3 tenemos 36 vértices y buscamos 12 marcas. Probamos a usar seis cuadrados con dos marcas y tres vacíos. Al dejar vacío el centro, sus vecinos de arriba, izquierda, derecha y abajo deben tener S, E, O y N, respectivamente.

```text
 A   B   C        ?   S   ?        NO  SE   ∅
 D   E   F   →    E   ∅   O   →    SE   ∅  NO
 G   H   I        ?   N   ?         ∅  NO  SE
```

Dos vacíos contiguos dejarían descubiertos los dos vértices enfrentados. Elegimos C como segundo vacío. Con los bordes conectados, solo G puede ser el tercero. Las marcas que exigen los tres vacíos dan el dibujo de la derecha.

| Vértice del vacío | Lo cubre en C | Lo cubre en E | Lo cubre en G |
|---|---|---|---|
| N | I.S | B.S | D.S |
| E | A.O | F.O | H.O |
| S | F.N | H.N | A.N |
| O | B.E | D.E | I.E |

Los otros seis cuadrados se cubren por dentro. Las 12 marcas bastan.

**Teorema.** Hay cobertura perfecta si y solo si $3$ divide a $n$. En ese caso $a(n)=4n^2/3$. La necesidad descarta los demás tamaños. La suficiencia garantiza que podemos colocar las marcas en todos los tamaños que pasan la prueba aritmética.

Ya demostramos la necesidad. Para la suficiencia repetimos el dibujo de 3 × 3. De nuevo las filas y columnas leen el mismo ciclo, ahora `NO SE ∅`. Cada vacío tiene `SE` arriba y a la izquierda y `NO` abajo y a la derecha. El entorno se conserva al cruzar cualquier borde porque el lado es múltiplo de tres. Cada bloque de nueve cuadrados contiene doce marcas. Eso alcanza la cota inferior y termina la prueba. En particular, también resolvemos los múltiplos impares de tres, como 9 × 9 con 108 marcas y 15 × 15 con 300.

Este patrón utiliza $3(n/3)^2=n^2/3$ cuadrados vacíos. Es una propiedad del dibujo. En 6 × 6 el patrón de seis alcanza el mismo mínimo sin dejar ninguno vacío. El período de una construcción no determina todos los tamaños que admiten solución.

## 5. Qué se rompe en 5 × 5

Tenemos 100 vértices. Con 33 marcas solo generamos 99 coberturas. Una solución de 34 tendría exactamente dos coberturas sobrantes y una de 35 tendría cinco. Para demostrar que el mínimo es 35 basta construirla y descartar 34. El valor 35 ya figura entre los [términos conocidos](../literature.md). El reto es explicarlo a mano.

### Al recortar el patrón de tres

```text
      1   2   3   4   5
 A   NO  SE   ∅  NO  SE
 B   SE   ∅  NO  SE   ∅
 C    ∅  NO  SE   ∅  NO
 D   NO  SE   ∅  NO  SE
 E   SE   ∅  NO  SE   ∅
```

Ocho `NO`, nueve `SE` y ocho vacíos. Son 34 marcas. Los vacíos interiores B2, C4 y D3 conservan su entorno. En los bordes quedan sin cubrir **A3.N, B5.E, C1.O, E2.S, E5.E y E5.S**. En particular, los cuatro vecinos de E5 son `SE`. Le llega ayuda de arriba y de la izquierda, pero le falta por la derecha y por abajo.

Quedan 94 vértices distintos cubiertos. Las 102 coberturas dejan **ocho sobrantes**. Las podemos señalar una por una. Cada unión de la lista aporta dos porque sus extremos se cubren mutuamente y ya estaban cubiertos desde dentro.

```text
A1.N ↔ E1.S       A1.O ↔ A5.E
D1.O ↔ D5.E       A4.N ↔ E4.S
```

¿Qué pasa si retiramos A1.N? A1.O sigue cubierto por A5.E y E1.S por E1.E. Solo perdemos A1.E. Pasamos a 33 marcas, 93 vértices cubiertos y seis coberturas sobrantes. Para recuperar A1.E podemos devolver la marca, poner A1.S o poner A2.O. Las dos alternativas cubren además dos vértices ya cubiertos. El balance no mejora. Esto descarta esa reparación concreta.

### Cuántos vacíos podemos permitirnos

En una fila circular de cinco, dos vacíos son contiguos o están separados por un único cuadrado por el camino corto. El primer caso es imposible. En el segundo, el cuadrado intermedio necesita O y E. Eso duplica la cobertura de N y S. En una columna ocurre lo mismo intercambiando las direcciones.

- Si solo usamos cuadrados con cero o dos marcas, hacen falta 17 dobles y ocho vacíos. Caben como máximo dos vacíos por fila, pues tres obligarían a poner dos consecutivos. Al menos tres filas tendrían dos vacíos y generarían seis coberturas sobrantes.
- Incluso permitiendo cualquier número de marcas por celda, con seis o más vacíos se repetiría fila y también columna. Son al menos dos excesos sobre vértices verticales y dos sobre horizontales. Aunque se crucen en una misma celda, los vértices son distintos. **Con 34 marcas caben como máximo cinco vacíos.**

### Dos formas de colocar cinco vacíos

Un vacío obliga a cada vecino a marcar la punta que lo mira. Esa marca necesita una compañera dentro de su propio cuadrado porque su vecino exterior está vacío. Luego **todo cuadrado contiguo a un vacío cuesta al menos dos marcas**.

Probamos dos distribuciones con un vacío por fila y columna. El número en cada celda ocupada indica cuántos vacíos tiene al lado.

```text
Paso de uno       Paso de dos
∅ 2 0 0 2         ∅ 1 1 1 1
2 ∅ 2 0 0         1 1 ∅ 1 1
0 2 ∅ 2 0         1 1 1 1 ∅
0 0 2 ∅ 2         1 ∅ 1 1 1
2 0 0 2 ∅         1 1 1 ∅ 1
```

Separar los vacíos parecía dar más libertad. En el segundo dibujo obliga a que los veinte cuadrados restantes cuesten al menos dos marcas cada uno. Eso suma 40.

En la diagonal, diez cuadrados tienen dos vecinos vacíos. Si les damos solo las dos marcas forzadas, queda lo siguiente.

```text
 ∅  SO   X   Y  NE
NE   ∅  SO   X   Y
 Y  NE   ∅  SO   X
 X   Y  NE   ∅  SO
SO   X   Y  NE   ∅
```

Con 34 marcas quedarían 14 para las diez incógnitas. Si solo usamos una o dos por cuadrado ocupado, necesitaríamos seis simples y cuatro dobles.

En A3, ni O ni S reciben cobertura exterior. Para cubrir O hace falta N o S, y para cubrir S hace falta E u O. Una sola marca no puede cubrir esos dos vértices contiguos. En A4 pasa lo mismo con N y E. Un giro de 180° alrededor de A1 intercambia A2 con A5, A3 con A4 y `SO` con `NE`. Desplazando las filas se repiten los dos casos. Con los vecinos fijados como en el dibujo harían falta al menos 40 marcas.

También probamos a gastar una tercera marca en los vecinos para ahorrar una en las incógnitas. La primera fila `∅ SOE E O NOE`, desplazada una posición a la derecha en cada fila siguiente, funciona. Los triples son autosuficientes. Los dos simples se ayudan entre sí y reciben la ayuda de los triples por el otro lado. El vacío conserva sus cuatro coberturas. Volvemos a gastar $5(3+1+1+3)=40$.

Estos ejemplos explican por qué cambiamos de estrategia. No hemos clasificado todas las distribuciones de cinco vacíos.

## 6. Contar por filas y columnas

Llamaremos **vertical** a una marca en N o S y **horizontal** a una en E u O. Usaremos la misma convención para los vértices que reciben cobertura. Importa distinguir el tipo de la marca del tipo de vértice que cubre.

| Una marca | Cubre en E u O | Cubre en N o S |
|---|---:|---:|
| Vertical | 2 | 1 |
| Horizontal | 1 | 2 |

Los diez vértices E y O de una fila solo pueden recibir cobertura desde la propia fila. Si la fila tiene $v$ marcas verticales y $h$ horizontales, genera $2v+h$ coberturas sobre esos diez vértices. En una columna, las coberturas sobre los diez N y S son $2h+v$, contando ahora las marcas de esa columna.

**Por qué podemos girar el razonamiento.** La regla de vecindad sigue siendo válida al girar 90°. Una afirmación sobre una fila se convierte en otra sobre una columna intercambiando las direcciones y conservando las hipótesis. No podemos presuponer que las marcas formen un dibujo simétrico.

Cada cobertura sobrante se cuenta una sola vez si sumamos los excesos horizontales de las cinco filas y los verticales de las cinco columnas. En una solución de 34 esa suma vale dos. Un exceso sobre E u O y otro sobre N o S nunca se cancelan.

### Ninguna fila puede tener cinco marcas o menos

Cuatro marcas generan como máximo ocho coberturas horizontales. Con cinco, las cinco deben ser verticales y estar en cuadrados diferentes para cubrir los diez vértices horizontales.

La fila C del ejemplo obliga a poner cinco S en B y cinco N en D. En C faltan marcas horizontales, así que cada N y cada S de C necesita ayuda exterior.

```text
 B    S    S    S    S    S
 C    N    S    N    S    N
 D    N    N    N    N    N
```

En cada columna, la marca de C devuelve la ayuda a una de las dos marcas exteriores. La otra necesita una compañera horizontal dentro de su cuadrado. En el dibujo son dos en B y tres en D. Con cualquier orientación de C suman cinco. Como B y D ya tienen todos sus E y O cubiertos, esas cinco marcas adicionales generan al menos cinco excesos horizontales. Imposible con 34.

Por el mismo argumento, cada columna tiene al menos seis marcas. Y como $5\times7=35$, **existen al menos una fila y una columna de seis marcas**.

### Qué puede haber en una fila de seis

| Verticales | Horizontales | Coberturas de E y O | Consecuencia |
|---:|---:|---:|---|
| 0 a 3 | 6 a 3 | 6 a 9 | Insuficientes |
| 4 | 2 | 10 | Ninguna repetición horizontal en la fila |
| 5 | 1 | 11 | Un exceso horizontal |
| 6 | 0 | 12 | Dos excesos horizontales |

Con cuatro verticales y dos horizontales, las cuatro verticales deben estar en cuadrados distintos. Dos opuestas en un cuadrado duplicarían E y O. En el quinto faltan las dos coberturas horizontales. Si es el cuadrado 3, solo pueden llegar desde 2.E y 4.O. **El 3 queda vacío.**

Con cinco verticales y una sola horizontal debe haber una vertical en cada cuadrado. Si faltase en alguno, harían falta dos marcas horizontales para cubrir sus dos extremos.

### Descartamos el tablero sin vacíos

Supongamos que no hay vacíos. Si solo usamos simples y dobles, habría 16 simples y nueve dobles. La prueba siguiente evita depender de ese reparto.

1. Por la tabla, cada fila de seis consume al menos un exceso horizontal, ya que el caso de cuatro verticales exige un vacío. Cada columna de seis consume al menos un exceso vertical por la misma razón.
2. Como solo hay dos excesos, hay exactamente una fila y una columna de seis. Ambas consumen uno. Las otras cuatro filas tienen al menos siete marcas y suman 28, así que tienen siete cada una. Lo mismo vale en las columnas.
3. En una fila de siete necesitamos $v+h=7$ y $2v+h=10$. Son tres verticales y cuatro horizontales. La fila de seis tiene cinco verticales y una horizontal.

| Filas | Verticales por fila | Horizontales por fila | Marcas por fila |
|---|---:|---:|---:|
| A | 5 | 1 | 6 |
| B, C, D y E | 3 | 4 | 7 |
| Total en el tablero | 17 | 17 | 34 |

Podemos llamar A a la fila de seis por la circularidad del tablero. Cuatro de sus cuadrados tienen solo una marca vertical. Cada uno necesita recibir cobertura exterior en N y en S. Hacen falta **ocho** marcas verticales entre B y E. Solo hay **seis**. Contradicción.

La distribución de la tabla se dedujo bajo la hipótesis de que no había vacíos. Al volver a admitirlos no podemos arrastrar esa conclusión.

## 7. Una fila de seis con un vacío

Volvimos a la distribución de cuatro verticales y dos horizontales. Podemos llamar A a la fila y 3 a la posición vacía. Las marcas 2.E y 4.O son obligatorias. En los cuadrados 1 y 5 hay una única marca vertical. Los tres cuadrados 1, 3 y 5 necesitan ayuda exterior en N y S. Eso exige seis marcas verticales entre las filas vecinas.

```text
       1    2    3    4    5
 E     S    ?    S    ?    S
 A     N   NE    ∅   NO    N
 B     N    ?    N    ?    N
```

Las N de A1 y A5 son una elección para dibujar. Cambiarlas por S no modifica las seis exigencias. En B y E figuran solo las marcas ya obligatorias.

### Lo que aprendimos intentando completar B

Si B solo tiene las tres verticales dibujadas, para cubrir los extremos horizontales de B2 y B4 hacen falta B1.E, B3.O, B3.E y B5.O. Con esas marcas obtenemos

```text
 B    NE    ∅   NOE   ∅   NO
```

B3.O y B3.E cubren ambos a B3.N y B3.S. Eso ya consume dos excesos verticales. Si E también tuviera solo tres verticales, repetiría el problema. No pueden tener solo tres cada una.

En este intento, B2 y B4 vacíos obligan a cambiar A2.N y A4.N por A2.S y A4.S para cubrir B2.N y B4.N. Entonces E2.S queda sin ayuda desde A. Marcar E2.O duplica E1.E y marcar E2.E duplica E3.O. Cualquiera de las dos alternativas añade un tercer exceso. Añadir una N o una S en E2 no cubre E2.S.

### El argumento que sobrevive a todos los cambios de orientación

Retiramos las decisiones provisionales sobre B y E. Solo conservamos las seis marcas exteriores exigidas en las columnas 1, 3 y 5. Las dos opciones de A2 llevan a un exceso horizontal de una forma u otra.

| Marca vertical en A2 | Vértice que pierde la ayuda de A | Marca interior que exige | Vértice que recibe cobertura de más |
|---|---|---|---|
| S | E2.S | E2.O o E2.E | E1.E o E3.O |
| N | B2.N | B2.O o B2.E | B1.E o B3.O |

En la columna 4 ocurre lo mismo. La marca horizontal que se exige en E4 o B4 duplica el E de la columna 3 o el O de la 5, en esa misma fila. Si ambas obligaciones apuntan al cuadrado 3, una llega a O y la otra a E. Son dos excesos distintos.

**Conclusión.** Una fila de seis con cuatro marcas verticales y dos horizontales fuerza al menos dos excesos horizontales en las filas vecinas. Esto no depende de que hayamos completado B o E de una forma concreta.

## 8. Qué aporta esto al 11 × 11

El bloque de seis deja de cerrar limpiamente al cortar en 5 u 11. Eso no impide cubrir el tablero. La diferencia es que aparece una cobertura de más en cada fila.

Para $n=6k+5$, con $k\geq0$, escribimos $k$ bloques completos y las cinco primeras posiciones de otro. Desplazamos cada fila una posición a la izquierda.

```text
 5    NE E O SO S
11    NE E O SO S N | NE E O SO S
17    NE E O SO S N | NE E O SO S N | NE E O SO S
```

En la unión final leemos `SO S NE`. En el cuadrado `S`, el N recibe ayuda de la S de `SO` desde arriba y el propio S la recibe de la N de `NE` desde abajo. La primera `NE` se cubre por dentro y, además, su N recibe ayuda de la última S de la banda desde arriba. Las demás posiciones conservan las ayudas del bloque de seis. En cada fila hay $8k+7=(4n+1)/3$ marcas.

Así se ven las 35 marcas que intentábamos mejorar. La cobertura adicional cae en el N de cada `NE`.

```text
NE   E   O  SO   S
 E   O  SO   S  NE
 O  SO   S  NE   E
SO   S  NE   E   O
 S  NE   E   O  SO
```

| Lado | Vértices | Marcas de la construcción | Coberturas sobrantes |
|---:|---:|---:|---:|
| 5 | 100 | 35 | 5 |
| 11 | 484 | 165 | 11 |
| 17 | 1156 | 391 | 17 |
| 23 | 2116 | 713 | 23 |

Así obtenemos a mano la **cota superior** $a(n)\leq n(4n+1)/3$. La [prueba de 11](../proofs/once.md) y el [diario de experimentos](../journal.md) dan el contexto de los resultados previos.

**Conjetura de la sesión.** Si $n=6k+5$, toda cobertura completa tiene al menos $n$ coberturas sobrantes. De ser cierta, la cota superior sería el mínimo para toda la familia. En 11 × 11 querríamos excluir las 164 marcas, que dejan $3\times164-484=8$ excesos. En 5 × 5 queremos excluir las 34, que dejan dos. La misma pregunta aparece a escalas distintas.

Este cuaderno recoge el razonamiento de la sesión. No establece prioridad, no contiene una formalización en Lean y no sustituye la exclusión por ordenador de 164.

<a id="donde-lo-dejamos"></a>

## 9. Cierre del 5 × 5

**¿Cómo sabemos que la columna de seis marcas tiene la misma distribución que la fila?**

Que el tablero sea cuadrado permite intercambiar las reglas de filas y columnas. Para intercambiar las conclusiones necesitamos verificar las hipótesis.

Supongamos que en 5 × 5 existe una solución de 34 y contiene la fila del apartado 7. Esa fila obliga a gastar los dos excesos sobre vértices horizontales. Por tanto, en todas las columnas cada vértice vertical debe recibir cobertura exactamente una vez.

Ya sabemos que alguna columna tiene seis marcas. Si en ella hay $h$ horizontales y $v$ verticales, deben cumplirse

$$h+v=6,\qquad 2h+v=10.$$

Restar las dos igualdades da $h=4$ y por tanto $v=2$. Pasemos de las cantidades a las posiciones.

¿Podrían dos de las cuatro horizontales ser E y O del mismo cuadrado? Ambas cubrirían N y S de ese cuadrado, imposible porque no queda ningún exceso vertical. Hay una horizontal en cada uno de cuatro cuadrados. Al quinto, sin horizontal, solo le pueden llegar las coberturas de N y S desde la S de arriba y la N de abajo. Esas son las dos marcas verticales de la columna. El quinto cuadrado queda vacío. Se cumplen así todas las hipótesis del apartado 7 con las direcciones giradas.

### Tres casos que agotan las posibilidades

Por el apartado 6 hay al menos una fila y una columna de seis marcas. Llamaremos H y V al número de coberturas sobrantes sobre vértices horizontales y verticales, respectivamente. Disponemos de H + V = 2.

1. **Hay una fila con cuatro verticales y dos horizontales.** El apartado 7 exige H ≥ 2. Entonces V = 0 y, como acabamos de ver, una columna de seis cumple las hipótesis del mismo argumento girado. Exige V ≥ 2. Contradicción.
2. **No hay tal fila, pero hay una columna con cuatro horizontales y dos verticales.** Al girar el tablero un cuarto de vuelta queda el caso 1, ya descartado.
3. **No hay ninguna de las dos.** Por la tabla del apartado 6, cada fila de seis aporta al menos un exceso horizontal y cada columna de seis al menos uno vertical. Solo caben una de cada y H = V = 1. La fila de seis tiene cinco verticales y una horizontal. Las otras cuatro filas reúnen 28 marcas y tienen al menos siete cada una, luego tienen siete cada una. Como el único exceso horizontal ya está gastado, en cada una se cumple $v+h=7$ y $2v+h=10$. Son tres verticales y cuatro horizontales.

En el tercer caso, cada celda de la fila de seis tiene una vertical. Si faltase en alguna, sus dos extremos horizontales necesitarían dos marcas horizontales exteriores y en la fila solo hay una. Así, cuatro celdas tienen únicamente una marca vertical. Cada una exige una S arriba y una N abajo. Las dos filas vecinas tendrían que aportar **ocho verticales** y solo tienen **tres más tres**. Esta vez el reparto se deduce de los excesos, sin suponer que el tablero carezca de vacíos.

Quedan descartadas las 34 marcas. El apartado 8 construye una solución de 35, luego **a(5) = 35**. La [otra prueba](../proofs/cinco.md) agrupa los casos por filas antes de girar. Ambas explican a mano un valor conocido. Para 11 × 11 la exclusión de 164 sigue dependiendo de la enumeración.

## 10. ¿Forman siempre los excesos una línea cerrada?

Después del [intercambio](../proofs/once.md#por-qué-basta-excluir-164-sin-parejas-dobles) cada pareja de opuestos lleva cero o una marca. La ficha A indica que N y S están vacíos. B indica que E y O están vacíos. Una celda admite las dos fichas. Para cada celda exigimos

$$A_{izq}+B_{centro}+A_{der}\le 1,\qquad B_{arriba}+A_{centro}+B_{abajo}\le 1.$$

Una A a la izquierda obliga a marcar O en el centro, una A a la derecha obliga a marcar E. B en el centro prohíbe ambas marcas. Por eso a lo sumo uno de los tres indicadores puede valer uno. En vertical ocurre lo mismo.

**¿Y la vuelta?** Si hay una exigencia exterior, orientamos la marca hacia ella. Si la pareja está ocupada y nadie exige su ayuda, elegimos cualquiera de sus dos extremos. Así se cubren todos los vértices. Cuando falta la cobertura interior de una pareja, las dos marcas exteriores que necesita quedaron forzadas. Por tanto, con F fichas usamos $2n^2-F$ marcas y maximizar F equivale a minimizar las marcas.

### Dónde nace el exceso y dónde se recibe

Una desigualdad con suma cero identifica una **pareja libre**. La pareja contiene una marca, pero podemos elegir su orientación. Su vecino exterior ya está cubierto desde dentro y recibe una cobertura de más. Al invertir la marca, el exceso cambia de destino. Las fichas siguen siendo las mismas.

Cada ficha figura en tres desigualdades. Hay $2n^2-3F$ parejas libres, exactamente el exceso $3(2n^2-F)-4n^2$. Distinguimos así dos dibujos, el de las celdas que contienen parejas libres y el de las celdas que reciben cobertura repetida.

Decimos que un dibujo **da la vuelta** si contiene un camino cerrado que rodea el toro. Permitimos pasos entre celdas que comparten lado o esquina, incluidos los cruces de borde. Desplegamos el recorrido en una cuadrícula infinita. Si al volver a la misma celda el desplazamiento es un múltiplo de n distinto de cero en alguna coordenada, hay vuelta. Un pequeño circuito local no basta. Si dos vértices de una celda reciben excesos, contamos ambos para el exceso y una sola celda para la conectividad.

### Enumeración completa de 5 y 7

| Lado | Máximo de fichas | Configuraciones de fichas | Parejas libres por configuración | Configuraciones con vuelta de las libres | Orientaciones sin parejas dobles | Con vuelta de los excesos recibidos |
|---|---:|---:|---:|---:|---:|---:|
| 5 | 15 | 20 | 5 | 20 | 640 | 40 |
| 7 | 30 | 98 | 8 | 0 | 25 088 | 0 |

Estos dos representantes generan el catálogo completo por traslaciones, giros y reflexiones. Al intercambiar ejes se intercambian A y B. X significa ambas fichas y el punto, ninguna. A la derecha de cada representante, los asteriscos indican las parejas libres.

```text
5 × 5              7 × 7
.A.BB   .*...      ...X..X   .*...*.
A.BB.   *....      .X..AA.   *......
.BB.A   ....*      ..X..AA   ...*...
BB.A.   ...*.      X...X..   ..*..*.
B.A.B   ..*..      .B.X..X   .......
                   .BB..X.   *..*...
                   X.B.X..   .......
```

En 5 las cinco libres forman una diagonal. De las 32 orientaciones de cada configuración solo dos conservan la vuelta en los destinos. Entre las 640 orientaciones, 400 tienen destinos conectados sin vuelta y 200 presentan dos componentes. En 7 las parejas libres forman seis componentes y los destinos siempre tienen entre tres y siete.

### Contraejemplo con una sola marca

En la banda de 35 del apartado 8, cambiemos **A5.S por A5.N**. Ambos extremos cubren E y O de su propio cuadrado. B5.N pierde la cobertura exterior, pero conserva la de B5.E. En cambio, E5.S, que ya estaba cubierto por E5.O, recibe además la de A5.N. Nadie queda descubierto.

```text
Excesos antes     Excesos después
    12345             12345
 A  *....          A  *....
 B  ....*          B  .....
 C  ...*.          C  ...*.
 D  ..*..          D  ..*..
 E  .*...          E  .*..*
```

El mismo cambio funciona en la banda de 11. En coordenadas desde cero, los excesos iniciales están en $i+j=0$ módulo n. Cambiar S por N en $(0,n-1)$ traslada el exceso de $(1,n-1)$ a $(n-1,n-1)$. Al borrar el primer punto la diagonal se abre. El nuevo punto solo toca a $(0,0)$ entre los puntos restantes para $n\ge5$. Así hay una solución óptima de 165 cuyos excesos tampoco cierran.

**Alcance.** Queda refutada la necesidad de que los excesos recibidos formen una línea cerrada, incluso para lados de la forma 6k + 5. Sigue abierta la cota de al menos n excesos para esa familia. El 7 pertenece a otra clase de tamaños y no decide si las parejas libres deben dar la vuelta en 6k + 5.

### Cómo repetirlo

Desde la carpeta del problema, con el [entorno del proyecto](../README.md#entorno), ejecutar

```bash
.venv/bin/python -B experiments/fichas.py
```

[El enumerador](../experiments/fichas.py) descarta primero una ficha más con CP-SAT. A continuación fija el máximo y exige que termine la enumeración de todas las soluciones, sin reducir por simetrías. Solo después comprueba que las imágenes de una configuración coinciden con el conjunto entero. La función `optimas(n, objetivo)` devuelve la lista completa. Cada terna identifica fila, columna y tipo de ficha, con índices desde cero y tipos 0 para A y 1 para B.

Para cada configuración prueba las dos orientaciones de cada pareja libre y calcula la cobertura en el grafo original. Se cuentan todas las soluciones **sin parejas dobles**. El intercambio conserva el valor mínimo, pero puede enviar varias soluciones a una misma configuración reducida.
