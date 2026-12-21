# A2 · El supremo se reduce a un máximo entre finitos patrones

21 de diciembre de 2026 · [Ruta A](../rutas/optimos.md) · [Lean](../lean/Erdos11.lean) · [Revisión y reproducción](../review/2026-12-21-a2.md)

Sea $k\ge1$. Etiquetamos los exponentes positivos distintos de una lista $A$ con $I=\{0,\ldots,k-1\}$. Escribimos $D(A)$ para la densidad relativa entre impares positivos de los $n$ con algún $n-2^{a_i}$ positivo y libre de cuadrados.

**Teorema.** Hay una familia finita explícita $\mathcal P_k$, independiente del corte de la criba, tal que

$$
\sup_A D(A)=\max_{P\in\mathcal P_k}D(P).
$$

Para cada lista **basta elegir un patrón que la refine en todos los módulos a la vez**. La elección puede no ser única. En sentido inverso, para cada patrón y cada conjunto finito de módulos hay una lista que reproduce exactamente todas sus particiones en ese conjunto. La lista puede depender del corte.

Solo necesitamos saber qué etiquetas coinciden. Al refinar una partición se permite separar etiquetas, nunca juntar dos que estaban separadas.

## 1. Qué datos guardamos

Distinguimos el primo impar $p$ que criba de los primos auxiliares $q$ que dividen el periodo $d_p=\operatorname{ord}_{p^2}(2)$. En particular $q$ puede ser 2. Como 2 es invertible módulo $p^2$,

$$
2^{a_i}\equiv2^{a_j}\pmod{p^2}
\quad\Longleftrightarrow\quad
a_i\equiv a_j\pmod{d_p}.
$$

Para $k=1$ ponemos $h_q=0$. Para $k\ge2$ usamos

$$
h_q=\left\lceil\frac{k-1}{q-1}\right\rceil
=1+\left\lfloor\frac{k-2}{q-1}\right\rfloor.
$$

Un patrón $P$ elige para cada primo $q<k$ una inyección $c_q:I\to\{0,\ldots,q^{h_q}-1\}$. Para todo primo $q\ge k$ fijamos $c_q(i)=i$. Hay espacio porque $q^{h_q}\ge 1+h_q(q-1)\ge k$. Hay finitas elecciones, incluso si guardamos códigos que dan las mismas particiones. Para $k=1,2$ no hay que elegir nada.

Para cada $d\ge1$ juntamos dos etiquetas cuando

$$
i\sim_{P,d}j\quad\Longleftrightarrow\quad
c_q(i)\equiv c_q(j)\pmod{q^t}
\quad\text{para toda potencia prima }q^t\mid d.
$$

El módulo 1 las junta a todas. Para $d>1$ basta la mayor potencia de cada primo divisor. Hay a lo sumo $d$ bloques por el teorema chino del resto. Para $d=d_p$ caben en la criba, pues $d_p\le p^2-1$.

## 2. Refinamiento simultáneo

**Lema.** Dada $A$, existe $P$ tal que, para todo $d\ge1$ y toda pareja,

$$
i\sim_{P,d}j\quad\Longrightarrow\quad a_i\equiv a_j\pmod d.
$$

Fijemos $q<k$ y leamos de derecha a izquierda los dígitos en base $q$, empezando por las unidades. En el borrador se saltaban los niveles sin separación. Eso es válido porque, hasta su primera separación, dos etiquetas recorren la misma rama y saltan los mismos niveles. Después, ningún dígito superior borra la diferencia ya creada. Podemos obtener una altura mejor sin saltarnos ningún nivel.

Al principio todas las etiquetas están en la raíz. En un nodo a profundidad $e$ hay $s$ etiquetas con los mismos $e$ dígitos nuevos. Mantenemos como invariante que sus $e$ dígitos originales también coinciden entre sí. No exigimos que los dígitos nuevos valgan lo mismo que los originales.

1. Agrupar por el dígito original $\lfloor a_i/q^e\rfloor\bmod q$.
2. Mientras haya un dígito libre y un grupo de al menos dos etiquetas, mover una de ellas a ese dígito libre. Cada movimiento crea un grupo sin vaciar otro.
3. Guardar el dígito resultante y continuar por separado en cada hijo. En una hoja de una etiqueta se puede completar con ceros.

Si dos etiquetas siguen juntas, compartían el siguiente dígito original. Esto prueba el invariante por inducción, aunque una rama siga dividiéndose mucho después de que otra termine. Al acabar el reparto hay $\min(q,s)$ hijos. Si un hijo tiene más de una etiqueta, los otros $q-1$ hijos contienen al menos una cada uno. Su tamaño es como máximo $s-(q-1)$. Por tanto, tras $h_q$ pasos, todo grupo tiene tamaño a lo sumo uno.

Los dígitos nuevos dan códigos inyectivos. Para $t\le h_q$ vale el invariante y para $t>h_q$ la igualdad módulo $q^t$ fuerza $i=j$. En $q\ge k$ basta el primer dígito. Aplicando esto a todos los factores de $d$ obtenemos el lema. El patrón no depende de $d$.

**Qué árboles basta enumerar.** Basta conservar las particiones en las que cada nodo de $s>1$ etiquetas tiene exactamente $\min(q,s)$ hijos. Cualquier otro árbol admite un refinamiento estricto aplicando el reparto a sus propios códigos. En el primer nodo que tenga un dígito libre y etiquetas repetidas se obtiene una separación nueva. Recíprocamente, con todos los hijos posibles, un refinamiento no puede dividir ningún grupo sin exceder la capacidad. Aplicado desde la raíz, esto fuerza la misma partición en cada nivel. Son exactamente los árboles que ya no se pueden refinar, si comparamos todos los módulos. Todavía pueden ser equivalentes al mirar solo los periodos $d_p$.

## 3. Realizar un corte finito

Fijemos **cualquier** patrón, incluso uno que no haya salido del reparto anterior. Sea $L$ el mínimo común múltiplo de los módulos del corte, con $L=1$ si está vacío. Para cada $i$ tomamos por el teorema chino del resto el único $0\le r_i<L$ tal que

$$
r_i\equiv c_q(i)\pmod{q^{v_q(L)}}\qquad(q\mid L,\ q\text{ primo}).
$$

Tomamos $b_i=r_i+(i+1)L$. Son positivos y distintos incluso cuando se repite $r_i$, porque $\lfloor b_i/L\rfloor=i+1$. Para **todos** los divisores $d$ de $L$ se tiene

$$
b_i\equiv b_j\pmod d\quad\Longleftrightarrow\quad i\sim_{P,d}j.
$$

Se han copiado los residuos de cada potencia prima necesaria en una sola lista. Los periodos pueden compartir factores. Para cribar hasta $Y$ se usan los $d_p$ de los primos impares $p\le Y$.

### Dos ramas con profundidades diferentes

En $A=(1,3,2,82)$ los impares se separan en el segundo dígito binario y los pares en el quinto, pues $82-2=80=16\cdot5$. El reparto permite $c_2=(1,3,0,2)$ y $c_3=(1,0,2,4)$. Los demás códigos son $i$. Los pares ahora se separan en el segundo dígito sin alterar la separación de los impares.

Para $p=3,5,7$ los periodos son $6,20,21$ y $L=420$. Los representantes positivos $B=(385,351,212,178)$ ya son distintos sin añadir múltiplos de $L$. Se conserva la separación módulo 6 y 21 y se rompe la coincidencia entre 2 y 82 módulo 20. La [criba de A1](criba7.md) cuenta los residuos de $n$ según el número de etiquetas eliminadas.

| Lista | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| $A$ | 4950 | 5040 | 911 | 122 | 2 |
| $B$ | 4725 | 5388 | 888 | 24 | 0 |

La última columna es el número de fallos en este corte. Esta comparación por sí sola no ordena las dos densidades completas.

## 4. Qué módulos pueden juntar etiquetas

Para $i\ne j$ guardemos un solo entero por pareja,

$$
g_{ij}=\prod_{\substack{q<k\\ q\ \mathrm{primo}}}
\gcd\bigl(|c_q(i)-c_q(j)|,q^{h_q}\bigr).
$$

La inyectividad hace que cada factor divida $q^{h_q-1}$. Para $q\ge k$ no se comparte ni el primer dígito. Por tanto

$$
i\sim_{P,d}j\quad\Longleftrightarrow\quad d\mid g_{ij},
\qquad
g_{ij}\mid M_k=\prod_{\substack{q<k\\q\ \mathrm{primo}}}
q^{\left\lfloor(k-2)/(q-1)\right\rfloor}.
$$

El producto vacío es 1. Solo puede haber bloques no individuales para primos $p$ con $p^2\mid 2^{M_k}-1$. Son finitos. Los demás primos siguen eliminando etiquetas individuales. Para 25, $M_{25}=18\,613\,452\,051\,997\,183\,180\,800\,000$. Construir $2^{M_{25}}-1$ sería impracticable. La finitud de la familia no da un comparador eficiente.

**La altura es ajustada si exigimos refinar todos los módulos.** Para $q<k$, llenar en cada paso los $q$ dígitos dejando una etiqueta en cada uno de $q-1$ hijos y todas las demás en el último. Repetir en el último hijo mientras queden más de $q$ etiquetas. Al llegar a un grupo de entre 2 y $q$ etiquetas, separarlas. Dos de las últimas comparten $h_q-1$ dígitos. En cada uno de esos niveles el padre usaba los $q$ dígitos, así que cualquier refinamiento con solo $q$ dígitos debe conservar la partición de sus hijos. Por inducción la pareja sigue junta a esa profundidad. Estos dígitos son realizables con enteros positivos por la sección 3, o directamente sumando múltiplos de $q^{h_q}$. No afirmamos que la altura sea necesaria si solo interesan los $d_p$.

## 5. De las particiones a la densidad

Para cada $p$ impar, en la partición de $d_p$ se elimina cada bloque con probabilidad $1/p^2$ y ninguno con la probabilidad restante. Solo se puede eliminar un bloque por primo. Tomamos elecciones independientes en los primos del corte. Sea $D_Y$ la probabilidad de que sobreviva al menos una etiqueta tras los $p\le Y$. Se aplica a listas y patrones.

En listas, el modelo finito viene de contar impares por el teorema chino del resto. Para cada lista fija los $n\le\max_i 2^{a_i}$ no afectan a la densidad. Por encima, los cuadrados omitidos hasta $n\le X$ afectan a lo sumo a $k(X/Y+\sqrt X)$ enteros. Al dividir por el número de impares y tomar primero $X\to\infty$ y luego $Y\to\infty$ se obtiene $D(A)=\lim_Y D_Y(A)$, como en la [prueba de 25](optimo.md#1-del-infinito-a-tres-cuadrados).

En patrones definimos $D(P)$ por el mismo límite, que existe por monotonía en $Y$ y acotación. Para listas y patrones, cada etiqueta se elimina con probabilidad $1/p^2$ en $p$. Aplicando la cota de la unión entre dos cortes y pasando el mayor al límite, para todo entero $Y\ge1$,

$$
0\le D_Y-D\le k\sum_{p>Y}p^{-2}\le k/Y.
$$

Usamos la observación de [Rakhmanov](https://erdosproblemaday.com/submission/xrfmpb). Fijados los demás primos, si ya no quedan etiquetas el fallo es seguro. Si queda un conjunto no vacío, la probabilidad de fallo al añadir $p$ es $1/p^2$ si están todas en un mismo bloque y cero en otro caso. Refinar bloques solo puede reducirla. Se cambia un primo cada vez, en un corte finito.

- Para toda lista $A$, el patrón de la sección 2 da $D_Y(A)\le D_Y(P)$ en **cada** corte. Al pasar al límite, $D(A)\le D(P)$.
- Para todo patrón $P$ y cada corte, la sección 3 da una lista $B_Y$ con $D_Y(B_Y)=D_Y(P)$. Por la cota uniforme, $D(B_Y)\ge D(P)-k/Y$.

Así se obtiene tanto $\max_A D_Y(A)=\max_P D_Y(P)$ para cada corte como el teorema sobre el supremo. El segundo paso usa listas que pueden cambiar con $Y$. No se ha intercambiado el límite con una elección de exponentes fijos.

### Qué queda de la parte infinita

Para un mismo $k$ bastan **$k$ constantes comunes** y un vector de coeficientes racionales por patrón. Extendemos el cálculo por inclusión y exclusión de [Hercher, ecuaciones (1) y (2)](https://arxiv.org/pdf/2411.01964#page=4), a los patrones de A2. En los productos siguientes $p$ recorre solo los primos impares. Para $1\le r\le k$ definimos

$$
C_{k,r}=\prod_{p^2>k}\left(1-\frac{r}{p^2}\right).
$$

Son positivas porque ningún factor se anula y $\sum_p r/p^2$ converge. Sea $J$ un conjunto de $r$ etiquetas y $b_p(J)$ el número de bloques de $d_p$ que tocan $J$. En un corte, la probabilidad de que **todas** las etiquetas de $J$ sobrevivan es el producto de $1-b_p(J)/p^2$ sobre los primos del corte. Para $p^2>k$ se puede extraer el factor $1-r/p^2$. El cociente vale 1 salvo cuando hay alguna colisión dentro de $J$. Por la sección 4 solo hay finitas excepciones.

Por inclusión y exclusión sobre las etiquetas, y pasando al límite en la suma finita,

$$
D(P)=\sum_{r=1}^{k}(-1)^{r+1}C_{k,r}R_r(P),
$$

$$
R_r(P)=\sum_{\substack{J\subseteq I\\ |J|=r}}
\prod_{p^2\le k}\left(1-\frac{b_p(J)}{p^2}\right)
\prod_{\substack{p^2>k\\ b_p(J)<r}}\frac{p^2-b_p(J)}{p^2-r}.
$$

Los primos del segundo producto se pueden localizar por las parejas de $J$ usando $p^2\mid 2^{g_{ij}}-1$. Mantener aparte $p^2\le k$ evita dividir por cero o asignar más bloques que residuos. La fórmula también vale para una lista sustituyendo $g_{ij}$ por $|a_i-a_j|$. Dos vectores idénticos certifican un empate. Para vectores diferentes queda por decidir el signo de la combinación, que podría ser cero.

## 6. Cuándo se alcanza el supremo

**Criterio.** Una lista alcanza el supremo si y solo si sus particiones para todos los $d_p$ coinciden, con las mismas etiquetas, con las de algún patrón de densidad máxima.

La suficiencia se sigue de la definición. Para la necesidad basta mostrar que, al refinar la lista con el patrón de la sección 2, una separación nueva en un solo $d_p$ mejora estrictamente la densidad.

Sean $i,j$ dos etiquetas antes juntas y ahora separadas en $p$. Cambiemos primero solo la partición de $p$. En la lista original hay únicamente un número finito de primos con colisión, pues cada uno satisface $p^2\mid 2^{|a_u-a_v|}-1$ para alguna pareja distinta. Podemos elegir $k-2$ primos diferentes de $p$ con bloques individuales, uno por cada etiqueta distinta de $i,j$.

Exijamos que cada primo elegido elimine su etiqueta y que los demás, salvo $p$, no eliminen nada. Elijamos $T>2k$ mayor que $p$ y que todos los primos elegidos. Hasta $T$, sin incluir $p$, el suceso tiene probabilidad $c>0$ porque hay menos de $r^2$ bloques en cada primo $r$. Para $T<r\le Y$ la probabilidad de alguna eliminación es a lo sumo $k/T<1/2$. Por independencia la probabilidad del suceso completo es al menos $c/2$ para todo $Y\ge T$. Para $k=2$ no hace falta prescribir ninguna eliminación.

Quedan justo $i,j$. La probabilidad condicional de fallo baja de $1/p^2$ a cero. En los demás casos no aumenta. La mejora de al menos $c/(2p^2)$ persiste al pasar al límite y los demás refinamientos no la deshacen. Esto prueba el criterio.

Para una lista y un patrón dados basta contrastar por pareja los divisores primos cuyos cuadrados dividen $2^{|a_i-a_j|}-1$ y $2^{g_{ij}}-1$. Es una condición finita, sin garantía de coste práctico ni de encontrar una lista.

## 7. Dos límites de la realización

**Un corte no certifica una lista.** Con dos etiquetas el patrón las separa para cada $d_p$. Tanto $(1,2)$ como $(1,111)$ lo reproducen hasta $p=7$. Sin embargo, $110$ es el periodo de 2 módulo $121$ y la segunda lista pierde la separación en $p=11$. Incluso $(420,85681)$, que copia exactamente los códigos $0,1$ módulo $420$, tiene una colisión en $p=23$ porque $85681-420=337\cdot253$ y $2^{253}\equiv1\bmod 529$. La primera lista sí sirve para todos los primos.

**Exigir todos los módulos sería demasiado fuerte.** Una lista reproduce un patrón para todo entero $d\ge1$ si y solo si $|a_i-a_j|=g_{ij}$ para toda pareja, pues dos enteros positivos con los mismos divisores son iguales. Con cuatro etiquetas tomemos

$$
c_2=(0,2,1,3),\qquad c_3=(0,3,1,2).
$$

Se tiene $g_{01}=6$, $g_{23}=2$ y las otras cuatro distancias valen 1. Es imposible en la recta porque $6>g_{02}+g_{21}=2$. Es el primer tamaño donde ocurre. Con dos etiquetas la única distancia es 1. Con tres, los códigos binarios distintos entre 0 y 3 dan una pareja de igual paridad y las distancias son $2,1,1$, realizables en tres enteros consecutivos.

Sin embargo, $(1,7,2,3)$ reproduce el patrón de cuatro para **todos los periodos de la criba**. Tanto las diferencias de la lista como los $g_{ij}$ están entre 1 y 6. Entre $1,3,7,15,31,63$ solo 63 tiene un divisor cuadrado primo, el 9, y el 6 corresponde en ambos casos a la pareja $0,1$. El contraejemplo invalida la exigencia de todos los módulos, sin refutar que se alcance el supremo.

Quedan pendientes la [comparación de densidades y la realización exacta](../roadmap.md#generalización) en general. Esta reducción tampoco decide la pregunta de Erdős sobre todos los impares suficientemente grandes.
