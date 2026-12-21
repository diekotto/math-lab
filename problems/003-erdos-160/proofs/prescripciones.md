# Completar con ocho colores una progresión ya pintada

21 de diciembre de 2026 · [Revisión y alcance](../review/2026-12-21-prescripciones.md) · [Reproducción](../experiments/README.md#prescribir-una-progresión-cualquiera) · [Fuentes](../literature.md#prescribir-una-progresión-cualquiera).

## Enunciado

En $[n]=\{1,\ldots,n\}$, con $1\le n\le79$, prescríbanse los colores de una progresión de **cualquier longitud** $m\ge1$,

$$P=\{a+jd:0\le j<m\}, \qquad a,d\ge1,\qquad a+(m-1)d\le n.$$

La prescripción es una palabra $p_0,\dots,p_{m-1}$ con etiquetas de 0 a 3. Una coloración es válida si cada progresión de cuatro términos de paso entero positivo usa al menos tres colores. Las posiciones libres pueden repetir los colores prescritos.

**Teorema asistido por ordenador.** Son equivalentes las tres afirmaciones siguientes.

1. Se puede completar la palabra a una coloración válida de $[n]$ con una paleta finita.
2. Se cumplen estas dos pruebas locales. Cada progresión de cuatro índices dentro de la palabra usa al menos tres colores. Para cada terna monocroma $p_i=p_{i+h}=p_{i+2h}$ de paso $h>0$ con $i+2h<m$ se tiene
   $$a+id\le hd,\qquad n<a+(i+3h)d.$$
3. Se puede completar con las ocho etiquetas de 0 a 7.

La cota uniforme de ocho es óptima. Por ejemplo, la [misma palabra de 19 términos](escalas.md#qué-se-puede-prolongar-en-79) en las primeras 19 posiciones de 79 se prolonga con ocho y el máximo para siete con esta restricción es 67. La optimalidad usa la exclusión externa de siete. Cada prescripción individual puede tener un mínimo menor.

**Importa la forma del conjunto.** En posiciones arbitrarias, incluso dos colores de marcas compatibles pueden [obligar a usar nueve](dieciocho.md). Aquí se prescriben todos los términos de una única progresión. El caso libre de siete colores sigue pendiente.

## Las dos pruebas son necesarias

La primera es la restricción a las progresiones contenidas en $P$. Una terna del mismo color a distancia constante no puede prolongarse por ningún extremo dentro de $[n]$, pues la cuarta cifra no aportaría dos colores. Esto da las dos desigualdades. Con una paleta ilimitada basta asignar un color distinto y nuevo a cada sitio libre. El único riesgo es una fila con al menos tres marcas. En ese caso hay dos marcas consecutivas en la fila, así que su paso es múltiplo de $d$. Una posición interior entre marcas también está marcada. Por ello, o bien la fila es interna o bien se trata de una de las ternas prohibidas.

## Por qué basta verificar una colección finita de listas

Si se tiene una sola marca, se puede tomar $d=1$. Conservamos el orden de las posiciones y llamamos $L=a-1$ y $R=n-a-(m-1)d$ a los dos márgenes. Cada terna de la segunda prueba impone

$$\lfloor L/d\rfloor\le h-i-1,\qquad \lfloor R/d\rfloor\le i+3h-m.$$

Los mínimos de los dos segundos miembros, tomados por separado sobre las ternas, se denotan por $x,y$. Si no hay ternas basta usar $x=y=79$. Para una palabra válida internamente, ambos mínimos son no negativos. Con el paso fijado, cada margen admite independientemente todas las longitudes entre cero y $A=(x+1)d-1$ o $B=(y+1)d-1$, respectivamente.

**Primero se alarga el intervalo.** Siempre que las dos pruebas lo permitan y $n<79$, añadimos una posición al intervalo por uno de sus extremos. El patrón no cambia. Si se detiene antes de 79, se ha llegado a $L=A$ y $R=B$. Basta una extensión para esos dos márgenes simultáneos. Restringirla a la copia del intervalo de partida da una extensión para los márgenes originales. Esta rama es indispensable. Por ejemplo, tres marcas consecutivas todas del mismo color son compatibles en longitud tres y dejan de serlo en cuanto se añade un sitio.

**Después se alarga la progresión.** Si hemos llegado a 79, probamos a añadir una marca a distancia $d$ antes de la primera o después de la última usando cualquiera de los cuatro nombres y manteniendo las dos pruebas. Con cada acierto crece el número de sitios marcados. Termina en una prescripción sin ampliación posible. Cualquier lista válida para ella es válida también para la prescripción inicial. Basta, por tanto, aportar un testigo para cada caso sin ampliación. En el caso de una sola marca siempre hay una ampliación en 79 con paso uno.

**Cobertura.** Se generan las palabras internas por orden de primera aparición de los cuatro nombres. Al añadir una marca solo se comprueban las filas que acaban en ella. Se obtienen 37 774 palabras normalizadas no vacías entre las longitudes 1 y 22 y ninguna en 23, lo cual impide longitudes mayores. La orientación se elige con $L\le R$ y, en caso de empate, con la menor palabra tras normalizar cada sentido por separado. La reflexión del intervalo y la permutación de las cuatro primeras etiquetas conservan todas las condiciones. La permutación inversa, extendida por la identidad a los otros cuatro colores, permite restaurar los nombres originales.

| Longitudes del intervalo | Casos que pasan ambas pruebas | Casos que quedan antes de reflejar | Testigos tras reflejar |
|---|---:|---:|---:|
| 1 a 78 | 77 407 824 | 91 749 | 46 313 |
| 79 | 3 183 795 | 552 670 | 276 619 |
| Total | 80 591 619 | 644 419 | 322 932 |

Se cuenta una vez cada combinación de longitud del intervalo, conjunto de marcas y palabra normalizada, antes de identificar los reflejos en la última columna. [Python](../experiments/prescripciones.py) genera las listas de ocho, verifica la prescripción y comprueba las filas por paso. [C++](../experiments/contrastar-prescripciones.cpp) vuelve a recorrer todos los márgenes en cada longitud y verifica las filas por los extremos. Los dos aceptan los mismos 322 932 testigos. Esto da la implicación de 2 a 3. La de 3 a 1 es inmediata.

## Máximo de marcas en 79

En 79 hay 671 combinaciones orientadas de ubicación y palabra normalizada que pasan las pruebas con $m=20$. El recuento da cero al pasar a 21. Una progresión más larga contendría los 21 primeros términos. En consecuencia, 20 es el máximo de marcas en una progresión con cuatro colores, aun si el resto puede usar tantos colores como se quiera. Lo alcanza la palabra siguiente, con el primer término marcado en 2 y paso 3.

~~~text
00123211033120032312
5035003114250372261172145046365334177255046067357261372113236546740603452410723
~~~

El ejemplo y la exclusión de 21 son independientes de la búsqueda con siete colores. En particular, el máximo de 20 no se atribuye a las listas de siete.
