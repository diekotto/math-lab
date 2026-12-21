# Por qué se distribuyen las cadenas de longitud fija

Probamos la alternativa de la [sección 2 de la prueba de las cadenas](cadenas.md#2-distribución-de-los-caminos). Partimos de las parametrizaciones de [Davis](../literature.md#inserciones-y-cortes) para una pareja. El paso adicional consiste en encontrar, a cada profundidad, un cero o un polo que no intervenga en los términos anteriores. El grado puede crecer con la longitud $j$, que se fija **antes** de hacer crecer el cuerpo.

| Familia | Grupo cíclico de orden $v$ | Marcas antes del cambio afín |
|---|---|---|
| Singer | $\mathbb F_{q^3}^\times/\mathbb F_q^\times$, $v=q^2+q+1$ | Rectas del plano de traza cero |
| Bose–Chowla | $\mathbb F_{q^2}^\times$, $v=q^2-1$ | $\vartheta+\mathbb F_q$, $\vartheta\notin\mathbb F_q$ |
| Ruzsa | $\mathbb F_p\times\mathbb F_p^\times$, $v=p(p-1)$, $p$ primo | $(u,u)$ para $u\ne0$, con suma en la primera coordenada y producto en la segunda |

Todos son de Sidon en el grupo. Para Singer el argumento de [la construcción](rigidez.md#2-cómo-imponer-los-dos-huecos) se aplica en toda característica. La forma traza de $E/K$ es no degenerada por separabilidad, incluso en característica tres. Por tanto la traza es un funcional no nulo y, para $\xi\notin K$, los funcionales $\operatorname{Tr}$ y $\operatorname{Tr}(\xi\,\cdot)$ son independientes. Sus núcleos se cortan en una recta, de donde la unicidad de la diferencia. Para Bose–Chowla una igualdad de productos de dos marcas identifica la suma y el producto de los parámetros gracias a la independencia de $1,\vartheta$. Para Ruzsa se leen directamente la suma y el producto. Esos dos datos identifican la pareja sin ordenar.

Al deshacer el cambio de índice $i\mapsto\lambda i+\beta$, con $\lambda$ unidad, la igualdad de una colisión modular sigue siendo de la misma forma. Llamaremos exterior a la imagen de $x$ en el modelo de la tabla. En una frecuencia entera $h$, el cambio afín solo introduce un factor constante de módulo uno y cambia un carácter generador por otro elevado a $h$.

## 1. Criterio común de caracteres multiplicativos

Sea $K=\mathbb F_q$, $E=\mathbb F_{q^d}$ para $d=2,3$, y $\chi$ un carácter de $E^\times$ de orden $v$ en la fila pertinente. En Singer es trivial en $K^\times$. En Bose–Chowla su restricción a $K^\times$ tiene orden $q-1$. Para aplicar el criterio de Fourier a (3) necesitamos, para toda lista de frecuencias enteras fija y no toda nula,
$$
 \sum_{z\in K}\prod_i \chi^{h_i}(F_i(z))=O_{j,h}(\sqrt q), \tag{7}
$$
omitiendo ceros, polos y a lo sumo $O_j(1)$ parámetros. Las funciones $F_i\in E(Z)$ tienen grados acotados en función de $j$. Para Singer basta elegir representantes de las clases.

Detallamos la reducción al [teorema 2.1(i) de Wan](../literature.md#cadenas-de-colisiones). Si un factor mónico irreducible sobre $E$ tiene una raíz $\rho$ de grado $d b$ sobre $K$ y grado $b$ sobre $E$, su valor en $z$ es la norma de $z-\rho$ a $E$. Salvo un signo constante, se evalúa el polinomio mónico lineal $Z-z$ en $\rho$. La norma es sobreyectiva, así que este factor, con multiplicidad con signo $a$ y frecuencia $h$, aporta un carácter de orden $v/\gcd(v,ah)$ módulo el polinomio mínimo de $\rho$ sobre $K$. Para factores definidos sobre $K$ que se evalúen como un todo en $K$ se usa en cambio la norma a $K$ y el carácter restringido. En ambos casos se combinan los caracteres locales de un mismo polinomio mínimo. Si al menos uno queda no trivial, el carácter producto lo es por el teorema chino del resto. El grado del módulo está acotado y la suma de grado uno da (7). Factores constantes solo aportan fases.

Las aplicaciones de abajo indican por qué los factores tienen uno de esos dos tipos y por qué alguna contribución local queda aislada. Para la distribución marginal de la primera marca basta el único factor lineal sobre $E$ cuya raíz tiene grado $d$ sobre $K$.

## 2. Singer

Usamos la [involución proyectiva de las colisiones](cortes.md#1-dónde-se-sitúan-las-representaciones). Sea $W$ el plano de traza cero. Escribamos $X(z)=u+zw$, con $u,w$ una base de $W$, y $Y(z)=M X(z)$ para la transformación lineal invertible que da la pareja. Sea $\delta\notin W$ un representante exterior. Entonces
$$
 Z(z)=X(z)Y(z)/\delta\in W[z].
$$
Aquí la notación significa que sus coeficientes están en $W$. En efecto la forma bilineal de la traza aplicada a $X,MX$ se anula como polinomio, por la construcción del vector de su núcleo. En coordenadas homogéneas el producto da dos formas cuadráticas sobre $K$ que definen el parámetro $\phi$ del resultado.

Si $M$ es escalar estamos en el caso diagonal. En otro caso las raíces $\alpha=-u/w$ y $\gamma=-Mu/Mw$ de $X,Y$ son de grado tres y sus órbitas de Frobenius son disjuntas, como se demuestra en [los cortes](cortes.md#1-dónde-se-sitúan-las-representaciones). No hay punto base de las dos formas cuadráticas, ni sobre la clausura algebraica. En efecto sus evaluaciones en las tres inmersiones son proporcionales a los productos con raíces respectivas $\{\alpha^{q^i},\gamma^{q^i}\}$ para $0\le i<3$. No se anulan todos a la vez, tampoco en el infinito. Por tanto $\phi$ es una aplicación de grado dos de la recta proyectiva. Los ceros en la primera inmersión dan
$$
 \phi(\alpha)=\phi(\gamma)=\alpha. \tag{8}
$$

Para calcular las coordenadas del vector (3) usamos $X(z)$ y los valores de la forma homogénea $Y$ en las parejas de polinomios homogéneos que representan $\phi^i(z)$ para $0\le i<j$. Se toman las composiciones sin dividir, ya que el factor de escala sobre $K$ no afecta a $\chi$. Las raíces del término de índice $i$ son exactamente la fibra $\phi^{-i}(\gamma)$. No contienen el infinito, que es racional sobre $K$. Por (8) sus conjugadas están separadas tanto de las de $\alpha$ como de las de cualquier otra profundidad. En una misma fibra, dos raíces conjugadas por una potencia de Frobenius sobre $K$ lo son ya sobre $E$, pues dicha potencia debe fijar $\gamma$. Cada raíz contiene a $\gamma$ en su cuerpo de definición sobre $K$ y su grado es por ello múltiplo de tres. Incluso con ramificación, la multiplicidad es a lo sumo $2^i$. Para toda frecuencia no nula se obtiene entonces un carácter local no trivial cuando $q$ es grande. Esto prueba (7).

## 3. Bose–Chowla

Escribimos $X(z)=\vartheta+z$ y tomamos la forma $K$-lineal $l$ con $l(1)=0$, $l(\vartheta)=1$. Sea $\delta$ el elemento exterior. La pareja $Y=\vartheta+s$ debe satisfacer
$$
 l(X\vartheta/\delta)+s\,l(X/\delta)=1.
$$
El denominador $l(X/\delta)$ no es idénticamente nulo. Si se anula para un parámetro de $K$, se tiene $X/\delta\in K^\times$ y la ecuación exigiría $X=\delta$, imposible. La fórmula da una transformación fraccionaria $\tau(z)=s$ definida sobre $K$, no constante por la misma unicidad al intercambiar los sumandos. Su cuadrado es la identidad. En efecto, para $\delta=d+e\vartheta$ con $e\ne1$, $T=\operatorname{Tr}(\vartheta)$ y $N=\operatorname{Norm}(\vartheta)$, se obtiene
$$
 \tau(z)=\frac{dz-d^2+(1-e)(dT+eN)}{ez-d},\qquad
 \phi(z)=z+(1-e)\frac{z^2+Tz+N}{ez-d}.
$$
Basta igualar las dos coordenadas de $(\vartheta+z)(\vartheta+s)=\delta(\vartheta+\phi(z))$. La matriz de $\tau$ tiene traza cero y determinante $(e-1)\operatorname{Norm}(\delta)\ne0$.

Si $\tau$ es la identidad estamos en la diagonal. En otro caso, con $Y(z)=\vartheta+\tau(z)$, el parámetro del resultado es
$$
 \phi(z)=X(z)Y(z)/\delta-\vartheta\in K(z).
$$
La ecuación de $l$ da la pertenencia a $K(z)$ por coeficientes. Si $\lambda=\tau^{-1}(\infty)$ es finito, los polos de $\phi$ son $\lambda$ y el infinito. No hay cancelación porque $X(\lambda)\ne0$ e $Y(\infty)\ne0$. Si $\lambda=\infty$ obtenemos un polinomio cuadrático. En ambos casos $\phi$ tiene grado dos y fija el infinito. Al poner $\alpha=-\vartheta$ y $\gamma=\tau^{-1}(\alpha)$, de grado dos sobre $K$, se cumple de nuevo (8). En particular $\gamma\ne\alpha^q$, pues $\phi$ fija también $\alpha^q$.

Las funciones de (7) son ahora $X$ y $Y\circ\phi^i$ para $0\le i<j$. Sus ceros corresponden a $\alpha$ o a una fibra sobre $\gamma$. Cada uno tiene grado múltiplo de dos y dentro de una fibra los conjugados sobre $K$ ya lo son sobre $E$. Los denominadores pueden tomarse en $K[z]$.

- Si $\lambda=\infty$, la transformación afín $\tau$ no puede fijar a $\alpha$ sin ser la identidad. Así las dos órbitas son disjuntas y funciona el argumento de Singer con las fibras de ceros.
- Si $\lambda$ es finito, los polos de $Y\circ\phi^i$ son las fibras sobre $\lambda$ a profundidad $i$. Son disjuntas incluso tras conjugación porque $\phi(\lambda)=\infty$ y $\phi(\infty)=\infty$. No contienen ceros de ninguna de las funciones, por (8). Un polo de un término de frecuencia no nula da por la norma a $K$ un carácter local no trivial de orden $(q-1)/\gcd(q-1,ah)$ para $q$ grande. Si solo la primera frecuencia es no nula basta la raíz de $X$.

Esto prueba (7) también cuando $\gamma=\alpha$. Las preimágenes de los parámetros omitidos suman $O_j(1)$ por el grado de $\phi$.

## 4. Ruzsa

Sea $(b,c)$ el punto exterior, con $c\ne0$ y $b\ne c$. El parámetro de la primera marca es $z$. Resolver simultáneamente la suma y el producto da
$$
 \tau(z)=\frac{c(z-b)}{z-c},\qquad \phi(z)=\frac{z(z-b)}{z-c}.
$$
Aquí $\tau$ es una involución no trivial y $\phi$ tiene grado dos. Hay que excluir ceros y polos, junto con las preimágenes necesarias para los $j$ pasos. Son $O_j(1)$ parámetros.

Un carácter generador del grupo se descompone en un carácter aditivo no trivial $\psi$ y uno multiplicativo generador $\chi$. Las funciones $F_i$ son $z$ y $\tau\circ\phi^i$ para $0\le i<j$, con las frecuencias respectivas. En la suma
$$
 \sum_z\psi\left(\sum_i h_i F_i(z)\right)
           \chi\left(\prod_i F_i(z)^{h_i}\right)
$$
los polos de la primera función están en el infinito y los de las siguientes en las fibras $\phi^{-i}(c)$. Son conjuntos disjuntos, ya que $\phi(c)=\phi(\infty)=\infty$. La fase aditiva tiene al menos un polo porque alguna frecuencia es no nula módulo $p$ para $p$ grande. Todos los órdenes de polo son acotados en función de $j$, luego menores que $p$.

Aplicamos el [teorema 1.1 de Cochrane y Pinner](../literature.md#cadenas-de-colisiones) con extensión de grado uno. La condición (1.12) se cumple por los órdenes de los polos, incluido el posible polo en el infinito. Si la parte multiplicativa es constante, se elimina. Si es una constante por una potencia de orden divisor de $p-1$, se pasa la potencia al carácter y se repite hasta que se cumpla (1.11) o el carácter sea trivial. El proceso termina por descenso del grado y, fuera de ceros y polos ya omitidos, solo extrae factores constantes de módulo uno. Sirve también la cota puramente aditiva. Resulta $O_{j,h}(\sqrt p)$.

## 5. Conclusión

En los tres casos no diagonales las frecuencias fijas no nulas dan sumas $o(n)$ con cotas uniformes en el representante exterior y el cambio afín. Cada involución fraccionaria no trivial tiene como máximo dos puntos fijos. Por el criterio de Weyl obtenemos (3), incluso si las elecciones cambian con el tamaño. En la diagonal basta la distribución marginal de la primera coordenada. Esto demuestra la alternativa utilizada en la [prueba del coste de inserción](cadenas.md).
