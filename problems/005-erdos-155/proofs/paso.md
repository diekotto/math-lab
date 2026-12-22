# Existencia de un paso primitivo

Usamos la [curva de Carlitz](carlitz.md) $X$ sobre $\mathbb F_2$ y sus funciones. Fijamos el primo impar $b$ y el polinomio $P$ como en [la construcción de grado creciente](grado.md#1-parámetros-en-característica-dos). Recordamos $\ell=2^b-1$, $d=2\ell$, $Q=2^k$, $q=Q^\ell$, $v=Q^d-1$. El automorfismo $\tau$ tiene orden $d$. Escribimos
$$
 \beta_i=\beta\circ \tau^i,\quad
 \beta=\frac{\theta+\lambda}{\theta}=\frac{y+r}{y},\quad
 U=y^2+y=\frac1{T+1},\quad r=U\lambda.
$$
Los índices de las funciones se leen módulo $d$.

**Lema.** Existe una progresión infinita de $k\equiv b+1\bmod 2b$ en la que para todo $k$ suficientemente grande hay un punto $x$ con
$$
 F_Q x=\tau x,\qquad
 \operatorname{ord}(\beta(x))=v,
$$
donde $F_Q$ es la potencia $Q$ en las coordenadas. Se puede evitar simultáneamente todo cero o polo de $y,y+1,\lambda,U,\beta_i$ y los ceros de
$$
 W_{\alpha,j}=y^{\alpha-j}(y+r)^j+(y+1)^{\alpha-j}(y+r+1)^j+1
 \quad(\alpha=1,2,\quad 1\le |j|\le Q^{1/3},\quad j\ne\alpha).
 \tag{1}
$$
En tales puntos $y^Q=y+1$. La identidad $\lambda^Q=C_{T^{-1}\bmod P}(\lambda)$ implica $r^{Q^\ell}=r$ y $f(r^Q)=r$, con $f$ como en [el producto de las potencias pares](carlitz.md#4-producto-de-los-términos-pares). Así quedan verificadas las condiciones del lema usado en la construcción.

## 1. Un producto sin potencias propias

Pongamos
$$
 B=\prod_{i=0}^{d-1}\beta_i^{Q^{d-1-i}}.
$$
Probaremos que para cada primo $p\mid v$ alguna valoración geométrica de $B$ no es divisible por $p$. El lugar puede depender del primo. La elección de la progresión solo depende de la curva y de $b$.

Sea $D$ el polinomio de valoraciones de [la ecuación (4)](carlitz.md#3-una-transformada-que-no-se-anula). Por esa coprimalidad hay un entero no nulo $C$ en el ideal de $\mathbb Z[X_0]$ generado por $D(X_0)$ y $(X_0^d-1)/(X_0^2-1)$. Para cada primo impar $p\mid C$, escribimos el orden de 2 módulo $p$ como $b^a u_p$ con $b\nmid u_p$. Exigimos que $k$ sea múltiplo de todos los $u_p$, además de $k\equiv b+1\bmod 2b$. Las condiciones son compatibles por el teorema chino del resto, pues $b$ es primo y $b+1$ es par.

Si $p\mid C$ y $p\mid v$, el orden de $Q$ módulo $p$ divide tanto una potencia de $b$ como $d=2(2^b-1)$. Dado que $2^b\equiv2\bmod b$, son coprimos. Por tanto $Q\equiv1\bmod p$. En particular, si $p\mid v$ y $Q^2\not\equiv1\bmod p$, entonces $p\nmid C$. En el lugar usado para definir $D$,
$$
 \nu(B)\equiv Q^{d-1}D(Q^{-1})\not\equiv0\pmod p ,
$$
porque $Q^{-1}$ es raíz del otro polinomio en la identidad que da $C$.

Para $p\mid v$ y $Q^2\equiv1\bmod p$ elegimos en cambio un lugar del infinito donde $y=0$. Usando [los dos productos (5)](carlitz.md#4-producto-de-los-términos-pares) resulta
$$
 \nu(B)\equiv -Q+2^b\pmod p.
$$
Si esto fuera cero, $p$ dividiría $2^{2b}-1$ y $2^b Q-1$. Pero $2^b Q\equiv2\bmod(2^{2b}-1)$ por la elección de $k$. Esto concluye la prueba para todos los primos.

## 2. Contar potencias en los puntos de Frobenius prescrito

Quitamos de $X$ un conjunto fijo de puntos geométricos, estable por $\tau$ y $F_2$, que incluye los lugares del infinito y los ceros y polos de las funciones indicadas en el lema salvo las de (1). Trabajamos en el abierto afín restante $X^\circ$. El número de lugares retirados depende solo de $b,P$. Para cada $a\mid v$ contamos los $x\in X^\circ$ con $F_Qx=\tau x$ y $\beta(x)$ una potencia $a$-ésima en $\mathbb F_{Q^d}^\times$. La pertenencia de las coordenadas a este cuerpo se deduce aplicando $d$ veces la condición de Frobenius.

Consideremos la cubierta de $X^\circ$ dada por
$$
 Z^a=B(x).
$$
Es lisa y geométricamente irreducible. En efecto $a$ es impar y el cuerpo de funciones con constantes algebraicamente cerradas contiene las raíces de la unidad de orden $a$. La extensión obtenida con una raíz es de Galois con grupo incluido en ellas. Si tuviera grado $e<a$, la potencia $Z^e$ pertenecería al cuerpo base y $B$ sería una potencia $p$-ésima para algún primo $p\mid(a/e)$, imposible por la sección 1. Solo hay ramificación sobre los lugares retirados y es moderada porque $a$ es impar. Por [Riemann–Hurwitz](../literature.md#torsión-de-carlitz-y-recuento-en-curvas) el género de su modelo liso proyectivo es $O_b(a)$, uniformemente en $k$. Cada lugar retirado tiene como máximo $a$ preimágenes. Aquí y en lo que sigue la constante puede depender de $P$.

**La acción que se debe contar.** En los puntos geométricos de la cubierta consideramos
$$
 \Phi(x,Z)=(\tau^{-1}F_Q x,\ \beta_{d-1}(x)^{v/a}Z).
$$
Esta aplicación es un Frobenius de una forma de la cubierta sobre $\mathbb F_Q$. Lo comprobamos para precisar el recuento en cada fibra. Tenemos
$$
 B(\tau^{-1}F_Q x)=B(x)\beta_{d-1}(x)^v .
$$
Por tanto $\Phi$ respeta la ecuación. Además $\Phi=A F_Q$ para el morfismo sobre $\mathbb F_2$
$$
 A(x,Z)=\left(\tau^{-1}x,\ Z^{Q^{d-1}}
    \prod_{i=0}^{d-2}\beta_i(x)^{-(v/a)Q^{d-2-i}}\right).
$$
En efecto $Z^{Q^d}=Z B(x)^{v/a}$. Las igualdades en puntos geométricos bastan en estas curvas reducidas. Al iterar $d$ veces $\Phi$, la segunda coordenada se multiplica por $B(x)^{v/a}$ y la primera pasa a $F_Q^d x$. Así $\Phi^d=F_Q^d$ y $A^d=1$, ya que $A$ conmuta con $F_Q$ y este es biyectivo sobre los puntos geométricos.

Para ver directamente el descenso, incrustamos la curva afín mediante unas coordenadas sobre $\mathbb F_2$ junto con sus $d-1$ traslaciones sucesivas por $A$. Entonces $A$ actúa por un desplazamiento cíclico en cada bloque de $d$ coordenadas. Un cambio lineal sobre $\mathbb F_{Q^d}$ transforma ese desplazamiento compuesto con $F_Q$ en $F_Q$ solo. Basta tomar como columnas vectores de conjugadas de una base de $\mathbb F_{Q^d}$ sobre $\mathbb F_Q$, en el sentido que los haga fijos por la acción compuesta. Son independientes por separabilidad. La imagen de la curva es ahora estable por $F_Q$ y se define sobre $\mathbb F_Q$. Por ejemplo, en cada grado el espacio de ecuaciones que se anulan en ella tiene una base escalonada reducida única y por tanto fija por $F_Q$. El cambio conserva el género geométrico y los puntos que faltan en la compactificación.

Un punto base con $F_Q x=\tau x$ cumple $\beta_{d-1}(x)=\beta(x)^{Q^{d-1}}$. Tiene $a$ puntos fijos en la fibra si $\beta(x)^{v/a}=1$ y ninguno en otro caso. Esta condición equivale a ser potencia $a$-ésima en el grupo de orden $v$. Por la [cota de Weil](../literature.md#torsión-de-carlitz-y-recuento-en-curvas), el número de puntos fijos de $\Phi$ es $Q+O_b(a\sqrt Q)$. Al dividir por $a$ se obtiene
$$
 \#\{x\in X^\circ:F_Qx=\tau x,\ \beta(x)\in(\mathbb F_{Q^d}^\times)^a\}
 =Q/a+O_b(\sqrt Q). \tag{2}
$$

## 3. Generadores y ventanas limpias

Por inclusión y exclusión sobre los divisores primos de $v$, (2) da
$$
 Q\,\frac{\varphi(v)}{v}+O_b(2^{\omega(v)}\sqrt Q)
$$
puntos con paso primitivo. Para $b$ fijo, $2^{\omega(v)}=Q^{o(1)}$ por $\omega(v)!\le v<Q^d$ y $\varphi(v)/v\ge2^{-\omega(v)}$. En particular hay $Q^{1-o(1)}$ puntos.

Cada función de (1) tiene divisor de polos de grado $O_b(1+|j|)$. Es importante comprobar que no es idénticamente nula. Elegimos un lugar del infinito donde $y=0$ y $\nu(\lambda)=-1$. Podemos hacerlo porque los automorfismos que fijan $\theta$ recorren todos los puntos no nulos de la torsión de $P$. Entre ellos hay alguno de valoración $-1$ por [la fórmula (2)](carlitz.md#2-un-lugar-del-infinito) aplicada a $C_{(T+1)^2 T^{b-1}}(\zeta)$, de anulador $P$. El elemento $r=U\lambda$ tiene entonces valoración cero y residuo 1 al ser racional el lugar. Así $y+r$ tiene residuo 1 y $y+r+1$ tiene valoración positiva.

Si $j>\alpha$ el primer sumando de (1) tiene polo allí y el segundo no. Si $j<0$ ocurre lo contrario. En el caso restante $\alpha=2$, $j=1$, la función es exactamente $r\ne0$. Por tanto excluir todos los ceros cuesta $O_b(Q^{2/3})$ puntos. Quedan puntos con todas las propiedades enunciadas.
