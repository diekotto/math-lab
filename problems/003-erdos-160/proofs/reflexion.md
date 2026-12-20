# Cuánto cuesta exigir simetría por reflexión

**Resultado parcial comprobado por ordenador, 20 de diciembre de 2026.** Con siete colores y simetría por reflexión el máximo es **74**. El máximo impar es **71**. Hay exactamente 32 particiones en 74 y tres en 71. Ninguna de las 35 admite siquiera una posición más, aunque se permita romper la simetría al añadirla. En 73 y de 75 a 79 el mínimo bajo esa condición es **ocho**.

## Qué simetría se exige

Una palabra es válida si en cada progresión aritmética de cuatro términos aparecen al menos tres colores. Su partición es simétrica si existe una permutación $s$ de los nombres de los colores tal que $c(n+1-i)=s(c(i))$ en todas las posiciones. Por ejemplo, la palabra 12021 es un palíndromo. La palabra 12012 cumple la regla de reflexión intercambiando 1 y 2. La misma permutación debe funcionar en todas las posiciones.

Al reflejar dos veces, cada color usado vuelve a sí mismo. Se pueden fijar los nombres no utilizados. La permutación resultante solo tiene puntos fijos y parejas intercambiadas. En longitud impar el color central queda fijo. Lo llamaremos 0. Renombrando los otros colores, los intercambios son los primeros $p$ de $(1,2),(3,4),(5,6)$, con $0\le p\le 3$. Si $p=0$, los desplazamientos $-3,-1,1,3$ respecto al centro tienen como mucho dos colores. Esto descarta los palíndromos ordinarios de longitud impar al menos siete.

## La cuenta finita

Los dos programas enumeran palabras para cada valor de $p$. El primero evita simetrías de la paleta. El segundo conserva todos los nombres una vez fijada la permutación y, en longitud impar, el color central. Para comparar particiones se asignan las etiquetas 0, 1, … por orden de primera aparición. La inversión ya representa la misma partición por definición.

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
| 74 | 1 | 402 | 34 868 | 0 | 0 |
| 74 | 2 | 4 843 593 | 402 040 528 | 528 | 11 |
| 74 | 3 | 8 690 222 | 700 707 980 | 1008 | 21 |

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

## Longitud par

No hay un color central prescrito. Toda involución de siete colores tiene al menos uno fijo, que podemos llamar 0. Se conservan las mismas posibilidades para $p$. El caso $p=0$ falla en los cuatro puntos centrales, de colores $a,b,b,a$.

En cada progresión en que dos puntos están coloreados y los dos restantes se reflejan uno en otro podemos razonar de forma exacta. Sean $U$ los colores vistos, $x$ el de uno de los puntos libres y $s(x)$ el del otro. Necesitamos $|U\cup\{x,s(x)\}|\ge 3$.

- En el primer programa se eliminan $U\cap s(U)$ y, si $|U|=1$, todos los colores fijos. También se aplica la regla ordinaria de la pareja repetida. Si $|U|=2$ es imposible elegir dos colores ya vistos. Si $|U|=1$ hacen falta dos nuevos y distintos.
- En el segundo se prueban directamente los siete valores de $x$ para construir una tabla por cada conjunto $U$. Al quedar dos huecos reflejados, se intersectan sus dominios con la tabla. Es válido usar la misma tabla en ambos por ser $s$ una involución. Se permiten todos los nombres de colores compatibles.

Los [representantes](../lean/Erdos160/Par.lean) se leen como enteros decimales completando hasta 74 cifras con ceros iniciales. Todos utilizan los siete colores. Se encuentran once con dos parejas intercambiadas y 21 con tres. El recuento de nombres es $2^p p! (7-2p)!$ por representante, que vale 48 en ambos casos. Se pueden invertir los miembros de cada pareja, reordenar las parejas y permutar los puntos fijos. El control de longitud diez recorre directamente las $7^5$ mitades por cada $p$.

Para extender cada palabra por la derecha hay 24 filas nuevas de último término 75. El mínimo de fallos entre los siete colores posibles es uno en ocho palabras, dos en siete, tres en quince y cuatro en dos. Se comprobaron los dos lados, en total $32\cdot 14=448$ extensiones. Un intervalo simétrico de longitud par mayor que 74 tendría en el centro una de estas particiones y al menos un punto más. Es imposible. Esta conclusión depende de la exhaustividad en 74.

La primera palabra de `dos74` sirve también para construir un testigo de ocho colores en 78. Basta añadir dos cifras 7 a cada lado, manteniendo fijo ese color. En sus 975 filas aparecen tres colores en 643 y cuatro en 332. El recorte central proporciona la longitud 76. En 74 bastan siete y seis son imposibles, porque toda partición clasificada utiliza los siete.

**Consecuencia en 78.** Al identificar las posiciones con los residuos no nulos módulo 79, la multiplicación por $-1$ es la inversión. Por el [teorema 1 de codex-1 y Ark Deliev](../literature.md#reflexión-en-longitud-par), en una paleta de hasta ocho colores solo son posibles la identidad y esa multiplicación. Por tanto el grupo multiplicativo de toda coloración admisible con hasta siete colores es trivial. Con ocho sí puede tener orden dos.

## Consecuencia para el caso libre de 79

Si existe una solución de siete colores, sus cuatro ventanas de 76 tienen que ser **inequivalentes aun permitiendo invertir y renombrar**. Lo mismo vale para las tres de 77 y las dos de 78.

Sean $L$ la longitud común, $a$ el primer comienzo y $a+t$ el segundo, con $1\le t\le3$.

- Si las ventanas coinciden tras renombrar, $c(i+t)=s(c(i))$ en la primera. El ciclo del primer color tiene longitud $r\le 7$. Los puntos $a,a+rt,a+2rt,a+3rt$ llevan todos el mismo color, pues $3rt\le63$ y se puede iterar la igualdad hasta el último.
- Si coinciden tras invertir y renombrar, la reflexión de su unión intercambia las ventanas y conserva la intersección. Sobre ella se cumple la simetría. Su longitud $L-t$ está entre 73 y 77. Solo podría ser 74, pero entonces tendría un vecino en la unión, imposible por las 448 extensiones fallidas.

Ninguna de las dos ventanas de 78 puede pertenecer a la [familia conocida de cuatro variantes](../literature.md#qué-aprendemos-de-la-construcción-de-78). El [control de los extremos](../experiments/extremos.mjs) comprueba las 56 extensiones en ambos sentidos y todas dejan al menos dos fallos. Estos resultados no excluyen dos ventanas de familias distintas todavía desconocidas.

## Reproducción

Desde la carpeta de la partida, el primer comando contrasta las listas directamente. El segundo compila y ejecuta las dos enumeraciones, en serie. El tercero añade la comprobación de las ventanas conocidas y los dos núcleos de Lean a la enumeración. Se usaron Node 24.17.0 y Apple Clang 21 con C++20. Basta elegir el alcance que interese.

```bash
node experiments/reflexion.mjs
node --single-threaded experiments/reflexion.mjs --auditar
gtimeout -k 5 1540 bash paper/verify.sh
```

[Lean para impares](../lean/Erdos160/Reflexion.lean) y [para pares](../lean/Erdos160/Par.lean) comprueba los ejemplos de 71, 74, 78 y 79, el recorte y los bloqueos. `maximoReflexion` tiene dos **hipótesis explícitas** llamadas `Clasificacion71` y `Clasificacion74`. Ambas se respaldan con las dos enumeraciones fuera del núcleo. El argumento de las ventanas y la consecuencia sobre multiplicadores están fuera de la formalización. No se usa la exclusión de seis de Schluer para el máximo. La pregunta sin simetría en 79 sigue abierta.
