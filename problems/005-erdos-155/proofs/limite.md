# El límite para muchas reglas y cómo aproximarlo

Sea $n\ge3$ fijo y $s=\binom n2$. Escribimos $B_n(U)$ para el máximo número de reglas enteras de $n$ marcas y diámetro a lo sumo $U$, con todas las diferencias positivas internas distintas en conjunto. Se permiten traslaciones independientes. Sea $M(I,n-1)$ el mínimo $U$ para el que $B_n(U)\ge I$. Esta es la notación de [Kløve, teorema 6 y pregunta posterior, p. 357](https://www.academia.edu/26869360/Bounds_on_the_size_of_optimal_difference_triangle_sets). Con la de [Ma y Yi](https://arxiv.org/pdf/2608.13739#page=2) se tiene $P_n(U)=sB_n(U)$.

**Teorema.** Existe una constante positiva $\alpha_n$ tal que
$$
       \lim_{U\to\infty}\frac{B_n(U)}U=\alpha_n,\qquad
       \lim_{I\to\infty}\frac{M(I,n-1)}I=\frac1{\alpha_n}.       \tag{1}
$$
Se puede calcular con error relativo arbitrariamente pequeño mediante programas lineales finitos con datos racionales. Además
$$
       \alpha_n=\sup_{I\ge1}\frac{I}{M(I,n-1)}.                \tag{2}
$$
El [resto cuantitativo](limite-error.md) permite reemplazar el segundo límite por
$M(I,n-1)=I/\alpha_n+O_{n,\epsilon}(I^{1-2/(n+3)+\epsilon})$ para todo $\epsilon>0$. Para $n=2$ los resultados son inmediatos con $\alpha_2=1$.

## 1. Un programa que conserva la forma de cada regla

Fijar $K\ge1$ entero. Para cada lista $a=(0=a_1\le\cdots\le a_n\le K)$ de **enteros, admitiendo empates**, sea $c_j(a)$ el número de pares $i<i'$ con $a_{i'}-a_i=j$, incluido $j=0$. Poner $b_0=b_K=1/2$ y $b_j=1$ para $0<j<K$. Definir
$$
 V_K=\max\left\{\sum_a x_a\ \middle|\
 x_a\ge0,\quad\sum_a x_a c_j(a)\le b_j\quad(0\le j\le K)\right\}.
$$
Se omite $n$ en la notación. El óptimo existe, es positivo y a lo sumo $K/s$ por la suma de las filas. Probaremos
$$
              \frac{V_K}{K+1}\le\alpha_n\le\frac{V_K}{K}.          \tag{3}
$$
La razón de los extremos del intervalo es $1+1/K$. A diferencia del [programa de Shearer](shearer.md), se distribuye peso entre listas completas. Las marcas de una misma lista comparten el desplazamiento del redondeo en un sentido de la prueba. En el otro sentido reciben desplazamientos independientes.

## 2. Cota superior por redondeo común

Tomar reglas óptimas en $[0,U]$ con mínimo cero. Para cada una sustituir cada marca $y$ por $\lfloor Ky/U+\theta\rfloor$ con la misma $\theta$ uniforme en $[0,1)$ dentro de la regla. La probabilidad de que una distancia $d$ se convierta en $j$ es $p_j(Kd/U)$, con $p_j(t)=(1-|t-j|)_+$. Se ve comparando las dos partes fraccionarias o usando que la diferencia redondeada solo toma los dos enteros contiguos y tiene media $Kd/U$.

El peso de una lista es el número esperado de apariciones. La carga total en $j$ es a lo sumo
$$
          \sum_{d=1}^U p_j(Kd/U)=\frac{U}{K}b_j+O(1).
$$
Cada distancia original se usa a lo sumo una vez. La igualdad es una suma de Riemann con error acotado por la variación total. Como $b_j\ge1/2$, un divisor común $U/K+O(1)$ produce pesos factibles. Luego
$\limsup B_n(U)/U\le V_K/K$.

## 3. Cota inferior por desplazamientos independientes

Para un entero $m$ grande usar $[0,(K+1)m-1]$. Para cada lista $a$ formar marcas
$$
                  y_i=ma_i+Z_i
$$
con $Z_i$ independientes y uniformes en $\{0,\ldots,m-1\}$. Asignar a cada realización peso $m x_a$ multiplicado por su probabilidad. Eliminar toda realización con marcas repetidas o dos distancias positivas iguales. Esto cuesta $O_n(1/m)$ de la masa relativa. En efecto cada igualdad de dos marcas o de dos diferencias con un signo fijado es una ecuación lineal no trivial en los desplazamientos. Basta fijar todos menos uno con coeficiente no nulo.

Construir un hipergrafo sobre las distancias positivas posibles. Por cada realización admitida tomar como arista el conjunto de sus $s$ distancias. Se suman los pesos de aristas iguales, conservando una realización representativa. Un emparejamiento es una familia de reglas admisible tras ordenar y trasladar las marcas. El peso total es
$$
                    m V_K(1-O_n(1/m)).
$$
Para $d>0$ la probabilidad de distancia absoluta $d$ en un par de separación inicial $j$ es
$$
             \frac1m\big(p_j(d/m)+p_{-j}(d/m)\big).
$$
Es la ley triangular de la diferencia de dos uniformes, incluyendo ambas orientaciones. La carga fraccionaria en $d$ es así a lo sumo
$$
       \sum_{j=0}^K b_j\big(p_j(d/m)+p_{-j}(d/m)\big)
             \le\sum_{j\in\mathbb Z} p_j(d/m)=1.                 \tag{4}
$$
La media capacidad en cero compensa el doble recuento. En $K$ bastaría aquí capacidad uno.

Para dos distancias distintas especificar qué dos pares las dan y sus signos. Los dos pares forman un bosque. Fijada una variable por componente, las ecuaciones determinan los otros dos desplazamientos, con probabilidad conjunta a lo sumo $1/m^2$. Hay $O_n(1)$ asignaciones. Incluso si $K$ varía, solo pueden contribuir listas con $|j-d/m|<1$ para la primera distancia. La suma de sus $x_a$ es a lo sumo dos por las filas correspondientes. El peso total que utiliza dos vértices dados es por tanto $O_n(1/m)$.

El [teorema 1.2 de Kahn](https://onlinelibrary.wiley.com/doi/abs/10.1002/%28SICI%291098-2418%28199603%298%3A2%3C149%3A%3AAID-RSA5%3E3.0.CO%3B2-Y), en la [formulación del lema 2.3 de Liu y Shangguan](https://arxiv.org/pdf/2401.00733#page=7), da un emparejamiento con al menos $1-o(1)$ veces el peso total. En efecto el rango $s$ es fijo, (4) da un emparejamiento fraccionario y el máximo peso conjunto de dos vértices distintos tiende a cero. Tomar $m=\lfloor(U+1)/(K+1)\rfloor$ para todo $U$ grande, con $K$ fijo. Esto da
$\liminf B_n(U)/U\ge V_K/(K+1)$.

## 4. Consecuencias

Se tiene $\liminf B_n(U)/U>0$ ya con $K=1$. Como $\limsup$ y $\liminf$ están en razón a lo sumo $1+1/K$ para todo $K$, coinciden y vale (3). La inversión es elemental. En $U=M(I,n-1)$ se tiene $B_n(U-1)<I\le B_n(U)$ y $U\to\infty$ con $I$. De aquí se sigue (1).

Hay una mejora para todos los tamaños finitos. Sea $U=M(I,n-1)$. Si se omite una distancia $h\in\{1,\ldots,U\}$, partir de la familia óptima con peso uno por regla y añadir una lista formada por $\lfloor n/2\rfloor$ ceros y $\lceil n/2\rceil$ copias de $h$. Escribir
$$
          \ell=\lfloor n^2/4\rfloor,\qquad
          x=\min\{1/\ell,1/(2(s-\ell))\}.
$$
La lista añadida recibe peso $x$. Usa $\ell$ veces la distancia $h$ y $s-\ell$ veces la distancia cero. Se respetan las capacidades con $K=U$ permitiendo uno en la fila $K$, lo que basta para la cota inferior por (4). Como $s/2<\ell<s$ para $n\ge3$ y $\alpha_n\le1/s$,
$$
       \alpha_n\ge\frac{I+x}{U+1},\qquad
       U\ge\frac{I+x}{\alpha_n}-1\ge\frac I{\alpha_n}+sx-1
          >\frac I{\alpha_n}.                                   \tag{5}
$$
La idea de usar la distancia omitida se debe a la revisión independiente de esta prueba.

Si se cubren todas las distancias, $U=sI$ y necesariamente $n\le5$. En efecto, por la [prueba de Fourier de Ma y Yi](https://arxiv.org/pdf/2608.13739#page=4), con $\theta=3\pi/(2U+1)$ la suma sobre las reglas del cuadrado del módulo de $\sum_a e^{ia\theta}$ vale
$$
             \frac{2U}{n-1}-1-\frac1{\sin(3\pi/(4U+2))}.
$$
Esto sale de sumar los cosenos de $1$ a $U$. Sería negativo para $n\ge6$ porque $\sin z\le z$ y $4/(3\pi)>2/5$. Para $3\le n\le5$ se tiene $\alpha_n=1/s$ por [Ma y Yi, teorema 1.1](https://arxiv.org/pdf/2608.13739#page=2), luego en el caso perfecto $U=I/\alpha_n$. Así (5) y el límite prueban (2). En particular $B_n(U)\le\alpha_n U$ para todo $U$.

Un certificado dual $w_j\ge0$ con $\sum_j c_j(a)w_j\ge1$ para todas las listas da simultáneamente
$$
 \alpha_n\le \frac{\sum_j b_jw_j}{K},\qquad
 M(I,n-1)\ge \left\lceil\frac{IK}{\sum_j b_jw_j}\right\rceil .
$$
Para $n\ge6$ se puede usar incluso $\lceil (I+x)K/(\sum_j b_jw_j)-1\rceil$.

## 5. Forma continua

Equivalentemente, $\alpha_n$ es la masa máxima de una medida positiva sobre las listas reales $0=a_1\le\cdots\le a_n\le1$ cuya suma de las $s$ medidas de distancias está dominada por Lebesgue en $[0,1]$. Un límite débil de las familias óptimas reescaladas, con masa $1/U$ por regla, da una medida factible de esa masa. La compacidad del espacio de listas y la cota de la masa total por $1/s$ dan la subsucesión. La dominación se comprueba integrando cualquier función continua no negativa contra las distancias y pasando al límite en la suma de Riemann. A la inversa, el redondeo común de la sección 2 aplicado a una medida factible da, tras multiplicar por $K$, pesos admisibles de la malla, ahora sin error de discretización. Basta tomar $K\to\infty$ en (3).

Las marcas coincidentes forman un conjunto de medida cero en el problema continuo. Se permiten igualdades de dos distancias no nulas dentro de una lista. La prueba por desplazamientos demuestra por qué permitirlas conserva el óptimo asintótico sin alterar las reglas enteras que se quieren construir. El límite describe muchas reglas de tamaño fijo. Por sí solo no controla los saltos al cambiar el tamaño de una regla óptima.
