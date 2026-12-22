# Cuánto hay que desplazar la ventana

**Teorema.** Hay una sucesión de reglas de Sidon $A\subset[0,L]$ de $m\to\infty$ marcas, con extremos $0,1,L-2,L$, $L\sim m^2$, y enteros
$$
H\sim\frac{\sqrt m}{\log_2 m},\qquad T\sim\frac{\log_2 m}{2\log_2\log_2 m}
$$
con las propiedades siguientes para toda regla de Sidon entera $B$ de $m-1$ marcas y diámetro a lo sumo $L-3$.

1. Si $B\subset[-H,L+H]$, entonces $|A\setminus B|\ge(1/8-o(1))m$.
2. Si $|A\setminus B|\le T$, entonces $\min B<-H$, incluso sin límite por la derecha.
3. En los [cortes circulares](cortes.md) con $P>L$, para todo término suficientemente grande la única marca interior cuya eliminación podría servir es la penúltima. En ese caso, al volver a colocar el bloque grande en sus coordenadas iniciales, la última marca tendría que desplazarse a la izquierda de $-H$.

La ventana puede trasladarse en ambas direcciones. El segundo punto es asimétrico porque orientamos el hueco 1 a la izquierda. Ningún punto establece optimalidad exacta ni excluye todos los desplazamientos posibles.

**Mejora posterior.** Por el [teorema de intersección](interseccion.md#4-traslaciones-libres) y la [iteración](iteracion.md) en el punto 1 puede sustituirse $1/8$ por $(3-\sqrt5)/2$. Incluso con desplazamiento libre, toda propuesta que introduzca una marca ajena módulo $v$ exige esa pérdida asintótica.

## Elección de parámetros

Usamos la [construcción de Singer](rigidez.md#2-cómo-imponer-los-dos-huecos), en característica dos, con
$$
R=2^r,\quad T=2^{3r-1},\quad q=RT^{2T},\quad
v=q^2+q+1,\quad s=\frac{(R-1)v-1}{T-1},\quad L=v-s+2,
\quad H=\left\lfloor\frac{\sqrt q}{\log_2 q}\right\rfloor.
$$
Para $r\to\infty$, $q\equiv R\pmod{T-1}$ y $R^3=2T$, de modo que $(T-1)(-s)\equiv1\pmod v$. Además $s/v\sim R/T\to0$, $H=o(s)$ y $(\log v)/\sqrt q=o(s/v)$. Los argumentos de distribución y de tamaño de dos huecos usados en [los cortes](cortes.md#3-aplicación-a-los-extremos-1-y-2) se aplican directamente con estas relaciones, aunque ahora el exponente $2T$ crece.

Para una unidad $y$ en el conjunto de Singer $S$ de exponentes de traza cero, definimos
$$
D=\{x\bmod v:(1+(T-1)x)y\in S\},\qquad A=D\cap[0,L],
$$
usando representantes entre 0 y $v-1$ para $D$. El tamaño $m$ de $A$ es asintótico a $q$, uniformemente en $y$. Esto da las dos equivalencias del teorema porque $\log_2 q=r+2T\log_2 T$.

Definimos $x_j=(T^j-1)/(T-1)$ para $j\ge0$. Se cumple $x_0=0$, $x_1=1$ y $x_T\le H$ a partir de cierto $r$, pues
$$
\frac{x_T\log_2 q}{\sqrt q}\le\frac{\log_2 q}{(T-1)\sqrt R}\longrightarrow0.
$$
Siempre que $x_j\le H$, se tiene $x_j\in A$ porque $(1+(T-1)x_j)y=T^jy$ y $S$ es invariante bajo multiplicación por 2. Esto incluye $0\le j\le T$ y $x_{T+1}>T^T>H$ para $r$ grande.

## Excluir marcas exteriores accidentales

**Cuenta de raíces.** Si $d\ge1$ no es potencia de dos, hay a lo sumo $d$ clases $y\in S$ tales que $dy\in S$. Para $-dy\in S$ la cota es $2d$ para todo $d\ge1$.

En efecto, sea $z$ un representante de campo de la clase $y$, con traza cero en $\mathbb F_{q^3}/\mathbb F_q$. En el plano de traza cero las coordenadas $X=z$, $Y=z^q$ se entienden como formas lineales en una base del plano sobre $\mathbb F_q$. Son independientes después de extender escalares, porque para dos vectores básicos $u,w$ se tiene $u/w\notin\mathbb F_q$ y por ello $uw^q-wu^q\ne0$. La tercera forma es $X+Y$. La condición positiva equivale en los puntos racionales a
$$
X^d+Y^d+(X+Y)^d=0.
$$
Es un polinomio homogéneo no nulo salvo si $d$ es potencia de dos. Al desarrollar por las cifras binarias de $d$, cada subconjunto de los bits activos produce un monomio distinto. Si hay al menos dos bits, aparece un término mixto. La condición negativa, después de quitar denominadores, usa el polinomio
$$
(XY)^d+(X(X+Y))^d+(Y(X+Y))^d.
$$
Vale 1 en $(0,1)$, así que no es el polinomio cero. En los puntos de traza cero no nulos, ninguna de las tres coordenadas se anula. Un polinomio homogéneo no nulo de grado $e$ tiene a lo sumo $e$ raíces en la recta proyectiva. Esto demuestra ambas cotas.

**Aplicación simultánea.** En $D+v\mathbb Z$, para $1\le h\le H$ las posiciones $-h$ y $L+h$ se prueban con los exponentes respectivos
$$
1-(T-1)h,\qquad 2T+(T-1)h.
$$
Descartamos todas las clases de $S$ que dan un acierto negativo o un acierto positivo sin ser potencia de dos. La cuenta de raíces elimina a lo sumo $O(TH^2)$ clases. Por [la inclusión y exclusión para unidades](rigidez.md#2-cómo-imponer-los-dos-huecos) hay al menos
$$
\frac{q+1}{1+\log_2 v}-O(2^{\omega(v)}\sqrt q)
$$
unidades antes de descartar. En efecto, el $i$-ésimo primo divisor de $v$ es al menos $i+1$, así $\varphi(v)/v\ge1/(1+\omega(v))$ y $\omega(v)\le\log_2 v$. Como $2^{\omega(v)}=v^{o(1)}$ y $TH^2=O(qT/(\log_2 q)^2)=o(q/\log q)$, queda una unidad $y$ admisible.

Con esa elección no hay marcas periódicas en $[-H,-1]$. A la derecha, $2T+(T-1)h$ es potencia de dos si y solo si es $2T^j$ para algún $j\ge2$. En efecto, el orden de 2 módulo $T-1$ es $3r-1$ y el residuo es 2. Por tanto las únicas marcas en $[L+1,L+H]$ son las prescritas por
$$
h=2(x_j-1),\qquad j\ge2,\qquad h\le H.
$$

## Comparar altas y bajas

Si $B\subset[-H,L+H]$ y contiene una marca exterior a $D$ módulo $v$, se aplica la [pérdida de Davis](rigidez.md#1-representaciones-enteras). El argumento por franjas mantiene la cota $1/8-o(1)$ porque $H/v\to0$. Se restan las $q+1-m=o(m)$ bajas que ya hay en $A$.

Si en cambio se suponen a lo sumo $T$ bajas sin fijar ventana, se tiene $T=o(m)$. Por la [reducción a la extensión periódica](rigidez.md#3-conclusión-y-alcance) también aquí todo $B$ debe quedar en $D+v\mathbb Z$ a partir de cierto término. Si no fuera uniforme, se aplicaría la reducción a una subsucesión de contraejemplos.

Veamos que un $B$ periódico con $\min B\ge-H$ es imposible en ambos casos. No tiene marcas negativas. Sea $u=|B\setminus A|$, todas ellas a la derecha de $L$. Se cumple $|A\setminus B|=u+1$. Si $u=0$, una sola baja no ahorra tres unidades. Si $u\ge1$, con $h=\max B-L$ se necesita $\min B\ge h+3$.

- Si $h\le H$, la lista de marcas prescritas da $h\ge2(x_{u+1}-1)$. Luego $x_0,\ldots,x_{u+1}$ son marcas de $A$ anteriores a $\min B$, pues $x_{u+1}\le h/2+1\le H$ para $H$ grande.
- Si $h>H$, solo queda el segundo caso del teorema. Entonces $u+1\le T$ y $x_{u+1}\le H<\min B$.

En ambos casos faltarían al menos $u+2$ marcas. Esta contradicción prueba los dos primeros puntos. Para el tercero, el [teorema de los cortes de Singer](cortes.md) excluye los cortes con dos marcas por cada lado. Borrar la segunda y trasladar la primera perdería a lo sumo dos marcas sin salir por la izquierda. Borrar la penúltima y trasladar el prefijo equivale, tras restar $P$, a sustituir la última por $L-P$, de donde $P>L+H$ por el segundo punto.

## El corte que queda, medido dentro de la regla

Escribimos $d=L-a_{m-3}$ y llamamos $e$ a la menor distancia par mayor que 2 medida desde $L$ hacia dentro. Sea $l_1$ la primera distancia a la izquierda de 0 en $D+v\mathbb Z$. Entonces
$$
e=2l_1+2,\qquad
\text{el último corte es posible}\ \Longleftrightarrow\ e\le 2d-4.
$$

En efecto, $x\mapsto 2x-s\equiv L+2x-2\pmod v$ permuta $D$ por la invariancia de $S$ bajo duplicación. Por distribución, $l_1=O(v\log v/\sqrt q)=o(s)$. La imagen de $-l_1$ es $L-2l_1-2$ en $A$, y toda marca de $A$ a distancia par $j>2$ tiene preimagen periódica $-(j-2)/2$. Se sigue la igualdad y el [criterio de los dos cortes](cortes.md#3-aplicación-a-los-extremos-1-y-2) da la equivalencia. Si $d$ es par, $e=d$ y el corte funciona porque $d\ge4$. Para que quede bloqueado hace falta que $d$ sea impar y $e\ge2d-2$.

## Ejemplo de radio finito

En el [ejemplo independiente de 121 marcas](rigidez.md#4-ejemplo-finito-con-desplazamiento-libre) se puede agrandar el intervalo 457 unidades por ambos lados sin reducir la cota de doce bajas. En ese dominio se mantienen al menos 45 ternas para toda posición exterior módulo $v$ y ninguna ventana de diámetro $L-3$ contiene 120 marcas periódicas. Al llegar a 458 unidades ya hay un testigo con cinco bajas. El radio 458 es por tanto el primero que permite bajar de doce. Se comprueba con `python3 -B experiments/singer.py`. Para descartar toda selección periódica basta comparar la primera y la última de cada bloque de 120 posiciones consecutivas. El ejemplo no se obtiene con los parámetros asintóticos de esta página.
