# Las caras de 682 con pocos cuadrados pares

**Teorema.** Sea $G\subseteq Q_8$ sin cuadrados completos, con 682 aristas. Si hay a lo sumo catorce cuadrados pares, ocurre exactamente uno de estos casos.

- Todos los cuadrados son impares.
- Hay **doce** cuadrados pares. De un grafo impar de 682 se recupera $G$ añadiendo la arista entre sus dos vértices de grado cuatro y quitando uno de los otros tres lados del único cuadrado que se completaría.
- Hay **catorce** cuadrados pares. De un grafo impar de 680 se recupera $G$ añadiendo dos aristas disjuntas de distintas direcciones, cada una desde un grado tres a un grado cuatro. Los dos vértices de grado tres están a distancia uno en el cubo. Todos los cuadrados pares de $G$ tienen dos lados elegidos adyacentes.

Los tres casos existen. En el de catorce, ninguna dirección interviene en todos los cuadrados pares. En el de doce, si el lado retirado es paralelo al añadido, esa dirección sí interviene en todos. Si los lados se tocan, no hay una dirección común a todos.

## 1. Dos cambios

Por la [cota de corrección para dimensión ocho](treinta-y-dos.md#1-de-pocos-cuadrados-pares-a-pocos-cambios-de-arista) basta cambiar a lo sumo dos aristas para obtener un grafo impar $H$. En dimensión ocho todo grafo impar tiene un número par de aristas, contando las siete apariciones de cada arista en los 1792 cuadrados. Además tiene a lo sumo 682 por la [cuenta de grados](dos-mitades-impares.md#3-restricciones-sobre-los-soportes).

Si $G$ no es impar hacen falta dos cambios, únicos porque dos correcciones difieren en un corte y un corte no vacío tiene al menos ocho aristas. Si las dos aristas pertenecen al mismo cuadrado quedan $2\cdot7-2=12$ cuadrados pares. Si no, quedan catorce. Solo hay dos posibilidades para $H$.

**682 aristas.** Sea $uv$ la arista que se quiere añadir. Si $c$ es el número de direcciones transversales ausentes en ambos extremos, se completarían

$$L=d_H(u)+d_H(v)-7+c$$

cuadrados. Por paridad basta contar las direcciones con enlaces elegidos en ambos extremos. Como solo retiramos una arista, $L\le1$. Por [los grados de un óptimo impar](extensiones.md#1-completar-una-cara), ambos extremos tienen grado cuatro, $c=0$ y $L=1$. Es necesario y suficiente retirar uno de los otros tres lados del único cuadrado. El original y los tres cambios son verificables en los [ejemplos](../experiments/contraste_caras.py).

**680 aristas.** Hay que añadir dos aristas. En cada una se necesita $L=0$, pues no se retira nada. Los grados de $H$ son al menos tres, ya que invertir las ocho aristas de un vértice de grado menor daría al menos 684. Cada adición toca por tanto un grado tres. Si hay dos vértices de grado tres, son vecinos y su arista falta. En efecto, invertirlos simultáneamente ganaría cuatro si no fuesen vecinos y seis si su arista estuviese elegida. No puede haber tres porque el cubo no tiene triángulos.

Dos adiciones de tipo $3,4$ no pueden tocarse. Las dos tendrían $c=0$, pero en su cuadrado había exactamente un lado elegido, de modo que una de ellas tendría otra ausencia común. Si solo hubiese un grado tres ambas adiciones se tocarían. Así hay dos grados tres, que llamaremos $x,y$. Al menos una adición va de uno de ellos, digamos $x$, a un vértice $z$ de grado cuatro.

## 2. Qué obliga la adición de $xz$

Sea $w$ el cuarto vértice de $yxzw$ en orden cíclico. En $H$, como $c=L=0$ en $xz$, en cada dirección transversal se elige exactamente uno de los dos enlaces. En particular $zw$ está elegida y $yw$ falta por paridad.

Invertimos en $H$ las aristas de $x$ y de $y$ simultáneamente. Se obtiene un grafo impar $K$ con 682 aristas, $x,y$ de grado cuatro, $z$ de grado cinco y las tres aristas $xz,zw,wy$ elegidas. Entre las seis direcciones exteriores al cuadrado, $x$ y $z$ eligen las **mismas** tres, digamos las de $S$. En efecto, se han invertido los enlaces de $x$ y se han conservado los de $z$.

Para $i\in S$, escribamos $x_i$ para el vecino en esa dirección. Los tres $x_i$ tienen grado seis en $K$. En la identidad $Mh=2\mathbf1-2h$ de [extensiones](extensiones.md#1-completar-una-cara), con $h=d_K-5$, el vértice $x$ necesita cuatro. El vecino $y$ aporta uno, $z$ cero y solo los tres $x_i$ pueden aportar los tres restantes.

Por paridad falta cada arista $x_i z_i$. En cada pareja de direcciones de $S$ debe faltar una de las salidas desde los dos $x_i$ hacia el vértice de la pareja. Hay tres parejas y cada $x_i$ solo puede gastar una ausencia más. Por tanto están elegidas las tres aristas $x_i y_i$. El cuadrado por $x,y$ en dirección $i$ obliga a que $y$ elija también $i$. Así $x,y$ tienen las mismas tres direcciones exteriores elegidas en $K$ y también en $H$. En particular $xy$ no es una adición válida, pues en $H$ completaría tres cuadrados.

La otra adición parte de $y$ y llega a otro grado cuatro. Si fuese $yw$, entonces en $K$ el grado de $w$ sería cinco y, por el mismo argumento, también $w$ elegiría las tres direcciones de $S$. En $z$ la ecuación $Mh=2\mathbf1-2h$ necesita dos. El vecino $x$ aporta menos uno y $w$ cero. Por tanto sus tres vecinos $z_i$ tienen grado seis. En cada uno faltan $z_i x_i$ y $z_i w_i$, esta última por el cuadrado con $zw$. Tendrían que elegir todas las salidas en las otras dos direcciones de $S$ y se completaría un cuadrado por $z$. Contradicción.

Las adiciones son entonces disjuntas y de direcciones distintas. En cada una, $L=c=0$ implica que cada cuadrado incidente tenía un solo lado elegido, tocando la adición. Ningún cuadrado contiene las dos. De ahí los catorce cuadrados de dos lados adyacentes. La descripción de las direcciones en ambos casos se obtiene recorriendo los cuadrados de cada arista cambiada.

## 3. Una condición que también sirve para caras alejadas

Supongamos ahora solo que **dos subcaras opuestas** de $G$ son impares. Sean $p$ los puentes. Entre los cuadrados transversales contemos $a$ con solo los dos puentes presentes, $b$ con solo los dos lados interiores presentes y $z$ vacíos. Definamos $t=b-z-a$.

En cada subcara conservamos los puentes y reconstruimos la opuesta para que todos los cuadrados sean impares. Sean $m_1,m_2$ los tamaños de las dos extensiones impares. Por cada posición con exactamente un puente se copian los lados interiores, manteniendo el total de ambas extensiones. Con cero o dos puentes cada extensión elige un solo lado interior. Por tanto

$$(682-m_1)+(682-m_2)=2t.$$

Cada sumando es par y no negativo. Por el recuento de pares de aristas incidentes en los cuadrados,

$$\sum_x \frac{(d_G(x)-5)(d_G(x)-6)}{2}=2+z-a-b=2-t-2a.$$

De aquí $0\le t\le2$, $a\le1$ y todos los grados son cinco o seis salvo como máximo dos excepciones, de grado cuatro o siete. Al menos una reconstrucción tiene 682 aristas, salvo si ambas tienen 680. En ese último caso todos los grados de $G$ son cinco o seis. La hipótesis de las dos subcaras impares no es automática, como demuestran los casos anteriores.

[Revisión y reproducción](../review/2026-12-19-caras.md).
