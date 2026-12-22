# Mezcla al recorrer una cónica de involuciones

Sea $K=\mathbb F_q$, $\Omega=\mathbb P^1(K)$, $G=\mathrm{PGL}_2(K)$, y sean $P,R,S$ una base de las matrices de traza cero. Escribamos
$$
                  M(t)=P+tR+t^2 S .
$$
En característica dos suponemos que $R$ no es escalar. Para $t$ con $M(t)$ invertible sea $\pi_t$ la permutación de $\Omega$ que induce. Se admite la identidad, que puede aparecer en característica dos. En el espacio de funciones sobre $\Omega$ de media cero, para cualquier subconjunto $B$ de dichos parámetros,
$$
                     \left\|\sum_{t\in B}\pi_t\right\|_{2\to2}
                                \le 4q^{1/3}\sqrt{|B|}.                    \tag{1}
$$
La permutación actúa sobre funciones por composición con su inversa. La estimación que usaremos para [dos traslaciones de un modelo clásico](dos-copias.md) es por tanto, para cualesquiera $U,C\subseteq\Omega$,
$$
 \left|\#\{(t,u)\in B\times U:\pi_t(u)\in C\}
          -\frac{|B||U||C|}{q+1}\right|\le 4q^{1/3}\sqrt{|B||U||C|}. \tag{2}
$$
Se aplica (1) a los indicadores centrados. La prueba es independiente del [lema para conjuntos arbitrarios de involuciones](haces.md).

## 1. Tres factores

Sobre la clausura algebraica consideramos
$$
 H(x,y,z)=M(x)M(y)M(z),\qquad
 \Delta=\det(H,H_x,H_y,H_z).
$$
En el determinante cada matriz ocupa una columna de cuatro entradas y los subíndices indican derivadas. Si $\det M$ se anula idénticamente no hay parámetros invertibles y (1) es inmediata. En los demás casos probaremos que $\Delta$ no es el polinomio cero.

Denotamos por $[A]$ la clase de una matriz módulo las escalares, en el espacio vectorial de dimensión tres $\mathfrak g$. Como $M(t)^2$ es escalar, la derivada logarítmica derecha, módulo escalares y salvo un factor no nulo, es
$$
 D(t)=[M'(t)M(t)]=[RP+2tSP+t^2 SR].
$$
Se usa que $RS+SR$ es escalar. En efecto el cuadrado de cualquier matriz de traza cero es escalar, por Cayley–Hamilton. La condición $\Delta\ne0$ en un punto de matrices invertibles equivale a la independencia de
$$
               D(x),\qquad D(y),\qquad
               \operatorname{Ad}_{M(y)}D(z),                    \tag{3}
$$
donde $\operatorname{Ad}_M$ es conjugación por $M$. Para verlo se multiplica a la derecha por $H^{-1}$ y se conjuga por $M(x)^{-1}$. La primera columna queda escalar y la segunda cambia a la derivada logarítmica izquierda, que es la opuesta de la derecha módulo escalares al derivar $M^2$.

**Característica impar.** El producto módulo escalares de dos matrices de traza cero es la mitad de su conmutador en $\mathfrak g$. La aplicación alternada induce un isomorfismo del cuadrado exterior del espacio de traza cero sobre $\mathfrak g$. En la base $E_{12},E_{21},E_{11}-E_{22}$ se obtienen las tres direcciones de esa misma base. Así $D(t)$ genera $\mathfrak g$ al variar $t$. Elegimos primero dos direcciones independientes en $x,y$ y después una tercera en la última columna de (3).

**Característica dos.** El emparejamiento $(A,[B])\mapsto\operatorname{tr}(AB)$ entre las matrices de traza cero y $\mathfrak g$ es no degenerado. La traza de $R M(t)$ no es idénticamente cero, pues el radical de la traza sobre las matrices de traza cero es la recta escalar y $P,R,S$ son base. Esta traza es la derivada de $\det M(t)$ en característica dos por la fórmula de la adjunta. En particular hay un abierto de parámetros invertibles.

El espacio generado por los $D(t)$ es el plano $R^\perp$ para el emparejamiento anterior. En efecto, la aplicación $A\mapsto[RA]$ sobre las matrices de traza cero tiene núcleo la recta de $R$. Si $R$ es invertible esto se deduce de su cuadrado escalar. Si es singular se lleva a $E_{12}$ por conjugación y se comprueba por multiplicación. La imagen es ortogonal a $R$ y está generada por $[RP],[RS]$.

Este plano no es invariante por todas las conjugaciones por $M(y)$. En otro caso todas normalizarían la recta de $R$ y preservarían su única recta propia sobre la clausura algebraica, ya que $R$ no es escalar y tiene un valor propio doble. Las matrices de traza cero que preservan una recta dada forman un subespacio de dimensión dos. Esto es imposible porque los $M(y)$ invertibles generan las tres dimensiones. Elegimos un $y$ que no preserve el plano y para el que $D(y)\ne0$, pues ambas condiciones son abiertas y no vacías en la recta. Elegimos $x$ para completar el plano y $z$ para que la última columna quede fuera. Así (3) también se cumple en característica dos.

## 2. Contar las ternas regulares

El grado total de $\Delta$ es a lo sumo $6+3\cdot5=21$. Hay por tanto a lo sumo $21|B|^2$ ternas de $B^3$ donde se anula, por la cota de ceros de un polinomio en una caja finita. Esta última se obtiene por inducción en el número de variables separando los ceros del coeficiente principal en la última variable.

Para cada $g\in G$ hay a lo sumo $7^3$ ternas con $\Delta\ne0$ que dan $g$ como producto. Tomamos tres formas lineales independientes que se anulan en un representante de $g$. Aplicadas a $H$ dan tres polinomios $f_1,f_2,f_3$ de grados a lo sumo 6. En cada una de las ternas que contamos el jacobiano de estos tres polinomios es invertible porque las tres derivadas de $H$ son independientes módulo la recta de $H$.

Damos un argumento elemental para contar solo esos ceros. Con $X_1=x,X_2=y,X_3=z$ perturbamos las ecuaciones a $f_i+wX_i^7=0$. Cada cero con jacobiano invertible da un cero en $K[[w]]^3$ con ese término constante. Al resolver cada orden de $w$ se usa el mismo sistema lineal invertible para los tres nuevos coeficientes. Sobre el cuerpo $K((w))$ el álgebra cociente tiene dimensión a lo sumo $7^3$, pues al reducir $X_i^7$ por $-f_i/w$ baja el grado total. Las evaluaciones en puntos distintos son linealmente independientes por interpolación. Hay por tanto a lo sumo $7^3$ ceros iniciales con la condición indicada.

## 3. La norma

Usamos la norma de conteo. Para $f,g$ de media cero sobre $\Omega$ se tiene
$$
     \sum_{s\in G}|\langle\pi(s)f,g\rangle|^2
                  =\frac{|G|}{q}\|f\|_2^2\|g\|_2^2 .
$$
En efecto, al promediar el producto de dos entradas de $\pi(s)f$, conjugando la segunda, se obtiene $\|f\|_2^2/(q+1)$ en la diagonal y $-\|f\|_2^2/(q(q+1))$ fuera de ella por la doble transitividad. Al sumar contra las dos copias de $g$ queda la igualdad.

Sea $T=\sum_{t\in B}\pi_t$, autoadjunto porque $M(t)^2$ es escalar. En $T^3$ las ternas con $\Delta=0$ aportan a la norma a lo sumo $21|B|^2$. Las demás dan multiplicidades $r(s)$ con $\sum_s r(s)^2\le7^3 |B|^3$. Por Cauchy y la última igualdad, usando $|G|=q(q^2-1)$,
$$
         \|T\|^3=\|T^3\|\le21|B|^2+\sqrt{7^3|B|^3(q^2-1)}
                 \le 64q|B|^{3/2}
$$
en el espacio centrado, ya que $|B|\le q$. Esto prueba (1).
