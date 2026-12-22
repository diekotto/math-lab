# Coordenadas de un haz y distribución de los resultados

Usamos los modelos y la notación de las [cadenas](cadenas-campos.md). Sea $K=\mathbb F_q$, con $q=p$ en Ruzsa, y $n=q+O(1)$. La recta proyectiva $\Omega$ de los parámetros contiene, salvo a lo sumo dos puntos omitidos, las marcas de $D$. Una transformación afín de índices se deshace en las ecuaciones de cuerpo. En una marca $a$ conservamos $a/v$ para su posición real tras esa transformación.

Salvo $O(1)$ altas $x$, los sumandos de las representaciones modulares $a+b=x+c$ se intercambian por una involución proyectiva no escalar $b=\tau_x(a)$ y el resultado es $c=\phi_x(a)$, de grado dos. Hay $O(1)$ parámetros omitidos por $x$. Usaremos siempre los promedios con denominador $n$ y podemos omitir estos parámetros al coste de $O(1/n)$ para funciones acotadas. Aquí no se exige aún la igualdad entera.

## 1. El plano de las parejas sin ordenar

Representamos un par de puntos de $\Omega$ por el producto de sus dos formas lineales en una variable $T$, como cuadrática homogénea salvo escala. En la carta afín la forma del parámetro $z$ es $T+z$ y la del infinito es 1. Escribimos $Q=WT^2+VT+U$, entendiendo la homogeneización a grado dos. Una pareja corresponde a un punto del plano sobre $K$ si es racional como pareja, aunque los factores individuales solo sean racionales sobre $\mathbb F_{q^2}$.

Para cada $x$ los puntos que pueden ser productos de sumandos están en la recta $\ell_x$ de los productos $x+c$ al variar $c$. Usamos notación aditiva para el grupo de índices, también cuando se representa por productos de elementos de un cuerpo.

- **Singer.** Como en la [prueba de las correlaciones](interseccion-campos.md), cambiamos la base por una homotecia y representamos las marcas mediante $\vartheta+z$ y 1, con $\vartheta$ de grado tres. Evaluar en $\vartheta$ identifica el plano de cuadráticas con el plano de las clases no nulas del cuerpo cúbico módulo escalares. La recta es el producto de la recta de las marcas por el representante de $x$.
- **Bose–Chowla.** En $W=1$ evaluar en $\vartheta$ de grado dos da una biyección afín con el cuerpo cuadrático. Para el exterior $\delta$ la recta es el cierre proyectivo de $\delta(\vartheta+K)$ en esa carta. Los puntos del grupo tienen $W\ne0$ y $Q(\vartheta)\ne0$.
- **Ruzsa.** En $W=1$ usamos las coordenadas $(V,U)$. Para el exterior $(b,c_0)$ la recta es $U=c_0(V-b)$ y el parámetro del resultado es $V-b$. Los puntos del grupo tienen $W U\ne0$.

En cada familia $c\mapsto x+c$ se extiende a una aplicación proyectiva de la recta de parámetros sobre $\ell_x$. Las rectas de exteriores distintos son distintas. En Singer y Bose una coincidencia daría dos trasladados idénticos de $D$ en el grupo, imposible por unicidad de diferencias. En Ruzsa se leen directamente el corte y la pendiente.

Una recta $l U+m V+k W=0$ da en los parámetros ordinarios la ecuación
$$
 l z z'+m(z+z')+k=0,\qquad
 z'=\frac{-m z-k}{l z+m}.
$$
Se obtiene una correspondencia proyectiva lineal entre los coeficientes de las rectas y las matrices de traza cero. Para nuestras rectas las matrices son invertibles por la [descripción de las involuciones](cadenas-campos.md). Hemos excluido los casos escalares. Proyectar desde un factor $a$ al producto con el otro factor sobre $\ell_x$ da la aplicación de grado dos $\phi_x$. Esto se ve también conjugando la involución sobre la clausura algebraica. La aplicación que olvida el orden tiene como fibra la pareja de factores, con multiplicidad si coinciden. En concreto, para el valor $z$ del resultado, los dos puntos de $\phi_x^{-1}(z)$ son los factores de la cuadrática que representa $x+z$. No hay indeterminación, pues el producto homogéneo de dos formas no nulas nunca es nulo.

Llamaremos **regular** a un parámetro de marca sobre la clausura algebraica si representa un punto del grupo tras la extensión de escalares. En Singer se exige que no se anule ninguna de las tres evaluaciones conjugadas de la forma. En Bose el parámetro debe ser finito y distinto de $-\vartheta,-\vartheta^q$. En Ruzsa se excluyen 0 e infinito. Si $z$ es regular, la pareja de factores de $x+z$ determina $x$ de forma única. En Singer se puede dividir coordenada a coordenada en las tres evaluaciones, en Bose en las dos y en Ruzsa se invierte la ley del grupo. Solo necesitamos la unicidad, incluso cuando los factores no están en $K$.

## 2. Haces con muchas altas

Por la identificación lineal anterior, una recta en el plano de matrices corresponde a un haz de rectas $\ell_x$ por un punto común $Q$ del plano de las cuadráticas. Si hay al menos $q^{1-\eta}$ altas distintas de $A$ en el haz, con $\eta=1/100$, ese punto está definido sobre $K$ y pertenece al grupo para $q$ grande.

- En Singer todo punto racional del plano pertenece al grupo.
- En Bose el cero de la carta afín no está en ninguna de las rectas. En un punto del infinito la dirección $\delta K$ está fijada. Todas las altas correspondientes están en una clase lateral del subgrupo $K^\times$.
- En Ruzsa, en el infinito queda fijada la pendiente $c_0$ y en $U=0$ queda fijada la primera coordenada $b$. En ambos casos las altas están en una clase lateral de un subgrupo de orden a lo sumo $q$.

En los casos de clase lateral, las diferencias positivas entre las altas tienen a lo sumo $q$ residuos posibles. Son distintas y menores que $v$ porque proceden de una regla entera en $[0,v)$. El cambio afín invertible no altera la cuenta. Esto solo admite $O(\sqrt q)$ marcas.

Los dos factores de $Q$ son regulares. Para Singer se comprueba por las evaluaciones conjugadas del producto. En Bose se usa además que los dos factores son finitos. En Ruzsa se usa que ambos son finitos no nulos. En estas condiciones se elige una de las siguientes coordenadas $u$ y un grupo abeliano $\Gamma$ de tamaño $q+O(1)$.

| Factores de $Q$ | Coordenada | Grupo |
|---|---|---|
| Dos racionales distintos $r,s$ | Transformación proyectiva que manda $r,s$ a $0,\infty$ | $K^\times$ |
| Dos conjugados $r,r^q$ | $(z-r)/(z-r^q)$ | Núcleo de la norma de $\mathbb F_{q^2}^\times$ a $K^\times$ |
| Uno doble $r$ | Transformación proyectiva que manda $r$ a $\infty$ | $(K,+)$ |

Las transformaciones de las filas racionales se eligen sobre $K$. La segunda coordenada toma todos los valores de norma uno por inyectividad y cardinalidad. Se omiten como máximo dos puntos de $\Omega$ para parametrizar el grupo. La involución de cada recta intercambia los dos factores o fija el doble. Por ello, en notación aditiva para $\Gamma$, las parejas se escriben
$$
 u(\tau_x(a))=k_x-u(a) . \tag{1}
$$
En las primeras dos filas se trata de la inversión seguida de una multiplicación. En la última la transformación es afín de pendiente $-1$ por la traza, también en característica dos. Los $k_x$ son distintos por la inyectividad de la correspondencia con las rectas.

## 3. Un carácter en el parámetro del resultado

Consideremos **cualquier** coordenada regular de la tabla y un carácter no trivial $\chi$ de su grupo. Ponemos $H(c)=\chi(u(c))$, con valor cero en los puntos omitidos. Sea $e_j(c)=\exp(2\pi i j c/v)$ para el representante entero ordinario de una marca. La media de $H$ sobre $D$ es $O(1/n)$ por ortogonalidad. Para todo $j\in\mathbb Z$ fijo usaremos
$$
 \frac1n\sum_{c\in D}H(c)e_j(c)=O_j(q^{-1/2}). \tag{2}
$$

Si $X_0$ es cualquier grupo de altas con $|X_0|\gg q$, la segunda estimación necesaria, uniforme para $|f|\le1$, es
$$
 \mathbb E_{x\in X_0}\frac1n\sum_{a\in D}
 f(a)\,H(\phi_x(a))e_j(\phi_x(a))=O_j(q^{-1/4}). \tag{3}
$$
Las constantes pueden depender de la cota inferior de $|X_0|/q$. No se pide que $X_0$ pertenezca al haz que define $u$. Esto permitirá estudiar las bajas en toda la recta a partir de altas situadas en cualquier zona del intervalo.

## 4. Localizar los caracteres

Damos detalles para usar el [teorema 2.1(i) de Wan](../literature.md#involuciones-y-haces) en (2) y (3). Los productos que aparecen son evaluaciones, en un parámetro de la recta, de caracteres multiplicativos de funciones racionales sobre extensiones de grado a lo sumo tres y de caracteres aditivos de funciones racionales sobre $K$. Los grados de las funciones son acotados. Podemos cambiar la coordenada del parámetro por una transformación proyectiva sobre $K$ para que el infinito evite los ceros y polos relevantes, pues en cada comparación hay un número acotado de ellos. El cambio permuta la recta y solo exige corregir $O(1)$ términos en la carta afín.

Al campo de parámetros $K$ le asociamos el anillo $K[T]$. A cada función de un parámetro $z$ asociamos un carácter de Dirichlet evaluado en $P=T-z$, salvo una constante de módulo uno. El módulo total es de grado acotado. Por el teorema chino del resto, basta un factor local no trivial para concluir que la suma en $z$ es $O_j(\sqrt q)$.

- Para un carácter multiplicativo aplicado a $R(z)$, factorizamos en la clausura algebraica. En polinomios mónicos $P$, el producto de $R$ sobre sus raíces se expresa por evaluaciones $P(\rho)$ en los ceros y polos $\rho$ de $R$, con sus multiplicidades con signo, salvo factores constantes para grado uno. Quitamos el factor principal de $R$ y agrupamos las raíces conjugadas sobre el cuerpo del carácter $\xi$. Para una órbita $O$ sobre ese cuerpo el factor es $\xi(\prod_{\rho\in O}P(\rho)^{\operatorname{ord}_\rho R})$, con orden negativo en los polos. Esto da una función multiplicativa en las unidades del anillo de residuos módulo el producto de los mínimos sobre $K$. Es el argumento de [las cadenas](cadenas-campos.md#1-criterio-común-de-caracteres-multiplicativos). No se requiere que el módulo sea mínimo.
- Para un carácter aditivo de $K$ aplicado a una función racional $R(z)$, quitamos la parte constante y sumamos $R$ sobre las raíces de $P$, con multiplicidades. Para un polo $\rho$ de orden $d$, los coeficientes que se necesitan son los de grado $0,\ldots,d-1$ de $P'/P$ en $\rho$. En efecto la expansión de $\sum_{\alpha:P(\alpha)=0}1/(T-\alpha)$ da esas sumas de potencias inversas, con los signos correspondientes. Dependen solo de la clase de $P$ módulo la potencia $d+1$ del mínimo de $\rho$. La derivada logarítmica es aditiva en productos. Sumando las contribuciones conjugadas se obtiene un elemento de $K$ y al aplicar el carácter aditivo se tiene un carácter multiplicativo de las unidades del anillo de residuos. Para un polo simple de residuo no nulo el carácter local es no trivial. Se puede fijar $P(\rho)=1$ y escoger libremente $P'(\rho)$ en $K(\rho)$ por separabilidad, y la traza sobre $K$ es sobreyectiva.

Si existen polos o ceros en los que se omite un valor del parámetro, se omiten todos los de esa lista, que son $O(1)$. Un factor local se refiere siempre a toda una órbita de Frobenius sobre $K$.

**Soportes en la recta de $c$.** Para el carácter $H$ de un haz con dos factores racionales, los lugares son los dos factores, con caracteres inversos. Para los dos conjugados se escribe $H(c)=\chi'(z-r)$, donde $\chi'(w)=\chi(w/w^q)$ es no trivial en $\mathbb F_{q^2}^\times$ y trivial sobre $K^\times$. La única órbita es entonces $\{r,r^q\}$. Si el parámetro cambia por una homografía, su denominador sobre $K$ no afecta a este carácter. Para el factor doble se tiene un carácter aditivo con un polo simple en dicho factor.

En cambio, $e_j$ solo usa parámetros **no regulares**. En Singer aplicamos un carácter del cuerpo cúbico trivial en $K^\times$ a una forma lineal homogénea en el parámetro y sus únicos lugares posibles son los ceros en las tres evaluaciones. En Bose el carácter del cuerpo cuadrático se aplica a $\vartheta+z$ y solo puede intervenir en los dos ceros conjugados y en el infinito. En Ruzsa se aplican un carácter aditivo y otro multiplicativo al parámetro $z$, con lugares en cero e infinito. El cambio afín de índices modifica la potencia y la fase constante, sin añadir lugares. De aquí se deduce (2), pues el carácter de $H$ queda separado de todos los lugares de $e_j$ y tiene un factor local no trivial.

## 5. Las dos raíces de una fibra

Consideremos $H\circ\phi_x$ sin el factor $e_j$. Las posibles contribuciones locales están en las fibras de los factores de $Q$. Descartamos las altas para las que $H(\phi_x(a))$ es constante de módulo uno salvo para un número acotado de parámetros, usando una cota fija que cubra las omisiones en cualquier cambio de carta de las secciones 4 y 6. Esto incluye el caso en que todos sus caracteres locales sean triviales. Hay solo $O(1)$ altas así para cada $H$, uniformemente en el carácter y en la coordenada.

En efecto, sea $r_x(c)$ el número de representaciones modulares ordenadas de $x+c$ por dos marcas. Salvo los exteriores ya excluidos, se tiene $r_x=2R_x$ con a lo sumo dos correcciones de una unidad por los puntos fijos. Por las [correlaciones de signos](interseccion-campos.md), los vectores $r_x-1$ tienen norma cuadrada $O(n)$ para la medida de conteo y productos escalares $O(\sqrt q)$ salvo $O(1)$ excepciones por fila. Se han usado aquí solo las cotas del signo, para las que el número de parámetros con el mismo discriminante o fase reducida es acotado, también en Ruzsa. Si hubiese $k$ altas de fase constante, el producto escalar de cada vector con $\overline H$ tendría módulo al menos $n-O(1)$, pues la suma de $H$ es $O(1)$. Girando las fases para sumar esos productos y usando Cauchy,
$$
 k^2(n-O(1))^2\le n\,O(kn+k^2\sqrt q),
$$
lo que da $k=O(1)$. Las omisiones al pasar entre parámetros y marcas afectan a $O(1)$ sumandos por alta.

Para cada $x$ restante hay al menos un factor $r$ de $Q$ cuya fibra **entera**, con una o dos raíces geométricas, pertenece al soporte de los caracteres locales no triviales de $H\circ\phi_x$.

- Si la fibra es doble, contiene un solo punto y basta que quede una contribución local allí. Se permite que una contribución de orden dos desaparezca, incluso en característica dos. Ya se ha descartado que desaparezcan todas.
- Con dos puntos simples, ambos contribuyen. Para factores racionales distintos el carácter multiplicativo no trivial se aplica en cada raíz simple. Si las raíces son conjugadas, se aplica a la norma sobreyectiva de la evaluación. Para los factores conjugados se usa lo mismo sobre $\mathbb F_{q^2}$. La raíz contiene a $r$ en su cuerpo de definición porque $\phi_x$ está definida sobre $K$. Dos raíces de la misma fibra conjugadas sobre $K$ son entonces conjugadas también sobre $\mathbb F_{q^2}$. Las evaluaciones sobre la fibra conjugada no añaden cancelación, pues se está aplicando $\chi'$ solo al numerador de $\phi_x-r$, con denominador sobre $K$. Para el carácter aditivo, los dos polos simples tienen residuos no nulos, como en la sección 4.

No hay cancelación entre las fibras de dos factores racionales distintos, pues sus órbitas son disjuntas. Tampoco con el factor $e_j\circ\phi_x$, que solo usa las fibras de los puntos no regulares y por tanto no toca los lugares anteriores.

## 6. Comparación de dos altas

Fijemos $x'$ y el producto $(H e_j)\circ\phi_{x'}$. Sus lugares posibles forman un conjunto de tamaño acotado, incluidas las conjugadas. Para que el cociente
$$
 ((H e_j)\circ\phi_x)\,\overline{((H e_j)\circ\phi_{x'})}
$$
tenga todos sus caracteres locales triviales, una de las fibras enteras anteriores de $\phi_x$ debe estar en ese conjunto. Solo hay $O(1)$ elecciones para sus dos puntos con repetición y para el factor $r$ del que son fibra. Cada elección determina $x$ por la regularidad de $r$, como se vio en la sección 1. De aquí resulta que, para cada $x'$, salvo $O(1)$ altas $x$, la suma de ese producto en el parámetro de $a$ es $O_j(\sqrt q)$ por la sección 4.

El cuadrado de la norma en media cuadrática normalizada sobre $a$ del promedio de $(H e_j)\circ\phi_x$ sobre $X_0$ es así $O_j(q^{-1/2})$. Cauchy contra $f$ demuestra (3). Este paso es la razón para localizar los **dos** puntos de una fibra. Una sola raíz compartida por dos representaciones no determinaría el exterior.
