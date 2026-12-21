# Un óptimo global para 25 exponentes positivos

21 de diciembre de 2026 · [Reproducción](../journal.md) · [Controles y alcance](../review/2026-12-21.md)

**Proposición.** Entre todos los conjuntos de 25 enteros positivos distintos, uno que maximiza la densidad relativa entre impares de los $n$ representables como $s+2^a$, con $s$ positivo libre de cuadrados y $a$ en el conjunto, es

$$
A=\{3,5,6,15,17,19,20,21,22,24,25,28,29,30,31,32,33,34,36,44,47,56,58,60,67\}.
$$

Además, para $R=\{1,2,4,5,\ldots,24,46,63\}$ del [informe del revisor](https://erdosproblemaday.com/submission/xrfmpb), se tiene $1-D(A)<0.48(1-D(R))$. La comparación es relativa a los fallos. Ningún conjunto fijo finito representa a todos los impares grandes, pues podemos asignar a cada exponente un primo impar distinto y exigir las respectivas congruencias de fallo por el teorema chino del resto.

## 1. Del infinito a tres cuadrados

Usamos la reducción de [Maxim Rakhmanov](https://erdosproblemaday.com/submission/xrfmpb). Etiquetamos los 25 exponentes. Cada primo impar $p$ elimina las etiquetas para las que $n\equiv 2^a\bmod p^2$. Cada bloque de residuos iguales tiene probabilidad $1/p^2$ de ser eliminado, con a lo sumo un bloque eliminado por primo. Los residuos para distintos primos son independientes por el teorema chino del resto. Los valores pequeños que afectan al signo son finitos. Entre $1$ y $N$, para cada exponente las diferencias positivas con algún divisor $p^2$, $p>Y$, afectan a lo sumo a $N/Y+\sqrt N$ enteros para $Y$ entero. Dividir por el número de impares y tomar primero $N\to\infty$ y luego $Y\to\infty$ justifica el modelo infinito.

Dividir bloques, respetando la capacidad de $p^2$ resultados, solo puede reducir la probabilidad de fallo total. Fijados los demás primos, si aún quedan etiquetas, el primo puede acabar con todas precisamente si están en un mismo bloque. Aplicamos el argumento con cortes finitos y pasamos al límite.

Relajamos todos los primos $p\ge11$ a bloques individuales. Para A y R esto es exacto. Una colisión exigiría $p^2\mid 2^d-1$ con $1\le d\le64$. El [verificador](../experiments/verifica.py) quita los factores 3, 5 y 7 y comprueba la ausencia de cuadrados por división hasta la raíz cúbica del resto actual. Al parar quedan a lo sumo dos factores primos con multiplicidad, así que basta descartar un cuadrado perfecto distinto de 1.

Los órdenes de 2 módulo 9, 25 y 49 son 6, 20 y 21, respectivamente, por exponenciación directa. Sean $h_j$ los números de ternas de residuos que eliminan exactamente $j$ etiquetas entre los tres módulos. Hay $9\cdot25\cdot49=11025$ ternas. Si $F_m$ es la probabilidad de que los primos relajados eliminen $m$ etiquetas prefijadas, el fallo relajado multiplicado por 11025 es

$$L=\sum_j h_j F_{25-j}.$$

Otra comparación útil emplea $M_t=\sum_j h_j\binom jt$. Condicionadas a que queden $t$ etiquetas tras los primos grandes, son un subconjunto uniforme por simetría. El fallo condicional es $M_t/(11025\binom{25}t)$. Por tanto basta minimizar simultáneamente los momentos entre los rivales que sobrevivan a las primeras cotas.

## 2. Cuánto cuesta una novena eliminación

Probamos $F_m/F_{m-1}<1/140$ para $17\le m\le25$. La cota se hará uniforme para cualquier subconjunto cofinito $S$ de primos desde 11. Escribimos $F_m(S)$ y $F_0(S)=1$. Son probabilidades positivas, pues se pueden escoger primos distintos para las etiquetas.

Fijado $p\in S$, escribimos $G_i=F_i(S\setminus\{p\})$. Para $m\ge2$,

$$F_{m-1}(S)=G_{m-1}+(m-1)p^{-2}(G_{m-2}-G_{m-1}).$$

Para cubrir las $m$ etiquetas, algún primo debe cubrir la última y los demás cubrir las anteriores. La cota de la unión da $F_m(S)\le\sum_{p\in S}p^{-2}G_{m-1}$. Si $u_{m-1}$ acota el cociente anterior uniformemente, dividiendo obtenemos

$$\frac{F_m(S)}{F_{m-1}(S)}\le
\sum_{p\ge11}\frac{1}{p^2+(m-1)(1/u_{m-1}-1)}.$$

Para $m=1$ basta la suma de $1/p^2$. Arrancamos con $u_0=1$, redondeamos cada sumando hacia arriba a múltiplos de $10^{-9}$ hasta 4000 y añadimos $1/4000$ por todos los enteros mayores. Todas las cotas quedan por debajo de 1. La función es creciente en la cota anterior. La [cuenta entera](../experiments/verifica.py) da $u_{17}=7119126/10^9$ y cotas aún menores hasta 25.

Enumerando los 11025 residuos directamente, de $j=0$ en adelante,

| Conjunto | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A |420|1554|1224|435|1226|2986|2282|792|106|0|
| R |420|1560|1206|453|1221|2989|2266|812|97|1|

Así $L(A)/F_{17}\le106+792/140+10127/140^2<113$. En cambio $L(R)/F_{17}>97+140=237$. Esto prueba la mejora anunciada. Todo rival con alguna terna que elimine nueve o más pierde por esa sola terna, ya que $F_m$ decrece. También pierde con $h_8\ge113$. En adelante suponemos que todas las uniones tienen tamaño a lo sumo ocho y $h_8<113$.

## 3. Seis celdas

Distribuimos las etiquetas en dos filas por paridad y tres columnas por residuo módulo 3. Las seis celdas son las clases módulo 6. Los bloques P de módulo 20 viven dentro de filas, hasta diez por fila. Los bloques Q de módulo 21 viven dentro de columnas, hasta siete por columna. Podemos refinar hasta agotar esas capacidades o dejar solo individuales. Seguimos probando una cota inferior del fallo. Las condiciones del párrafo anterior se aplican al modelo ya refinado si aspira a competir.

Una celda de siete u ocho permitiría eliminar al menos nueve eligiendo etiquetas distintas fuera de ella con P y Q. Una mayor ya pierde sola. Para una celda de seis, fuera quedan 19 etiquetas. Cualquier pareja en un bloque permitiría eliminar tres externas con el otro primo. Por tanto hay al menos $19\cdot18$ ternas que eliminan ocho. Quedan celdas de a lo sumo cinco, y alguna de cinco.

Fijada una celda de cinco y borrada de todos los bloques, quedan 20 etiquetas. Cada bloque residual tiene tamaño a lo sumo dos, pues con tres se podría añadir una etiqueta externa y llegar a nueve. Sean $p,q$ los números de parejas residuales P y Q. Cada pareja P debe cortar a cada pareja Q. Si ambas familias son no vacías, $p,q\le2$ por disjunción dentro de cada familia. Para esta celda hay al menos

$$18(p+q)-pq$$

ternas que eliminan ocho. En efecto, cada pareja P permite 18 elecciones de una etiqueta externa mediante Q, todas en bloques distintos por la intersección forzosa. Lo mismo al revés. Se cuentan dos veces a lo sumo $pq$ elecciones.

Si la fila opuesta tiene $r$ etiquetas, $p\ge r-10$. Fuera de la columna de la celda quedan al menos 15 etiquetas, luego $q\ge1$. Dos cincos en filas distintas son imposibles, pues una de las filas tiene al menos 13 etiquetas y el cinco de la otra exigiría $p\ge3$.

Si hay tres cincos en una fila, sean $c_j$ los tamaños de las columnas. Al borrar un cinco, cada una de las otras columnas aporta al menos $(c_j-7)_+$ parejas Q. Cada columna cuenta dos veces, así que la suma de los tres valores de $q$ es al menos $2\sum_j(c_j-7)_+\ge 2(25-21)=8$. Como $q\le10$ en 20 etiquetas, $18(p+q)-pq\ge18q$. La contribución total es al menos $18\cdot8$.

Si hay dos cincos en una fila y ningún otro, su fila suma a lo sumo 14 y cada una de sus columnas a lo sumo nueve. Para cada cinco, $p\ge1$ y $q\ge2$, luego $q=2$. Si algún $p=2$ suman al menos $68+52=120$. Si ambos son 1, la única pareja P de la fila opuesta es común a ambos recuentos. Cada columna de un cinco debe sumar nueve (fuera de ella caben a lo sumo 14 bloques Q y dos etiquetas adicionales), y por tanto contiene dos parejas Q que sobreviven al borrar el otro cinco. La pareja común tendría que cortar cuatro parejas disjuntas.

## 4. La familia final

Queda exactamente un cinco. Denotamos las celdas por

| | 1 | 2 | 3 |
|---|---|---|---|
| primera fila | X (5) | Y (4) | Z (4) |
| segunda fila | W (4) | V (4) | U (4) |

Al quitar X se fuerzan $p=q=2$. Las dos parejas P de la segunda fila cortan ambas parejas Q de las columnas 2 y 3. Por tanto utilizan dos etiquetas de V y dos de U, cruzadas entre columnas. Las dos parejas Q están una en V y otra en U. Las cuatro intersecciones son simples. Los demás bloques contienen a lo sumo una etiqueta fuera de X.

Ningún bloque P de la primera fila tiene tres etiquetas. Si las tuviera, se podría quitar una celda entre Y y Z que no lo tocara y añadir una pareja Q de la segunda fila, llegando a nueve. Análogamente, un bloque Q de la primera columna con tres etiquetas permitiría quitar Y y añadir una pareja P de la segunda fila. Tras el refinamiento quedan exactamente tres parejas P que tocan X y dos parejas Q que tocan X, por las capacidades 10 y 7. El resto son individuales.

El [contraste por enumeración](../experiments/verifica.py) recorre esta familia con 1800 elecciones, contando repeticiones. Sigue una comparación algebraica independiente.

## 5. Comparación de todos los momentos

Fijado un resultado módulo 9 que borra $d$ etiquetas, ponemos $m=25-d$. En las etiquetas restantes sean $p,q$ los números de parejas, $S$ el número de cruces P–Q con una etiqueta común, $T$ el de parejas idénticas y $D$ el de cruces disjuntos. El polinomio de momentos para ese resultado es

$$
(1+x)^d\left[1225+73mx+
(m(m-1)+47p+23q+T)x^2+
((m-2)(p+q)-S)x^3+D x^4\right].
$$

El coeficiente interior de grado $i$ cuenta, sumando sobre todos los subconjuntos de $i$ etiquetas externas, las elecciones de residuos de P y Q que los cubren. El factor $(1+x)^d$ permite elegir libremente etiquetas ya cubiertas por el resultado módulo 9. Para una etiqueta hay $49+25-1$ elecciones. Para dos hay dos asignaciones separadas, salvo si forman pareja P o Q, cuando hay 49 o 25 elecciones respectivamente, y 73 si son pareja en ambos. Para tres se elige una pareja y una tercera etiqueta, descontando el doble recuento en los cruces simples. Para cuatro hacen falta dos parejas disjuntas.

Sean $a,b$ los números de parejas enteramente en X de P y Q, respectivamente. En A valen cero. Sus tres parejas P que tocan X son $(20,60),(24,44),(36,56)$ y las dos Q son $(3,24),(15,36)$. Estas dos cortan a dos de las tres P. Identificamos X con la clase 0 módulo 6.

- Para $d=5$ el polinomio es fijo por la estructura cruzada.
- Para los tres resultados con $d=0$ hay cinco parejas P y cuatro Q. Los cuatro cruces simples inferiores son fijos. En X hay a lo sumo $2+b$ cruces simples adicionales, pues se usan $2+b$ etiquetas de X en Q. En A hay dos. También hay a lo sumo $2+b$ cruces no disjuntos en X. Por tanto respecto de A los coeficientes interiores de grados 3 y 4 pierden a lo sumo $b$ cada uno, y el de grado 2 no pierde nada.
- Sumemos los interiores para los cinco resultados con $d=4$. Respecto de A la suma de $p$ aumenta en $a$ y la de $q$ en $b$, pues una pareja interna de X sobrevive una vez más. En grado 2 se ganan al menos $47a+23b$. Los cuatro cruces inferiores sobreviven tres veces cada uno. En A los dos cruces en X sobreviven tres veces cada uno, pues tocan otras dos celdas distintas. En general sobreviven a lo sumo $5(2+b)$ en total en X. Así, si $a+b>0$, en grado 3 se ganan al menos $19(a+b)-4-5b\ge0$. Si $a=b=0$, cada cruce en X sobrevive tres veces y hay a lo sumo dos, de modo que tampoco hay pérdida.
- Para el grado 4 de esa misma suma, los seis cruces de las tres P superiores con las dos Q inferiores aportan $18+2a$ supervivencias disjuntas. Los cuatro de las dos P inferiores con las dos Q de la primera columna aportan $8+2b$. Entre las tres P y dos Q que tocan X hay al menos $4-b$ cruces disjuntos, cada uno sobrevive al menos tres veces. Cada Q interna de X es disjunta de al menos una de esas tres P y en ese cruce aporta al menos una supervivencia adicional. Total al menos $18+2a+8+2b+3(4-b)+b=38+2a$. En A son exactamente 38.

Al multiplicar la suma para $d=4$ por $(1+x)^4$, la ganancia de grado 2 aporta al menos $4(47a+23b)$ en grado 3 y $6(47a+23b)$ en grado 4. Cubre de sobra las posibles pérdidas de $3b$ en cada grado para $d=0$. Ningún otro coeficiente disminuye. Esto prueba la comparación simultánea en la familia final. A realiza el modelo sin relajaciones, así que es óptimo entre **todos** los conjuntos iniciales. No se afirma unicidad.
