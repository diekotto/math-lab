# Dos ternas cortas a distancia casi igual al periodo

**Teorema.** Hay una sucesión de potencias de dos $Q\to\infty$ y enteros impares $\ell\to\infty$, con $q=Q^\ell$ y $v=q^2-1$, y copias afines invertibles $D\subset[0,v)$ de Bose–Chowla con las siguientes propiedades. Escribimos $L=v-s+2$ y usamos la extensión periódica $\widetilde D=D+v\mathbb Z$.

1. Se cumple $s/v\sim1/(\ell+1)^2$. Aparecen en $D$, en ese orden,
   $$
   0,\quad 1,\quad Q^2,\quad L-Q-1,\quad L-2,\quad L.
   $$
2. Para $H=\lfloor Q^{1/3}\rfloor$,
   $$
   \widetilde D\cap[-H,H]=\{0,1\},\qquad
   \widetilde D\cap[L-2-H,L-2+H]=\{L-2,L\}.
   $$
3. Para $A=D\cap[0,L]$ y $m=|A|$ se cumple $m\sim q$ y $L\sim m^2$. De los [cortes circulares](arcos.md) al eliminar una marca interior, a lo sumo $Q^2+Q=m^{o(1)}$ parejas de índice y desplazamiento pueden dar una regla de $m-1$ marcas y diámetro $\le L-3$. Solo hace falta probar las dos marcas interiores más próximas a los extremos, y en cada caso el exceso del desplazamiento sobre $L$ debe tender a infinito.

Comparado con [la extensión cúbica](cubica.md), ahora la fracción de periodo que se pierde tiende a cero. Comparado con [la construcción de Singer](ventana.md), se acota a la vez el tamaño de las dos ternas y se prescribe una distancia impar a la derecha. Sigue sin demostrarse que $Q+1$ sea la primera distancia desde la derecha tras el 2, ni que ambos cortes de los extremos estén bloqueados.

## 1. Parámetros en característica dos

Sea $b$ un primo impar suficientemente grande y escribamos
$$
 A_0=2^b,\quad \ell=A_0-1,\quad J=A_0^2-1.
$$
Elegimos un polinomio irreducible mónico $P\in\mathbb F_2[T]$ de grado $b$ tal que $T$ y $T+1$ sean generadores del grupo multiplicativo módulo $P$, y $P'(1)=1$.

En efecto, cada primo $r\mid\ell$ tiene $\operatorname{ord}_r(2)=b$ y por ello $r\ge2b+1$. Hay a lo sumo $b\log 2/\log(2b+1)$ de ellos y $\sum_{r\mid\ell,\ r\text{ primo}}1/r=o(1)$. Así todos salvo $o(2^b)$ elementos $\rho\in\mathbb F_{2^b}$ tienen a la vez $\rho,\rho+1$ primitivos. Entre los $\rho\ne1$, exactamente $2^{b-1}$ cumplen $\operatorname{Tr}(1/(1+\rho))=1$, ya que la traza a $\mathbb F_2$ es no nula. Elegimos tal $\rho$ con las dos primitividades. Su polinomio mínimo tiene $P(1)=1$ y la condición de traza equivale a $P'(1)=1$ por derivada logarítmica.

El siguiente paso es el [lema de existencia de pasos primitivos](paso.md). Para este $b$ fijo hay una progresión infinita de $k\equiv b+1\bmod 2b$ tales que con
$$
 Q=2^k,\quad q=Q^\ell,\quad v=q^2-1,\quad w=Q^2-1,\quad h=v/w
$$
se puede elegir $y\in\mathbb F_{Q^2}$ con $y^Q=y+1$, $U=y^2+y$, y $r\ne0$ en $\mathbb F_q$ con las propiedades siguientes.
- La aplicación aditiva $f(X)=(X^2+(1+U)X)/U$ satisface $f(r^Q)=r$ y $P(f)(r)=0$. El polinomio en $f$ se evalúa por composición y suma, con término constante actuando por la identidad.
- Con $z=y+r$, el elemento $\beta=z/y$ tiene orden $v$ en $\mathbb F_{q^2}^\times$.
- Si $1\le |j|\le H$, $\alpha=1,2$ y $j\ne\alpha$, entonces
$$
 y^{\alpha-j}z^j+(y+1)^{\alpha-j}(z+1)^j\ne1. \tag{1}
$$

## 2. Qué marcas se obtienen

Tomamos $S=\{x\in\mathbb F_{q^2}:x^q+x=1\}$ y $D=\{0\le i<v:y\beta^i\in S\}$. Es una recta afín en los [modelos clásicos](cadenas-campos.md), pues $S=y+\mathbb F_q$ con $y\notin\mathbb F_q$. Tenemos $z\in S$ y $y^{Q^2}=y$, por lo que las marcas $0,1,Q^2$ están en $D$. Sea $y=\beta^{L-2}$ con $0\le L-2<v$. Este exponente es un múltiplo no nulo de $h$, así que $Q^2<L-Q-1<L-2<L<v$. Las clases de $L-2,L$ corresponden a $y^2,z^2$. Como $f(y^Q)=y$ y $f(r^Q)=r$, se tiene $f(z^Q)=z$. Por [la ecuación de traza](cubica.md#1-construcción), que solo requiere $\ell$ impar, esto equivale a $L-Q-1\in D$. La condición (1) comprueba exactamente las dos ventanas del punto 2 al medir desde 0 y desde $L-2$.

Para calcular $s$, las $\ell$ conjugadas de $r$ bajo la potencia $Q$ recorren las raíces no nulas de $P(f)$. En efecto $f$ actúa sobre ellas como la inversa de esa potencia en la órbita de $r$. El anulador de $r$ para la acción de $f$ es $(P)$ por irreducibilidad y $r\ne0$. El orden de $T$ módulo $P$ es $\ell$, así que la órbita tiene $\ell$ elementos. El polinomio $P(f)(X)$ tiene grado $2^b$ y coeficiente principal $U^{-\ell}$ por inducción. La potencia $Q^2$ recorre la misma órbita porque $\ell$ es impar.

Como $f(y)=y+1$ y $f(y+1)=y$, tenemos $P(f)(y)=P(1)y+P'(1)=y+1$. Por tanto la norma $N$ a $\mathbb F_{Q^2}$ da
$$
 N(z)=\prod_{i=0}^{\ell-1}(y+r^{Q^{2i}})
      =U^\ell\frac{P(f)(y)}{y},
 \qquad N(\beta)=(y+1)^\ell\frac{y+1}{y}=y^{A_0 Q-1}.
$$
En particular $y$ genera el grupo de orden $w$. Poniendo $B=A_0Q+1$, $\kappa=A_0Q-1$ se tiene
$$
 \kappa B=(J+1)w+J,\qquad
 \kappa\equiv 1\pmod J,\qquad
 \kappa\,s/h\equiv-1\pmod w .
$$
La segunda congruencia usa $k\equiv b+1\bmod 2b$ y la tercera que $\beta^h=N(\beta)$. Para $k$ suficientemente grande $0<B<w$, y se obtiene la fórmula exacta
$$
 \frac{s}{v}=\frac1J\left(1-\frac{B}{w}\right). \tag{2}
$$
En efecto $w-B$ es divisible por $J$ porque $\kappa\equiv1\bmod J$ y $\kappa B\equiv w\bmod J$. El cociente satisface la tercera congruencia y está entre 0 y $w$.

## 3. Pasar a las reglas enteras

Para cada $b$ elegimos $k$ tan grande en la progresión del lema que $B/w\le1/b$ y $v\log v/\sqrt q\le s/b$, posible por (2). Después hacemos crecer $b$ entre los primos. Entonces $s/v\sim1/(\ell+1)^2$ y $H\to\infty$. Las diferencias orientadas de $D$ son distintas módulo $v$ y faltan solo $q-2$ residuos no nulos, pues $v-1-q(q-1)=q-2$. El cuadrado de cada coeficiente de Fourier no trivial en valor absoluto es por tanto a lo sumo $2q$. Por [la suma geométrica](rigidez.md#1-representaciones-enteras), en cualquier intervalo de $[0,v)$ la cuenta de marcas es $q$ veces la longitud relativa con error $O(\sqrt q\log v)$. Así $m\sim q$ y $L\sim m^2$.

Cada tramo entre las vecinas de una marca interior tiene longitud $O(v\log v/\sqrt q)=o(s)$ por esa cuenta. Al cortar en una marca y trasladar el prefijo en $P_0=L+j$, $j\ge1$, para lograr diámetro $\le L-3$ es necesario $j\le$ la longitud de ese tramo menos tres. Se sigue $P_0<v$ y $P_0/v\to1$ uniformemente.

Para cortes con al menos dos marcas conservadas por lado se aplica la [prueba del bloqueo de bloques](cortes.md#2-un-bloque-impide-mover-el-otro). Precisamos la extensión a Bose–Chowla. Las representaciones modulares $a+b-c=x$ para $x$ exterior a $D$ tienen, fuera de $O(1)$ excepciones, las dos coordenadas $(a/v,b/v)$ equidistribuidas o diagonales, por [la alternativa de las cadenas con $j=1$](cadenas.md#2-distribución-de-los-caminos). Los intervalos fijos $[0.78,0.98]$ y $[0.02,0.22]$ dan al menos $q/25-o(q)$ ternas en el lado requerido. Se borran $o(q)$ marcas y cada una afecta como máximo a cuatro ternas ordenadas. Al trasladar las dos marcas del extremo opuesto, al menos una queda fuera de $D$ módulo $v$ porque $P_0$ no es múltiplo de $v$ y la diferencia entre esas marcas es única. La elección de intervalos convierte la congruencia en igualdad entera exactamente como en aquella prueba.

Para un corte junto al extremo izquierdo basta trasladar 0 a $L+j$. Para el derecho, tras deshacer el traslado del bloque grande, se mueve $L$ a $-j$. En ambos casos la misma cuenta de ternas impide que la nueva posición sea exterior a $\widetilde D$. En el primero se usa el intervalo de la derecha y en el segundo el de la izquierda, pues $j/v\to0$ y solo se han perdido $o(q)$ marcas. Si es periódica, el diámetro menor que $v$ asegura Sidon. La lista completa de posibilidades restantes es por tanto
$$
 \begin{array}{ll}
 L+j\in\widetilde D,& H-1\le j\le Q^2-3,\\
 -j\in\widetilde D,& H+1\le j\le Q-2 .
 \end{array}
$$
En la primera fila hay que imponer también $j\le a_2-3$ y en la segunda $j\le L-a_{m-3}-3$ para las terceras marcas efectivas de $A$. Los límites inferiores usan el punto 2 del teorema. La cantidad de pares por probar es como máximo $Q^2+Q=m^{o(1)}$. Cada una de las dos listas de excesos que dan un corte válido es una regla de Sidon por separado. Sus diámetros son a lo sumo $Q^2$ y $Q$, por lo que la cuenta de diferencias da a lo sumo $\sqrt2 Q+\sqrt{2Q}+2$ pares válidos entre los candidatos. Las congruencias que quedan no se han excluido.
