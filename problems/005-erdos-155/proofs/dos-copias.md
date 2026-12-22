# Más de media regla impide otra traslación grande

**Teorema.** Sean $D\subset[0,v)$ los $n$ representantes enteros de una copia afín invertible de un conjunto de Singer, Bose–Chowla o Ruzsa con parámetro $q$ y periodo $v$, como en [la tabla de modelos](cadenas-campos.md). Sea $A\subset[0,v)$ una regla de Sidon en los enteros, de cualquier tamaño. Si
$$
          |A\cap D|\ge(1/2+\epsilon)n,\qquad 0<\epsilon\le1/2,
$$
entonces, para todas las traslaciones no nulas módulo $v$,
$$
                 |A\cap(D+h)|\ll \epsilon^{-3}\log^2(2/\epsilon)q^{2/3}.             \tag{1}
$$
La constante es absoluta. Si $A$ también es de Sidon módulo $v$, basta $\epsilon^{-2}$ en lugar de $\epsilon^{-3}\log^2(2/\epsilon)$. En Bose–Chowla y Ruzsa el umbral $1/2$ no se puede bajar uniformemente. En Singer el periodo es impar y el ejemplo de la mitad no existe.

La [cota anterior para una sola copia](iteracion.md) permite conservar hasta la proporción $(\sqrt5-1)/2+o(1)$ en una regla de tamaño asintótico $n$ con algún punto exterior. Entre $1/2+\epsilon$ y esa proporción, (1) exige que todas las demás traslaciones tengan muy pocas coincidencias, incluso si hay colisiones modulares en $A$. No se afirma (1) para cambios independientes del multiplicador.

## 1. La cuenta que se necesita

Sea $h\ne0$ en el grupo de índices. Para $F,U,C\subseteq D$ contamos las ternas $(a,t,c)\in F\times U\times C$ tales que
$$
               t+c=(a-h)+b\pmod v\qquad\text{para algún }b\in D.
$$
Para cada terna el valor de $b$ es único. Si denotamos la cuenta por $N(F,U,C)$, probaremos
$$
 \left|N(F,U,C)-\frac{|F||U||C|}{q+1}\right|
        \le 4q^{1/3}\sqrt{|F||U||C|}+O(|F|+q\mathbf1_{F\cap E_0\ne\varnothing}).                         \tag{2}
$$

Aquí $E_0\subseteq D$ consta de un número acotado de excepciones que solo dependen del modelo, la carta y $h$.

Al deshacer el cambio afín de índices en $D$, la traslación $h$ queda multiplicada por una unidad. Seguimos llamándola $h$. Para cada $a$ fijo, salvo a lo sumo uno, $a-h$ es exterior a $D$, por la unicidad de la diferencia $h$. La ecuación empareja $t$ y $c$ por la involución proyectiva de [las fórmulas de cuerpo](cadenas-campos.md). Se pueden omitir $O(1)$ valores de $a$ a coste $O(q)$, ya que por la propiedad de Sidon modular cada $b$ determina a lo sumo dos parejas ordenadas. Para los demás $a$, usar la recta proyectiva completa en vez de las cartas de las marcas cuesta $O(1)$ parejas por $a$. Lo comprobamos en los tres casos.

### Singer

Sea $K=\mathbb F_q$, $E=\mathbb F_{q^3}$ y sea $W$ el plano de traza cero con base $u,w$. Tomamos $H\in E^\times$ representante de la clase $h$ y parametrizamos $a$ por $u+s w$, omitiendo el infinito. Así $a-h$ tiene representante $\xi=(u+s w)/H$. Para los vectores $X,Y\in W$ que representan $t,c$, necesitamos
$$
                       \operatorname{Tr}(XY/\xi)=0 .
$$
Como en [la prueba de los cortes](cortes.md#1-dónde-se-sitúan-las-representaciones) la forma bilineal es no degenerada para $\xi\notin W$. La involución lleva un vector al núcleo del funcional asociado, es decir, se obtiene multiplicando la matriz simétrica por una matriz alternada invertible fija. Limpiar denominadores multiplicando la forma por $\operatorname{Norm}(\xi)$ da una matriz de traza cero para la involución, cuadrática en $s$.

Los tres coeficientes son independientes. En efecto, la aplicación $z\mapsto(\operatorname{Tr}(zXY))_{X,Y\in\{u,w\}}$ identifica $E$ con las matrices simétricas, pues $u^2,uw,w^2$ son base y la traza es no degenerada. Los coeficientes de $\operatorname{Norm}(\xi)/\xi$ son también una base. Salvo un factor común son $1$, $g^q+g^{q^2}$ y $g^qg^{q^2}$ en orden inverso, con $g=u/w$ de grado tres. Los dos últimos son polinomios en $g$ de grados uno y dos con término principal no nulo, por las relaciones de su polinomio mínimo.

Para comprobar la condición en característica dos, el determinante de la matriz cuadrática es, salvo una constante no nula,
$$
                       \operatorname{Norm}(\xi)\operatorname{Tr}(\xi).
$$
Antes de limpiar denominadores se trata del menor principal de tamaño dos de la forma en $E$ en una base que prolonga $u,w$ por un vector de traza uno. El determinante de la forma en $E$ es una constante por $1/\operatorname{Norm}(\xi)$. La última entrada diagonal de la inversa es $\operatorname{Tr}(\xi)$, ya que el funcional última coordenada es la traza y su vector dual es $\xi$. Al limpiar se multiplica el menor por $\operatorname{Norm}(\xi)^2$. El factor cúbico es irreducible salvo constante, con raíces simples. El factor lineal o constante no es idénticamente nulo, pues $H$ no estabiliza $W$. De otro modo la traslación no nula por $h$ estabilizaría $D$. El determinante tiene por ello derivada no nula. El coeficiente lineal de la matriz no puede ser escalar en característica dos, pues entonces la derivada de su determinante sería cero al tener traza cero.

### Bose–Chowla

Tomamos $D$ en coordenadas $\vartheta+s$ sobre $K=\mathbb F_q$, con $\vartheta$ de grado dos, traza $T$ y norma $N$. El representante de $a-h$ es $\delta=(\vartheta+s)/H=d+e\vartheta$, con $H\ne1$ el representante multiplicativo de $h$. La matriz de la involución es
$$
 \begin{pmatrix}
 d & -d^2+(1-e)(dT+eN)\\ e & -d
 \end{pmatrix},\qquad \det=(e-1)\operatorname{Norm}(\delta).
$$
Las funciones afines $d,e$ son independientes, pues $\vartheta/H$ y $1/H$ son base. El coeficiente cuadrático de la entrada superior derecha es $-\operatorname{Norm}(1/H)\ne0$. Se obtienen las tres direcciones de traza cero. El determinante tiene un factor cuadrático irreducible y $e-1$ no es idénticamente cero por $h\ne0$. Como en Singer se cumple también la condición en característica dos. Se pierde como máximo el parámetro cuya imagen es el infinito. Para valores finitos la ecuación de la involución asegura que el cociente por $\delta$ pertenece a $\vartheta+K$, como se requiere.

### Ruzsa

Escribimos $a=(s,s)$ en $\mathbb F_p\times\mathbb F_p^\times$, $q=p$. El exterior $a-h$ tiene forma $(s-d,rs)$ con $r\ne0$ y $(d,r)\ne(0,1)$. La matriz es
$$
                      \begin{pmatrix}rs&-rs(s-d)\\1&-rs\end{pmatrix}.
$$
Los coeficientes de grados cero, uno y dos son independientes. Se omiten el cero y el infinito, y sus preimágenes. La condición de suma y producto da un $b$ no nulo en los demás casos. Para este modelo podemos suponer $p$ impar, pues $p=2$ es un caso acotado.

Se ha obtenido en los tres casos la parametrización de [la cónica de involuciones](conica.md). Aplicando su desigualdad (2) a los parámetros correspondientes a $F$ salvo las excepciones indicadas, se obtiene (2) de esta página. En $E_0$ incluimos la posible marca $a$ con $a-h\in D$ y el parámetro del infinito de Singer. Omitir esas marcas altera el término principal en $O(q)$ si $F$ contiene alguna de ellas y no lo altera en los demás casos.

## 2. Cuándo una congruencia es una colisión

Sea $Z=A\cap D$, $Y=D\setminus Z$ y $X=(A\cap(D+h))\setminus D$. Como $h\ne0$, queda como máximo una marca de $A\cap(D+h)$ fuera de $X$. Para $x\in X$ escribimos $x=t+h$ módulo $v$ con $t\in D$. Se tiene
$$
                     x+c\equiv a+b\pmod v .
$$
Si $c\in Z$ y la igualdad es entera, al menos uno de $a,b$ pertenece a $Y$. En efecto $x$ es exterior a $D$, así que no hay coincidencia trivial de parejas.

Si $A$ es de Sidon módulo $v$, esto vale para todas las congruencias. Con $U=X-h$, $C=Z$ se sigue por intercambio de $a$ y $b$ que $N(Z,U,C)\le N(Y,U,C)$. Por (2),
$$
       (2|Z|-n)\frac{|X||Z|}{q+1}\ll q^{5/6}\sqrt{|X||Z|}+q .
$$
Usando $2|Z|-n\ge2\epsilon n$ y $|Z|\ge n/2$, se obtiene $|X|\ll q^{2/3}/\epsilon^2$.

### Intervalos en el caso entero

Si $\epsilon n<8$, (1) es inmediata. En otro caso sea $m=\lfloor\epsilon n/4\rfloor$. Para cada $x\in X$ el exceso de $Z$ sobre $Y$ a la izquierda o a la derecha de $x$ es al menos $\epsilon n$, pues la suma de ambos es $2|Z|-n$. Tras reflejar simultáneamente las reglas por $u\mapsto v-1-u$ y sustituir $h$ por $-h$ si hace falta, hay un conjunto $X'\subseteq X$ de al menos $|X|/2$ puntos con ese exceso a la izquierda. Suponemos $X'$ no vacío.

Sean $C$ las primeras $m$ marcas de $Z$. Quedan a la izquierda de todo $x\in X'$. Dividimos el periodo en bloques consecutivos de a lo sumo $m$ marcas de $D$, cortando después de cada $m$ marcas y prolongando el último hasta el final. Añadimos bloques vacíos hasta tener $2^r$ bloques, con $r=O(\log(2/\epsilon))$. Sea $i(u)$ el índice desde cero del bloque de $u$ y $U=\{x-h:x\in X'\}\subseteq D$, módulo el periodo.

En la cuenta (2) para cada $t\in U$ tomamos su $x$ correspondiente y comparamos dos condiciones sobre $a$,
$$
 \begin{aligned}
 L_x&=\{a\in Z:a>\max C,\ i(a)<i(x)\},\\
 R_x&=\{a\in Y:i(a)\le i(x)\}.
 \end{aligned}
$$
Se tiene $|L_x|-|R_x|\ge\epsilon n-2m\ge\epsilon n/2$. Se pierden $m$ marcas al quitar $C$ y como máximo $m$ más por el bloque de $x$, contando juntas las marcas de $Z$ que se excluyen y las de $Y$ que se añaden. Si $c\in C$ y $a\in L_x$, se cumple $c<a<x$. El único representante posible de $b$ es $x+c-a\in(c,x)$. Por la propiedad de Sidon en los enteros, $b\in R_x$. El intercambio de $a,b$ inyecta la primera cuenta en la segunda.

Para aplicar (2) con $L_x,R_x$ variables, en $i(a)<i(x)$ separamos los dos índices escritos con $r$ bits por la primera posición en que difieren. Fijada la posición, para cada prefijo común se exige el bit 0 en $i(a)$ y el bit 1 en $i(x)$. Se obtiene una unión de rectángulos $F_j\times U_j$, tras imponer las restricciones a cada coordenada por separado. Los $F_j$ son disjuntos y los $U_j$ también. Para la condición no estricta se añade un nivel de rectángulos con el mismo índice. Por (2) y Cauchy, el error total por nivel es
$$
 \begin{aligned}
 &\ll q^{1/3}\sqrt{|C|}\sum_j\sqrt{|F_j||U_j|}+O(q)\\
 &\ll q^{5/6}\sqrt{|C||X'|}+q .
 \end{aligned}
$$
Cada marca excepcional interviene en a lo sumo un rectángulo de cada nivel. Los términos principales dan la diferencia $\frac{|C|}{q+1}\sum_{x\in X'}(|L_x|-|R_x|)$. Por la inyección,
$$
   \epsilon |X'||C|\ll
     \log(2/\epsilon)\big(q^{5/6}\sqrt{|X'||C|}+q\big).
$$
Como $|C|\gg\epsilon q$, despejar $|X'|$ da (1), incluyendo el caso en que domina el sumando $q$.

## 3. Por qué la mitad es un límite

Tomemos un modelo de Bose–Chowla con $q$ impar y $v=q^2-1$. Como $4\mid v$, el número $1+v/2$ es una unidad módulo $v$. Definimos $A=(1+v/2)D$ tomando representantes ordinarios. Esta regla es incluso de Sidon módulo $v$. Cada marca par permanece en $D$ y cada marca impar se desplaza a $D+v/2$. Las dos copias son disjuntas, pues una diferencia de orden dos no puede aparecer en una regla de Sidon modular.

Las $q-2$ diferencias no nulas ausentes son los múltiplos de $q+1$. En efecto, $(\vartheta+s)/(\vartheta+t)\in K^\times$ implica $s=t$. El recuento agota las ausencias y una unidad de índices preserva este subgrupo. Las ausencias son pares, por lo que
$$
 \left|\sum_{a\in D}(-1)^a\right|^2=q-1-(q-2)=1.
$$
Así $|A\cap D|$ y $|A\cap(D+v/2)|$ valen $(q+1)/2$ y $(q-1)/2$ en algún orden. En Ruzsa con $p\equiv1\bmod4$, el mismo multiplicador produce dos mitades exactas. La proyección al logaritmo multiplicativo recorre todas las clases módulo $p-1$ y la paridad de ese logaritmo es la paridad del índice, salvo un posible intercambio.

Esto excluye reemplazar $1/2$ por una constante menor en un enunciado uniforme. No establece que el exponente $2/3$ sea óptimo.

## 4. Aplicación al paso tres

En un eventual fallo con $n+1$ marcas y un modelo clásico de $n$ marcas, se puede colocar la regla grande en $[0,v)$ para $n$ grande, como en [la aplicación de la cota anterior](iteracion.md). Si su recorte óptimo de $n$ marcas conserva más de la mitad de una copia con margen fijo, la regla grande tiene $O_\epsilon(q^{2/3})$ coincidencias con cualquier otra traslación de esa copia.

Por otra parte, si el recorte contiene dos grupos disjuntos de tamaño al menos $\delta n$ cada uno, con $\delta>0$ fijo, tomados de dos traslaciones distintas de la misma copia, cada grupo tiene tamaño a lo sumo $n/2+O_\delta(q^{8/9}\log^{2/3}q)$. En efecto, para un exceso relativo $\epsilon\ge 1/q$ en uno de ellos, (1) da $\epsilon^3\ll_\delta q^{-1/3}\log^2 q$. Si juntos cubren $n-o(n)$ marcas, los dos tienen tamaño $(1/2+o(1))n$. No se exige que los grupos sean intervalos ni que el desplazamiento sea próximo a $v$.

La restricción deja abierta la posibilidad de altas repartidas entre muchas traslaciones. Tampoco obliga a que los óptimos tengan una intersección grande con algún modelo.
