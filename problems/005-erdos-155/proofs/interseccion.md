# Cuánto puede compartir un óptimo extensible con un modelo clásico

**Teorema de intersección.** Sea $D\subset[0,v)$ el conjunto de $n$ representantes ordinarios de una copia afín invertible de una de las [tres familias clásicas](cadenas-campos.md), Singer, Bose–Chowla o Ruzsa, de periodo $v$. Sea $A\subset[0,v)$ un conjunto de Sidon entero con $|A|\sim n$ y $A\not\subseteq D$. Entonces, uniformemente en todas las elecciones,
$$
 |A\cap D|\le(2/3+o(1))n,\qquad n\longrightarrow\infty. \tag{1}
$$
La hipótesis sobre el tamaño de $A$ es esencial para el argumento. Para una inserción sin condición de tamaño tenemos la [cota por cadenas](cadenas.md).

**Consecuencia para $k=3$.** En un fallo con $m=n+1$ marcas, la regla óptima del tamaño anterior obtenida por recorte tiene que diferir en al menos $(1/3-o(1))n$ marcas de **cada** modelo clásico de $n$ marcas, cuando exista. Se permite trasladar, reflejar y comparar las marcas módulo $v$.

En efecto, la regla grande tiene diámetro $L=G(n)+2$. Cortando $D$ por su mayor hueco obtenemos $G(n)\le v-\lceil v/n\rceil$. Por tanto $L<v$ para $n$ grande. Normalizada la regla grande a mínimo cero, no cabe en $D$ por cardinalidad y se aplica (1). Sus $n$ marcas conservadas siguen cumpliendo el límite. Cambiar el origen o la orientación solo sustituye $D$ por otra copia afín a efectos de la intersección modular. Esto exige separar el óptimo extensible de todos los modelos citados. Podría haber otros óptimos. No se garantiza que haya un modelo clásico de cada tamaño.

## 1. Las altas y las bajas se reparten por todo el intervalo

Sea $X=A\setminus D$ el conjunto de altas y $Y=D\setminus A$ el de bajas. Tomemos cualquier sucesión y pasemos a una subsucesión tal que $|Y|/n\to\alpha$ y las medidas $n^{-1}\sum_{a\in Y}\delta_{a/v}$ converjan débilmente a una medida $\mu$ en $[0,1]$. Se tiene $\alpha>0$ por la [cota de una sola alta](cadenas.md) o por [Davis](../literature.md#inserciones-y-cortes).

Tanto $D$ como $A$ tienen tamaño asintótico $\sqrt v$ y se equidistribuyen a esta escala. Basta la [estimación por ventanas](residuos.md#2-una-estimación-finita-de-distribución) con intervalo ambiente $[0,v]$, aunque falten los extremos. Por diferencia las medidas de $X$ con la misma normalización convergen también a $\mu$. Esta medida tiene masa $\alpha$ y está dominada por la medida de Lebesgue.

**El soporte de $\mu$ es todo $[0,1]$.** En caso contrario hay un intervalo abierto sin masa con un extremo $t$ en el soporte. Supongamos que el intervalo queda a su derecha. Hay altas $x\in X$ con $x/v\to t$. Fijamos $\epsilon>0$ tan pequeño que $[t+\epsilon,t+5\epsilon]$ quede dentro del intervalo. Por la distribución de parejas de la [sección 2 de cadenas](cadenas.md#2-distribución-de-los-caminos), una fracción positiva de las colisiones modulares $a+b\equiv c+x$ tiene $a/v,b/v\in[t+3\epsilon/2,t+2\epsilon]$. Esto vale también en la diagonal.

Para esas parejas $(a+b-x)/v$ pertenece a $[t+\epsilon,t+5\epsilon]$, de modo que la igualdad es entera. Al menos una de $a,b,c$ pertenece a $Y$. Cada baja afecta como máximo a cuatro ternas ordenadas, así que hay una fracción positiva de bajas en ese intervalo cerrado sin masa, contradicción. Si el intervalo queda a la izquierda se hace la misma cuenta con los signos invertidos.

## 2. Dos promedios en un grupo de altas

Tomemos $X_0\subseteq X$ de tamaño $k$ con $\liminf k/n>0$. Para $x\in X_0$ y $a\in D$, denotamos por $\tau_x(a)$ el otro sumando si existe una terna modular $a+\tau_x(a)\equiv c+x$ con $c\in D$. Sea $R_x(c)$ el indicador de que $x+c$ se representa módulo $v$ como suma de dos marcas de $D$, permitiendo repetición.

Usaremos los siguientes promedios. Para todo intervalo fijo $J\subset[0,2]$ de longitud $h$ y cualesquiera subconjuntos $Y_1,Y_2\subseteq D$,
$$
\begin{aligned}
 \frac1k\sum_{x\in X_0}\#\{a\in Y_1:(a+\tau_x(a))/v\in J\}
   &\le h|Y_1|+o(n),\\
 \frac1k\sum_{x\in X_0}\sum_{c\in Y_2} R_x(c)
   &=\tfrac12|Y_2|+o(n). \tag{2}
\end{aligned}
$$
Se omiten los términos con pareja indefinida. La [justificación algebraica](interseccion-campos.md) demuestra estas dos propiedades.

- Para cada $x$ salvo $o(k)$ excepciones, las coordenadas $(a,\tau_x(a))/v$ recorren asintóticamente el cuadrado uniforme. Para todas salvo $o(k^2)$ parejas $x,x'$ las tres coordenadas $(a,\tau_x(a),\tau_{x'}(a))/v$ recorren asintóticamente el cubo uniforme. Faltan $O(1)$ valores de $a$ por pareja.
- Para todas salvo $o(k^2)$ parejas $x,x'$ se cumple $\sum_{c\in D}(2R_x(c)-1)(2R_{x'}(c)-1)=o(n)$.

Veamos cómo dan (2). Sea $w(s)$ la longitud de $[0,1]\cap(J-s)$, de modo que $0\le w\le h$. Ponemos $f_x(a)$ igual al indicador del primer suceso menos $w(a/v)$. Para una pareja del primer punto,
$$
 n^{-1}\sum_{a\in D}f_x(a)f_{x'}(a)=o(1)
$$
por integración en el cubo, pues al fijar la primera coordenada cada factor tiene media cero en la que le corresponde. Los indicadores tienen fronteras de medida cero. Expandiendo el cuadrado se obtiene $\sum_a(k^{-1}\sum_x f_x(a))^2=o(n)$. Cauchy permite sumar el promedio sobre cualquier $Y_1$ con error $o(n)$. El segundo punto da lo mismo para $2R_x-1$ y cualquier $Y_2$. La uniformidad sobre los subconjuntos es importante, ya que las bajas pueden depender de todas las altas.

## 3. Colisiones con suma próxima al periodo

Fijemos un entero $b\ge3$. Dividimos el intervalo unidad en $b$ intervalos de anchura $1/b$ con centros $t_i=(i+1/2)/b$ para $0\le i<b$. Sea $I_i$ el intervalo de anchura $1/b$ centrado en $1-t_i$, abierto por ambos lados. Usamos las altas
$$
 X_i=\{x\in X:|x/v-t_i|<1/b^2\}.
$$
Cada grupo tiene una fracción positiva de $n$ por el soporte pleno de $\mu$, manteniendo $b$ fijo. Ponemos $h=1/b-2/b^2$ y $J=(1-h/2,1+h/2)$.

Para $x\in X_i$ contamos las ternas modulares **ordenadas** con $(a+b')/v\in J$, donde $a,b'$ son los sumandos. Todas son igualdades enteras, pues
$$
 \frac{a+b'-x}{v}\in I_i\subset(0,1).
$$
Por el área de la franja del cuadrado, el promedio de su número sobre $X_i$ es $(h-h^2/4+o(1))n$. Cada una necesita una baja entre $a,b',c$.

- Las bajas como sumandos cubren en promedio a lo sumo $2h|Y|+o(n)$ ternas por (2).
- Las bajas como resultado $c$ deben estar en $Y_i=\{c\in Y:c/v\in I_i\}$. Cada una interviene a lo sumo en $2 R_x(c)$ ternas ordenadas. Por (2) cubren en promedio a lo sumo $|Y_i|+o(n)$ ternas.

Sumando sobre los $b$ grupos y usando que los $Y_i$ son disjuntos, resulta
$$
 b(h-h^2/4)n\le(2bh+1)|Y|+o_b(n).
$$
Primero hacemos tender $n$ a infinito a lo largo de la subsucesión. Después $b$ tiende a infinito. Como $bh\to1$, se obtiene $1\le3\alpha$. Esto demuestra (1).

## 4. Ventanas ligeramente mayores

Si $A$ tiene tamaño asintótico $n$ y está contenido en $[-o(v),v+o(v)]$, los puntos fuera de $[0,v)$ son $o(n)$ por la cuenta de diferencias en cada intervalo exterior. Si hay un solo punto con residuo ajeno a $D$, por (1) de [cadenas](cadenas.md) deben faltar una fracción positiva de los representantes ordinarios. Así $A\cap[0,v)$ aún contiene puntos ajenos y se aplica el teorema a esa restricción.

En la [ventana ampliada](ventana.md), cualquier regla de $m-1$ marcas de diámetro a lo sumo $L-3$ contenida en la ventana tiene un punto ajeno, pues el caso enteramente periódico ya está excluido allí. La pérdida de marcas originales es al menos $(1/3-o(1))m$ al restar las $o(n)$ marcas no conservadas en la construcción. Para desplazamientos sin límite permanece la posibilidad de una selección de la extensión periódica.
