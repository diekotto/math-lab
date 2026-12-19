# Cuánto cuesta exigir simetría por reflexión

**Resultado parcial comprobado por ordenador, 19 de diciembre de 2026.** El máximo **impar** con siete colores y simetría por reflexión es **71**. Hay exactamente tres particiones en esa longitud. Ninguna admite siquiera una posición más, aunque se permita romper la simetría al añadirla. En 73, 75, 77 y 79 el mínimo bajo esa condición es **ocho**.

## Qué simetría se exige

Una palabra es válida si en cada progresión aritmética de cuatro términos aparecen al menos tres colores. Su partición es simétrica si existe una permutación $s$ de los nombres de los colores tal que $c(n+1-i)=s(c(i))$ en todas las posiciones. Por ejemplo, la palabra 12021 es un palíndromo. La palabra 12012 cumple la regla de reflexión intercambiando 1 y 2. La misma permutación debe funcionar en todas las posiciones.

Al reflejar dos veces, cada color usado vuelve a sí mismo. Se pueden fijar los nombres no utilizados. La permutación resultante solo tiene puntos fijos y parejas intercambiadas. En longitud impar el color central queda fijo. Lo llamaremos 0. Renombrando los otros colores, los intercambios son los primeros $p$ de $(1,2),(3,4),(5,6)$, con $0\le p\le 3$. Si $p=0$, los desplazamientos $-3,-1,1,3$ respecto al centro tienen como mucho dos colores. Esto descarta los palíndromos ordinarios de longitud impar al menos siete.

## La cuenta finita

Los dos programas enumeran palabras para cada valor de $p$. El primero evita simetrías de la paleta. El segundo conserva todos los nombres una vez fijados el color central y la permutación. Para comparar particiones se asignan las etiquetas 0, 1, … por orden de primera aparición. La inversión ya representa la misma partición por definición.

| Longitud | Parejas | Nodos del primero | Nodos del segundo | Listas del segundo | Particiones |
|---:|---:|---:|---:|---:|---:|
| 57 | 1 | 4705 | 3 222 053 | 192 | 4 |
| 59 | 1 | 5372 | 3 160 709 | 0 | 0 |
| 71 | 1 | 2611 | 2 551 949 | 0 | 0 |
| 71 | 2 | 319 738 | 17 062 383 | 32 | 2 |
| 71 | 3 | 66 324 | 9 651 937 | 48 | 1 |
| 73 | 1 | 2291 | 2 356 733 | 0 | 0 |
| 73 | 2 | 306 944 | 15 931 567 | 0 | 0 |
| 73 | 3 | 58 465 | 8 418 385 | 0 | 0 |

Cada nodo corresponde a una llamada recursiva. Se comparan todas las palabras normalizadas que devuelven, además de los totales.

**Primera enumeración.** [reflexion.cpp](../experiments/reflexion.cpp) genera las filas por comienzo y salto. Conserva los dominios de las dos posiciones reflejadas como imágenes mutuas por $s$. Si el centro y el desplazamiento $t$ tienen color 0, también lo tiene $-t$. Cuando cabe $2t$, la fila $(-t,0,t,2t)$ falla. Por eso se excluye ese color en ambos lados para tales valores de $t$.

En cada fila, si dos puntos tienen color $x$, los otros dos deben evitar $x$ y ser distintos entre sí. Cuando estos últimos se reflejan uno en otro deben evitar además todos los colores fijos. Cada dominio que queda reducido a una opción reactiva la regla. Basta procesar el miembro izquierdo de cada pareja porque la fila reflejada también existe. Toda eliminación forzada se aplica en espejo. Al final, cualquier fila inválida habría violado esta regla en alguna pareja repetida.

Se elige un dominio no unitario de tamaño mínimo. Entre los colores sin usar basta probar un fijo y un miembro de una pareja libre, si existen. En efecto, se pueden permutar los fijos no asignados, permutar las parejas libres o intercambiar sus dos miembros sin alterar ninguna elección anterior. Esas operaciones conmutan con $s$ y conservan todas las reglas de eliminación. Un dominio vacío descarta la rama.

**Segunda enumeración.** [recontar.cpp](../experiments/recontar.cpp) genera las progresiones por sus extremos. Prueba todas las etiquetas compatibles en una posición libre y su reflejo. Después de cada asignación suma el número de colores visibles en una fila y el número de huecos. Si la suma es menor que tres, la rama es imposible. Si es tres, cada hueco debe aportar un color nuevo. Se eliminan los visibles. Una lista completa que pasa las pruebas satisface el enunciado, y toda solución sigue una de las ramas. Las dos implementaciones comparten la reducción matemática a $p$ y al color central. Sus reglas de descarte son diferentes.

**Comprobaciones cruzadas.** Para longitud siete se probaron directamente las $7^3$ mitades izquierdas por cada $p$. Las tres enumeraciones coinciden tras normalizar. En longitud 71 las tres formas utilizan los siete colores. En el caso de dos parejas, cada partición admite $2^2\cdot 2!\cdot 2!=16$ formas de nombrarla conservando la permutación y el centro. Con tres parejas hay $2^3\cdot 3!=48$. Así se explican las 32 y 48 listas de la tabla. Con siete nombres libres, las tres particiones dan en total $3\cdot 7!=15\,120$ palabras.

## La prueba corta del máximo

Las tres palabras completas están en [simetricas.json](../experiments/simetricas.json), dos en `dos` y una en `tres`. A partir de cada una, estos son los fallos al añadir un color por la derecha. Solo es necesario comprobar las 23 filas que acaban en 72.

| Palabra | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Primera | 4 | 2 | 3 | 2 | 2 | 3 | 3 |
| Segunda | 4 | 2 | 4 | 3 | 2 | 3 | 3 |
| Tercera | 1 | 4 | 4 | 4 | 4 | 3 | 1 |

Todos los valores son positivos. Invirtiendo y renombrando se obtiene la imposibilidad de extender por la izquierda. Toda palabra simétrica impar más larga tendría un bloque central simétrico de 71 y un punto a su derecha. Imposible. Las tres exclusiones directas en longitud 73 comprueban por separado esta conclusión.

La palabra de 79 en `ocho` intercambia tres parejas y fija 0 y 7. Las 1001 filas se distribuyen en 606 con tres colores y 395 con cuatro. Al recortarla por ambos extremos se obtienen las demás longitudes impares anunciadas. La cuenta de 57 y 59 da también el máximo impar de 57 si se permite una sola pareja intercambiada. El recorte siempre conserva la permutación, incluso si desaparecen colores.

## Consecuencia para el caso libre de 79

Si existe una solución de siete colores, sus ventanas de 78 tienen que ser **inequivalentes aun permitiendo invertir y renombrar**.

- Si una se obtiene de la otra renombrando, $c(i+1)=s(c(i))$ para $1\le i\le 78$. El ciclo del primer color tiene longitud $r\le 7$. Entonces $1,1+r,1+2r,1+3r$ llevan todos el mismo color.
- Si se obtiene invirtiendo y renombrando, $c(80-i)=s(c(i))$ para $1\le i\le 78$. Al restringir a las posiciones 2 a 78 se obtiene una palabra simétrica de longitud 77, imposible por el máximo demostrado.

Ninguna de las dos ventanas puede pertenecer a la [familia conocida de cuatro variantes](../literature.md#qué-aprendemos-de-la-construcción-de-78). El [control de los extremos](../experiments/extremos.mjs) comprueba las 56 extensiones en ambos sentidos y todas dejan al menos dos fallos. Estos resultados no excluyen dos ventanas de familias distintas todavía desconocidas.

## Reproducción

Desde la carpeta de la partida, el primer comando contrasta las listas. El segundo compila y ejecuta las dos enumeraciones de la tabla, en serie. Se usaron Node 24.17.0 y Apple Clang 21 con C++20. El cálculo completo tardó unos 29 segundos.

```bash
node experiments/reflexion.mjs
node --single-threaded experiments/reflexion.mjs --auditar
node experiments/extremos.mjs
(cd lean && LEAN_NUM_THREADS=1 lake build)
```

[Lean](../lean/Erdos160/Reflexion.lean) comprueba los ejemplos de 71 y 79, el recorte, los bloqueos y la deducción del máximo a partir de `Clasificacion71`. Esta proposición es una **hipótesis explícita** de los dos últimos teoremas. La clasificación se respalda con los dos algoritmos, fuera de Lean. No se usa la exclusión de seis de Schluer. El resultado libre de 79 y el máximo para longitudes pares quedan fuera de esta prueba.
