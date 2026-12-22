# Una curva y las valoraciones de un cociente de puntos de torsión

Datos de [la construcción de grado creciente](grado.md). Sean $P\in\mathbb F_2[T]$ irreducible de grado $b\ge3$, $P'(1)=1$, con $T$ y $T+1$ primitivos módulo $P$. Sean
$$
 \ell=2^b-1,\qquad d=2\ell,\qquad M=P(T)(T+1)^2,\qquad n=\deg M=b+2 .
$$
Escribimos $C_T(X)=X^2+TX$ y para $a\in\mathbb F_2[T]$ definimos $C_a$ por sustitución de $C_T$ en $a$, con suma y composición de aplicaciones aditivas. Es el [módulo de Carlitz](../literature.md#torsión-de-carlitz-y-recuento-en-curvas). Damos los argumentos necesarios para este módulo concreto.

## 1. La curva

Sobre $K=\mathbb F_2(T)$ elegimos $\lambda,\theta$ tales que
$$
 C_P(\lambda)=0,\quad\lambda\ne0,\qquad
 C_{T+1}(\theta)=\theta^2+(T+1)\theta=T+1 .
$$
Así $\theta$ es un generador de la torsión de $(T+1)^2$ porque $C_{T+1}(T+1)=0$. El anulador de $\lambda$ es $(P)$. La curva $X$ será el modelo proyectivo liso del cuerpo $K(\lambda,\theta)$.

Para cualquier primo mónico $\pi$ de grado $e$ se tiene
$$
 C_\pi(Z)\equiv Z^{2^e}\pmod\pi . \tag{1}
$$
La aplicación reducida conmuta con $C_T$ y su término lineal es cero. Si la primera potencia que aparece es $Z^{2^j}$, al comparar ese coeficiente en las dos composiciones se obtiene $T^{2^j}=T$ módulo $\pi$. Luego $e\mid j$ y $1\le j\le e$. El coeficiente principal es uno.

Por (1), $C_P(Z)/Z$ es Eisenstein en $P$ y de grado $\ell$. Todas las raíces no nulas son $C_a(\lambda)$ para $a\not\equiv0\bmod P$, por el anulador y el grado. El segundo polinomio, $Z^2+(T+1)Z+T+1$, es Eisenstein en $T+1$ y sus raíces son $\theta$ y $\theta+T+1=C_T(\theta)$. Las extensiones son de Galois de grados coprimos. Por tanto
$$
 G=\operatorname{Gal}(K(\lambda,\theta)/K)
     \simeq(\mathbb F_2[T]/M)^\times
     \simeq C_\ell\times C_2 .
$$
En esta identificación la clase de $a$ actúa por $C_a$ en ambos puntos de torsión y en su suma. La clase de $T$ genera $G$. Sea $\tau$ el automorfismo de la curva dado en coordenadas por aplicar $C_{T^{-1}\bmod M}$ a ambos puntos, dejando $T$ fijo. Tiene orden $d$.

En cualquier primo finito $\pi$ que no divide a $M$, el polinomio $C_M$ tiene derivada constante $M$, unidad local. Su cuerpo de descomposición es no ramificado allí y por (1) el Frobenius aritmético corresponde a $\pi\bmod M$. Lo mismo se aplica por separado a los dos factores. Encima de $P$ hay un solo lugar. La parte de grado $\ell$ tiene ramificación total y la de grado dos es inerte, pues $P\equiv T\bmod (T+1)^2$ por $P(1)=P'(1)=1$. Encima de $T+1$ también hay un solo lugar. La parte de grado dos tiene ramificación total y la de grado $\ell$ es inerte porque $T+1$ es primitivo módulo $P$.

## 2. Un lugar del infinito

Normalizamos la valoración en $\mathbb F_2((1/T))$ por $\nu(T)=-1$. El coeficiente de $Z^{2^i}$ en $C_M(Z)$ tiene grado $(n-i)2^i$ para $0\le i\le n$. Se obtiene para $C_{T^n}$ por inducción con $C_T$ y las potencias inferiores no alteran el término principal. Por tanto
$$
 T^{-2} C_M(T^{2-n}Z)\equiv Z+Z^2\pmod{1/T}.
$$
Los términos de índices $i\ge2$ tienen valoración al menos $2+(i-2)2^i$. Por Hensel en la raíz simple 1 existe una raíz $\zeta$ de $C_M$ de valoración $n-2$. Para todo $a\ne0$ de grado menor que $n$,
$$
 \nu(C_a(\zeta))=n-2-\deg a. \tag{2}
$$
En efecto $C_T$ reduce en uno la valoración de un elemento con valoración no negativa, y los términos de grado inferior no cancelan la valoración mínima.

Las $2^n$ imágenes, incluyendo cero, son distintas por (2) y aditividad. Así todas las raíces están en el cuerpo local, el infinito se descompone en $d$ puntos racionales y el cuerpo de constantes es $\mathbb F_2$. En particular $X$ es geométricamente irreducible. Fijamos el lugar de (2). El punto $\alpha=\theta+\lambda$ tiene anulador $(M)$ por coprimalidad, así que $\alpha=C_{a_0}(\zeta)$ para una unidad $a_0$ módulo $M$. También podemos escoger el lugar para que $a_0=1$, al recorrer las conjugadas.

## 3. Una transformada que no se anula

Sea $\chi$ un carácter complejo no trivial de $G$, extendido por cero fuera de las unidades. Pongamos
$$
 L_\chi(t)=\sum_{a\text{ mónico}}\chi(a)t^{\deg a}.
$$
A partir del grado $n$ aparecen todas las clases por igual y el coeficiente se anula. Los polinomios no nulos de grado inferior a $n$ son mónicos en característica dos con cuerpo base $\mathbb F_2$. Por tanto $L_\chi(1)=0$.

**Este cero es simple para todos los caracteres no triviales.** En efecto, por producto de Euler
$$
 \prod_{\chi\in\widehat G}L_\chi(t)
 = Z_X(t)(1-t)^d (1-t^{f_1})(1-t^{f_2}), \tag{3}
$$
donde $f_1,f_2$ son los grados absolutos de los dos lugares sobre $P$ y $T+1$. Para un primo no ramificado de grado $e$ cuyo Frobenius tiene orden $j$, sus valores por los caracteres son las $j$ raíces de la unidad repetidas $d/j$ veces. El factor es $(1-t^{ej})^{-d/j}$, el de los $d/j$ lugares de grado $ej$. Los factores restantes de (3) quitan de la zeta los lugares del infinito y los dos primos excluidos.

Por el [teorema de Weil para curvas](../literature.md#torsión-de-carlitz-y-recuento-en-curvas), $Z_X$ tiene polo simple en 1. El carácter principal aporta $(1-t^b)(1-t)/(1-2t)$, de orden dos allí. A los $d-1$ caracteres restantes les queda orden total $d-1$. Como cada uno tiene un cero, todos son simples. De aquí y (2) se deduce
$$
 \sum_{a\in G}\chi(a)\nu(C_a(\alpha))\ne0,
$$
pues tras cambiar $a$ por $aa_0$ la suma es $-L_\chi'(1)$ por una constante de módulo uno.

Escribamos
$$
 \beta=\frac{\theta+\lambda}{\theta},\qquad \beta_i=\beta\circ\tau^i,\qquad
 D(X_0)=\sum_{i=0}^{d-1}\nu(\beta_i)X_0^i\in\mathbb Z[X_0].
$$
Las valoraciones del denominador tienen periodo dos. Para toda raíz compleja $\xi$ de $\xi^d=1$ con $\xi^2\ne1$, su contribución a $D(\xi)$ es nula. El numerador da la suma anterior con el carácter que envía $T^{-1}$ a $\xi$. Resulta
$$
 \gcd_{\mathbb Q[X_0]}\left(D(X_0),\,\frac{X_0^d-1}{X_0^2-1}\right)=1. \tag{4}
$$
Esta es la propiedad que se utilizará para [elegir un paso de orden completo](paso.md).

## 4. Producto de los términos pares

Escribimos $y=1/\theta+1$, de modo que $U=y^2+y=1/(T+1)$ y $\theta=y/U$. Al aplicar $\tau$ se cambia $y$ por $y+1$, y $\tau^2$ fija $y$. Con $r=U\lambda$ se tiene
$$
 f(X)=(X^2+(1+U)X)/U,\qquad f(UZ)=U C_T(Z),\qquad \beta=(y+r)/y.
$$
Al recorrer las potencias pares de $\tau$, $r$ recorre todas las raíces no nulas de $P(f)$, porque $T^{-2}$ tiene orden $\ell$ módulo $P$. Al igual que en [el cálculo de la norma](grado.md#2-qué-marcas-se-obtienen), $P(f)(y)=y+1$ y el coeficiente principal es $U^{-\ell}$. Resultan las dos identidades de funciones
$$
 \prod_{i\text{ par}}\beta_i=\frac{(y+1)^{\ell+1}}{y},\qquad
 \prod_{i\text{ impar}}\beta_i=\frac{y^{\ell+1}}{y+1}. \tag{5}
$$
En los lugares del infinito con $y=0$ su orden de anulación es uno para $y$, pues $1/(T+1)$ tiene allí orden uno. Existen tales lugares ya que en el infinito $y^2+y=0$ en el cuerpo residual y $\tau$ intercambia los dos valores.
