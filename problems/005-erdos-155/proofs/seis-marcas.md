# Seis marcas de dos ternas en un modelo clásico

**Teorema.** Sea $D$ una copia afín invertible de uno de los [tres modelos cíclicos](cadenas-campos.md) de periodo $v$. Supongamos que en los representantes de $0$ a $v-1$ aparecen
$$
 0,\ 1,\ a,\ L-d,\ L-2,\ L,\qquad 1<a<L-d<L-2<L<v.
$$
Se permiten otras marcas entre las indicadas y después de $L$. Se cumple $a\ge4$ y $d\ge5$ por las diferencias 1 y 2. Para $q=p^f$, con $p$ primo,
$$
 (a-2)(2d-5)\ \ge\
 \begin{cases}
  6f & \text{en Singer sobre }\mathbb F_q,\\
  2f & \text{en Bose–Chowla sobre }\mathbb F_q.
 \end{cases} \tag{1}
$$
Para Ruzsa sobre $\mathbb F_p$,
$$
 p\binom a2^2\le(2d)^{a-2}(a-1)^d. \tag{2}
$$

Por tanto $\max(a,d)$ debe crecer con el grado $f$ en las dos primeras familias, al menos como $\sqrt{3f}$ y $\sqrt f$ respectivamente. No se controla por esta vía $p$ creciente con $f$ fijo. En la tercera familia $\max(a,d)\ge (1/2-o(1))\log p/\log\log p$, pues para $b=\max(a,d)\le\log p$ se tiene $\log p\le2b\log(2\log p)$.

## 1. Dos cocientes

Pongamos $e=d-2\ge3$ y
$$
 f_a(z)=\frac{z^a-1}{z-1}=\sum_{i=0}^{a-1}z^i,\qquad
 g_e(z)=\frac{1-z^{-e}}{z^2-1}=\frac{P(z)}{Q(z)},\qquad
 P(z)=\sum_{i=0}^{e-1}z^i,\quad Q(z)=z^e(z+1).
$$
En cada uno de los dos primeros modelos obtendremos $X,Y$ distintos, ambos de orden $v$, tales que
$$
 f_a(X)=f_a(Y),\qquad g_e(X)=g_e(Y). \tag{3}
$$

**Singer.** Al deshacer el cambio afín, tomamos un representante $s\in\mathbb F_{q^3}^\times$ del paso entre 0 y 1. Su clase genera el cociente por $\mathbb F_q^\times$, de orden $v=q^2+q+1$. Las potencias $s^j$ para $j\in D$ están en un plano vectorial sobre $\mathbb F_q$, obtenido al dividir el plano de traza cero por el representante de la marca inicial. Son linealmente dependientes tanto $1,s,s^a$ como $1,s^2,s^{-e}$, pues para la segunda terna podemos dividir por $s^{L-2}$.

Para $1,s^i,s^j$ dependientes se anula el determinante cuyas filas son esta terna y sus dos conjugadas. Al dividir la segunda columna por $s^i$ y la tercera por $s^j$, y restar la primera fila, queda
$$
 (X^i-1)(Y^j-1)=(Y^i-1)(X^j-1),\qquad
 X=s^{q-1},\quad Y=s^{q^2-1}=X^{q+1}.
$$
El núcleo de la potencia $q-1$ es precisamente $\mathbb F_q^\times$ y $\gcd(q+1,v)=1$. Así $X,Y$ tienen orden $v$, son distintos y dan (3) con $(i,j)=(1,a),(2,-e)$.

**Bose–Chowla.** El paso $s$ genera $\mathbb F_{q^2}^\times$, de orden $v=q^2-1$. Las marcas se representan por potencias de $s$ en una recta afín sobre $\mathbb F_q$ después de dividir por el representante inicial. Ahora ambas ternas son afínmente dependientes por separado. Los cocientes $f_a(s)$ y $g_e(s)$ están en $\mathbb F_q$, lo que da (3) para $X=s$, $Y=s^q$.

## 2. Un número finito de primeros argumentos

Las ecuaciones (3) dan un cero común de
$$
 F(x,y)=\frac{f_a(x)-f_a(y)}{x-y},\qquad
 G(x,y)=\frac{P(x)Q(y)-P(y)Q(x)}{y-x}.
$$
Son polinomios simétricos de grados totales a lo sumo $m=a-2$ y $n=2e-1$. En particular $F$ es mónico en $y$ de grado $m$.

No tienen factor no constante común sobre la clausura algebraica $K$ del cuerpo primo. Tal factor tendría grado positivo en $y$ y coeficiente principal constante, por la monicidad de $F$. Por ello tendría un cero $(0,y_*)$ incluso tras especializar $x=0$. Como $F(0,0)=1$ y $G(0,y)=y^{e-1}(y+1)$, solo queda $y_*=-1$. Si este punto es común, allí
$$
 F_x=1,\qquad G_x=0,\qquad G_y=(-1)^{e-1}\ne0.
$$
En efecto $f_a'(0)=1$ y $Q(0)=Q'(0)=Q(-1)=0$. Los gradientes son independientes, imposible si ambos polinomios son múltiplos de un factor que se anula allí. El argumento incluye característica dos y no exige cancelar factores de $P,Q$.

La multiplicación por $G$ en $K(x)[y]/(F)$ es invertible por coprimalidad y el lema de Gauss. En la base de las potencias $y^j$ con $0\le j<m$ tiene matriz polinómica en $x$. El coeficiente de la fila $i$ y columna $j$ tiene grado a lo sumo $n+j-i$, pues la reducción de $y^m$ por $F$ no aumenta el grado total. El determinante es un polinomio no nulo de grado a lo sumo $mn$, sumando los grados en cada permutación. En un cero común $(X,Y)$, la evaluación en $Y$ tras especializar $x=X$ anula la imagen de la matriz y vale 1 en la constante. Por tanto hay **a lo sumo $mn$ primeros argumentos** en los ceros comunes.

Para Bose–Chowla, la órbita de $X$ por la potencia $p$ tiene tamaño $2f$. Un tamaño menor dividiría $2f$ y sería a lo sumo $f$, imposible porque $p^f-1<v$. En Singer el mismo argumento da tamaño $3f$ usando $p^{3f/2}+1<v$. Además $Y=X^{-q^2}$ pertenece a otra órbita. Si estuviera en la de $X$, la clase $-1$ pertenecería al grupo de orden $3f$ generado por $p$ módulo $v$. Tendría orden dos y sería $p^{3f/2}$ con $3f$ par, excluido por la misma desigualdad. Por simetría también $(Y,X)$ es un cero común. Tras aplicar las potencias de $p$ tenemos en total al menos $6f$ primeros argumentos en Singer. Esto prueba (1).

**Dos precisiones según la paridad.** Si $a$ es impar, $f_a(-1)=1$ y también se anulan $F,G$ en $(0,-1)$ y $(-1,0)$. Esto añade dos primeros argumentos fuera de las órbitas y permite aumentar el lado derecho de (1) en 2. Por otra vía, si $d$ es par podemos cancelar $z+1$ en $P,Q$ antes de formar $G$. Ahora $G(0,y)=y^{e-1}$, incompatible con $F(0,0)=1$. Se obtiene (1) sustituyendo $2d-5$ por $2d-7$ a la izquierda. Se enuncian por separado porque el argumento de la primera mejora usa dos puntos que la segunda cancelación puede quitar.

## 3. Un determinante entero para Ruzsa

En el producto $\mathbb F_p\times\mathbb F_p^\times$, el origen marcado corresponde a $(u,u)$ y el paso generador es $(h,g)$ con $g$ primitivo. Para toda marca $j$ se tiene $u+jh=ug^j$. La marca 1 da $h=u(g-1)$ y por tanto $g^j=1+j(g-1)$. Hay al menos seis marcas, así que $p\ge7$.

El primer trío da $U(g)=0$ y el segundo $V(g)=0$ en $\mathbb F_p$, donde
$$
 U(z)=\frac{z^a-az+a-1}{(z-1)^2},\qquad
 V(z)=e z^{e+2}-(e+2)z^e+2.
$$
Para el segundo se usa $2(1-g^{-e})=e(g^2-1)$, restando las igualdades en $L,L-2,L-d$ y dividiendo por $g^{L-2}$. Se cumple $V(1)=V'(1)=0$. Escribimos $W(z)=V(z)/(z-1)^2\in\mathbb Z[z]$. Como $g\ne1$, también $W(g)=0$ módulo $p$. La matriz entera de multiplicación por $W$ módulo $U$ existe porque $U$ es mónico de grado $a-2$. Como antes, su determinante es divisible por $p$.

**No se anula sobre los complejos.** Toda raíz $z$ de $U$ cumple $|z|>1$. En efecto $f_a(z)=a$ en el disco unidad cerrado solo es posible en 1, y $U(1)=\binom a2$. Si $W(z)=0$ también, el entero algebraico $z$ tendría grado $b\le e$ y norma de valor absoluto al menos 2, ya que todos sus conjugados son raíces de $U$. Pero
$$
 z^e(e+2-ez^2)=2.
$$
Al tomar normas en $\mathbb Q(z)$ resulta $2^e\le2^b$, luego $b=e$. Por tanto $W/e$ sería el polinomio mínimo mónico de $z$, imposible porque tiene término independiente $2/e$ con $e\ge3$.

El determinante es el producto de $W(z)$ sobre las raíces complejas de $U$, con multiplicidades. Se ve triangularizando la multiplicación por la variable, cuya matriz compañera tiene polinomio característico $U$. Usando $|V(z)|\le (2e+4)|z|^{e+2}$, $\prod |z|=a-1$ y $\prod |z-1|=\binom a2$ se obtiene (2).

## 4. Aplicación y control de igualdad

En la [familia de la ventana](ventana.md), elegimos $a=T+1$ porque es una marca prescrita. Para $r$ grande se tiene $L-d\ge m-3>T+1$ al tomar las tres últimas marcas. Si $d$ es la distancia desde $L$ a la tercera marca desde la derecha, (1) implica
$$
 d\ge\frac52+\frac{3(r+2T(3r-1))}{T-1}.
$$
La tercera distancia crece al menos como $18r$. Para excluir el último corte sigue haciendo falta controlar la paridad de $d$ y la distancia al siguiente punto par.

En Singer con $q=32$ se alcanza (1) con $a=8$, $d=5$, $L=606$, $v=1057$. Tomamos una raíz $Z$ de $Z^{15}=Z+1$ en característica dos. En la recta proyectiva con representantes $1+tZ$ para $t\in\mathbb F_{32}$ y $Z$, tomamos los exponentes en base $Z$ módulo $v$. Normalizamos llevando los exponentes 452 y 255 a 0 y 1. Cualquier plano vectorial de dimensión dos da un trasladado del de traza cero por la no degeneración de la forma traza. Tenemos $(8-2)(2\cdot5-5)=30=6f$. Este ejemplo impide aumentar el factor 6 uniformemente en (1).

Desde la carpeta 005, con Python sin optimización

    python3 -B experiments/seis_marcas.py

[El control](../experiments/seis_marcas.py) verifica el orden completo del generador en cada anillo cociente recorriendo todos los elementos no nulos, lo que certifica también que es un cuerpo. Recorre todas las parejas ordenadas de diferencia unidad de la recta fijada, mide $a,d$ en las terceras marcas de cada lado cuando caben seis y comprueba (3) y (1). En Ruzsa usa cada generador con la ecuación normalizada y comprueba las dos congruencias y (2).

Para $q$ en $5,7,8,9,11,13,16,25,27,32$ se controlan 2169 ternas dobles de Singer y 1090 de Bose–Chowla, contando normalizaciones repetidas. Para todos los primos entre 7 y 43 se controlan 74 casos de Ruzsa. El cálculo aporta el ejemplo de igualdad. Las cotas generales son analíticas.
