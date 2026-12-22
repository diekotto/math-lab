# Una regla con más de $10^{21}$ marcas que bloquea todos los cortes

**Teorema asistido por ordenador.** Existe una regla de $m>10^{21}$ marcas, con extremos $0,1,L-2,L$, $L<1{,}018m^2$, para la cual **ningún** borrado de una marca interior y traslado del prefijo en $P>L$ consigue una regla de diámetro $\le L-3$. Además, si un conjunto de Sidon $B\subset\mathbb Z$ de $m-1$ marcas y diámetro $\le L-3$ está contenido en
$$
 [-1048576,L+2097149],
$$
entonces $|A\setminus B|\ge2^{56}$. Con desplazamiento libre se mantiene esa cota si $B$ introduce al menos una marca de residuo ajeno al modelo.

Este es un único ejemplo explícito. No resuelve la finitud de los saltos de dos. No se le atribuye optimalidad global.

## 1. Definición y zona comprobada

Usamos $Q=1024$, $q=Q^7=2^{70}$, $v=q^2-1$ y la recta $S$ de traza uno de $\mathbb F_{q^2}$ sobre $\mathbb F_q$. Definimos
$$
 D=\{0\le i<v:y\beta^i\in S\},\qquad \widetilde D=D+v\mathbb Z,\qquad A=D\cap[0,L].
$$
En el anillo binario módulo $X^{140}+X^8+X^4+X+1$, un entero representa el polinomio cuyos coeficientes son sus bits, con el independiente en el bit inferior. Los datos son
$$
\begin{aligned}
 y&=49728185546980417808853315837197433304370,\\
 r&=108386337694979345473896088211399752466994,\\
 \beta&=(y+r)/y=506429853138554644683879171814107960444440,\\
 L&=1371845682851769869231844106059875344170879 .
\end{aligned}
$$
[El verificador](../experiments/grado.py) comprueba $\beta^v=1$ y $\beta^{v/p}\ne1$ para cada divisor primo de $v$, además de la factorización completa por producto y primalidad por división hasta la raíz cuadrada. Por tanto las $v$ potencias distintas de $\beta$ agotan los elementos no nulos, lo que prueba también que el anillo es un cuerpo. La construcción de [Bose–Chowla](cadenas-campos.md) da $q$ marcas de Sidon módulo $v$.

Se tiene $\beta^{L-2}=y$, $y^Q=y+1$, y $r$ cumple las condiciones de [grado creciente](grado.md) para $P(T)=T^3+T^2+1$. Para esta verificación finita solo importan las congruencias y las trazas, sin usar la existencia asintótica de pasos primitivos.

El programa obtiene exactamente
$$
\begin{aligned}
 \widetilde D\cap[-Q^2,2Q^2]&=\{0,1,Q^2\},\\
 (\widetilde D-L+2)\cap[-Q^2,2Q^2]&=\{1-Q,0,2,2Q^2\}.
\end{aligned} \tag{1}
$$
Para ello recorre $t=\beta^i$ en los dos sentidos desde $i=0$ y comprueba si alguna de las trazas de $yt$ o $y^2t$ es 1. Cada paso y ambas trazas son lineales sobre $\mathbb F_2$, así que basta precomputar sus valores en los vectores básicos y sumar por bloques de 14 bits. Se verifican también las potencias finales por exponenciación binaria. No se itera hasta $L$.

## 2. Distribución efectiva

Escribimos $m=|A|$. Las diferencias orientadas de $D$ cubren sin repetir todos los residuos no nulos salvo $q-2$. El cuadrado del módulo de cada suma de Fourier no trivial es por ello menor que $2q$. Al desarrollar un intervalo de $v$ posiciones o menos, el coeficiente normalizado en la frecuencia $i$ es a lo sumo $1/(2\min(i,v-i))$ para $0<i<v$, por la [suma geométrica](rigidez.md#1-representaciones-enteras). El error de recuento en un intervalo de $t$ posiciones frente a $tq/v$ es menor que
$$
 2\sqrt q(1+\log v)< 10^{-8}q .
$$
En particular $0{,}984<L/v<0{,}985$, $0{,}984q<m<0{,}985q$ por sustitución, y $L<1{,}018m^2$. Todo tramo de $[0,L]$ con solo tres marcas mide menos de $v/10000$.

**Ternas para una posición ajena.** Sea $x$ un entero de residuo exterior a $D$. En el modelo de cuerpos se escribe $\delta=y\beta^x\notin S$. Buscamos
$$
 a+b\equiv x+c\bmod v,\qquad a,b,c\in D.
$$
Para cualquier centro real $\mu$, hay más de $q/4096$ ternas ordenadas con las dos posiciones $a/v,b/v$ a distancia circular menor que $0{,}09$ de $\mu$.

Probamos el dato cuantitativo. Al parametrizar $S$ por $y+t$, $t\in\mathbb F_q$, la pareja se escribe $y+\tau(t)$ para la [involución fraccionaria de Bose–Chowla](cadenas-campos.md#3-bosechowla). Hay $q$ o $q-1$ primeras posiciones válidas, pues se omite a lo sumo el polo racional. En el caso no diagonal, para $|u|,|w|\le256$ no ambos cero,
$$
 \left|\sum_{a,b}\exp(2\pi i(ua+wb)/v)\right|\le 4\sqrt q+1 .
$$
En efecto, si la involución es afín, los ceros de $y+t$ e $y+\tau(t)$ tienen polinomios mínimos distintos de grado dos, como en la prueba citada. Si hay un polo racional y $w\ne0$, ese polo aporta un carácter sobre $\mathbb F_q^\times$ no trivial, pues $0<|w|<q-1$ y la restricción del carácter generador tiene orden $q-1$. Si $w=0$ basta el primer cero. Las dos raíces de grado dos y el posible polo racional dan un módulo de grado a lo sumo cinco. Por [Wan, teorema 2.1(i)](../literature.md#cadenas-de-colisiones) el módulo de la suma de grado uno es a lo sumo $4\sqrt q$. Se permite además una omisión cuando el polo no figura en el módulo. Para la diagonal usamos solo la distribución de una posición.

Tomamos $F(t)=\cos^{512}(\pi(t-\mu))$. Tiene frecuencias de $-256$ a 256 y la suma de módulos de sus coeficientes es 1. Su media $4^{-256}\binom{512}{256}$ es al menos $1/32$, por la cota $4^{-n}\binom{2n}n\ge1/(2\sqrt n)$, inmediata por inducción. A distancia circular al menos $0{,}09$ del centro se cumple
$$
 0\le F(t)\le(1-4\cdot0{,}09^2)^{256}<(31/32)^{256}<1/2048,
$$
pues $\sin(\pi u)\ge2u$ en $[0,1/2]$. En el caso general la suma de $F(a/v)F(b/v)$ es al menos $(q-1)/1024-4\sqrt q-1$. En la diagonal la media de $F^2$ es al menos $1/1024$ por Cauchy, y el error es a lo sumo $\sqrt{2q}+1$ por la distribución de una posición. Restamos en ambos casos $q/2048$ para los pares fuera del cuadrado. Como cada producto es a lo sumo 1, quedan más de $q/4096$ ternas dentro, como se quería.

## 3. Pérdida de marcas

Si $x\in B$ y $x/v$ queda fuera de $[-0{,}001,1{,}001]$, la condición de diámetro obliga a perder un intervalo de longitud al menos $0{,}001v$ en una de las puntas de $A$. Esto exige más de $q/16384$ bajas por la cuenta de intervalos. Para $x$ de residuo ajeno dentro de ese rango, aplicamos la estimación de ternas con $\mu=(x/v+1/2)/2$. Entonces $a,b\in A$ y
$$
 0{,}32<(a+b-x)/v<0{,}68.
$$
Así $a+b-x=c$ en los enteros y $c\in A$. Como $x$ es exterior, $B$ tiene que omitir alguna marca de cada terna. Una marca interviene a lo sumo en cuatro ternas ordenadas, una en cada papel de sumando y dos como resultado. Esto fuerza al menos $q/16384=2^{56}$ bajas.

En la ventana indicada en el enunciado, (1) implica que las únicas marcas periódicas son las de $A$. Quitando una sola marca de $A$ se reduce el diámetro dos unidades como máximo. Por tanto toda regla de llegada en esa ventana necesita un punto exterior.

## 4. Todos los cortes

Si el índice borrado es $i$, el exceso $j=P-L$ ha de estar entre 1 y $a_{i+1}-a_{i-1}-3$, de modo que $j<v/10000$ y $P<v$. Para $i=1$ o $i=m-2$, (1) da respectivamente $j\le Q^2-3$ y $j\le Q-2$. En el primer caso se mueve $0$ a $L+j$. En el segundo, tras trasladar la respuesta en $-P$, se mueve $L$ a $-j$. Ambos casos quedan en la ventana de la sección 3 y solo pierden dos marcas.

Para los demás índices, si la marca eliminada está a lo sumo en $v/2$, las dos primeras marcas trasladadas están en $P,P+1$. Al menos una posición $x$ es exterior módulo $v$, pues la pareja de diferencia 1 es única. Usamos las ternas con $\mu=0{,}88$. Ambas posiciones $a/v,b/v$ están en $(0{,}79,0{,}97)$ y $0{,}59<(a+b-x)/v<0{,}96$. Así las tres marcas necesarias para la colisión están en el bloque derecho conservado.

Si se elimina por encima de $v/2$, restamos $P$ a la respuesta. Al menos una de las dos posiciones $-j-2,-j$ es exterior por unicidad de la diferencia 2. Tomamos $\mu=0{,}12$. Entonces $a/v,b/v$ están en $(0{,}03,0{,}21)$ y $0{,}06<(a+b-x)/v<0{,}43$. La colisión está en el bloque izquierdo conservado. Esto agota los cortes.

## Reproducción

Desde el directorio 005, con Python 3.15.3, un solo núcleo local y sin paquetes externos

    python3 -B experiments/grado.py

El programa comprueba el cuerpo, el paso, los índices y (1). Las otras secciones son analíticas. El alcance finito del teorema no depende del lema de existencia sobre curvas.
