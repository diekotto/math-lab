# Qué cortes impide una regla de Singer

Partimos de una copia afín invertible $D$ de un conjunto de Singer, con $n=q+1$ representantes entre $0$ y $v-1$, donde $v=q^2+q+1$. Los [cortes](arcos.md) consisten en quitar una marca interior y desplazar las anteriores en $P$ unidades hacia la derecha. Si $P$ supera el diámetro inicial, la nueva regla comienza en el antiguo bloque derecho.

**Obstrucción uniforme.** Para todo $q$ suficientemente grande, quitemos de $D$ hasta $n/128$ marcas cualesquiera. Dividamos lo que queda en dos bloques $U,V$ con $\max U<\min V$ y al menos dos marcas por bloque. Para cualquier entero $P$ tal que
$$
0{,}99v\le P\le1{,}01v,\qquad P\ne v,\qquad P>\operatorname{diam}(U\cup V)
$$
el conjunto $(U+P)\cup V$ tiene una colisión de sumas. En particular, el resultado cubre simultáneamente todas las elecciones de bajas, punto de corte y desplazamiento. Para $P=v$ la regla sigue siendo de Sidon por reducción modular.

## 1. Dónde se sitúan las representaciones

Usamos la distribución de parejas de [Cinna Davis](../literature.md#inserciones-y-cortes). Detallamos la prueba en la familia de Singer para fijar la uniformidad. Al usar la involución se pueden tratar de una vez todas las frecuencias.

Si $x\bmod v\notin D$, hay una terna modular $a+b-c\equiv x\pmod v$ por cada $a\in D$. La correspondencia $a\mapsto b$ es una involución y cada marca interviene en hasta cuatro ternas ordenadas, contando todos los papeles, por [la unicidad de diferencias](rigidez.md#1-representaciones-enteras).

Para un intervalo $I\subset[0,1]$, el número de esas ternas con $a/v,b/v\in I$ es, uniformemente en $D,x,I$,

- $n|I|+O(\sqrt q\log v)$ si $a=b$ para todas las ternas,
- $n|I|^2+O(\sqrt q\log^2 v)$ en otro caso.

La primera estimación se deduce de la distribución de un conjunto perfecto. Para la segunda, escribimos $K=\mathbb F_q$, $E=\mathbb F_{q^3}$ y $W=\ker\operatorname{Tr}_{E/K}$. Los índices de Singer corresponden a las rectas de $W$ en $E^*/K^*$. Una copia afín $D$ sustituye el exponente $j$ por $\lambda j+\beta$ con $\lambda$ unidad módulo $v$. Tomamos $\xi$ representante de la clase de exponente $\lambda^{-1}(x-\beta)$. Entonces $\xi\notin W$. La condición sobre los dos sumandos en coordenadas de campo es
$$
\operatorname{Tr}(XY/\xi)=0,\qquad X,Y\in W\setminus\{0\}.
$$
En efecto, la clase del tercer término debe ser la de $XY/\xi$. Esta forma bilineal simétrica en $W$ es no degenerada. El anulador de $W$ para la forma traza es $K$ por no degeneración de la traza de una extensión separable y por dimensión. Un vector en el radical pertenecería a $W\cap \xi K=\{0\}$.

Por tanto $X\mapsto Y$ viene dado proyectivamente por una aplicación lineal invertible $M$ de $W$. Basta llevar las coordenadas del funcional $(a_1,a_2)$ al vector $(-a_2,a_1)$ de su núcleo. La simetría da una involución proyectiva. Para una base $u,w$ de $W$, las parejas se parametrizan por
$$
(u+t w,Mu+t Mw)\quad(t\in K),\qquad (w,Mw).
$$

Los cocientes $\alpha=u/w$ y $\gamma=Mu/Mw$ tienen grado tres sobre $K$. Si $\gamma=\alpha^{q^j}$ con $j\in\{0,1,2\}$, entonces $M$ coincide en la base y por linealidad en $W$ con $X\mapsto dX^{q^j}$ para cierto $d\in E^*$. Como $dW=W$, resulta $d\in K^*$ por el anulador de $W$. Para $j=1,2$ la potencia de Frobenius tiene orden proyectivo tres en $W$. Si fijara todas las rectas, la multiplicación por $q^j$ en los índices de Singer fijaría también todas sus diferencias, incluida 1, imposible. Su cubo es la identidad. Queda solo $j=0$, el caso diagonal.

Fuera de la diagonal los dos polinomios mínimos son distintos. Sea $\chi$ el carácter que envía la clase de exponente 1 a $\exp(2\pi i/v)$. Para una frecuencia $(h,k)\ne(0,0)$ módulo $v$, definimos sobre $K[Z]$ el carácter de Dirichlet
$$
\psi(f)=\chi^{\lambda h}(f(\alpha))\chi^{\lambda k}(f(\gamma))
$$
en las unidades módulo el producto de los dos polinomios mínimos, y cero en los demás casos. Es no trivial por el teorema chino del resto y trivial en las constantes no nulas. La suma de $\exp(2\pi i(ha+kb)/v)$ sobre las parejas es, salvo un factor de módulo 1,
$$
1+\sum_{t\in K}\psi(Z+t).
$$
El 1 procede del parámetro infinito. El [teorema 3.1 de Garefalakis y Kapetanakis](../literature.md#inserciones-y-cortes), con grado del módulo 6 y primer coeficiente, acota el módulo por $4\sqrt q$. El desarrollo de Fourier en los dos intervalos cuesta $O(\log^2 v)$ en suma de valores absolutos de coeficientes normalizados, como en [rigidez](rigidez.md). Esto prueba la segunda estimación.

## 2. Un bloque impide mover el otro

Sea $t$ un número real estrictamente entre $\max U/v$ y $\min V/v$.

**Si $t\le1/2$**, las dos primeras marcas conservadas están en $U$ y en $[0,0{,}01v]$ para $q$ grande. En ese intervalo había $n/100+o(n)$ marcas. Como $P$ no es múltiplo de $v$, a lo sumo una de las dos vuelve a $D$ módulo $v$ al trasladarla en $P$, por unicidad de diferencias. Elegimos la otra y llamamos $x$ a su posición trasladada. Entonces $0{,}99\le x/v\le1{,}02$.

Tomamos $I=[0{,}78,0{,}98]$. Hay al menos $n/25-o(n)$ ternas con $a/v,b/v\in I$. Cumplen
$$
0{,}54\le(a+b-x)/v\le0{,}97.
$$
Así $a+b-x=c$ como enteros y las tres marcas están por encima del corte. Se destruyen a lo sumo $4n/128=n/32$ ternas. Queda alguna con las tres en $V$, luego $x+c=a+b$ es una colisión.

**Si $t>1/2$**, trasladamos toda la respuesta en $-P$. Elegimos una de las dos últimas marcas conservadas en $V\cap[0{,}99v,v)$ cuya imagen $x$ bajo ese traslado sea exterior módulo $v$. Ahora $-0{,}02\le x/v\le0{,}01$. Con $I=[0{,}02,0{,}22]$ obtenemos
$$
0{,}03\le(a+b-x)/v\le0{,}46.
$$
Esta vez las tres marcas quedan en $U$ y la misma cuenta da la colisión.

## 3. Aplicación a los extremos 1 y 2

En la [construcción de rigidez](rigidez.md#2-cómo-imponer-los-dos-huecos), conservamos $R=2^r$, $T=2^{3r-1}$, $s=((R-1)v-1)/(T-1)$ y usamos $q=RT^\ell$ para cualquier entero fijo $\ell\ge2$. Se mantiene $q\equiv R\pmod{T-1}$. Para $r\to\infty$ se obtiene de nuevo
$$
A=D\cap[0,L]=\{0=a_0<a_1<\cdots<a_{m-1}=L\},
\qquad L=v-s+2,\qquad a_1=1,\quad a_{m-2}=L-2.
$$
Se tiene $m\sim n$, $L\sim m^2$ y $s/v\sim R/T$. Todo intervalo $[a_{i-1},a_{i+1}]$ contiene solo tres marcas de $D$. Por la estimación unidimensional,
$$
a_{i+1}-a_{i-1}=O(v\log v/\sqrt q)=o(s).
$$

Si borramos $a_i$ y trasladamos el prefijo en $P=L+h$, $h\ge1$, el diámetro resultante es $P-(a_{i+1}-a_{i-1})$. Para acortar en tres se requiere
$$
1\le h\le a_{i+1}-a_{i-1}-3.
$$
En consecuencia $P<v$ y $P/v\to1$ uniformemente. Las bajas fuera de $[0,L]$ más la marca borrada son $o(n)$. El teorema descarta todos los cortes $2\le i\le m-3$.

**Los dos casos restantes.** Sea $r_1$ la distancia desde $L$ a la primera marca de $D+v\mathbb Z$ estrictamente a la derecha y $l_1$ la análoga desde 0 hacia la izquierda. Para $i=1$ existe un corte válido si y solo si $r_1\le a_2-3$. Para $i=m-2$ existe si y solo si $l_1\le L-a_{m-3}-3$. En el primero se añade $P$ y en el segundo, tras trasladar, $L-P$. Si su residuo es exterior, la [cota de inserción](rigidez.md#1-representaciones-enteras) fuerza más de $o(n)$ bajas. Si pertenece a la extensión periódica, el diámetro menor que $v$ asegura la propiedad de Sidon.

Hasta aquí la densidad asintótica es compatible con el bloqueo simultáneo de los $m-4$ cortes centrales. La optimalidad exacta sigue pendiente.

## 4. Control finito

Ejecutar desde la carpeta 005 con Python sin optimización

    python3 -B experiments/singer.py
    python3 -B experiments/cortes.py

[El segundo programa](../experiments/cortes.py) enumera todos los $h$ de la desigualdad anterior. Las diferencias interiores de ambos bloques son distintas y las cruzadas pasan de $y-x$ a $P-y+x$. Por tanto solo hay que comprobar si alguna de esas últimas coincide con una interior. El bit $h-1$ se borra al encontrar esa coincidencia.

En los 19346 cortes que acortan el diámetro de las reglas de 3 a 18 unidades se contrasta el filtro con todas las sumas. En la [regla de ocho marcas](cambio.md) hay una salida entre 51 ensayos, $(i,h)=(5,9)$. Para [las 121 marcas](rigidez.md#4-ejemplo-finito-con-desplazamiento-libre) los 29474 cortes posibles chocan, incluidos los dos índices extremos. Esa misma regla admite otra forma de acortamiento con cinco bajas. Ninguno de estos ensayos establece optimalidad.
