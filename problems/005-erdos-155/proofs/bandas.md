# Qué permiten las cuentas acumuladas de diferencias

En [las cuatro filas de frecuencia](frecuencia.md) las dos constantes son óptimas si solo se usan las restricciones del siguiente modelo de listas. También se alcanzan en el límite el coeficiente $4\log 2$ del [máximo normalizado](escalas.md#3-el-factor-logarítmico) y el coeficiente $1/(4\log 2)$ de la suma de recíprocos en ese modelo. La clave es interrumpir la sucesión cuadrática con logaritmo de [iis:2611.00077, teorema 3](../literature.md#frecuencia-y-modelos-de-las-dos-puntas) en bandas elegidas por el logaritmo del índice.

## 1. Qué se mantiene

Para una sola lista de enteros no negativos crecientes pedimos $P(r)\le\gamma r$ para todo $r>0$, donde $P$ cuenta pares internos a distancia positiva a lo sumo $r$.

Para los recortes pedimos dos listas
$$
 0=a_0<a_1=1<a_2<\cdots,\qquad
 0=b_0<b_1=2<b_2<\cdots
$$
con **un solo** límite $P(r)\le r$ para la suma de los dos recuentos. Se imponen incluso los recortes desde ambos extremos,
$$
 C_s=\max_{i+l=s}(a_i+b_l),\qquad
 C_{2j-1}\le h_j,\qquad C_{2j-2}\le h_j-2\qquad(j\ge1).
$$
En los ejemplos tomaremos $h_j=C_{2j-1}$, con $h_1=2$ y $h_{j+1}-h_j\ge24$. Definimos
$$
 H_{2j-2}=h_j-2,\quad H_{2j-1}=h_j,\qquad
 d(h)=\#\{s\ge0:H_s<h\},\quad t(h)=\#\{j:h_j<h\}
$$
para $h\ge0$ entero. Como $H_s\ge C_s$, $d(h)$ está limitado por el recuento en cada lista hasta $h-1$. Los dos saltos de cada pareja ocurren en $h_j-1$ y $h_j+1$. Por tanto $t(h)$ cuenta exactamente los $q$ entre 3 y $h$ con $d(q)-d(q-3)=2$. Se trata de un modelo de los incrementos y fallos de paso tres que respeta los recortes desde un mismo punto final. No se impone la optimalidad global.

El límite conjunto implica todas [las desigualdades por rangos](rangos.md), pues en cualquier selección de $n$ pares distintos la distancia que ocupa el lugar $i$ al ordenar es al menos $i$. Las dos listas pueden repetir entre sí una distancia grande. Se pierde la unicidad, que es una exigencia de Sidon mucho más fuerte que el límite acumulado.

## 2. Construcción

Sean $p=1$ o $2$ el número de listas, $\gamma>0$ el límite conjunto por unidad de longitud, $u>0$ y $0<\lambda\le\log 2$ con
$$
 \frac{p\lambda}{2u}<\gamma,\qquad \kappa=e^{-\lambda}.
$$
Con dos listas tomamos $\gamma=1$. Para $k\ge2$ entero ponemos
$$
 f(k)=u k^2\log k,\qquad z_k=\lfloor f(k)\rfloor .
$$
Retenemos solo los índices con
$$
 \log k\in \bigcup_{r=1}^\infty [\kappa 2^r,2^r].                 \tag{1}
$$
Tras suprimir un tramo inicial, usamos la misma cola de los $z_k$ retenidos en cada lista. Con dos listas añadimos también los dos pares iniciales prescritos. Podemos suponer saltos de al menos 12 desde el índice 1 de cada lista. Para $s\ge1$ al aumentar el mayor índice de un par que realiza $C_s$ se obtiene $C_{s+1}\ge C_s+12$. Se cumplen las desigualdades del modelo, incluida la de $j=1$ por $C_0=0$ y $C_1=2$.

### Límite para todas las distancias

En una copia contamos los pares $i<j$ de la cola, por los índices originales, con $z_j-z_i\le D$. Podemos empezar con cualquier tramo fijo eliminado que haga la sucesión estrictamente creciente. Cuando $D\to\infty$ se cumple lo siguiente.

- Para $i<\sqrt D$ hay en total $o(D)$ pares. En efecto $f(j)-f(i)<D+1$ y, para $j-i\ge2$, la superaditividad da $f(j-i)<D+1$. Por tanto cada $i$ admite $O_u(\sqrt{D/\log D})$ valores de $j$.
- Para $i>D$ no hay pares por convexidad, pues $f'(i)>D+1$.
- Para $\sqrt D\le i\le D$, otra vez por convexidad, el número de opciones está acotado por $(D+1)/(2u i\log i)$. Solo se suma sobre los $i$ de (1). Por integración de la función decreciente,
$$
 \sum_{\sqrt D\le i\le D,\ i\ \text{retenido}}\frac1{i\log i}
 \le \lambda+o(1).
$$
En efecto $[\log\log D-\log 2,\log\log D]$ tiene longitud exactamente un periodo y la parte admitida en cada periodo tiene longitud $\lambda$. Solo se cortan un número acotado de bandas, de modo que el error de la suma frente a la integral es $o(1)$.

Los pares con una marca inicial fija cuestan $O_u(1+\sqrt D)$ más. Así $P(D)\le(p\lambda/(2u)+o(1))D$, inferior a $\gamma D$ desde cierto $D_0$. Al suprimir más marcas de la cola solo se reduce la cuenta. Podemos eliminar así todos los pares con distancia $\le D_0$ salvo los pares iniciales, que satisfacen el límite incluso conjuntamente. Esto prueba el límite para todo $D>0$.

## 3. Lo que sucede en una banda

Fijemos $0<\varepsilon<(1-\kappa)/2$. Si
$$
  (\kappa+\varepsilon)2^r\le\log j\le(1-\varepsilon)2^r,           \tag{2}
$$
el índice original del término de rango $2j-1$ es $(2+o(1))j$. De hecho entre 1 y $2j+O(e^{\kappa 2^r})$ faltan como mucho $e^{\kappa 2^r}+O(1)$ índices iniciales o de bandas anteriores, y la cota superior de (2) evita salir por el otro borde. Para cada rango $i\le2j$ basta la cota superior $i+O(e^{\kappa 2^r})$. Como $i^2+l^2\le(i+l)^2$, los recortes mixtos dan
$$
 h_j=(4u+o(1))j^2\log j.                                       \tag{3}
$$
La cota inferior usa simplemente el rango $2j-1$ en una de las listas.

Para el recuento en un intervalo de tamaño $n$, pedimos en cambio
$$
 (\kappa+\varepsilon)2^r\le\tfrac12\log n\le(1-\varepsilon)2^r .
$$
Sea $K=\sqrt{2n/(u\log n)}$. Entonces $\log K=(\log n)/2+O_u(\log\log n)$, y para todo $s\asymp K$ se tiene $C_s\sim u s^2\log s$ por el mismo argumento. Además $H_s=C_s$ para $s$ impar, y $C_s\le H_s\le C_{s+1}$ para $s$ par. Evaluando en $s$ cercano a $(1\pm\eta)K$ para cada $\eta>0$ pequeño se obtiene
$$
 d(n)\sim K,\qquad t(n)\sim K/2,\qquad A(n)\sim K                \tag{4}
$$
donde $A$ corresponde al caso de una lista. Todos los errores de (3) y (4) son uniformes en el interior indicado de las bandas.

## 4. Proporciones óptimas

En cada fila elegimos $0<\lambda<\theta$ y a continuación $u$ en el intervalo abierto de la tabla.

| Magnitud | $\theta$ | $u$ |
|---|---|---|
| $h_j$ | $C/4$ | $\lambda<u<C/4$ |
| $t(n)$ | $1/(2B^2)$ | $\lambda<u<1/(2B^2)$ |
| $d(n)$ | $2/B^2$ | $\lambda<u<2/B^2$ |
| $A(n)$ | $4\gamma/B^2$ | $\lambda/(2\gamma)<u<2/B^2$ |

Por (3) o (4) el interior de las bandas queda en el complemento de $E$ desde cierto índice. Para $h_j$ hacemos $\log X\sim2^R$ tomando $X=\lfloor\exp(2^R)\rfloor$. Para las otras filas tomamos $X=\lfloor\exp(2^{R+1})\rfloor$. En la variable $\log n$ la longitud de los interiores hasta ese punto, dividida por $\log X$, tiende a $2(1-\kappa-2\varepsilon)$ por suma geométrica. En la variable $\log\log n$ la proporción tiende a $\log((1-\varepsilon)/(\kappa+\varepsilon))/\log2$. Los errores al sustituir las integrales por las sumas de los pesos de [frecuencia](frecuencia.md) son acotados, pues se suman los recíprocos de los inicios de bandas que crecen al menos geométricamente.

Haciendo $\varepsilon\downarrow0$ y $\lambda\uparrow\theta$, las dos proporciones superiores posibles para $E$ se acercan a $2e^{-\theta}-1$ con peso $1/n$ y a $1-\theta/\log2$ con peso $1/(n\log n)$. Por tanto ninguna constante mayor es válida en el modelo, aun admitiendo que los términos de error dependan de cada lista. Para cada aproximación usamos listas infinitas fijas.

Por último, tomando $p=2$, $\lambda=\log2$ y $u>\log2$ no quedan interrupciones entre bandas. Entonces (3) vale para todo $j\to\infty$, con lo que
$$
 \max_{\lceil\sqrt t\rceil\le j\le t}\frac{h_j}{j^2\log j}\to4u,
 \qquad
 \sum_{j=2}^t\frac{j}{h_j}\sim\frac{\log\log t}{4u}.
$$
Hacer $u\downarrow\log 2$ prueba las dos afirmaciones restantes. Para superar estas constantes en el problema de Erdős habrá que emplear alguna otra propiedad de los óptimos o de las distancias.
