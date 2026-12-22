# El coste de insertar una marca exterior

**Teorema.** Sean $D\subset[0,v)$ los representantes de una copia afín invertible de un conjunto de Singer, Bose–Chowla o Ruzsa en su grupo cíclico usual, $n=|D|$, y $x\in\mathbb Z$ con $x\bmod v\notin D$. Sea $\theta=\operatorname{dist}(x/v,[0,1])$. Si $B\subset\mathbb Z$ es de Sidon y contiene $x$, entonces, uniformemente en todas las elecciones,
$$
 |D\setminus B|\ \ge\ n\left(\frac{(1-\theta)_+^2}{2e}-o(1)\right),\qquad n\to\infty. \tag{1}
$$
La constante $1/(2e)=0{,}183939\ldots$ mejora el $1/8$ de [Davis](../literature.md#inserciones-y-cortes). Davis ya esboza una pérdida de la forma $(1-\theta)^2/8$ para bloques trasladados; el factor $(1-\theta)_+^2$ no es propio. No afirmamos que sea óptima. El argumento refuerza la pérdida de la [construcción de reglas densas](rigidez.md) dentro del intervalo original y en la [ventana ampliada](ventana.md), pues allí $\theta=o(1)$ y se han descartado $o(n)$ marcas. Los traslados que permanecen en la extensión periódica no requieren introducir una marca exterior y quedan fuera de (1).

## 1. Seleccionar colisiones disjuntas

Para cada igualdad entera $a+b=c+x$ con $a,b,c\in D$, formamos una ficha $(\{a,b\},c)$, admitiendo $a=b$. La llamaremos colisión. Hay que retirar una marca de cada colisión. El resultado $c$ es distinto de los dos sumandos. Cada marca es sumando en una sola colisión como máximo, pues $a-x=c-b$ determina una diferencia no nula. Cada marca es resultado en una sola colisión como máximo por la unicidad de la suma $c+x$.

De una colisión pasamos a la que tiene su resultado como sumando, si existe. Dos colisiones distintas comparten una marca solo si una sucede a la otra. Pueden confluir dos caminos. No necesitamos que sean disjuntos ni que terminen.

Sea $C_j$ el número de colisiones desde las que hay al menos $j$ colisiones seguidas contando la inicial, incluso con repetición. Para cualquier entero $r\ge1$ se cumple
$$
 |D\setminus B|\ \ge\ C_1-C_2+\cdots+C_{2r-1}-C_{2r}. \tag{2}
$$
En efecto, la suma selecciona exactamente las colisiones con longitud restante impar menor que $2r$. Dos consecutivas no pueden ser seleccionadas porque sus longitudes difieren en uno si son finitas. Los ciclos y las cadenas que entran en ellos no aportan nada. Las colisiones seleccionadas son disjuntas. Las posibles igualdades $a+b=2x$ no hacen falta para esta cota.

## 2. Distribución de los caminos

Hacemos primero las operaciones en el grupo de periodo $v$. Para cada $a$ llamamos $\tau(a)$ al otro sumando de su colisión modular y $\phi(a)$ al resultado, si existen. La aplicación $\tau$ es una involución parcial y $\phi(a)\equiv a+\tau(a)-x$. La [prueba de distribución](cadenas-campos.md) da la siguiente alternativa para estas tres familias.

- **Diagonal.** $\tau$ es la identidad salvo $O(1)$ excepciones y $a/v$ está equidistribuido en $[0,1]$.
- **General.** Para todo $j\ge1$ fijo, salvo $O_j(1)$ excepciones, al recorrer $a\in D$ el vector
  $$
   v^{-1}\big(a,\tau(a),\tau(\phi(a)),\ldots,\tau(\phi^{j-1}(a))\big) \tag{3}
  $$
  está definido y se equidistribuye en el cubo unidad de dimensión $j+1$. Hay $O(1)$ puntos fijos de $\tau$.

La alternativa depende de $D,x$. En cada caso las estimaciones son uniformes, permitiendo pasar a subsucesiones con $t=x/v$ convergente. Suponemos $-1\le t\le2$, pues fuera de ese intervalo basta la cota trivial. Las fronteras de todas las regiones que siguen tienen medida cero. Por tanto los pasos al límite valen también con $t$ variable.

En el caso general sean $U_0,U_1,\ldots$ uniformes independientes en $[0,1]$. Definimos
$$
 P_j(t)=\Pr\left\{0\le \sum_{i=0}^k U_i-kt\le1\text{ para }k=1,\ldots,j\right\}.
$$
Una colisión modular es entera exactamente cuando el resultado sin reducir pertenece a $[0,v)$. Mientras eso ocurra, las posiciones sucesivas son las sumas parciales del enunciado de $P_j$ con las coordenadas de (3). Cada colisión inicial cuenta dos veces salvo las diagonales. Por ello
$$
 C_j/n=\tfrac12 P_j(t)+o_j(1). \tag{4}
$$
En el caso diagonal las posiciones sucesivas son $t+2^k(U_0-t)$ y basta controlar la última por convexidad. Así para $0\le t\le1$ tenemos $C_j/n=2^{-j}+o_j(1)$. Fuera de ese intervalo,
$$
 C_j/n=\frac{(1-(2^j-1)\theta)_+}{2^j}+o_j(1).
$$
Una excepción en cualquiera de los $j$ pasos cuesta $O_j(1)$ inicios porque cada resultado tiene como máximo dos preimágenes. Ya con $C_1-C_2$ resulta en todos los casos diagonales una cota de al menos $n((1-\theta)^2/4-o(1))$.

## 3. Mínimo en el borde

Probaremos para $0\le t\le1$ que
$$
 P_1(t)-P_2(t)+P_3(t)-\cdots\ \ge\ 1/e. \tag{5}
$$
La reflexión permite suponer $0\le t\le1/2$. Escribimos sobre $[0,1]$
$$
 (Kf)(s)=\int_{[0,1]\cap[s-t,s+1-t]} f(u)\,du.
$$
Partiendo de $s$ se suma una uniforme menos $t$ y se termina si el resultado sale del intervalo. Por tanto $P_j(t)=\int_0^1 K^j1$. Hay convergencia uniforme de la serie en potencias de $K$ con signos alternantes. En cuatro pasos, si las cuatro uniformes superan $3/4$, se sale hacia arriba desde cualquier punto de partida. En particular $\|K^4\|_\infty\le1-4^{-4}$.

Sea $f=\sum_{j\ge0}(-K)^j1$. Como $K^j1$ decrece, $0\le f\le1$, y $f+Kf=1$. Sea $B_0=1-\int f=\int Kf$. Esta cantidad es la serie de (5) y es positiva, pues si fuera cero tendríamos $f=1$ casi por todas partes y $\int Kf=P_1(t)>0$.

Al poner $g=f/B_0$ y restar la integración sobre el intervalo completo se obtiene
$$
 g(s)=1+
 \begin{cases}
  \int_{1-t+s}^1g(u)\,du & (s<t),\\
  \int_0^{s-t}g(u)\,du & (s\ge t).
 \end{cases} \tag{6}
$$
En particular $g(s)\ge1+|s-t|$. Si $t=0$ se tiene $g(s)=e^s$ y $B_0=1/e$. Si $t>0$, el mayor intervalo de (6) mide $1-t$, así que $\sup g\le1/t$.

Definimos $E(s)=g(s)-1-\int_0^s g$. Al multiplicar por $e^{-s}$ e integrar, por partes o por Fubini, se tiene
$$
 \int_0^1 g=e-1+e\int_0^1 e^{-s}E(s)\,ds.
$$
La contribución positiva posible a la última integral queda acotada por
$$
 \int_0^t e^{-s}\int_{1-t+s}^1g(u)\,du\,ds\ \le\ (t-1+e^{-t})/t.
$$
La cantidad que se resta es al menos
$$
\begin{aligned}
 \int_0^1 e^{-s}\int_{(s-t)_+}^s g(u)\,du\,ds
 &\ge\int_0^1 e^{-s}\min(s,t)\,ds+\frac12\int_0^t\int_0^s(t-u)\,du\,ds\\
 &=1-e^{-t}-t/e+t^3/6.
\end{aligned}
$$
Usamos $e^{-s}>1/2$ en $[0,t]$. Restando el tope positivo y usando $1-e^{-t}\ge t-t^2/2+t^3/7$ por Taylor hasta grado cuatro, queda al menos
$$
 t\left(\frac18-\frac5{14}t+\frac{13}{42}t^2\right)>0.
$$
Aquí $e>8/3$ y el discriminante del trinomio es negativo. Luego $\int g\le e-1$, lo que equivale a (5) porque $B_0=1/(1+\int g)$.

## 4. Fuera del intervalo

Por reflexión basta $t=-\theta$, con $0\le\theta\le1$. Ahora las posiciones crecen y la condición es la última. El volumen del simplex da
$$
 P_j(-\theta)=\frac{(1-j\theta)_+^{j+1}}{(j+1)!}.
$$
Para $0\le\theta<1$ dividimos por $(1-\theta)^2$ y llamamos $r_j$ al cociente. Se tiene $r_1=1/2$. Para $j\ge2$,
$$
 -r_j'(\theta)=\frac{(j-1)(j+2-j\theta)(1-j\theta)_+^j}{(j+1)!(1-\theta)^3}.
$$
Son no negativos y decrecen con $j$. Mientras el numerador siguiente sea positivo, el cociente entre términos consecutivos es a lo sumo
$$
 \frac{j}{j-1}\cdot\frac{j+3-(j+1)\theta}{j+2-j\theta}\cdot\frac1{j+2}
 \le 2\cdot\frac43\cdot\frac14<1 .
$$
Por tanto cada diferencia $-r_{2i}+r_{2i+1}$ es no decreciente. Sumando con $r_1$, el mínimo de la serie dividida se alcanza en $\theta=0$, con valor $1/e$. Para $\theta=1$ basta cero.

En (2) se toma primero el límite inferior en tamaño para cada $r$ fijo y $t$ convergente. Después se hace tender $r$ a infinito. Por (4), (5) y el argumento exterior resulta (1). La elección de subsucesiones justifica el error uniforme.

## Control finito

Con Python 3.15.3 ejecutar desde la carpeta 005

    python3 -B experiments/cadenas.py

El [control](../experiments/cadenas.py) ensaya todas las reglas enteras de al menos tres marcas y diámetro $3\le L\le15$ con extremos $0,L$ y todos los $x\in[-L,2L]\setminus D$. Para $2r=8$ contrasta (2), la disjunción y el mínimo de bajas por subconjuntos, comprobando todas las sumas. En 19068 casos hubo 852 con ciclos y 11274 en que la selección superó estrictamente el número de ternas ordenadas dividido por cuatro. En el recorrido hay 544 reglas de hasta cinco marcas, por lo que ocho pasos ya detectan un ciclo. El cálculo comprueba el procedimiento combinatorio y no interviene en la prueba asintótica. Por ejemplo en $D=\{0,1,4,9,11\}$, $x=-1$ hay dos colisiones disjuntas, $(0,0,1)$ y $(4,4,9)$, pero (2) solo selecciona su sucesora común $(1,9,11)$.
