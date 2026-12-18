# Dónde están los grados excepcionales de un óptimo impar

**Teorema.** En cualquier subgrafo $H$ de $Q_9$ con 1532 aristas y uno o tres lados elegidos en cada cuadrado hay una arista elegida $ab$ tal que

- $a,b$ tienen grado ocho.
- De los ocho vecinos de $a$ distintos de $b$, siete tienen grado cinco y uno tiene grado siete. Lo mismo vale en $b$.
- Los otros 494 vértices tienen grado seis.

**Consecuencia para la ruta A.** Si un grafo sin cuadrados completos tiene al menos 1533 aristas, omite al menos **cinco** aristas de cada óptimo impar, sea o no isomorfo a [Bil812](../experiments/bil812/edges_q9_1532.txt). Por tanto la diferencia simétrica tiene tamaño al menos once. Las aristas añadidas pueden romper cualquier paridad. La prueba no impone que las aristas cambiadas pertenezcan a un solo corte.

## 1. La forma de valor cuatro

Con la [notación de los cuadrados impares](cuadrados-impares.md#2-un-vector-entero-pequeño), sea $y_x=6-d_H(x)$ y sea $M$ la matriz de signos de una de las mitades en cualquier dirección. Para la descomposición $y=(u,v)$ en ese orden y los signos diagonales $D$ de los puentes tenemos

$$\|y\|^2=24,\qquad Dv=-(3I+M)u,\qquad u^\mathsf{T}(3I+M)u=4.$$

No hace falta que las caras tengan 682 aristas. La última igualdad sale de tomar normas y usar $M^2=8I$. Elijamos la mitad con $a=\|u\|^2\le12$. La forma obliga a que $a$ sea par y positivo. Además $y_x\le1$ en todo vértice, pues con grado a lo sumo cuatro invertir las nueve aristas incidentes mejoraría el [máximo de Wang](https://arxiv.org/abs/2611.14906) conservando impares todos los cuadrados.

Sumamos los productos de pesos $|u_i u_j|$ sobre las aristas con $M_{ij}u_i u_j<0$ para obtener $W$. Necesitamos $W\ge(3a-4)/2$, con igualdad solo si no hay ninguna contribución positiva. Las aristas negativas forman un grafo bipartito sin cuadrados. Para pesos todos unitarios, la [cuenta de pares de vecinos](dos-mitades-impares.md#3-restricciones-sobre-los-soportes) da

| $a$ | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| $W$ necesario | 1 | 4 | 7 | 10 | 13 | 16 |
| Cota sin cuadrados | 1 | 3 | 6 | 9 | 12 | 16 |

En doce, la igualdad excluiría las aristas positivas. Así tampoco puede haber un ciclo de seis, pues un ciclo inducido de seis del cubo tiene producto de signos negativo, como en la [misma cuenta](dos-mitades-impares.md#3-restricciones-sobre-los-soportes). Un ciclo mínimo de ocho, diez o doce carece de cuerdas y cada vértice exterior se une a él a lo sumo una vez. Los vértices exteriores inducen un bosque. Esto da a lo sumo $8+4+3=15$ aristas. Por tanto solo queda el dos.

Si hay un peso 2 y $t=a-4$ unos, en un bosque $W\le2t$ y necesitamos $W\ge4+3t/2$. Únicamente sirve $t=8$, con una estrella de ocho hojas y peso 2 central. Si hay un ciclo, entonces $t=6$ u $8$. En los siete o nueve puntos del soporte hay a lo sumo siete o diez aristas y el grado máximo es como mucho tres o cinco. Basta tomar un ciclo mínimo de longitud al menos seis, pues ningún vértice exterior tiene dos vecinos en un ciclo de seis sin crear un cuadrado. Así $W\le10$ o $15$, insuficiente.

Dos pesos 2 admiten a lo sumo cuatro unos. Con $t=0,2,4$ unos en un bosque se tiene $W\le4+2t$, y en un ciclo de seis se tiene $W\le11$. Tres pesos 2 dan como mucho ocho. Un peso 3 deja a lo sumo tres unos y da como mucho nueve. Con ello se agotan las particiones en cuadrados.

En el caso de la estrella, $u=\pm(2I-M)e_c$ con $e_c$ el vector unidad del centro. Por la expresión de $Dv$ también $v$ tiene un peso 2 en la misma posición y ocho pesos 1 en sus vecinos. En el caso $a=2$, las dos entradas de peso 1 son vecinas y su contribución es negativa. En sus posiciones $|(3I+M)u|$ vale dos. En los otros siete vecinos de cada una vale uno y es cero en el resto. En ambos casos los dos pesos 2 del cubo completo son vecinos y los pesos 1 se reparten como en el enunciado.

## 2. Los signos y los cortes

Los pesos 2 corresponden a $y_a=y_b=-2$ porque $y\le1$. En los dieciséis vecinos restantes, de peso 1, la suma es doce porque $\sum y=8$. Por tanto hay dos entradas negativas. Si $ab$ faltase, todos los demás vecinos de cada extremo estarían unidos a él. La ecuación de signos $H_{\rm sig}y=-3y$ en cada extremo exigiría que sus ocho vecinos exteriores sumasen cuatro. Esto daría ocho en total en vez de doce.

Así $ab$ está elegida. En cada extremo la contribución del otro vale $-2$, luego cada uno de los ocho términos exteriores debe valer $+1$. Precisamente el vecino unido por la única arista ausente tiene grado siete y los otros siete tienen grado cinco.

Llamemos dirección central a la de $ab$. Dos vértices de grado cinco solo son adyacentes en el cubo si se obtienen trasladando $a,b$ en la misma dirección transversal. Cada una de esas aristas falta en $H$, pues los otros tres lados del cuadrado que comparte con $ab$ están elegidos.

Hay también una predicción para los nueve cortes. Cada cara perpendicular a la dirección central tiene suma de déficits cuatro y norma cuadrada doce. Para obtener los recuentos empecemos por los otros ocho cortes.

En cada dirección no central, la cara que evita a $a,b$ contiene solo dos entradas no nulas, las de las dos hojas correspondientes. Ambas son excepciones de grado interno cuatro o siete, pues cada hoja de grado cinco conserva la arista hacia el centro y cada hoja de grado siete carece de ella. El recuento $\sum(d_X-5)(d_X-6)=4096-6|X|$ da 682 aristas. Si $q$ de las dos hojas son negativas, su suma es $2-2q$. De $\sum_{\rm cara} y=1536-2|X|-p$ se sigue $p=170+2q$. Sumando las ocho direcciones, que incluyen las dos hojas negativas, quedan 168 aristas en la dirección central. Las dos caras de ese corte tienen 682 aristas por sus sumas de déficits. Así los recuentos de aristas por dirección son, salvo orden, $168,170^{\times7},174$ o $168,170^{\times6},172,172$. Ambas alternativas se realizan. La lista original de Bil812 tiene un corte de 174. Su [otra lista](https://github.com/Bil812/erdos86-q9-c4/blob/main/q9b_spin_6.txt) y un [testigo de la búsqueda directa](../experiments/testigos_directos.py) tienen dos de 172.

## 3. Qué hace falta quitar

Supongamos que un candidato $G$ sin cuadrados completos omite $r\le4$ aristas de $H$. Sea $N=H\setminus G$. Para alcanzar 1533 deben aparecer al menos $r+1$ aristas nuevas. Elijamos exactamente $r+1$ de ellas y llamemos $P$ al conjunto elegido.

Para $e=xy\in P$ sea $L(e)$ el número de cuadrados en los que $e$ era el único lado ausente de $H$. Cada uno requiere una retirada en $N$. Elijamos una por cuadrado y llamemos $B_e$ a esta lista. Sus elementos son distintos porque dos cuadrados diferentes por $e$ solo comparten $e$. Si $c(e)$ cuenta las direcciones transversales ausentes en ambos extremos, se tiene

$$|B_e|=L(e)=d_H(x)+d_H(y)-8+c(e).$$

En efecto, basta que las dos aristas transversales estén elegidas para que también lo esté el lado opuesto, por paridad impar. Contamos su intersección en ocho direcciones. En particular $L(e)\ge2$. Llamemos de tipo I a las nuevas aristas cuyos dos extremos tienen grado cinco en $H$, incluso si requieren más de dos retiradas. Las de tipo II requieren al menos tres.

**Tipo I.** Estas aristas son por tanto paralelas a $ab$ y a distancia uno de ella, con un cuadrado que exige quitar $ab$ o uno de los dos lados que parten de sus extremos. Dos listas de tipo I solo pueden compartir $ab$. En efecto, sus posiciones en el cubo transversal son dos vectores unidad distintos. Otra retirada común solo podría ser la paralela en la suma de esos vectores. Para bloquear ambas nuevas aristas allí tendrían que estar elegidos los dos enlaces hasta esa suma, lo que junto con los dos enlaces desde el centro cerraría un cuadrado en $H$.

**Dos listas de tipo II.** Consideremos primero dos aristas nuevas disjuntas.

- Si son paralelas a distancia uno, el cuadrado común ya tenía dos ausencias y no puede contribuir. Si están a distancia dos, hay a lo sumo dos posiciones intermedias para una retirada común, y usar ambas completaría un cuadrado en $H$ con los enlaces de un extremo. A mayor distancia no hay ninguna.
- Si tienen direcciones distintas $i,j$, solo puede haber una retirada común cuando sus extremos más próximos están a distancia uno. En efecto, una retirada común toca ambas aristas o es paralela a una y toca la otra. Tras trasladar podemos escribirlas como $0,i$ y $k,kj$, en la notación de [conjuntos de coordenadas](dos-mitades-impares.md#5-contradicción-en-tres-pasos-desde-el-centro). Las únicas posibilidades comunes son $0,k$, $k,ki$ y $0,j$. La primera está en el mismo cuadrado que la segunda respecto de la primera arista nueva, y en el mismo que la tercera respecto de la segunda arista nueva. Por tanto compartir dos retiradas exige las dos últimas, con direcciones $i,j$.

En consecuencia, dos listas de tipo II de aristas disjuntas comparten como mucho dos retiradas. Si comparten dos, sus direcciones son precisamente las dos direcciones distintas de las nuevas aristas.

Si dos aristas nuevas de tipo II inciden en $x$, su cuadrado tiene en $H$ exactamente un lado elegido. En una de las dos nuevas aristas resulta $c(e)\ge1$. Para esa arista $L(e)\ge4$, pues sus grados suman al menos once. Las retiradas comunes solo pueden incidir en $x$. Las otras posibilidades estarían en el cuadrado de las dos ausencias y este no se cuenta en ninguna lista.

## 4. Imposibilidad de ganar con cuatro retiradas o menos

Si $ab\in N$, no figura en ninguna lista de tipo II. En efecto, una arista ausente que comparta cuadrado con $ab$ y no sea de tipo I tiene un extremo central o un extremo de grado siete. En el primer caso necesita al menos cinco retiradas. En el segundo, si es paralela a $ab$ y falta, ambas hojas tienen grado siete, lo que exige al menos seis retiradas. Como cada lista de tipo I necesita al menos una retirada propia además de la posible $ab$, puede haber como mucho $r-1$ de tipo I. Las dos o más listas de tipo II tendrían que compartir tres retiradas entre las $r-1\le3$ disponibles. Esto es imposible para aristas disjuntas. Si inciden en un mismo vértice una de las listas exige cuatro retiradas.

Supongamos entonces $ab\notin N$. Las listas de tipo I son disjuntas y hay a lo sumo $\lfloor r/2\rfloor$. Para $r<2$ no cabe ninguna arista nueva y para $r=2$ solo cabe una. Con $r=3$ habría al menos tres listas de tipo II, todas iguales, lo que acabamos de excluir. Queda $r=4$, con cinco aristas nuevas, al menos tres de tipo II.

Si dos de tipo II inciden en $x$, sus listas de tamaños al menos cuatro y tres tienen al menos tres elementos comunes, todos incidentes en $x$. Una arista nueva que no pasa por $x$ puede usar como mucho una de esas tres retiradas, pues a lo sumo un cuadrado contiene a $x$ y a esa arista. Así toda nueva arista exterior a $x$ es de tipo I y necesita la cuarta retirada. Como las listas de tipo I son disjuntas, a lo sumo hay una exterior. Para tener cinco aristas nuevas, al menos cuatro inciden en $x$, luego $d_H(x)=5$ y son exactamente cuatro. Pero una arista de tipo I que no pasa por esa hoja $x$ tiene sus dos extremos a distancia al menos dos de $x$. Ningún cuadrado que la contenga pasa por $x$, de modo que no puede usar ninguna de las tres retiradas. Contradicción.

Si las aristas de tipo II son disjuntas, tomemos tres. Dos cualesquiera de sus listas comparten al menos dos retiradas, así que las direcciones de las tres aristas son distintas. Además una retirada pertenece a las tres listas, pues cada lista omite a lo sumo uno de los cuatro elementos de $N$. Su dirección debería pertenecer a cada uno de los tres pares de direcciones, cuya intersección es vacía.

Esto prueba el límite anunciado. La exclusión y la de [dos caras impares](dos-mitades-impares.md) se complementan. Aquí los cambios pueden ocurrir en cualquier dirección, pero su número es limitado.
