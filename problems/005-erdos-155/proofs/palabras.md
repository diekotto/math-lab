# Dos pesos libres y un carácter en el resultado

Esta estimación permite [iterar la cuenta de dos bajas](iteracion.md). Trabajamos con los tres [modelos clásicos](cadenas-campos.md) y las [coordenadas de los haces](haces-campos.md). Sea $\Omega=\mathbb P^1(K)$, $K=\mathbb F_q$. Un exterior $x$ da una involución proyectiva $\tau_x$ y un mapa de grado dos $\phi_x$. En las ternas modulares
$$
 a+b=x+c,\qquad a,b,c\in D
$$
se tiene $b=\tau_x(a)$ y $c=\phi_x(a)$ salvo $O(1)$ términos omitidos. Se identifican las marcas con sus parámetros y se usa notación aditiva para el grupo de índices. Excluimos como antes $O(1)$ exteriores excepcionales, cuya contribución a la media es $O(1/q)$. Se tiene $\phi_x\circ\tau_x=\phi_x$.

Sea $H(c)=\chi(u(c))$ para un carácter no trivial de una coordenada regular cualquiera de la [tabla de haces](haces-campos.md#2-haces-con-muchas-altas). Lo ponemos a cero en los parámetros omitidos. Llamamos $R$ al conjunto de uno o dos factores geométricos del centro de esa coordenada. En particular, si $H$ es aditivo, $R$ consiste en un solo punto racional. La función y el centro pueden variar con $q$.

**Lema.** Si $X_0$ es cualquier conjunto de exteriores distintos módulo $v$ con $|X_0|\gg q$ y los pesos complejos $f,g,\omega$ tienen módulo a lo sumo uno, entonces
$$
 \left|\mathbb E_{x\in X_0}\omega(x)\,\frac1n\sum_{a\in D}
 f(a)\,g(\tau_x(a))\,H(\phi_x(a))\right|=O(q^{-1/30}). \tag{1}
$$
La constante puede depender de la cota inferior de $|X_0|/q$. Solo necesitamos $|X_0|\asymp q$. Para un conjunto mayor se puede partir en bloques de tamaños entre $q$ y $2q$. No se supone que los exteriores pertenezcan al haz de $H$.

## 1. Qué información conserva una fibra

Trabajamos primero sobre la clausura algebraica. Los puntos regulares de la recta de marcas se inyectan en el grupo extendido. Con las coordenadas de [las parejas sin ordenar](haces-campos.md#1-el-plano-de-las-parejas-sin-ordenar), cualquier suma de dos de esos puntos determina la pareja sin ordenar, incluso sobre la clausura.

- En Singer se evalúa una cuadrática homogénea en las tres conjugadas de $\vartheta$ y se toma la clase del triple salvo escala común. Esas evaluaciones determinan la cuadrática salvo escala por interpolación.
- En Bose se recupera una cuadrática mónica conociendo sus valores en las dos conjugadas de $\vartheta$.
- En Ruzsa se recuperan directamente la suma y el producto de los parámetros.

Esto implica también unicidad de la representación de una diferencia no nula entre puntos regulares. Para $r\in R$, la fibra de $r$ bajo $\phi_x$ es la pareja de factores de $x+r$, regular con las multiplicidades oportunas. En particular
$$
 \phi_x(z)=r\quad\Longrightarrow\quad x=z-r+d,\qquad d=\tau_x(z). \tag{2}
$$
Con $z,r$ fijos se tiene $z\ne r$, pues en otro caso $x$ sería una marca. Aquí usamos que los parámetros regulares que representan puntos del grupo racional son racionales, por inyectividad y compatibilidad con Frobenius.

Si dos condiciones $(z,r)$ y $(z',r')$ distintas como en (2) se cumplen para un mismo $x$, sus traslaciones $z-r$ y $z'-r'$ son distintas por unicidad de la diferencia no nula. Hay a lo sumo un $x$ común, pues $d'-d$ es una diferencia no nula fijada. En particular una condición con dos o más exteriores es racional. De no serlo, su conjugada por Frobenius sería una segunda condición común. La racionalidad se refiere a los parámetros del modelo sobre $K$, con las evaluaciones conjugadas permutadas al aplicar Frobenius.

Denotamos por $S_x=\phi_x^{-1}(R)$ el conjunto de lugares posibles de la fase $H\circ\phi_x$, incluyendo todos los conjugados. Usamos la [descripción de los caracteres locales](haces-campos.md#4-localizar-los-caracteres). Recordamos los hechos precisos que se necesitan.

1. El conjunto $S_x$ tiene a lo sumo cuatro puntos y $\tau_x$ lo permuta. Salvo $O(1)$ exteriores, el soporte no trivial contiene una fibra entera, con sus dos puntos o un punto doble. Se puede usar [el descarte por fases constantes](haces-campos.md#5-las-dos-raíces-de-una-fibra) con una cota fija de omisiones que cubra también las comparaciones de seis pasos de abajo.
2. Una fibra simple de $r$ contribuye con sus dos puntos. Esto se conserva al componer por la derecha con cualquier homografía definida sobre $K$. La norma sobre la extensión de una raíz simple es sobreyectiva y en un polo simple aditivo el cambio de variable multiplica el residuo por un escalar no nulo. En una fibra doble multiplicativa se conserva la contribución si el cuadrado del carácter es no trivial. Para los dos factores conjugados se entiende el carácter inducido sobre el cuerpo cuadrático.
3. En los productos de un número acotado de estas fases y sus conjugadas, se multiplican los caracteres locales en cada órbita. Si en una órbita queda un carácter no trivial, la media sobre la recta es $O(q^{-1/2})$ por [Wan, teorema 2.1(i)](../literature.md#involuciones-y-haces). Se puede elegir la carta común después de fijar los productos que se comparan. Una homografía transporta los lugares y preserva la no trivialidad local. Para verlo directamente, en el punto correspondiente induce un isomorfismo de los anillos locales truncados. Al transformar un polinomio mónico que representa un divisor, se añade un factor del cambio de coordenadas elevado al grado y un escalar de normalización. En el caso multiplicativo los escalares se cancelan en el cociente, o son del cuerpo base y el carácter inducido es trivial en ellos. En el caso aditivo se usa la derivada logarítmica, que elimina los escalares. Para comparar caracteres locales se pueden usar polinomios mónicos de un mismo grado suficientemente grande con residuos prescritos por el teorema chino del resto. Los factores que solo dependen del grado son entonces constantes y no alteran la comparación.

En particular, en característica dos, para una fase aditiva con un polo doble racional podemos escribir el carácter como $(-1)^{\operatorname{Tr}(\xi t)}$ con $\xi\ne0$ y traza absoluta. En una coordenada local racional $w$ la parte $\xi(A/w^2+B/w)$ se reduce dentro de la traza a $(\sqrt{\xi A}+\xi B)/w$. Si se anula este coeficiente, la contribución local es trivial. En la única fibra doble de una fase aditiva esto dejaría una fase constante, caso descartado en el punto 1.

## 2. Una condición con muchas soluciones

Supongamos que en un bloque de exteriores todos cumplen $\phi_x(z)=r$ con $z,r$ fijos y racionales. Sea $d_x=\tau_x(z)$, distinto para cada $x$ por (2). Descartemos el único posible $d_x=z$.

**Carácter multiplicativo.** El otro factor $s\in R$ es racional y distinto de $r$. Cada punto de la recta pertenece a $\phi_x^{-1}(s)$ para a lo sumo un $x$ del bloque, por la observación tras (2). Salvo $O(1)$ excepciones esta fibra completa está en el soporte no trivial. En efecto, el único problema sería una fibra doble con carácter de orden dos, en característica impar. Al variar $d_x$, los puntos $x+s=(z-r+s)+d_x$ están en una recta del plano de las cuadráticas, por la misma descripción que para $\ell_x$. El lugar de las cuadráticas con raíz doble es la cónica no degenerada $V^2-4UW=0$. La recta la corta en a lo sumo dos puntos. En característica dos todo carácter multiplicativo tiene orden impar.

**Carácter aditivo.** Ahora $R=\{r\}$. Se tiene un polo simple en $z$ y otro en $d_x$. El coeficiente del polo en $z$ depende inyectivamente de $d_x$ si se fija una coordenada local en $z$. Damos los detalles porque ese polo se comparte en pasos consecutivos.

En coordenadas locales, sea $L_t$ el vector tangente de la parametrización de las marcas en $t$, llevado a la identidad del grupo por traslación. Es no nulo y su dirección proyectiva identifica $t$. En efecto, llamando $\theta_i$ a las conjugadas de $\vartheta$, para parámetros finitos se obtienen los vectores
$$
 \begin{array}{c|c}
 \text{Singer} & ((t+\theta_1)^{-1}-(t+\theta_3)^{-1},\
                 (t+\theta_2)^{-1}-(t+\theta_3)^{-1})\\
 \text{Bose} & ((t+\theta_1)^{-1},(t+\theta_2)^{-1})\\
 \text{Ruzsa} & (1,1/t).
 \end{array}
$$
Se han tomado derivadas logarítmicas en las coordenadas multiplicativas y la derivada ordinaria en la aditiva. En cada fila el cociente de las dos entradas es una homografía no constante. En Singer, en el infinito se usa la coordenada $1/t$, dando el vector $(\theta_1-\theta_3,\theta_2-\theta_3)$ y la dirección que prolonga esa homografía.

Derivando la identidad de grupo $a+\tau_x(a)=x+\phi_x(a)$ en $a=z$ y tomando determinante contra $L_{d_x}$ resulta
$$
 \phi'_x(z)=\frac{\det(L_z,L_{d_x})}{\det(L_r,L_{d_x})}. \tag{3}
$$
El denominador no se anula, pues $d_x=r$ daría $x=z$ en el grupo, una marca. El numerador tampoco se anula tras descartar $d_x=z$. Dado que $L_z,L_r$ son independientes, el cociente es inyectivo en la dirección de $L_{d_x}$. El coeficiente del polo en $z$ de $u\circ\phi_x$ es el coeficiente fijo no nulo en $r$ de $u$ dividido por (3). Con un cambio de variable fijo que lleve otro punto a $z$ se sigue teniendo inyectividad. Esto prueba la afirmación para todos los cuerpos, incluida la característica dos.

## 3. Seis pasos y sus lugares

Partimos $X_0$ quitando sucesivamente bloques definidos por una condición $\phi_x(z)=r$ con $r\in R$ que se cumpla para al menos $q^{3/4}$ exteriores todavía presentes. Cada bloque se toma entero entre los restantes. Se aplica la sección 2. Al final, si el resto tiene tamaño menor que $q^{19/20}$, lo omitimos con coste $O(q^{-1/20})$ en (1). En otro caso forma un bloque en el que cada punto geométrico pertenece a $S_x$ para a lo sumo $2q^{3/4}$ elecciones de $x$. Llamemos a este último caso el de lugares dispersos. En cada bloque omitimos las excepciones de las secciones 1 y 2, de coste relativo $O(q^{-3/4})$. En lo sucesivo $M$ indica el tamaño del bloque resultante, al menos $q^{3/4}-O(1)$.

Elegimos independientemente seis exteriores $x_1,\ldots,x_6$ del bloque. Para cualquier elección de signos fijos $\epsilon_i=\pm1$ formamos
$$
 P_0=1,\quad P_i=\tau_{x_i}P_{i-1},\qquad
 W(a)=\prod_{i=1}^6 H(\phi_{x_i}(P_{i-1}a))^{\epsilon_i}. \tag{4}
$$
El signo negativo significa conjugación, también en los ceros. Los posibles lugares de $W$ están en la unión de $P_{i-1}^{-1}S_{x_i}$. Vamos a ver que, salvo una fracción $O(q^{-1/5})$ de las palabras, para **cualquier** conjunto prefijado $E$ de a lo sumo 24 puntos geométricos hay solo $O(1)$ palabras cuyo soporte no trivial está contenido en $E$. La exclusión de palabras se decide sin usar $E$.

**Lugares dispersos.** En el paso $i$ exigimos que los nuevos lugares sean disjuntos de los anteriores. Para un prefijo fijo fallan a lo sumo $O(q^{3/4})$ elecciones, fracción $O(q^{-1/5})$ porque $M\ge q^{19/20}-O(1)$. Así se conserva en cada paso del producto una fibra entera no trivial. Para reconstruir la palabra conociendo $E$, una vez conocido el prefijo, los dos puntos de esa fibra, tal vez coincidentes, deben estar en $P_{i-1}E$. Hay un número acotado de elecciones y, dado el factor de $R$, cada pareja determina $x_i$.

**Condición fija y carácter multiplicativo.** En el paso $i$ guardaremos la fibra de $s$ de la sección 2. Trabajemos en la coordenada antes de ese paso. Por inducción los puntos guardados en pasos anteriores, transportados por $P_{i-1}$, son distintos de $z$. Exigimos que $S_{x_i}$ no toque esos puntos y que la fibra de $s$ no toque ningún lugar anterior transportado. Cada prohibición excluye a lo sumo $O(1)$ elecciones, por (2) y la sección 2. En la primera prohibición se usa que la fibra de $r$ es $\{z,d_{x_i}\}$ con $d_{x_i}$ variable e inyectivo. Después de aplicar $\tau_{x_i}$, los puntos guardados, antiguos y nuevos, siguen sin tocar $z$, porque serían preimágenes de $z$ solamente en $d_{x_i}$. Así las fibras guardadas sobreviven en el producto. La reconstrucción a partir de $E$ es la misma que en el caso anterior.

**Condición fija y carácter aditivo.** Ponemos $w_i=P_i^{-1}z$ para $0\le i\le6$. El factor $i$ tiene como polos simples $w_{i-1},w_i$. Exigimos que $w_i$ sea nuevo. Esto elimina a lo sumo $i$ elecciones, ya que $w_i=P_{i-1}^{-1}d_{x_i}$. Para $i\ge2$ exigimos también que en $w_{i-1}$ no se anulen los dos coeficientes al sumarlos con los signos indicados. Por (3) se excluye a lo sumo una elección más, pues el prefijo está fijo. Todos los polos sobreviven como lugares no triviales. El carácter aditivo es el mismo en cada paso y en un polo simple basta que el coeficiente de la suma no sea cero. Para la reconstrucción, dado el prefijo, $w_i\in E$ determina $d_{x_i}$ y por tanto $x_i$ entre un número acotado de opciones.

En los tres casos se suman los costes de los seis pasos. La cuenta de reconstrucción se multiplica a lo sumo seis veces por una constante absoluta. En particular, para una palabra dada $W'$ hay solo $O(1)$ palabras no excluidas $W$ que no satisfagan
$$
 \left|\mathbb E_{a\in\Omega} W(a)\overline{W'(a)}\right|=O(q^{-1/2}). \tag{5}
$$
En efecto, para que se cancelen todos los caracteres locales de $W$, su soporte no trivial debe estar dentro de los posibles lugares de $W'$, un conjunto de tamaño a lo sumo 24. En todos los demás casos se aplica el punto 3 de la sección 1.

## 4. La media con dos pesos arbitrarios

Sobre las funciones de $\Omega$ con la media uniforme definimos
$$
 (Ug)(a)=\mathbb E_x\omega(x)\,H(\phi_x(a))\,g(\tau_x(a))
$$
usando las altas del bloque. En los puntos omitidos se usa la extensión de las funciones a la recta completa. Volver a las marcas en (1) cuesta $O(1/q)$ por exterior. En $U^*$ se conjugan los pesos, pues $\tau_x$ es involución y $\phi_x\circ\tau_x=\phi_x$.

Para $|g|\le1$, por el teorema espectral en dimensión finita y convexidad,
$$
 \|Ug\|_2^6\le\langle g,(U^*U)^3g\rangle .
$$
Se puede completar la medida espectral de masa $\|g\|_2^2\le1$ con un átomo en cero. Al expandir la derecha aparecen las palabras (4) con signos alternos, un escalar $\omega_{\bf x}$ de módulo a lo sumo uno y el factor $\overline{g(a)}g(P_6a)$. El coste de omitir las palabras excluidas en la sección 3 es $O(q^{-1/5})$.

Agrupamos las restantes por $P=P_6$. Escribimos $m_P$ para el número de palabras en ese grupo. Por (5),
$$
 \left\|\sum_{{\bf x}:P_6=P}\omega_{\bf x}W_{\bf x}\right\|_2^2
 \ll m_P+m_P^2q^{-1/2},
$$
donde se suma solo sobre las palabras no excluidas. Para cada $P$ aplicamos Cauchy contra la función acotada $\overline{g(a)}g(Pa)$. Hay menos de $q^3$ homografías y $\sum_P m_P\le M^6$. El resultado es
$$
 \|Ug\|_2^6
 \ll q^{-1/5}+M^{-6}\sum_P\big(\sqrt{m_P}+m_Pq^{-1/4}\big)
 \le O\big(q^{-1/5}+q^{3/2}M^{-3}+q^{-1/4}\big)
 =O(q^{-1/5}).
$$
Tomar la raíz sexta y aplicar Cauchy contra $f$ demuestra (1) en cada bloque. Al promediar con los pesos relativos de los bloques y restituir los costes de las omisiones se obtiene el lema completo. El conteo de palabras no presupone que los productos de involuciones recorran uniformemente el grupo proyectivo.
