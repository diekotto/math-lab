# Dos mitades con cuadrados impares nunca alcanzan 1533

**Proposición.** Sea $G\subseteq Q_9$ sin ciclos de longitud cuatro. Si existe una dirección en la que **las dos** caras opuestas tienen uno o tres lados elegidos en cada uno de sus cuadrados, entonces $e(G)\le1532$. Los cuadrados que cruzan el corte pueden tener cualquier número de lados de cero a tres. La cota es exacta por [Bil812](../experiments/bil812/edges_q9_1532.txt).

Esto incluye todos los cambios $B\triangle\delta T$ del corte inicial, con cualquier tamaño, con pérdidas interiores y con cualquier mezcla de puentes. Queda abierta la posibilidad de que **en cada dirección** haya al menos una cara con un cuadrado de cero o dos lados.

**Dependencias.** La cota de 682 en las dos caras se deduce de la ortogonalidad. No necesitamos la cota para caras arbitrarias ni una búsqueda por ordenador. El [manuscrito](../paper/nine-cube.tex) y la variante directa de abajo prescinden también del teorema de Wang.

## 1. Dos extensiones auxiliares

Supongamos que caben al menos 1533 aristas. Podemos quitar solo puentes hasta dejar exactamente 1533, ya que las dos caras juntas suman a lo sumo 1364. Identificamos las caras con $Q_8$, llamamos $A,B$ a sus conjuntos de aristas y $I$ a las posiciones con puente. Ponemos $p=|I|$ y $b=\mathbf 1_I$. Ambas caras tienen tamaño par por el recuento de cuadrados de [la sección 1](cuadrados-impares.md#1-dos-mitades-con-682-aristas). Por tanto $p$ es impar.

Para $X=A,B$ escribimos $M_X$ para su matriz de signos, con $+1$ en aristas elegidas, $-1$ en las demás del cubo y ceros fuera de ellas. Sean

$$u_X=6\mathbf1-d_X-b,\quad a_X=\|u_X\|^2,\quad Q_X=u_X^\mathsf{T}(3I_{256}+M_X)u_X,\quad f_X=(a_X+Q_X)/2.$$

Aquí $d_X$ es el vector de grados internos. En una extensión auxiliar conservamos $X$ y los puentes. Elegimos la otra cara de forma que **todos** los cuadrados sean impares. Para ello copiamos $X$ en las aristas con exactamente un extremo en $I$ y lo complementamos en el resto. Así cada cuadrado transversal tiene paridad impar. En la otra cara la paridad se conserva porque se complementan cuatro lados salvo los que cruzan un corte, cuyo número es par.

La [identidad de la forma cuadrática](cuadrados-impares.md#2-un-vector-entero-pequeño) vale para cualquier cara de una configuración de cuadrados impares. En efecto, si $v$ es el vector de déficits de grado respecto de seis en la otra cara, $Dv=-(3I_{256}+M_X)u_X$ con $D$ diagonal de signos. Usando $M_X^2=8I_{256}$ obtenemos $6Q_X=\|u_X\|^2+\|v\|^2=6(1536-m_X)$, donde $m_X$ cuenta las aristas de esta extensión. Por Wang, $m_X\le1532$ y por paridad $m_X$ es impar. En particular

$$Q_X\ge5,\qquad a_X\equiv\sum_x u_X(x)=1536-2|X|-p\equiv1\pmod2.\tag{1}$$

Si $a_X=1$ tendríamos $Q_X=3$. Así $a_X\ge3$.

## 2. Cómo se relacionan las caras reales

Escribimos $e_X(I)$ para las aristas de $X$ dentro de $I$, $e(I)$ para las del cubo dentro de $I$ y $z$ para las de esas últimas ausentes en ambas caras. En $I$ no puede haber aristas comunes elegidas. De aquí $e_A(I)+e_B(I)=e(I)-z$.

Para ver el efecto de esta restricción, sea $c_X$ el número de aristas de $X$ que cruzan $I$ y $c=8p-2e(I)$. Al contar la extensión auxiliar y expandir la norma, usando $\sum_x(d_X(x)-4)^2=512$, obtenemos

$$\begin{aligned}
Q_X&=512-p+c-2c_X,\\
a_X&=5632-8|X|-11p+4e_X(I)+2c_X,\\
f_X&=3072-4|X|-2p+2e_X(I)-e(I).
\end{aligned}$$

Al sumar y usar $|A|+|B|+p=1533$ queda

$$\boxed{f_A+f_B+2z=12.}\tag{2}$$

Necesitaremos también la versión puntual. Para $x\in I$, sea $z_x$ el número de aristas contadas en $z$ incidentes en $x$. Por $M_X\mathbf1=2d_X-8\mathbf1$ y $M_X^2=8I_{256}$,

$$(4I_{256}+M_X)u_X=4(\mathbf1-b)-M_Xb.$$

Al sumar en $x\in I$ las aristas presentes en una sola cara se cancelan. Resulta

$$[(4I_{256}+M_A)u_A+(4I_{256}+M_B)u_B]_x=2z_x.\tag{3}$$

### Variante directa sin extensiones auxiliares

La identidad puntual anterior se deduce en cada cara, sin usar la otra. Multiplicando por $u_X^\mathsf{T}/2$ y sustituyendo $u_X=(4I_{256}-M_X)\mathbf1/2-b$ se obtiene directamente la fórmula para $f_X$ y por tanto (2). El argumento de paridad de la sección 3 da $a_X$ impar y al menos tres. Como $M_X^2=8I_{256}$,

$ f_X\ge (2-\sqrt2)a_X. $

Para $a_X\ge7$ esto da $f_X\ge4$. Para tres y cinco basta la cuenta de pesos de la sección 3. De (2) se deduce $f_X\le8$ y, en consecuencia, $a_X\le13$.

Si $a_X=13$, se tiene $Q_X=2f_X-a_X\le3$. Sea $v=(3I_{256}+M_X)u_X$. Por multiplicación,

$\|v\|^2=6Q_X-a_X,\qquad v^\mathsf{T}(3I_{256}-M_X)v=Q_X.$

Por tanto $Q_X=3$ y $\|v\|^2=5$. Cinco pesos unitarios tienen a lo sumo cuatro aristas de contribución negativa, pues $-M_X$ también tiene producto negativo en cada cuadrado. Los pesos 2 y 1 dan como máximo dos de producto. En ambos casos la forma de $v$ vale al menos $15-2\cdot4=7$, imposible. Así $a_X\le11$. Con estas cotas se puede seguir la sección 3 sin usar (1).

## 3. Restricciones sobre los soportes

**Paridad.** Cada soporte corta las dos clases de paridad de $Q_8$. En cada clase $P$ se tiene $\sum_{x\in P}(d_X(x)-4)^2=256$, por la ortogonalidad de las filas de la matriz de signos entre las dos clases. De ahí

$$\sum_{x\in P}(d_X(x)-5)(d_X(x)-6)=2048-3|X|\ge2.$$

Algún grado difiere de cinco y seis, luego el déficit correspondiente es distinto de cero.

Sea $K$ la matriz ordinaria de adyacencia de $Q_8$. Como $M_X(d_X-4\mathbf1)=4\mathbf1$, módulo dos resulta $K(u_A-u_B)=0$. En cada clase de paridad por separado las posiciones donde $u_A$ y $u_B$ difieren módulo dos forman un conjunto vacío o de al menos ocho vértices.

En efecto, sea $D$ un conjunto no vacío de una sola paridad tal que todo vértice tiene un número par de vecinos en $D$. Su tamaño es par, sumando los números de vecinos sobre una cara de dimensión siete, pues cada punto de $D$ aporta uno o siete. Todo $x\in D$ requiere al menos cuatro compañeros de $D$ a distancia dos, para cubrir sus ocho vecinos por segunda vez. Solo habría que excluir $|D|=6$. Tras llevar $x$ a cero, los compañeros a distancia dos son parejas de direcciones que dan grado impar a cada dirección. Si hay cuatro parejas son disjuntas y cada una tiene a distancia dos como mucho al cero y al sexto vértice. Si hay cinco, los grados son un tres y siete unos, por lo que hay una pareja disjunta de las demás. También esta tiene menos de cuatro compañeros. Contradicción.

**Pesos pequeños.** Por (1) y (2), $3\le a_X\le11$. En el soporte, con pesos $w_i=|u_X(i)|$, guardamos las aristas de contribución negativa $M_X(i,j)u_X(i)u_X(j)<0$. Es un grafo bipartito sin cuadrados. Si $W$ suma los productos de pesos de esas aristas y $W^+$ los de las positivas, entonces

$$f_X=2a_X-W+W^+.$$

Para 3, 5, 7, 8, 9 y 11 vértices las aristas negativas son a lo sumo 2, 4, 7, 9, 10 y 14. Basta tomar partes de tamaños $b\le c$ y usar $\sum_{i=1}^c\binom{d_i}2\le\binom b2$, pues un par tiene a lo sumo un vecino común. A suma fija, el mínimo de la izquierda se obtiene con grados que difieren a lo sumo en uno. Para once vértices los topes por $b=1,\ldots,5$ son 10, 10, 11, 13 y 14.

- Para $a_X=3$, los pesos son tres unos y $f_X\ge4$. Para $a_X=5$, cinco unos dan $f_X\ge6$ con igualdad solo para un árbol de cuatro aristas negativas. Los pesos 2 y 1 dan $W\le2$, con $f_X\le8$ solo para una estrella de una hoja y centro de peso 2.
- Para $a_X=7$, siete unos dan $f_X\ge7$. Un 2 y tres unos dan $W\le6$ porque hay a lo sumo tres aristas. En este último caso $f_X\le8$ exige una estrella de tres hojas con el 2 en el centro.
- Para $a_X=9,11$ y solo unos, $f_X\le8$ exigiría respectivamente 10 y 14 aristas negativas y ninguna positiva. El grafo así inducido carece incluso de ciclos de seis. Una cuerda cerraría un cuadrado y un ciclo inducido de seis en el cubo es el borde de tres cuadrados de un $Q_3$ con un vértice común, luego tiene producto de signos negativo, incompatible con seis contribuciones negativas. Para ver la descripción del ciclo, se usan tres direcciones dos veces cada una, y sin cuerda los dos vértices omitidos son antípodas. En nueve u once vértices, un grafo de cintura al menos ocho no llega a los recuentos exigidos. Cada vértice fuera de un ciclo mínimo de ocho o diez se une a él a lo sumo una vez, y los tres vértices exteriores como máximo inducen un bosque. Si no hay ciclo la cota es inmediata.
- Para $a_X=9,11$ con un solo 2 y el resto unos, $W$ debe llegar a 10 o 14. Si hay un ciclo, en los seis u ocho vértices del soporte el grado máximo es a lo sumo dos o cuatro, respectivamente, pues un ciclo mínimo tiene al menos seis vértices y carece de cuerdas. Un vértice exterior a un ciclo de seis tiene como máximo un vecino en él. Así $W\le6+2$ o $9+4$. En un bosque solo se alcanza el valor requerido con una estrella de cinco o siete hojas y centro de peso 2. Dos pesos 2 dejan a lo sumo tres unos, un bosque de peso a lo sumo $4+3\cdot2=10$ para once y $4+2=6$ para nueve. Un peso 3 deja a lo sumo dos unos y tampoco sirve.

Por (1) o por la variante directa ambas caras tienen $4\le f_X\le8$. En todos los casos anteriores en que sería necesaria una estrella con centro de peso 2, la otra cara tiene $f\le4$ y por tanto $a=3$. Las entradas impares de la estrella están en una sola paridad, mientras que los tres unos de la otra cara ocupan ambas. La diferencia en la paridad del centro tendría entre una y tres posiciones, imposible por la restricción módulo dos.

## 4. Reducción a dos estrellas iguales

Quedan soportes con pesos unitarios. Por (2), salvo intercambiar caras, sus tamaños solo pueden ser $(3,3),(3,5),(3,7),(5,5)$. Un grado excepcional solo puede ser cuatro en $I$ o siete fuera de $I$. En cada clase de paridad hay $(2048-3|X|)/2$ grados excepcionales. Si $|X|\le680$ harían falta al menos ocho en total. Como $|X|$ es par, ambas caras tienen 682 aristas, hay una excepción en cada paridad, $p=169$ y $\sum u_X=3$. En particular las sumas de $u_A$ y $u_B$ en cada paridad coinciden, porque en una clase $P$ ambas suman $768-682-|P\cap I|$.

**Soportes distintos.** Su diferencia simétrica tiene al menos ocho puntos en una misma paridad y cada soporte tiene al menos uno en la otra. Así los tamaños suman diez, hay un único punto común en la otra paridad y los ocho puntos restantes son distintos. Todas las aristas de los soportes inciden en el punto común $c$. Por (2) hacen falta al menos $2\cdot10-12=8$ aristas negativas. Son, pues, dos estrellas con centro $c$ y hojas que se reparten sus ocho vecinos. Además $z=0$.

Ninguna hoja está en $I$. Si lo estuviera, en (3) la cara que la contiene aportaría $\pm3$ y la otra $\pm1$, imposible. Cada cara necesita una excepción en la paridad de las hojas, luego tiene una hoja negativa. La suma tres descarta el soporte de tres. Ambas estrellas tienen cuatro hojas, una negativa, y $u_A(c)=u_B(c)=1$. La excepción en la paridad del centro exige $c\in I$ y grado cuatro en cada cara.

Podemos invertir las ocho aristas en $c$ en una sola cara. Se conservan el número de aristas, la paridad de los cuadrados interiores y la admisibilidad de los puentes, pues ningún vecino de $c$ tiene puente. En esa cara $u_X(c)$ no cambia y en cada vecino $x$ se añade $M_X(c,x)$ a $u_X(x)$. Las hojas se anulan, ya que las aristas eran negativas para la forma. Aparecen cuatro hojas en los demás vecinos. Hemos reducido el caso a soportes iguales de tamaño cinco.

**Soportes iguales.** Si tienen tamaño tres, las seis entradas son positivas. Las dos excepciones por cara son los dos puntos del soporte en $I$. En cada uno, cada sumando de (3) vale al menos $4-2=2$. Así ambos tienen $z_x\ge2$ y $z\ge3$ al poder compartir a lo sumo una arista. Esto contradice $z\le2$ de (2).

Si tienen tamaño cinco, en ambas caras se exige $f_X=6$. Por tanto $z=0$ y el soporte induce un árbol con todas las aristas negativas para la forma. Cada cara tiene una sola entrada negativa, y las dos están en la misma paridad por la igualdad de sumas por clase. En la otra paridad hay una excepción, necesariamente un vértice $c\in I$ con las dos entradas positivas. Cada sumando de (3) vale allí cuatro menos el grado de $c$ en el árbol. Así ese grado es cuatro. El árbol es una estrella y el centro tiene grado interno cuatro en cada cara.

## 5. Contradicción en tres pasos desde el centro

Traslademos el centro a cero. Denotaremos por $i,ij,ijk$ los vértices obtenidos al cambiar las coordenadas indicadas, siempre distintas. Sean $S$ las cuatro direcciones de las hojas y $R$ las otras cuatro. Escribamos $b_i,b_{ij},b_{ijk}$ para los indicadores de puente. En cada cara $X$ ponemos

$$\alpha_i^X=M_X(0,i),\qquad T_{ij}^X=\alpha_i^X M_X(i,ij),\qquad U_{ijk}^X=T_{ij}^X M_X(ij,ijk).$$

Son productos de signos por un camino desde cero. Intercambiar dos pasos consecutivos cambia el signo, por el cuadrado impar que recorren. En particular $T$ es antisimétrica y $U$ alternante. Una barra denotará la media de ambas caras.

En $S$ se tiene $u_X(i)=-\alpha_i^X$, de modo que solo una de las cuatro $\alpha_i^X$ es positiva. En $R$ se tiene $u_X(i)=0$ y solo una $\alpha_i^X$ es negativa, pues el centro tiene grado cuatro. En cualquier dirección $b_i\bar\alpha_i=0$ porque $0\in I$ y $z=0$.

Multiplicamos la identidad puntual de una cara, $(4I_{256}+M_X)u_X=4(\mathbf1-b)-M_Xb$, en $i$ por $\alpha_i^X$. Separando el vecino cero resulta

$$\sum_{j\ne i} b_{ij} T_{ij}^X=4(1-b_i)\alpha_i^X+
\begin{cases}2&i\in S,\\-2&i\in R.\end{cases}\tag{4}$$

En $ij$ con $i\in S$ y $j\in R$, la única contribución a $(M_Xu_X)_{ij}$ viene de $i$ y vale $-T_{ij}^X$. Si $b_{ij}=1$, por (3) resulta $\bar T_{ij}=0$. Por tanto en la media de (4) solo contribuyen pares del mismo grupo.

En $S$ las posiciones de los signos positivos de las dos caras son distintas. Si coincidiesen, en esa fila la media de (4) valdría seis y solo hay tres sumandos del mismo grupo. Por el mismo argumento las dos posiciones negativas en $R$ son distintas. Dentro de cada grupo llamemos distinguidas a esas dos posiciones. En $S$ las filas distinguidas suman dos en la media de (4) y las otras dos suman menos dos. En $R$ sucede al revés. Sumemos las dos filas distinguidas de un grupo. El par entre ellas se cancela y los cuatro términos hacia las otras dos posiciones han de sumar $4$ o $-4$. En particular **cada dirección $i$ tiene en su grupo dos compañeras $h$ con $b_{ih}=1$ y $T_{ih}^A=T_{ih}^B$**.

Fijemos de nuevo $i\in S$, $j\in R$. La identidad puntual en $ij$, multiplicada por $T_{ij}^X$, da

$$\sum_{k\ne i,j} b_{ijk} U_{ijk}^X
=4(1-b_{ij})T_{ij}^X+1-b_i\alpha_i^X+b_j\alpha_j^X.\tag{5}$$

Cuatro de los seis términos se anulan al tomar la media. En efecto, sea $k$ una de las dos compañeras de $i$. Si $b_{ijk}=1$, la arista de $ik$ a $ijk$ tiene signos opuestos en las dos caras, dado que $b_{ik}=1$ y $z=0$. Como $T_{ik}^A=T_{ik}^B$, la media de $U_{ikj}$ se anula y también la de $U_{ijk}$ por alternancia. Lo mismo vale para las dos compañeras de $j$.

Así $|4(1-b_{ij})\bar T_{ij}+1|\le2$. Si $b_{ij}=0$ esto obliga a $\bar T_{ij}=0$, pues solo puede valer $-1,0,1$. Ya teníamos la misma conclusión si $b_{ij}=1$.

Finalmente, en cada cara y para $i\in S$, el grado de la hoja da

$$\sum_{j\ne i} T_{ij}^X=\alpha_i^X(2d_X(i)-8)-1=2(2-b_i)\alpha_i^X+1.$$

Al sumar sobre $S$ y tomar la media, los pares internos se cancelan. Como $\sum_{i\in S}\bar\alpha_i=-2$ y $b_i\bar\alpha_i=0$, queda $\sum_{i\in S,j\in R}\bar T_{ij}=-4$. Acabamos de probar que cada término es cero. Esta contradicción completa la prueba.

En particular, para dos mitades de 682 con cuadrados impares, el [criterio de puentes mixtos](cuadrados-impares.md#4-consecuencia-para-los-puentes) nunca alcanza 169.
