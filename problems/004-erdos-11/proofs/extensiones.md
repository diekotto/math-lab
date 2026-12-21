# A5 · Qué costaría optimizar dejando una posición libre

[Objetivo](../rutas/optimos.md) · [Patrones con exponentes fijos](intercambios.md#1-fijar-una-parte-de-los-exponentes) · [Frecuencia](realizacion.md)

Sea $d_p=\operatorname{ord}_{p^2}(2)$ para cada primo impar $p$. Escribimos
$$
R_m(u)=\frac{2^{mu}-1}{2^m-1},\qquad m,u\ge1.
$$
Llamamos admisible a una familia finita de formas $F_i(n)=a_i n+b_i$, con $a_i$ entero positivo y $b_i$ entero, cuando para cada primo $q$ hay un residuo de $n$ en el que ninguna forma se anula módulo $q$. Es la condición local usual para valores primos simultáneos. Aquí pedimos otra propiedad de los valores.

**Teorema.** Son equivalentes las afirmaciones siguientes.

1. Para cada conjunto finito $C$ de exponentes positivos distintos existe un entero positivo $x\notin C$ que maximiza $D(C\cup\{x\})$. No se impone clase de congruencia ni cota a $x$.
2. Para todo $m\ge1$ y toda familia admisible hay enteros $n$ arbitrariamente grandes tales que **todos** los $R_m(F_i(n))$ son libres de cuadrados.
3. Para cualquier tamaño y cualesquiera exponentes fijos, cada [patrón con etiquetas libres](intercambios.md#1-fijar-una-parte-de-los-exponentes) se realiza en todos los periodos $d_p$ simultáneamente. Las etiquetas libres se pueden escoger mayores que cualquier cota prefijada.
4. Para todo $k$ y todo $C$ con $|C|<k$ se alcanza el supremo de $D(A)$ sujeto a $C\subset A$ y $|A|=k$.

La implicación 1 ⇒ 2 utiliza un conjunto de exponentes fijos construido a propósito. Su tamaño puede ser enorme. La afirmación 2 incluye, por ejemplo, infinitos $n$ con $2^n-1$ y $2^{n+2}-1$ ambos libres de cuadrados. Saber que los índices son primos no excluye los factores cuadrados de sus números de Mersenne.

**Alcance.** La existencia en A5 solo pide el caso $C=\varnothing$ de 4. No hemos deducido 1 de ese caso. El teorema identifica la exigencia adicional de un método que necesite poder continuar desde cualquier conjunto de exponentes fijos. No decide los empates del [comparador](decision.md).

## 1. Pasar de las formas a los representantes

Probamos 2 ⇒ 3. Tomamos las etiquetas libres una a una. En cada primo auxiliar $q<k$ respetamos los códigos prescritos módulo $q^{h_q}$ de la construcción con exponentes fijos. Sea $T$ el producto de esas potencias y $a$ el residuo conjunto de la etiqueta que estamos añadiendo. Si no hay factores usamos $T=1$. Ante cada exponente anterior $c_i$, fijo o ya elegido, escribimos

$$
g_i=\gcd(a-c_i,T),\qquad x=a+Tn,\qquad
F_i(n)=\frac{x-c_i}{g_i}.
$$

Aquí $g_i$ es exactamente el dato de la pareja en el patrón. En cada $q\mid T$ su valuación es menor que $v_q(T)$ y la de $a-c_i$ coincide con ella. Así $F_i(n)$ es una unidad en esos primos para todo $n$. Si $q\nmid T$, entonces $q\ge k$ y cada forma prohíbe un residuo. Hay a lo sumo $k-1$ formas. La familia es admisible. Si no hay exponentes anteriores basta tomar cualquier representante suficientemente grande.

Ponemos $m=\operatorname{mcm}_i g_i$. Por el teorema chino restringimos $n$ a una progresión en la que ninguna forma se anule módulo los primos de $2^m-1$. Basta usar el producto de esos primos como paso. En los otros primos la progresión recorre todos los residuos, así que las formas en el nuevo parámetro siguen siendo admisibles. Aplicamos 2 y tomamos $x$ tan grande como haga falta.

Si $d_p\mid x-c_i=g_iF_i(n)$, entonces $d_p\mid mF_i(n)$. Para $p\nmid 2^m-1$ esto daría $p^2\mid R_m(F_i(n))$, imposible. Para $p\mid 2^m-1$ tenemos $d_p\mid pm$ por elevación al exponente $p$. Como $p\nmid F_i(n)$, de $d_p\mid mF_i(n)$ se deduce $d_p\mid m$. Finalmente $\gcd(F_i(n),m)=1$, pues todo primo de $m$ divide a $T$. Luego $d_p\mid g_i$. El recíproco se sigue de $g_i\mid x-c_i$.

Ya se han reproducido todas las particiones con las etiquetas anteriores. Repetir la elección no modifica las parejas resueltas. La reducción a una familia finita de [intercambios, sección 1](intercambios.md#1-fijar-una-parte-de-los-exponentes) da 3 ⇒ 4. Elegir $k=|C|+1$ da 4 ⇒ 1.

## 2. Un hueco que fuerza la clase del óptimo

Este es el paso central para demostrar 1 ⇒ 2. Sea $D=d_{p_0}$ un periodo efectivo y sea $t$ un entero. Fijemos $r\ge1$ exponentes distintos $0<c_i<D$. Suponemos que

- todo primo $q\le r$ divide a $D$,
- para cada $q^e\Vert D$ los $r+1$ residuos de $t,c_1,\ldots,c_r$ módulo $q^e$ son distintos.

**Lema.** Se puede construir un conjunto $C$ de $K-1$ exponentes positivos distintos, con $K=rD$, que contiene a los $c_i$, de forma que $x\notin C$ alcanza el supremo con una posición libre **si y solo si**
$$
x\equiv t\pmod D,\qquad
d_p\nmid x-c\quad(c\in C,\ d_p\nmid D).
\tag{1}
$$
Se entiende que $x$ es positivo. Las condiciones admiten soluciones para cualquier corte finito de los primos.

### Una tabla simétrica antes de quitar el hueco

Consideramos las $K$ etiquetas $(i,z)$ de $\{1,\ldots,r\}\times\mathbb Z/D\mathbb Z$. La etiqueta $(i,c_i)$ será el entero $c_i$. Reservamos como hueco la etiqueta $o=(1,t)$, usando siempre la clase módulo $D$ en la segunda coordenada. Sobre la tabla **completa** usamos las siguientes reglas para las particiones en las potencias de cada primo auxiliar $q$.

- Si $q^e\Vert D$, a cada clase $z\bmod q^e$ le asignamos un único levantamiento entero de esa clase, común a todas las etiquetas que la usen. Para la clase de $c_i$ tomamos $c_i$. Para la clase de $t$ tomamos $t+q^e$. Las hipótesis evitan incompatibilidades.
- Si $q\nmid D$ y $q\le K$, a la etiqueta $(i,z)$ le asignamos el entero $c_i$ en esa base. Hay al menos un primer dígito libre porque $q>r$.
- Si $q>K$ usamos primeros dígitos distintos, respetando los $c_i$. Hay sitio porque $c_i<D\le K$.

Para un periodo se intersectan las particiones de sus potencias primas. Toda traslación de $z$ por el mismo elemento del grupo conserva las particiones. En la primera regla, la igualdad al nivel $u$ equivale a la igualdad de $z$ módulo $q^{\min(u,e)}$. En la segunda solo interviene el tipo $i$. En la tercera las clases son individuales. Cuando $d_p\mid D$, la partición es exactamente la dada por $z$ módulo $d_p$.

Añadimos una etiqueta de prueba $x_a$ por turno, para $a\bmod D$. En $d_p\mid D$ le damos la clase de $a$, y en $d_p\nmid D$ la dejamos individual. Es una relajación para una posición libre de clase $a$. Las particiones tienen capacidad. Incluso al añadir una clase a las $d_p$ posibles quedan a lo sumo $d_p+1\le p^2$ clases.

### Por qué hay una ventaja estricta y uniforme

Calculamos en un corte finito que incluya a $p_0$. La probabilidad de éxito tras quitar $o$ es la suma del éxito de las etiquetas fijas restantes, independiente de $a$, y la probabilidad de que todas ellas se eliminen y sobreviva $x_a$. Separamos este último suceso en dos.

- Si también se elimina $o$, la probabilidad es independiente de $a$ por la simetría de la tabla completa.
- Si sobrevive $o$, la mejor elección es $a=t$. En efecto, acoplamos todas las elecciones usando el mismo sorteo de bloques de la tabla completa. En los primos con $d_p\nmid D$ usamos la misma salida individual adicional para $x_a$. En los otros, si sobrevive $o$, también sobrevive $x_t$ a todos ellos. Cualquier éxito de $x_a$ en esta segunda parte es también un éxito de $x_t$.

Para ver la mejora estricta elegimos para cada etiqueta $v\ne o$ un primo distinto $p_v$ en el que todos sean individuales, incluido $x_a$. Basta elegir primos distintos $q>K$ y tomar para cada uno un divisor primo $p_v$ de $2^q-1$. El orden ordinario es $q$, luego $q\mid d_{p_v}$. Esos primos son distintos de $p_0$.

Incluimos todos los $p_v$ en el corte. Cuando $a\ne t$, en $p_0$ elegimos la clase de $a$, en cada $p_v$ eliminamos $v$ y en los demás evitamos eliminar a $o$ y a $x_t$. Así sobrevive $o$, se eliminan todos los demás de la tabla completa y sobrevive $x_t$ pero no $x_a$. La probabilidad de esta diferencia es al menos

$$
\delta=\frac1{2p_0^2\prod_{v\ne o}p_v^2}>0 .
$$

En efecto, la suma de las probabilidades excluidas en los demás primos es a lo sumo $\sum_{j\ge1}2/(2j+1)^2<\sum_{j\ge1}1/(2j(j+1))=1/2$. El hueco es una etiqueta auxiliar. Al quitarla, una salida que solo la eliminaba pasa a ser vacía. Esto preserva exactamente la ley sobre las etiquetas restantes.

El lema [ventajaHueco en Lean](../lean/Erdos11/Hueco.lean) comprueba la identidad de recuentos en este acoplamiento. La permutación de las salidas se obtiene trasladando $z$ por $t-a$. En cada primo permutamos los bloques y dejamos iguales las salidas vacías y, si la hay, la salida individual de la etiqueta de prueba. En el enunciado formal se presuponen esa simetría y la implicación sobre las dos supervivencias.

### De la tabla a enteros fijos

Elegimos un corte $Y$ que incluya esos primos y con $K/Y<\delta$. Para las etiquetas distintas de $o$ imponemos por el teorema chino los dígitos indicados hasta todas las profundidades del corte. Incluimos además el nivel $e+1$ en cada $q^e\Vert D$ y el primer dígito en todo $q\le K$ que no divida a $D$. Conservamos los $c_i$ tal cual. Las demás etiquetas se levantan a enteros positivos distintos evitando los ya usados. Este es el conjunto $C$ definitivo.

En cualquier corte, por grande que sea, se puede cumplir (1) para los primos del corte. Fijamos $x\equiv t\bmod q^{e+1}$ en $q^e\Vert D$. En cada $q\nmid D$ que haga falta elegimos un primer dígito no usado por $C$, posible por la construcción si $q\le K$ y por el tamaño si $q>K$. Así cada periodo que no divide a $D$ falla en un factor. El teorema chino permite evitar también los enteros de $C$.

En el corte $Y$ la cota relajada de la clase $t$ se alcanza. Al incluir toda la cola se pierde a lo sumo $K/Y$. Las demás clases ya pierden al menos $\delta$ en sus cotas relajadas al corte $Y$. Esto fuerza la clase $t$ de cualquier máximo real.

Por último, con $C$ ya fijo consideremos la relajación **infinita** que conserva todas las coincidencias entre sus enteros y usa (1) para la posición libre. Es el supremo en la clase $t$ porque se alcanza en cada corte y el error de la cola tiende a cero. Cualquier coincidencia adicional empeora estrictamente el éxito por [la separación de A2](digitos.md#6-cuándo-se-alcanza-el-supremo). En este último argumento tanto $C$ como una extensión entera concreta tienen solo finitos primos con colisión. Así se demuestra el lema sin suponer que la tabla simétrica completa se realice en todos los periodos.

## 3. Codificar una familia de formas sin imponer una progresión a la respuesta

Supongamos 1. Fijemos $m$, una familia admisible de $r\ge1$ formas distintas y una cota arbitraria $N$. Cada forma es primitiva por admisibilidad. Dos formas proporcionales con pendiente positiva serían la misma, así que con
$$
A=\operatorname{mcm}_i a_i,\qquad g_i=mA/a_i
$$
los enteros $g_i b_i$ son distintos.

Tomamos como conjunto de primos auxiliares $S$ los divisores primos de $mA(2^m-1)$ y todos los primos hasta $r+1$. Por admisibilidad y el teorema chino elegimos $n_0>N$ tal que cada $b'_i=F_i(n_0)$ es positivo y coprimo con los primos de $S$. Tomamos $Q$ con soporte primo exactamente $S$ y potencias suficientemente altas. Ponemos
$$
T=mA Q,\qquad t=T,\qquad c_i=T-g_i b'_i.
$$
Exigimos $T>6$ y que cada potencia prima exacta de $T$ supere todos los $g_i b'_i$. Así $0<c_i<T$, y $t,c_1,\ldots,c_r$ son distintos en cada una de esas potencias. Las diferencias entre los $g_i b'_i$ son las mismas que entre los $g_i b_i$.

Por [Bang y Zsigmondy](https://mathworld.wolfram.com/ZsigmondyTheorem.html) hay un primo $p_0$ de orden ordinario $T$ para la base 2. Tenemos $D=d_{p_0}$ igual a $T$ o a $p_0T$, con $p_0>T$. Si se añade ese factor los residuos siguen siendo distintos. Además
$$
\gcd(D,t-c_i)=g_i.
$$
El lema de la sección 2 se aplica. Por 1 hay un óptimo $x$ para su conjunto $C$. De (1) se sigue $x=T+Tj$ con $j\ge0$, ya que $T\mid D$ y $x>0$. Para $n=n_0+Qj$ se tiene
$$
x-c_i=g_i F_i(n)>0,\qquad
\gcd(D,x-c_i)=g_i .
$$

Si $d_p\mid mF_i(n)$, entonces $d_p\mid x-c_i$. Por (1) debe dividir a $D$, y por tanto a $g_i$. Como $F_i(n)$ es coprimo con $g_i$ se obtiene $d_p\mid m$. Para $p\nmid 2^m-1$ esto descarta $p^2\mid R_m(F_i(n))$. Para $p\mid 2^m-1$ tenemos $R_m(F_i(n))\equiv F_i(n)\not\equiv0\bmod p$ por la elección de $S$. El cociente es impar. Todos los valores son libres de cuadrados y $n>N$. Esto prueba 2. El paso de divisibilidad con $d_p$, $g_i$ y $m$ se ha comprobado en [extraeForma](../lean/Erdos11/Hueco.lean).

## 4. Cuándo hay una proporción positiva de extensiones

En un patrón con $s$ etiquetas libres, para cada pareja con alguna libre exigimos la condición fuerte $g_{ij}\mid a_i-a_j$ y la exclusión de todo $d_p\nmid g_{ij}$. La proporción superior de soluciones sobre $[1,X]^s$ coincide con su media logarítmica y es positiva **si y solo si** todos esos $g_{ij}$ son admisibles en el sentido de [los conjuntos de múltiplos](realizacion.md#2-qué-quiere-decir-que-queden-suficientes-diferencias). No hay condición sobre las parejas de dos exponentes fijos.

La [prueba de frecuencia](realizacion.md#3-pasar-de-residuos-a-listas-enteras) vale para dos etiquetas libres. Para una libre y una fija $c$, cada diferencia positiva tiene a lo sumo dos representantes. Cuando $X\ge c$ la diferencia es menor que $X$, de modo que la misma cota para el error medio se aplica literalmente. Las cajas anteriores no afectan al límite. En un corte, la diferencia de un residuo uniforme y uno fijo sigue siendo uniforme. Para la cota inferior se imponen los códigos de las libres en los primos pequeños, eligiendo para $q\ge k$ dígitos distintos que eviten a los fijos. El coste es $T_0^{-s}$ para el producto $T_0$ de las potencias impuestas. En los primos restantes se conserva la uniformidad de cada diferencia. La [cota de la unión](realizacion.md#4-el-criterio-simultáneo-para-una-tabla) sigue funcionando.

Para las listas que alcanzan el óptimo con exponentes fijos basta la unión finita sobre los patrones ganadores, usando el refinamiento que preserva los exponentes fijos. En particular, la admisibilidad de todo entero positivo implica las cuatro afirmaciones de la cabecera. La equivalencia de las secciones 1 a 3 solo requiere existencia, aunque la proporción sea cero.

También se tiene un recíproco si se pide frecuencia positiva. **Basta** que para todo $C$ la proporción superior de exponentes $x\le X$ que alcanzan el máximo con una posición libre sea positiva. En efecto, aplicamos la sección 3 a una sola forma $F(n)=n$ y a cualquier $m$. La función $x\mapsto n_0+Q(x/T-1)$ es inyectiva y sus valores son $O_m(X)$ con los parámetros fijados. Por tanto los índices que dan $R_m$ libre de cuadrados tienen proporción superior positiva. Al ser el complemento de un conjunto de múltiplos, su proporción superior coincide con la densidad logarítmica por la aproximación por periodos finitos y el teorema de Davenport y Erdős. Esto da la admisibilidad de todo $m$. Así pedir frecuencia superior positiva para todos los problemas con una posición libre equivale a pedirla para los óptimos **sin** posiciones fijas en tamaños arbitrariamente grandes.

## 5. Contraste finito del hueco

El [control reproducible](../experiments/test_extensiones.py) usa $r=1$, $D=6$, $t=0$, $c_1=1$ y los primos impares hasta 19. En 5 las etiquetas fijas se agrupan por paridad. En 7, 11, 13, 17 y 19 son individuales y en 3 se observan las seis clases. Se construyen exponentes positivos y se cuentan los residuos mediante $2^a\bmod p^2$ en vez de dar por supuestas las particiones. Sobre $23520996524025$ salidas, el número que elimina la tabla completa y salva la posición de prueba es 590745948 en todas las clases. El término en que se salva también el hueco es

| Clase de prueba | Resultados adicionales |
|---|---:|
| 0 | 8630208278 |
| 1, 3, 5 | 8518260746 |
| 2, 4 | 4650183247 |

Al quitar físicamente el hueco se recupera la suma de ambos términos. Es un contraste del recuento al corte. El corte 19 no satisface la cota $K/Y<\delta$ del lema y no se afirma que estas seis posiciones concretas tengan el mismo comportamiento en la cola.

Un segundo control comprueba la codificación de $n,2n+1,3n+2$ con $m=2$, $n_0=5$ y $Q=2^6 3^4$ para veinte valores de $j$. El primer intento con $n_0=3$ violaba la coprimalidad de la primera forma en 3. El máximo común divisor era 36 en vez de 12. La prueba comprueba ahora expresamente esa hipótesis antes de las identidades.

## 6. Ya con dos exponentes fijos aparece un problema aditivo

Sea $\mathcal S=\{u\ge1:2^u-1\text{ es libre de cuadrados}\}$. Si $1\le |C|\le5$, se alcanza el supremo al añadir $x$ **si y solo si**
$$
|x-c|\in\mathcal S\qquad(c\in C).
\tag{2}
$$
La lista $C$ puede tener colisiones entre sus propios exponentes.

**Prueba.** La cota ideal deja la nueva etiqueta individual en todos los primos y conserva las particiones de las fijas. Para que sea el supremo basta realizarla en cualquier corte finito. Elegimos una clase de $x$ módulo 6 no ocupada y completamos por separado las potencias auxiliares.

- En 2 escogemos entre las dos clases compatibles módulo 4 la menos ocupada. Choca con a lo sumo dos fijas. Podemos elevarla hasta módulo 16 evitando a todas ellas.
- En 3 elegimos una clase módulo 27 compatible con la ya fijada módulo 3 y distinta de las fijas. Hay nueve posibilidades.
- En 5 evitamos los residuos de las fijas que chocaban módulo 4. Entre las tres o más clases disponibles tomamos la menos ocupada, que coincide con a lo sumo una fija. La elevamos módulo 25 evitando a esa fija.
- En todo primo auxiliar $q\ge7$ que intervenga en el corte usamos un primer dígito libre.

Así se evitan los periodos 6, 20 y 21. Si un periodo del corte divide una diferencia nueva, sus únicos factores primos posibles son 2, 3 y 5, con exponentes a lo sumo 3, 2 y 1. No contiene simultáneamente 2 y 3. Luego es a lo sumo 45, imposible en los primos desde 11 por [el certificado hasta 109](../lean/Erdos11/Cola109.lean). Combinamos las elecciones por el teorema chino. La [mejora estricta de A2](digitos.md#6-cuándo-se-alcanza-el-supremo) excluye la igualdad para toda extensión con una colisión nueva. La equivalencia $d_p\mid u\iff p^2\mid 2^u-1$ da (2).

**Dos fijas.** Si $C=\{a,a+h\}$ con $a,h>0$, existe un óptimo si y solo si
$$
h\in(\mathcal S+\mathcal S)\cup(\mathcal S-\mathcal S).
$$
En el caso de la suma $h=u+v$ tomamos $x=a+u$. En el de la diferencia $h=u-v$ tomamos $x=a+u>a+h$. A la inversa, una posición interior da la suma de las distancias y una exterior da su diferencia en el orden adecuado.

**Consecuencia aritmética.** Si se pudiese alcanzar el máximo al añadir un tercer exponente para infinitas distancias de la forma $6^j$, habría infinitos **primos** $\ell$ con $2^\ell-1$ libre de cuadrados. En efecto, $\mathcal S$ es cerrado al tomar divisores. Si contuviera solo finitos primos, todos sus elementos tendrían los factores en un mismo conjunto finito $P$ que podemos ampliar con 2 y 3. Cada representación anterior daría
$$
u/6^j+(\pm v/6^j)=1,\qquad u,v\in\mathcal S.
$$
Los pares son distintos para distintos $j$, ya que repetir la primera coordenada obligaría a que el $u$ mayor fuese múltiplo de 6 y $3^2\mid2^6-1$. El [teorema 1.1 de Beukers y Schlickewei](https://webspace.science.uu.nl/~beuke106/s-units.pdf#page=1) da a lo sumo $2^{16|P|+8}$ soluciones en el grupo de pares de unidades con signo y primos en $P$, de rango $2|P|$. Es una contradicción. El argumento solo usa dos exponentes fijos. Sin fijarlos, el óptimo en tres ya lo da $\{1,2,3\}$.

**Casos que sí se pueden garantizar.** Si $r=|C|\le5$ y $\max C-\min C\le219-6(r+1)$, el intervalo de enteros positivos a distancia a lo sumo 109 de todos los elementos de $C$ tiene al menos $6(r+1)$ puntos. Elegimos $r+1$ posiciones sucesivas de una clase ausente módulo 6. Cada fija puede prohibir a lo sumo una por ser la diferencia múltiplo de 20 o de 21. No puede prohibir por ambos módulos, pues se necesitaría coincidencia en la paridad y en el residuo módulo 3. Para un solo módulo los pasos de 6 repiten su clase solo tras 10 o 7 pasos respectivamente. Queda un candidato y su cola está certificada hasta la mayor diferencia posible. Para dos fijas se puede llegar al menos a $h=591$ con los [factores ya verificados para los intercambios](intercambios.md#4-alcanzar-las-cotas-con-exponentes-positivos), según el control de [extensiones](../experiments/test_extensiones.py). Se usan 132 índices hasta 395 cuya pertenencia a $\mathcal S$ se comprueba por la cota 109 o por divisibilidad por el producto de los factores certificados multiplicado por $105^4$, excluyendo en ambos casos los múltiplos de 6, 20 y 21.

**Comprobación de que fijar exponentes sí puede importar.** En la [variante que añade los periodos pares desde 62](amplitud.md#4-una-variante-en-la-que-el-supremo-no-se-alcanza), las cinco consecutivas siguen siendo óptimas. Pero si fijamos $C=\{1,2,125,126\}$, el quinto exponente no puede alcanzar el supremo. En cada corte sigue siendo posible separar la nueva etiqueta por el argumento de (2), pues los periodos nuevos son mayores que 45. En una extensión entera, las dos fijas de la misma paridad que $x$ distan 124 entre sí. Una dista de $x$ al menos 62, lo que fuerza una colisión nueva. Es una separación en ese tamaño para el modelo modificado. No es un contraejemplo en la base 2.
