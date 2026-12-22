# Qué exponentes pueden producir un corte de una sola marca

En la [familia de grado creciente](grado.md) se puede reforzar la elección del paso. Fijemos $b\ge7$ como allí y escribamos $Q=2^k$, $q=Q^\ell$, $v=q^2-1$. Llamaremos admisible a un par $(\alpha,j)$ con $\alpha\in\{1,2\}$ y $-Q^2\le j\le Q^2$ si
$$
 \operatorname{Tr}_{q^2/q}(y^\alpha\beta^j)=1.
$$
Para $\alpha=1$ significa $j\in\widetilde D$ y para $\alpha=2$ significa $L-2+j\in\widetilde D$. Las excepciones que se conservan son
$$
  j\in\{0,1,Q^2\}\quad(\alpha=1),\qquad
  j\in\{1-Q,0,2\}\quad(\alpha=2).                               \tag{1}
$$

**Teorema.** En una misma sucesión de reglas de [grado creciente](grado.md) se puede conseguir que, fuera de (1), ningún par admisible tenga una de las siguientes propiedades. Los logaritmos de esta página son en base dos.

1. $|dj-aQ^2-cQ|\le dH$ para enteros $a,c,d$ con $|a|,|c|,d\le k$, $d\ge1$ y $H=\sqrt Q/k^4$.
2. $j=aQ^2+cQ+e$ con enteros $|a|\le1$, $|c|,|e|\le Q^{1/3}/k$.
3. $j$ se expresa como suma de a lo sumo $\lfloor\sqrt{k/\log k}\rfloor$ potencias de dos con signos, de exponentes entre $0$ y $2k$.

En el primer punto se admiten, por ejemplo, ventanas de radio $H$ alrededor de $Q^2/3$, de $-Q/5$ y de cero. En el tercero se admiten tanto unos aislados como largas cadenas de unos que se escriben por resta. Las condiciones no excluyen todos los enteros del intervalo.

**Aplicación.** En un [corte con desplazamiento $L+u$](grado.md#3-pasar-a-las-reglas-enteras) que borre una marca interior y produzca una regla de Sidon de diámetro $\le L-3$, $u\ge1$, necesariamente se da una de estas dos situaciones.

- Se borra la segunda marca, $u\le Q^2-3$ y es admisible $(2,u+2)$.
- Se borra la penúltima, $u\le Q-2$ y es admisible $(1,-u)$.

Ninguno de esos pares está en (1). En particular $u>H-2$ y para la penúltima $u>H$. El umbral anterior era del orden de $Q^{1/3}$. Las reglas siguen siendo asintóticamente óptimas en razón. No se presupone que sean óptimas exactas.

## 1. Prescribir residuos simultáneos en un lugar del infinito

Usamos la [curva de Carlitz](carlitz.md) $X$, la torsión $\theta,\lambda$, el automorfismo $\tau$ y $U=y^2+y=1/(T+1)$. Ponemos, para todo índice entero $i$,
$$
 y_i=y\circ\tau^i,\quad r_i=U(\lambda\circ\tau^i),\quad z_i=y_i+r_i,
 \qquad \beta_i=\frac{z_i}{y_i}.
$$
Así $y_i=y$ o $y+1$ según la paridad de $i$, y $r_{i+\ell}=r_i$, $z_{i+\ell}=z_i+1$. Con $f(Z)=Z+(Z^2+Z)/U$ se tiene
$$
 f(z_i)=z_{i-1},\qquad f(z_i+1)=z_{i-1}+1.                       \tag{2}
$$
En efecto $f(UZ)=U C_T(Z)$ y $f$ intercambia $y$ e $y+1$.

En el infinito normalizamos $\nu(U)=1$ y elegimos $y$ de residuo 1, de modo que $\nu(y+1)=1$. Podemos prescribir **cualquier** cadena de residuos binarios de los $z_i$ en menos de $b$ índices consecutivos.

En efecto todas las raíces no nulas de $C_P$ tienen valoración al menos $-1$ y alguna tiene valoración $-1$. Se sigue de [la fórmula (2) de las valoraciones](carlitz.md#2-un-lugar-del-infinito) con los polinomios $(T+1)^2a$, $\deg a<b$. Fijamos el lugar y variamos la raíz $\lambda$ por acción de los automorfismos que fijan $\theta$. Esto equivale a variar el lugar sin cambiar el residuo de $y$. El residuo de $U C_a(\lambda)$ es una forma lineal no nula $l(a)$ en $K=\mathbb F_2[T]/P$. Las formas $l(T^{-i}a)$ en cualquier bloque de $b$ índices consecutivos son independientes. Una combinación nula daría $l(ca)=0$ para todo $a$ con $c$ la combinación correspondiente de potencias de $T^{-1}$. Para $c\ne0$ esto contradice que $l$ no se anula y para $c=0$ la combinación es trivial por el grado de $P$. Al prescribir menos de $b$ bits queda al menos una solución $a\ne0$. Sumar los residuos ya fijados de $y_i$ prueba la afirmación para $z_i$.

Si el residuo de $z_i$ es cero, (2) y $f(Z)=Z(Z+1+U)/U$ dan $\nu(z_i)=1+\nu(z_{i-1})$. Si es uno se usa $z_i+1$. Por tanto la valoración del término que se anula coincide con la longitud de la racha del mismo bit que termina en $i$, siempre que se haya prescrito también el bit distinto que la precede.

## 2. Un criterio para descartar identidades

Sean $A,d$ enteros positivos, $c_0,c_1,c_2$ enteros de cualquier signo. En el cuerpo de funciones de $X$ consideremos
$$
 M=y^A\prod_{i=0}^2\beta_i^{c_i},\qquad
 M'=(y+1)^A\prod_{i=0}^2\beta_{i+\ell}^{c_i}.
$$
Si en una extensión algebraica hay algún $w$ con
$$
                  w^d=M,\qquad(1+w)^d=M',                      \tag{3}
$$
el vector $c$ ha de ser uno de
$$
 (0,0,0),\quad(A,0,0),\quad(0,0,A),\quad(A/2,-A/2,0).           \tag{4}
$$
La última opción requiere $A$ par. Solo necesitamos la necesidad.

En cada lugar de la sección 1 el mínimo de $\nu(M),\nu(M'),0$ debe alcanzarse al menos dos veces. Por el [lema 10.50.2 de Stacks](https://stacks.math.columbia.edu/tag/00IA), en el cuerpo ampliado podemos tomar un anillo de valoración que domine al del lugar. Así se conservan las comparaciones de órdenes iniciales. Se usa la relación entre $w$, $1+w$ y 1 y se multiplican los órdenes por $d$. Esto vale también si $d$ es par. En particular, si al variar el lugar una de las dos primeras valoraciones permanece fija y la otra toma dos valores, la fija tiene que ser cero.

Supongamos $c\ne0$ y sea $i$ el primer índice con $c_i\ne0$. Prescribiremos un cero en $z_i$ con racha $h=1$ o $2$ y un uno en $z_{i+1}$. Para expresar las órdenes ponemos $c_s=0$ si $s>2$, $B=c_0+c_2$ y $C=c_1$. Con $e_s$ el residuo de $z_s$ y $l_s$ la longitud de su racha, se tiene
$$
 \nu(M)=-C+\sum_{e_s=0}l_s c_s,\qquad
 \nu(M')=A-B+\sum_{e_s=1}l_s c_s .                              \tag{5}
$$
Las sumas solo usan índices de 0 a 2 con coeficiente no nulo.

Para cualquier elección de los bits posteriores a $i+1$, cambiar $h$ altera la primera valoración en $c_i$ y deja fija la segunda. Así la segunda es siempre cero. Si $i=0$, alternar el último bit entre 0 y 1 cambia esa segunda valoración en $2c_2$, de donde $c_2=0$. En todos los casos solo quedan $c_i$ y $c_{i+1}$, y $A-B+c_{i+1}=0$. Si $i$ fuera impar tendríamos $B=c_{i+1}$, imposible. Por tanto $i$ es par y $c_i=A+c_{i+1}$.

Ahora prescribimos ceros en $i$ e $i+1$, manteniendo la posibilidad de $h=1,2$. Las dos valoraciones valen $h(c_i+c_{i+1})$ y $A-c_i$. Si $c_i+c_{i+1}\ne0$ se obtiene $c_i=A$ y $c_{i+1}=0$. En otro caso $c_i=A/2$ y $c_{i+1}=-A/2$. Se han usado a lo sumo cinco bits consecutivos. Esto prueba (4).

## 3. Coste de excluir un exponente

Fijemos un par fuera de (1) y una representación entera
$$
      2^t d j=c_0+Qc_1+Q^2c_2,\qquad A=2^t d\alpha,            \tag{6}
$$
con $d\ge1$ y $t\ge0$. En los puntos $x$ del [recuento de pasos primitivos](paso.md#2-contar-potencias-en-los-puntos-de-frobenius-prescrito) se tiene $F_Qx=\tau x$, de modo que $\beta_i(x)=\beta(x)^{Q^i}$. Si el par es admisible, entonces
$$
 w=(y(x)^\alpha\beta(x)^j)^{2^t}
$$
satisface (3) en ese punto, pues $w^q=1+w$. Sin embargo (3) no puede cumplirse en el cuerpo de funciones ni en su clausura algebraica. En efecto (4) y (6) exigirían $j=0,\alpha,\alpha Q^2$ o $\alpha(1-Q)/2$, que al restringir al intervalo y a enteros se reducen a (1).

En consecuencia el resultante en $Z$ de $Z^d-M$ y $(1+Z)^d-M'$ es una función racional no nula en $X$. Se anula en cada punto admisible del abierto donde se hace el recuento. Por el determinante de Sylvester su grado en cada uno de $M,M'$ es a lo sumo $d$. La suma de los grados de los divisores de polos de $M$ y $M'$ es $O_b(A+\sum |c_i|)$, porque solo intervienen funciones fijas de la curva y sus inversas. Al acotar localmente los polos del determinante y usar que el grado total de los ceros es el de los polos, se pierden a lo sumo
$$
                  O_b\big(d(A+|c_0|+|c_1|+|c_2|)\big)            \tag{7}
$$
puntos. No hace falta que el resultante tenga ceros simples.

Por [inclusión y exclusión sobre los divisores de $v$](paso.md#3-generadores-y-ventanas-limpias) hay al menos
$$
 Q\frac{\varphi(v)}v-O_b(2^{\omega(v)}\sqrt Q)\gg_b Q/k
$$
puntos con paso primitivo. Para la última cota, los primos divisores distintos en orden creciente verifican $p_i\ge i+1$, luego $\varphi(v)/v\ge1/(1+\omega(v))$ y $\omega(v)\le2k\ell$. También $\omega(v)!\le v$ da $\omega(v)=o_b(k)$. Basta que la suma de (7) sea $o_b(Q/k)$.

## 4. Las tres familias de exponentes

Para la primera familia usamos $t=0$ y los coeficientes $dj-aQ^2-cQ,c,a$. Hay $O(k^3(1+H))$ opciones para $a,c,d,j$, pues el intervalo para cada $j$ tiene radio $H$. Cada una cuesta $O_b(k^2(1+H))$. El coste conjunto es $O_b(Q/k^3)$ para $k$ grande.

Para la segunda usamos $t=0,d=1$ y coeficientes $e,c,a$. Hay $O((Q^{1/3}/k)^2)$ elecciones y cada una cuesta $O_b(Q^{1/3}/k)$. De nuevo el total es $O_b(Q/k^3)$.

Para la tercera escribimos $w_0=\lfloor\sqrt{k/\log k}\rfloor$. Contamos directamente los multiconjuntos de a lo sumo $w_0$ elementos entre $4k+2$ términos con signo. Hay a lo sumo
$$
 \binom{4k+2+w_0}{w_0}
 \le 2^{(1/2+o(1))\sqrt{k\log k}}
$$
por la cota $(en/r)^r$ para $\binom nr$.

Marcamos en un círculo de $k$ posiciones el residuo de cada exponente binario y además el 0. Dos marcas consecutivas en el círculo distan al menos $k/(w_0+1)$ en algún hueco, incluyendo la vuelta completa si solo hay una. Rotamos sumando $t$, $0\le t<k$, para que el hueco termine en cero. Todas las posiciones marcadas, incluida la de $t$ por el 0 original, quedan a lo sumo en $k-k/(w_0+1)$. Si un exponente $a$ cumple $a+t=ik+r$ con $0\le r<k$, su término da $\pm 2^r$ al coeficiente $c_i$ en (6) con $d=1$. Solo aparecen los tres índices 0, 1, 2. Por (7) el coste es a lo sumo
$$
 O_b\big((w_0+2)Q\,2^{-k/(w_0+1)}\big)
$$
por exponente $j$. El total es $Q\,2^{-(1/2+o_b(1))\sqrt{k\log k}}=o_b(Q/k)$.

Se eliminan simultáneamente todas las excepciones indeseadas y aún quedan puntos para todo $k$ suficientemente grande en la progresión. La primera familia cubre las [ventanas originales](grado.md) desde cierto índice. Como en esa construcción, se elige $k$ suficientemente grande para cada $b$ antes de hacer crecer $b$. La prueba no requiere uniformidad en $b$.

## 5. Control auxiliar

Desde la carpeta 005, con Python 3.15.3 y sin dependencias externas, ejecutar

```bash
python3 -B experiments/rotaciones.py
```

El [programa](../experiments/rotaciones.py) aplica la condición del mínimo de las tres órdenes a todas las cadenas de bits con racha inicial determinada. Para tres coeficientes en $[-4,4]$ y $A=1,2,4$ quedan 3, 4 y 4 vectores respectivamente, los de (4). Se contrasta también con cinco coeficientes pequeños como exploración. El control de 302 representaciones de exponentes con multiplicadores pares e impares usa el [ejemplo de $Q=1024$](grande.md). Su grado $b=3$ es menor que el exigido para poder prescribir los bits de la prueba. En ese ejemplo se contrasta únicamente la sustitución en (6) y la traza, con las coordenadas del cuerpo finito. La demostración del teorema es independiente de los cálculos.
