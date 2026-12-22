# Más de media regla limita las altas sobre cualquier curva de grado fijo

**Teorema.** Sean $D\subset[0,v)$ los $n$ representantes ordinarios de una copia afín invertible de Singer, Bose–Chowla o Ruzsa con parámetro $q$ y periodo $v$. Sea $A\subset[0,v)$ de Sidon en los enteros, con $|A\cap D|\ge(1/2+\epsilon)n$ para $0<\epsilon\le1/2$. Llevamos los índices a las coordenadas del modelo deshaciendo el mismo cambio afín que define $D$. En ese plano, para cualquier curva $\mathcal C$ de grado a lo sumo $d$,
$$
             |(A\setminus D)\cap\mathcal C|
                    \ll_{\epsilon,d} q^{7/8}.                      \tag{1}
$$
La curva puede depender de la regla y del cuerpo. Se entiende el lugar de ceros de un polinomio no nulo, homogéneo para el plano proyectivo. No hay restricción sobre el tamaño de $A$.

Los planos son los de los **elementos del grupo**, con las [coordenadas de las colisiones](interseccion-campos.md#2-reconocer-si-una-marca-es-resultado), no el plano de las matrices de las involuciones.

- En Singer se usa el plano proyectivo de las clases no nulas del cuerpo cúbico módulo escalares, en la base $1,\vartheta,\vartheta^2$. La recta de $D$ está generada por $1,\vartheta$ tras una homotecia de cuerpo.
- En Bose se usa el plano afín del cuerpo cuadrático con base $1,\vartheta$, sin el cero. Las marcas son $\vartheta+z$.
- En Ruzsa se usa el plano afín de las coordenadas aditiva y multiplicativa, con la segunda no nula. Las marcas son $(z,z)$.

En particular, uniformemente en $h$,
$$
                         |A\cap(h-D)|\ll_\epsilon q^{7/8}.          \tag{2}
$$
En efecto, la inversa de una marca depende racionalmente del parámetro con grado acotado. En Singer se toma el producto de las otras dos evaluaciones conjugadas de la marca, salvo escala. En Bose se divide la conjugada por la norma y en Ruzsa se usa $(-z,1/z)$. Aquí cada conjugación de cuerpo actúa linealmente en las coordenadas sobre el cuerpo base. La traslación por $h$ sigue siendo lineal o afín. Las imágenes están en curvas de grado acotado por eliminación, o simplemente contando los monomios de dos variables tras sustituir fracciones de una variable. Además $|D\cap(h-D)|\le2$ por unicidad de la suma modular. El mismo argumento con potencias fijas, positivas o negativas, da (1) sobre $h+jD$ para cada entero $j$ fijo, contando solo marcas ajenas a $D$.

## 1. Separar las rectas

Basta tratar por separado las componentes geométricas de la curva. Las no definidas sobre $K=\mathbb F_q$ solo tienen $O_d(1)$ puntos racionales por intersección con sus conjugadas. En una recta definida sobre $K$ tenemos los siguientes casos.

- En Singer las traslaciones de $D$ dan todas las rectas, pues son $v$ distintas por unicidad de diferencias y ese es el número de rectas.
- En Bose dan las rectas afines que no pasan por el cero. Se obtiene el número total $q^2-1$ por el mismo argumento.
- En Ruzsa dan las rectas de pendiente no nula, perdiendo el punto de segunda coordenada cero. En efecto son de la forma $(b+z,c_0 z)$ con $c_0\ne0$.

En esos casos basta [la cota $O_\epsilon(q^{2/3})$ para otra traslación](dos-copias.md). La propia recta de $D$ no contiene altas. Las rectas restantes, salvo los puntos fuera del grupo, son clases laterales de subgrupos de tamaño a lo sumo $q$. Los índices originales en cada una realizan diferencias positivas distintas de menos de $v$ en a lo sumo $q$ residuos, así que hay $O(\sqrt q)$ marcas de $A$.

## 2. Componentes no lineales

Sea $\mathcal C$ geométricamente irreducible de grado entre 2 y $d$, definida sobre $K$. En Singer todos los exteriores tienen representante $\vartheta^2+e\vartheta+d_0$ en la carta afín que usaremos. Sea $U$ el conjunto de puntos racionales de la curva en el grupo y fuera de $D$, con las excepciones de abajo. Cada exterior $x$ define, en parámetros de la recta proyectiva $\Omega$, las aplicaciones
$$
             a+b=x+c,\qquad b=\tau_x(a),\quad c=\phi_x(a)
$$
con la igualdad en el grupo de índices. Recordamos [las fórmulas](cadenas-campos.md). Las fibras de $\phi_x$ son las dos raíces, contadas con multiplicidad, de la cuadrática de la pareja de factores de $x+c$. Para obtener la aplicación como cociente de dos formas cuadráticas en $a$, se despeja el parámetro de $c$ en
$$
       U_0(c)-V_0(c)a+W_0(c)a^2=0 ,
$$
donde $U_0,V_0,W_0$ son los [coeficientes afines en el resultado](interseccion-campos.md#2-reconocer-si-una-marca-es-resultado). Los grados de los coeficientes en $x$ son acotados. Quitamos los $O(1)$ casos con $\tau_x$ escalar. Las demás $\phi_x$ son de grado dos, separables porque admiten la involución no trivial $\tau_x$. Faltan $O(1)$ términos por exterior al pasar entre las marcas y la recta completa.

Verificamos las tres hipótesis del [lema de los cuatro resultados](cajas.md). Se permite aumentar la cota de complejidad en función del grado inicial.

**Cubiertas.** Los $\tau_x$ son distintos por la [correspondencia de rectas con matrices](haces-campos.md#1-el-plano-de-las-parejas-sin-ordenar). Para comprobar la multiplicidad del tipo geométrico de cubierta usamos [los discriminantes y las fases de Artin–Schreier](interseccion-campos.md#3-característica-impar).

En característica impar la extensión cuadrática de $k(c)$, con $k$ clausura algebraica de $K$, se obtiene extrayendo la raíz de $V_0^2-4U_0W_0$. Es un polinomio de grado uno o dos con raíces simples. Dos cubiertas isomorfas sobre esa base tienen los mismos lugares de valoración impar y por tanto discriminantes proporcionales. La constante de proporcionalidad está en $K$ al comparar un coeficiente no nulo. Las fórmulas citadas dan a lo sumo dos parámetros racionales por clase en cada modelo.

En característica dos, tras un cambio $w\mapsto w+R(c)$ en la ecuación $w^2+w=U_0W_0/V_0^2$, se obtiene un único polo simple y se elimina la constante sobre $k$. El término polar es $\ell/(c+r)$ o $\ell c$ con $\ell\ne0$. Son los mismos $\ell$ que en [el cálculo de los signos](interseccion-campos.md#4-característica-dos), pues se resta el cuadrado más la primera potencia de la raíz del término de polo doble. Dos extensiones iguales obligan a que la diferencia de las funciones sea de la forma $H^2+H$. En efecto, dos generadores de ese tipo en la misma extensión cambian ambos en 1 bajo el automorfismo no trivial y su diferencia está en la base. Un polo simple en la diferencia sería imposible. Por tanto coinciden el polo y el coeficiente, lo que deja a lo sumo cuatro parámetros racionales por clase.

**Puntos excepcionales.** Sea $E$ la lista de parámetros no regulares de [los modelos sobre la clausura algebraica](haces-campos.md#1-el-plano-de-las-parejas-sin-ordenar). Se trata de los parámetros que no representan elementos del grupo geométrico. Cada $\phi_x$ fija los de $E$. En la fibra de $e\in E$ el segundo punto es $\tau_x(e)$.

- En Singer, $E$ son los tres conjugados de $-\vartheta$. La pareja de uno de ellos determina la homografía por las tres imágenes conjugadas. No puede ser el mismo punto por no ser escalar, ni otro de $E$ por estar fijo cada uno bajo $\phi_x$.
- En Bose, $E$ consta de $-\vartheta,-\vartheta^q,\infty$. El compañero del primero es $\delta^q-\vartheta^q$ para el representante $\delta=d_0+e_0\vartheta$ de $x$. Esto determina $\delta$ y lo mismo vale para el conjugado. Quitamos los casos de punto doble en esos valores, a lo sumo dos. En el infinito el otro punto es $d_0/e_0$. Quitamos la recta $e_0=0$. Fijar el cociente deja una recta.
- En Ruzsa, $E=\{0,\infty\}$ y para $x=(b,c_0)$ los compañeros son $b,c_0$, respectivamente. Quitamos la recta $b=0$. Cada compañero fijo deja una recta.

Las rectas quitadas o fijadas cortan $\mathcal C$ en $O_d(1)$ puntos. Se cumple así la hipótesis 2 y también la 3 para valores de llegada en $E$. Todas las excepciones son de complejidad acotada sobre $K$.

**Los demás valores.** Si $a,c$ son regulares y $\phi_x(a)=c$, la marca compañera es también regular, y $x\in(a-c)+D$ en coordenadas geométricas. Aquí $D$ designa la recta de las marcas en la clausura algebraica, restringida al grupo. Esto se sigue de [la factorización sobre la clausura](palabras.md#1-qué-información-conserva-una-fibra). La traslación de esa recta sigue siendo una recta. Por Bézout contiene a lo sumo $d$ puntos de $\mathcal C$, aunque $a,c$ no sean racionales. Se cumple la hipótesis 3.

## 3. Obtener una igualdad entera

Sea $Z=A\cap D$, $Y=D\setminus Z$ y $X$ el conjunto de marcas de $A$ en $U$, identificando los índices y sus parámetros. Si $X$ tiene menos de $\sqrt q$ elementos basta la cota trivial. Para cualquier $X_0\subseteq X$ de tamaño $N\ge\sqrt q$, y cualesquiera $F,C\subseteq D$, contamos las ternas
$$
              x\in X_0,\quad a\in F,\quad c\in C,\quad
                       x+c=a+b\pmod v,\quad b\in D.
$$
Para cada $x,a$ hay a lo sumo un $b$ por unicidad de la diferencia no nula $x-a$. El [lema de mezcla](cajas.md) con $f=1$, $g=\mathbf1_F$ y $l=\mathbf1_C$ da la cuenta
$$
 \frac{N |F||C|}{q+1}
           +O_d\left(Nq\left(\frac{q^{7/8}}{N}\right)^{1/4}+N\right).
                                                               \tag{3}
$$
Se usan las extensiones por cero a la recta proyectiva. Las omisiones cuestan $O(N)$.

Como en [la prueba para dos traslaciones](dos-copias.md#intervalos-en-el-caso-entero), tomamos un lado en el que al menos la mitad de los puntos de $X$ tienen a su izquierda o a su derecha un exceso de $Z$ sobre $Y$ de al menos $\epsilon n$. Describimos el caso izquierdo. Para el derecho se invierte el orden real en el recuento. Dividimos el periodo en $O_\epsilon(1)$ bloques consecutivos de a lo sumo $m=\lfloor\epsilon n/4\rfloor$ marcas de $D$. Basta $q$ bastante grande en función de $\epsilon$.

Elegimos $X_0$ en un solo bloque $B$ con ese exceso y $N\gg_\epsilon |X|$. Si $N<\sqrt q$ ya acabamos. Sean $C$ las primeras $m$ marcas de $Z$, $F$ las de $Z$ posteriores a $\max C$ en bloques anteriores a $B$, y $F'$ las de $Y$ en bloques anteriores a $B$ o en $B$. Queda
$$
                         |F|-|F'|\ge\epsilon n-2m\ge\epsilon n/2 .
$$
En cada terna contada para $F$ se tiene $c<a<x$, de modo que $b=x+c-a$ en los enteros y $c<b<x$. Por Sidon en $A$, $b\in F'$. Al intercambiar $a,b$ la cuenta de $F$ es a lo sumo la de $F'$. Aplicando (3) dos veces, y usando $|C|\gg\epsilon q$, se obtiene
$$
          \epsilon^2\ll_d (q^{7/8}/N)^{1/4}+1/q ,
$$
lo que prueba (1).

En particular, si una sucesión de reglas de tamaño asintótico $n$ conserva más de media regla clásica con margen fijo y tiene algún punto ajeno, las altas no pueden estar cubiertas por $o(q^{1/8})$ curvas de un mismo grado acotado. Hay una fracción positiva de altas por [la primera cota de intersección](interseccion.md), y (1) es uniforme en la curva. El resultado no controla un conjunto arbitrario de orden $q$ en el plano ni obliga a los óptimos a conservar muchas marcas clásicas.
