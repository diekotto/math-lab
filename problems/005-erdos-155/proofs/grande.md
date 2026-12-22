# Una regla con más de $10^{21}$ marcas que bloquea todos los cortes

**Teorema asistido por ordenador.** Existe una regla de $m>10^{21}$ marcas, con extremos $0,1,L-2,L$, $L<1{,}018m^2$, para la cual **ningún** borrado de una marca interior y traslado del prefijo en un entero $P>L$ consigue una regla de diámetro $\le L-3$. Además, si un conjunto de Sidon $B\subset\mathbb Z$ de $m-1$ marcas y diámetro $\le L-3$ está contenido en
$$
 [-1048576,L+2097149],
$$
entonces $|A\setminus B|>3q/25$, donde $q=2^{70}>m$. Con desplazamiento libre se mantiene esa cota si $B$ introduce al menos una marca de residuo ajeno al modelo.

Este es un único ejemplo explícito. Hay reglas con el mismo número de marcas y diámetro menor que $L-3$. Sigue abierta la finitud de los saltos de dos entre óptimos.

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
Para dos intervalos $I,J$ de $[0,1)$, sea $N(I,J)$ el número de ternas ordenadas con $(a/v,b/v)\in I\times J$. En el caso no diagonal se tiene
$$
 \left|N(I,J)/q-|I|\,|J|\right|<2\cdot10^{-6}. \tag{2}
$$
En la diagonal, $a=b$ y la medida que sustituye al producto es la longitud de $I\cap J$. Se usan longitudes reales y se puede incluir o excluir cada extremo.

Al parametrizar $S$ por $y+t$, $t\in\mathbb F_q$, la pareja se escribe $y+\tau(t)$ para la [involución fraccionaria de Bose–Chowla](cadenas-campos.md#3-bosechowla). Hay $q$ o $q-1$ primeras posiciones válidas, pues se omite a lo sumo el polo racional. En el caso no diagonal, para frecuencias $(u,w)\ne(0,0)$ módulo $v$,
$$
 \left|\sum_{a,b}\exp(2\pi i(ua+wb)/v)\right|\le 4\sqrt q+1
$$
salvo posiblemente si $w$ es un múltiplo no nulo de $q-1$ módulo $v$.

En efecto, si la involución es afín, los ceros de $y+t$ e $y+\tau(t)$ tienen polinomios mínimos distintos de grado dos, como en la prueba citada. Si hay un polo racional y $q-1\nmid w$, ese polo aporta un carácter sobre $\mathbb F_q^\times$ no trivial, pues la restricción del carácter generador tiene orden $q-1$. Si $w=0$ basta el primer cero. Las dos raíces de grado dos y el posible polo racional dan un módulo de grado a lo sumo cinco. Por [Wan, teorema 2.1(i)](../literature.md#cadenas-de-colisiones) el módulo de la suma de grado uno es a lo sumo $4\sqrt q$. Se permite además una omisión cuando el polo no figura en el módulo.

La suma de módulos de los coeficientes de Fourier normalizados de cada intervalo discreto está acotada por $2+\log v<100$, pues $\log 2<7/10$. En las frecuencias excepcionales de la segunda coordenada está acotada por $100/(q-1)$, sumando la misma progresión armónica con paso $q-1$. Basta la estimación trivial $q$ para aquellas parejas de frecuencias. El error por la masa total y el redondeo de los dos intervalos es a lo sumo $1/q+4/v$. En conjunto el error es a lo sumo
$$
 \frac1q+\frac4v+100^2\left(\frac{4\sqrt q+1}{q}+\frac1{q-1}\right)<2\cdot10^{-6}.
$$
En la diagonal basta la estimación marginal de esta sección.

## 3. Pérdida de marcas

Sea $x\in B$ exterior al modelo. Pongamos $\lambda=L/v$, $t=x/v$, $\rho=\operatorname{dist}(t,[0,\lambda])$. Si $\rho\ge\lambda/2$, la condición de diámetro ya obliga a perder al menos la mitad del intervalo de posiciones de $A$ en uno de los lados. Por la estimación marginal esto exige más de $3q/25$ bajas.

En otro caso consideramos
$$
 I=[0,\lambda]\cap[t-\lambda,t+\lambda],\qquad h=|I|=\lambda-\rho .
$$
Por el diámetro, todas las marcas de $A$ fuera de $vI$ se pierden. Son al menos $q(\rho-10^{-7})$, incluyendo el margen para el redondeo. Ahora buscamos ternas con las tres marcas en $vI$. Si $u=a/v$, $w=b/v$ están en $I$ y $u+w-t\in I$, el representante de la tercera marca cumple $a+b-x=c$ en los enteros.

La región de esos pares tiene área al menos $(h-\rho)^2/2$. Al trasladar $I$ a $[0,h]$ y $t$ en la misma cantidad, si $t$ queda fuera a distancia $\rho$ es un triángulo de catetos $h-\rho$. Si queda dentro, las dos esquinas recortadas son triángulos cuyos catetos suman $h$. En la diagonal la longitud de las primeras coordenadas válidas es al menos $(h-\rho)/2$, que sirve también.

Para el caso no diagonal, dividimos el intervalo de $u$ en mil partes disjuntas iguales de longitud $\eta=h/1000$. En cada una tomamos el intervalo común de valores admisibles de $w$ para todas sus $u$. Ambos extremos de la sección vertical varían a lo sumo $\eta$ si la sección no es vacía, por intersección con el intervalo trasladado. Si la intersección común es vacía la longitud que se pierde también está acotada por $2\eta$. Así perdemos como máximo $2h^2/1000$ de área. Usando (2) mil veces, resulta en ambos casos un número de ternas al menos
$$
 q\left(\frac{(\lambda-2\rho)^2}{2}-\frac4{1000}\right).
$$
Cada terna exige una baja dentro de $vI$ porque $x$ es exterior. Una marca interviene a lo sumo en cuatro ternas ordenadas, una en cada papel de sumando y dos como resultado. Al añadir las bajas exteriores a $vI$ se obtiene
$$
 \frac{|A\setminus B|}{q}\ge
 \rho-10^{-7}+\frac{(\lambda-2\rho)^2}{8}-\frac1{1000}
 \ge \frac{0{,}984^2}{8}-\frac1{1000}-10^{-7}>\frac3{25}.
$$
La segunda desigualdad usa que la expresión es creciente en $\rho\ge0$.

En la ventana indicada en el enunciado, (1) implica que las únicas marcas periódicas son las de $A$. Quitando una sola marca de $A$ se reduce el diámetro dos unidades como máximo. Por tanto toda regla de llegada en esa ventana necesita un punto exterior.

## 4. Todos los cortes

Escribimos $A=\{0=a_0<a_1<\cdots<a_{m-1}=L\}$. Si el índice borrado es $i$, el exceso $j=P-L$ ha de estar entre 1 y $a_{i+1}-a_{i-1}-3$, de modo que $j<v/10000$ y $P<v$. Para $i=1$ o $i=m-2$, (1) da respectivamente $j\le Q^2-3$ y $j\le Q-2$. En el primer caso se mueve $0$ a $L+j$. En el segundo, tras trasladar la respuesta en $-P$, se mueve $L$ a $-j$. Ambos casos quedan en la ventana de la sección 3 y solo pierden dos marcas.

Para los demás índices, si la marca eliminada está a lo sumo en $v/2$, las dos primeras marcas trasladadas están en $P,P+1$. Al menos una posición $x$ es exterior módulo $v$, pues la pareja de diferencia 1 es única. Por (2) hay ternas con ambas posiciones $a/v,b/v$ en $(0{,}79,0{,}97)$ y $0{,}59<(a+b-x)/v<0{,}96$. Así las tres marcas necesarias para la colisión están en el bloque derecho conservado.

Si se elimina por encima de $v/2$, restamos $P$ a la respuesta. Al menos una de las dos posiciones $-j-2,-j$ es exterior por unicidad de la diferencia 2. Por (2) hay ternas con $a/v,b/v$ en $(0{,}03,0{,}21)$ y $0{,}06<(a+b-x)/v<0{,}43$. La colisión está en el bloque izquierdo conservado. Esto agota los cortes.

## 5. Comparación con el óptimo global

Sea $p=1032973\cdot 2^{50}+1$. Se cumple $3^{(p-1)/2}\equiv-1\bmod p$ por exponenciación binaria. Para cualquier primo $r\mid p$ el orden de 3 módulo $r$ divide a $p-1$ y no divide a $(p-1)/2$, luego $2^{50}\mid r-1$. Como $p<2^{100}$, esto prueba que $p$ es primo. Se tiene
$$
 m<0{,}985q<p-1,\qquad p(p-1)<L-3 .
$$
Por [Ruzsa](cadenas-campos.md) hay una regla de $p-1$ marcas módulo $p(p-1)$. Cualesquiera $m$ representantes en $[0,p(p-1))$ de sus clases forman una regla entera más corta. Por tanto el bloqueo de los cortes y el coste de salir del modelo no bastan para reconocer un salto de dos entre óptimos.

## Reproducción

Desde el directorio 005, con Python 3.15.3, un solo núcleo local y sin paquetes externos

    python3 -B experiments/grado.py
    python3 -B experiments/contraste_grado.py

El primer programa comprueba el cuerpo, el paso, los índices y (1). El [contraste](../experiments/contraste_grado.py) usa una recurrencia distinta para recuperar las dos ventanas y verifica el margen numérico con racionales. Las otras secciones son analíticas. El alcance finito del teorema no depende del lema de existencia sobre curvas.
