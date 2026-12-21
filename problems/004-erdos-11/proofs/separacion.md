# A5 · Comparación exacta de todos los histogramas del corte en 7

[Objetivo](../rutas/optimos.md) · [Qué es un empate](decision.md) · [Verificador](../experiments/separacion.py) · [122 multiplicadores](../experiments/separacion7.txt) · [Controles](../experiments/test_separacion.py)

**Teorema asistido por ordenador.** En el modelo en que los primos desde 11 eliminan etiquetas individuales, dados dos histogramas enteros no negativos del corte en 7, de masa 11025 y con entre 1 y 121 etiquetas, se decide siempre qué densidad es mayor. Solo hay igualdad si los histogramas **por número de supervivientes**, completados con ceros, coinciden. Para un mismo tamaño basta comparar los histogramas habituales de eliminaciones.

No se necesita que procedan de exponentes, ni siquiera que coincidan sus tamaños. El modelo es una cota para las listas reales. Antes de asignar su valor a una lista se necesita [certificar su cola](comparador.md). En particular, con más de 110 etiquetas ya hay una colisión obligatoria en 11 porque $d_{11}=110$. El 121 viene de las 121 salidas en ese primo, no de la posibilidad de realizar el modelo.

## 1. Cómo lo prueba una matriz de enteros

Sea $F_m$ la probabilidad de que desaparezcan las $m$ etiquetas restantes en la cola individual, con $F_0=1$. Al invertir el histograma $h$ de eliminaciones de $k$ etiquetas obtenemos $b_m=h_{k-m}$ para $m\le k$, y cero a partir de ahí. El fallo es $b\cdot F/11025$.

Fijamos $K=121$ y $Q=2^{2562}$. Las secciones siguientes producen enteros $f_m$ con $f_0=Q$ y $|QF_m-f_m|<2$ para $0\le m\le K$. Para cada multiplicador $0<q<Q$ del certificado se redondea $q f_m/Q$ al entero más próximo $a_{qm}$, hacia abajo a igual distancia. Se comprueban dos hechos con aritmética entera.

1. La matriz de filas $a_q$ tiene rango 122 módulo 2.
2. Para $E=\max_{q,m}(|q f_m-Qa_{qm}|+2q)$ se obtiene $\lfloor(Q-1)/E\rfloor=437698$.

Sea $v$ un vector entero no nulo con $\sum_m|v_m|\le437698$. Existe una fila con $a_q\cdot v\ne0$. En efecto, se divide $v$ por la mayor potencia común de 2 y se utiliza el rango sobre el cuerpo de dos elementos. Para esta fila,

$$
\left|q F\cdot v-a_q\cdot v\right|\le \frac E Q\sum_m|v_m|<1,\qquad
\left|q f\cdot v/Q-a_q\cdot v\right|<1 .
$$

Ambas cantidades que se comparan con el mismo entero no nulo tienen su signo estricto. Como $q,Q>0$, basta el signo de **una sola suma entera** $f\cdot v$. Para la diferencia de dos histogramas basta $2\cdot11025=22050$. En particular se detectan todos los empates. La reducción de las filas para encontrar los multiplicadores no interviene en la prueba.

**Límite.** La cota en la suma de valores absolutos importa. De hecho $\sum_{m=0}^{121}(-1)^m\binom{121}{m}F_m=0$, por inclusión y exclusión, porque es imposible que sobrevivan las 121 etiquetas al primo 11. Esta relación tiene norma $2^{121}$. Aquí no se afirma independencia racional ni una separación uniforme al cambiar el corte.

## 2. Productos y resto

Por inclusión y exclusión,

$$
F_m=\sum_{r=0}^m(-1)^r\binom mr C_r,\qquad
C_r=\prod_{p>7}\left(1-\frac{r}{p^2}\right).
$$

$C_r$ es la probabilidad de que sobrevivan juntas $r$ etiquetas fijadas. Se tratan exactamente $C_0=1$ y el factor cero de $C_{121}$. En esta página la notación $C_r$ se refiere siempre al corte en 7.

Tomamos $N=512,\ J=245,\ W=2^{K+28}Q,\ S=2^{40}W K^J$. Para un $r\ge1$ fijo definimos $e_j$ por $\sum_{d\mid j}d e_d=r^j$. Es el número de órbitas por rotación de palabras de periodo mínimo $j$ con $r$ letras, ya que cada palabra de longitud $j$ tiene periodo mínimo divisor de $j$. Por tanto $0\le e_j\le r^j/j$ y es entero. Si $Z_j^*=\prod_{p>N}(1-p^{-2j})^{-1}$,

$$
-\sum_{p>N}\log(1-r/p^2)=\sum_{j\ge1}e_j\log Z_j^*.
$$

Basta desarrollar en potencias de $1/p^2$. El coeficiente de grado $n$ es $\sum_{j\mid n}j e_j/n=r^n/n$ y todos los sumandos son no negativos. Como $-\log(1-x)\le2x$ en $[0,1/2]$ y $\sum_{n>N}n^{-2j}\le N^{1-2j}$, el resto tras $J$ es a lo sumo

$$
2N\sum_{j>J}(r/N^2)^j\le 4N(K/N^2)^{J+1}\le 1/W .
$$

La última desigualdad se comprueba por multiplicación entera. Se trabaja a escala $S$ en los logaritmos. La suma finita se redondea hacia fuera a escala $W$ y se suma una unidad a la cota superior para el resto. Se acota su exponencial y se divide el producto racional de los primos entre 11 y $N$ por ese intervalo positivo. Esto da intervalos enteros para $WC_r$. Al sumarlos con los signos correctos el programa exige anchura menor que $W/Q$ y extremo inferior positivo para $WF_m$. Se toma la parte entera del punto medio a escala $Q$, con error menor que $2$.

## 3. Calcular los logaritmos con intervalos enteros

Partimos de $Z_j=\zeta(2j)$. Para $j=1$,

$$
\frac{Z_1}{2}=\int_0^1\frac{-\log t}{1+t}\,dt
=\sum_{i\ge1}\frac{H_i}{i\,2^i},\qquad H_i=\sum_{a=1}^i1/a.
$$

La primera igualdad se obtiene con la serie alternada, integrable término a término por la suma de integrales absolutas. Para la segunda se desarrolla $1/(1+t)$ en potencias de $(1-t)/2$. Integrar $(-\log t)(1-t)^{i-1}$ por partes usando la primitiva $(1-(1-t)^i)/i$ da $H_i/i$.

Para $B=\lfloor\log_2 S\rfloor$ se suman los primeros $B$ términos a escala $S$. Sustituir $SH_i$ por $\sum_{a\le i}\lfloor S/a\rfloor$ y redondear cada término a la baja pierde menos de $1+2^{-i}$ por término. El resto cuesta a lo sumo $S/2^B<2$ porque $H_i\le i$. La corrección superior usada es $B+3$ antes de duplicar.

Para $j>1$ se usa la identidad

$$
(2j+1)Z_j=2\sum_{i=1}^{j-1}Z_iZ_{j-i}.
$$

En efecto, la [expansión de la cotangente, DLMF 4.22.3](https://dlmf.nist.gov/4.22.E3) da $G=\pi x\cot(\pi x)=1-2\sum_{j\ge1}Z_jx^{2j}$ para $|x|<1$. Se comparan coeficientes en $xG'=G-G^2-\pi^2x^2$. Las operaciones de la recurrencia son positivas. Se multiplica luego por los factores $1-p^{-2j}$ con $p\le N$ para obtener $Z_j^*$. En cada operación se redondea hacia fuera. Se puede aumentar la cota inferior de $Z_j^*$ hasta 1. Se usa $x=S(1-1/Z_j^*)$ para calcular $S\log Z_j^*$.

**Series elementales.** La función de series certifica $-s\log(1-x/s)$ y $s\exp(x/s)$ en argumentos enteros con $0\le 2x\le s$. En la primera se generan potencias a escala $s$ y se divide la de grado $i$ por $i$. En la segunda se incorpora el factorial a la recurrencia y se incluye el término constante. Cada nuevo término antes de la división final se obtiene multiplicando por un factor a lo sumo $1/2$ y redondeando a la baja. El error acumulado es menor que 2, por suma geométrica. Una división final redondeada cuesta menos de una unidad adicional. Desde el primer término redondeado a cero el resto real es menor que 4. Al detenerse en el índice $i$ es suficiente sumar $3i+4$ a la cota inferior. El programa comprueba el dominio de cada llamada.

## 4. Reproducción

Desde el directorio de la partida, ejecutar **python3 -B experiments/separacion.py**. Solo requiere la biblioteca estándar y el fichero de enteros. La [auditoría](../review/2026-12-21-a5.md) distingue la búsqueda de multiplicadores, el contraste numérico y la verificación exacta. La [búsqueda general de certificados](decision.md) sigue necesitando argumentos adicionales cuando se incorporan más primos al corte.
