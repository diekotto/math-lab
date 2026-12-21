# Residuos ausentes después de borrar marcas

Sea $A\subset[0,L]$ una regla de Sidon entera de $m\ge2$ marcas, con extremos 0 y $L$. Para $B\subseteq A$ y entero $P>L$ sea $M_P(B)$ el conjunto de residuos no nulos que no son diferencias orientadas de marcas de $B$ módulo $P$. No exigimos que las diferencias de $A$ ni las de $B$ sean distintas módulo $P$.

**Teorema.** Si $L\sim m^2$ y se borran $t=o(m)$ marcas cualesquiera dejando $B$, entonces, uniformemente en el periodo y en las marcas borradas,
$$
 |M_P(B)|\ \ge\
 mt\left(2-\frac85(2-P/L)_+-o(1)\right)
 \ \ge\ (2/5-o(1))mt. \tag{1}
$$
En particular, si $B$ sí es de Sidon módulo $P$, necesariamente
$$
 P\ge (m-t)(m-t-1)+1+(2/5-o(1))mt.
$$
Para una sola baja, los residuos ausentes incluyen ambos signos de al menos $(1/5-o(1))m$ diferencias entre la marca borrada y las restantes.

**Antecedente.** La [prueba del corolario 3.7 de MathLab en Hexagon](https://hexagonmath.org/pdf/2612.01079v1#page=19) ya da el término $2/5$ cuando $B$ es de Sidon módulo $P$. Aquí se permite que $B$ siga teniendo colisiones. La cuenta distingue qué residuos desaparecen por las bajas incluso si ya faltaban otros en $A$.

**Aplicación a $k=3$.** En un fallo con $m$ marcas, al quitar el extremo del hueco 2 queda una regla óptima de $n=m-1$ marcas. Si hay una sucesión infinita de fallos, $m$ tiende a infinito y $L\sim m^2$ por la asintótica de [Erdős, §2](https://hrj.episciences.org/125/pdf#page=4). En efecto $F(L+1)=m$ y $F(N)\sim\sqrt N$. Esta regla de $n$ marcas no puede ser circular con periodo $P\le n^2-(3/5+\epsilon)n$ para ningún $\epsilon>0$ fijo a partir de cierto índice. Si $P\le L-2$, tomando representantes entre 0 y $P-1$ ya se obtendría una regla entera más corta. Para $P>L-2$ el arco de cierre $P-(L-2)$ en una regla circular óptima es un hueco máximo, pues cortar en uno mayor reduce el diámetro. Por tanto es al menos $P/n\ge n-1+1/n>2$ para $n\ge3$, lo que justifica $P>L$. El resultado concierne al óptimo que admite la extensión. Podría existir otro óptimo del mismo tamaño y diámetro.

En [la frontera de 585](periodos.md) demostramos una versión finita sin usar el error asintótico. La condición no decide si existe la regla entera original.

## 1. Qué hace falta para recuperar una diferencia

Fijemos $x\in A$ y $B_x=A\setminus\{x\}$. Si $a\in B_x$, la distancia $|x-a|$ falta en las diferencias positivas de $B_x$ por la propiedad de Sidon. Solo se puede recuperar su residuo mediante la distancia $P-|x-a|$.

Para $a<x$, esa recuperación exige y equivale a
$$
 a+b+P-x=c,\qquad b,c\in B_x. \tag{2}
$$
Se tiene $b<x$ porque $c\le L<P$. Fijado $a$, la diferencia $c-b$ determina ambos sumandos de la diferencia. Al intercambiar $a$ y $b$ resulta que los índices recuperados de la izquierda se emparejan por una involución, con posibles puntos fijos. Cada $c$ sirve para dos recuperaciones como máximo porque $c-P+x$ tiene a lo sumo una representación como suma no ordenada. A la derecha vale la misma descripción tras reflejar en $L/2$.

Escribamos $H_x=\{x-a\bmod P:a\in B_x\text{ sin recuperar}\}$. Entonces
$$
 H_x\cup(-H_x)\subseteq M_P(B_x),\qquad
 |H_x\cap(-H_x)|\le2. \tag{3}
$$
En efecto, un solapamiento da $a+b\equiv2x\bmod P$. La igualdad entera con $2x$ es imposible. A lo sumo uno de $2x\pm P$ pertenece a $[0,2L]$, y para él hay como máximo dos representaciones ordenadas, incluida la posibilidad de una diagonal. Los elementos de $H_x$ corresponden uno a uno a marcas porque $P>L$.

## 2. Una estimación finita de distribución

Para $h>0$ real, sea $C(z)=|A\cap(z,z+h]|$ y pongamos
$$
 \eta=\frac{h}{L+h}
       +\sqrt{\frac{L+h}{mh}+\frac{L+h}{m^2}-1}.
$$
Para todo $u\in[0,1]$ se cumple
$$
 |A\cap[0,uL]|,\ |A\cap[(1-u)L,L]|\ \le\ m(u+\eta). \tag{4}
$$
En efecto, $\int C=mh$ y $\int C^2\le mh+h^2$, ya que los pares aportan en total a lo sumo $2\sum_{d\ge1}(h-d)_+\le h^2$. Restando la media en $[-h,L]$ queda
$$
 \int_{-h}^L (C-mh/(L+h))^2\le mh+h^2-\frac{m^2 h^2}{L+h}.
$$
En particular el radicando es no negativo. La integral de $C$ en $[-h,uL]$ es al menos $h|A\cap[0,uL]|$. Usamos Cauchy para el resto y dividimos por $mh$. Por reflexión se obtiene el otro extremo. Con $h=m^{3/2}$ y $L\sim m^2$ tenemos $\eta=o(1)$.

## 3. Cuántas recuperaciones son posibles

En una selección de $k$ marcas distintas, la suma de las posiciones divididas por $L$ es al menos $k^2/(2m)-k\eta$. Basta integrar entre cero y $k/m$ la cota $k-m(u+\eta)$ para el número de puntos a la derecha de $u$. Con multiplicidad máxima dos el mismo argumento da $k^2/(4m)-k\eta$. Se puede reflejar la estimación.

Si hay $k>0$ recuperaciones por la izquierda, sumamos (2) dividida por $L$ y usamos (4) en ambas listas de sumandos y en las etiquetas $c$ desde la derecha. Se obtiene
$$
 k^2/m-2k\eta+k(P-x)/L
 \le k-k^2/(4m)+k\eta,\qquad
 \frac{k}{m}\le\frac45\left(1-\frac{P-x}{L}+3\eta\right).
$$
Para incluir $k=0$ se toma la parte positiva de $1-(P-x)/L$ antes de sumar $3\eta$. Al añadir la estimación reflejada, la suma de las dos partes positivas es a lo sumo $(2-P/L)_+$. Es una función convexa de $x$ en $[0,L]$ cuyos dos valores extremos son iguales a esta cota. Así
$$
 |H_x|\ge m-1-\frac{4m}5\big((2-P/L)_++6\eta\big). \tag{5}
$$
El argumento de cuantiles prolonga la [cuenta de representaciones](rigidez.md#1-representaciones-enteras) a un emparejamiento parcial sin suponer perfección ni siquiera la propiedad modular de Sidon.

## 4. Borrados simultáneos

Cada residuo de $H_x\cup(-H_x)$ se obtiene de una diferencia de $A$ y todas sus representaciones usan $x$, pues desaparece después de quitarla. Si pertenece también al conjunto correspondiente a otra marca $y$, toda representación tiene que usar a la vez $x$ e $y$. Por tanto la intersección está contenida en $\{\pm(x-y)\bmod P\}$ y tiene a lo sumo dos elementos. No hay intersecciones triples. Esta observación procede de la revisión interna.

Los conjuntos de (3) siguen ausentes en $B$ para cada $x$ borrada, incluso si también se borra alguna de las marcas $a$ que los definían. Al sumar (5), restar hasta dos solapamientos por marca y hasta dos por pareja, resulta la versión finita
$$
 |M_P(B)|\ge
 mt\left[2-\frac85\big((2-P/L)_++6\eta\big)\right]-t^2-3t.
$$
Esto prueba (1). Para $t/m\to\alpha$ con $0<\alpha<1$, la simple cuenta $P-1-(m-t)(m-t-1)$ ya da al menos $(2\alpha-\alpha^2-o(1))m^2$. La aportación de (1) se aprecia en bajas escasas cuando esa cuenta es pequeña o negativa. Si $B$ es de Sidon módulo $P$, sus diferencias cubren exactamente $(m-t)(m-t-1)$ residuos no nulos.

## Alcance

Cualquier regla entera es circular para periodos mayores que el doble de su diámetro. Aquí interesan los periodos cercanos al mínimo de la cuenta de diferencias. No se presupone que todo óptimo sea modular con un periodo de ese tamaño, ni se ha probado que lo sea.
