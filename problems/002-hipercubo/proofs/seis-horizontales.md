# Seis direcciones con todos sus cuadrados impares

**Teorema.** En un grafo de 1534 aristas de $Q_9$ sin cuadrados completos, si todos los cuadrados pares tienen dos lados contiguos elegidos, **cualquier conjunto de seis direcciones contiene las dos direcciones de algún cuadrado par**. Es decir, no basta seleccionar tres direcciones que toquen todos los cuadrados pares.

La conclusión permite cuadrados pares entre las propias direcciones seleccionadas. La hipótesis de dos lados contiguos es esencial para el argumento. No se restringe la posición ni el número de esos cuadrados. La prueba usa [la cota externa de 682 por cara](../literature.md#pregunta-y-cotas), dos cálculos enteros breves y una refutación local con certificado.

## 1. Sumas en columnas de ocho vértices

Supongamos que en seis direcciones horizontales todos los cuadrados son impares. Quedan tres verticales. Escribamos $(x,z)\in Q_6\times Q_3$. Sean $\sigma_i$ el signo de la arista en dirección $i$ por un vértice, positivo si está elegida, $p_i$ su recuento en el cubo, $d$ el grado total, $d_v$ el vertical e $y=6-d$.

Cada $p_i$ es al menos 170 y $\sum_i(p_i-170)=4$. Los seis horizontales tienen la misma paridad y por tanto son pares. Un grado cuatro [requeriría cuatro direcciones de 171](grados-altos.md#4-dos-perfiles-si-solo-hay-cuadrados-impares-y-de-dos-lados-contiguos), así que hay ocho marcas $y=1$ y cuatro $y=-1$, con ceros en el resto. Como en la [prueba de las diagonales](diagonales.md#4-contradicción-por-los-dos-recuentos-verticales),

$$\sum \sigma_i y=6p_i-1024,\qquad \sum_{\sigma_i=1}y=3p_i-510.$$

La segunda suma vale a lo sumo ocho. Luego los horizontales solo pueden valer 170 o 172.

En cada columna, con $x$ fijo, formamos

$$v_x=\sum_z y^2,\quad h_x=\sum_z y,\quad j_x=\sum_z d_vy,\qquad
F_{xi}=\sum_z \sigma_i(x,z)y(x,z)$$

para $i$ horizontal. Las sumas de $v,h$ son 12 y 4. Al sumar la identidad de las aristas elegidas en las tres direcciones verticales obtenemos

$$\sum_x j_x=12-3\sum_{i\text{ horizontal}}(p_i-170)\in\{0,6,12\}.\tag{1}$$

Los signos horizontales suman $6-2d_v-2y$ en cada punto. Además, la [contribución con signo](compensacion.md#1-los-grados-determinan-la-suma) de cualquier cuadrado par se anula en cada columna. Si es vertical, sus cuatro signos alternan dentro de ella. Si es mixto, se cancelan los dos signos que tocan cada columna. Por tanto, con $x^i$ el vecino de $x$ por el bit $i$,

$$|F_{xi}|\le v_x,\quad \sum_i F_{xi}=6h_x-2v_x-2j_x,\qquad
\sum_i F_{x^i i}=-2j_x.\tag{2}$$

En efecto, en la suma de $(3I+M)y$ en la columna, el término diagonal y las aristas verticales aportan $3h_x+2j_x-3h_x$. Multiplicando por $(-1)^{|x|}$ y sumando las dos igualdades de (2),

$$\sum_x(-1)^{|x|}(v_x+2j_x-3h_x)=0.\tag{3}$$

En la mitad $x_i=1$, llamemos $Y_i,V_i$ a las sumas de $h,v$. El tamaño máximo de cada cara opuesta y la diferencia de las igualdades de (2) en esa mitad dan

$$|Y_i-2|\le p_i-170,\qquad \sum_{x_i=1}F_{xi}=3p_i-512+3Y_i-V_i.\tag{4}$$

En la segunda igualdad se usa también $\sum_x F_{xi}=6p_i-1024$. El [argumento por mitades](diagonales.md#una-condición-por-dirección-horizontal) no requiere que los cuadrados verticales sean impares.

## 2. Qué columnas pueden llevar las marcas

Sea $U=\{x:v_x\text{ impar}\}$. Con $K$ la adyacencia ordinaria de $Q_6$ se cumple $K\mathbf1_U=0$ módulo dos. En una fila horizontal los quince cuadrados por cada punto son impares. Al sumar sus lados, cada arista por el punto se cuenta cinco veces y las lejanas una. Módulo dos, da la suma de los grados horizontales en los seis vecinos. Al sumar las ocho filas se anula la constante y se cancelan los grados verticales por columnas. Además, $U$ tiene un número par de puntos en cada mitad, porque $Y_i$ es par por (4).

En una sola paridad horizontal, dieciséis valores libres determinan el núcleo binario. En efecto, la ecuación de adyacencia en la primera mitad de un bit determina el valor en el vecino de la otra mitad. La segunda ecuación se cumple porque la adyacencia en cinco bits tiene cuadrado identidad módulo dos. [La cuenta directa](../paper/six.py) en una paridad da lo siguiente para pesos no nulos hasta doce. La otra paridad se obtiene por traslación.

| Peso | Cantidad | Descripción que se usa |
|---:|---:|---|
| 6 | 32 | Vecinos de un punto |
| 8 | 300 | Diferencia simétrica de dos vecindarios con centros a distancia dos, o tres pares de bits que varían juntos, salvo traslación |
| 10 | 1952 | Cantidad impar en una mitad del último bit |
| 12 | 6976 | Todo el peso en una paridad |

Si el peso total es doce en una paridad, cada marca está sola en su columna y no hay columnas vecinas con marcas. Por (2), $j_x=0$ en todas. Una marca negativa requiere grado siete y por tanto $d_v\ge1$, imposible. Los pesos seis y diez por sí solos se descartan por el último bit. Quedan tres tipos de $U$.

- Vacío. Hay seis incrementos de dos unidades de norma. Trasladamos uno al origen y ordenamos los demás por peso y valor, permitiendo repeticiones. Todos los bits han de aparecer. Si faltase uno, la mitad lejana daría $0=3p_i-512$ en (4).
- Ocho puntos de una de las dos formas de la tabla. Se añaden dos incrementos de dos en cualquier par de posiciones, incluso si coinciden.
- Dos vecindarios de seis en paridades opuestas. Los centros distan uno, tres o cinco. No queda norma por añadir.

## 3. Una única forma tras comprobar los intervalos

Para cada norma $v_x$ se distribuyen las marcas en $a$ positivas y $b$ negativas. Se prueba $h_x=a-b$ y cada entero $-3b\le j_x\le 3a-b$. Se permite cualquier grado vertical entre cero y tres en las positivas y entre uno y tres en las negativas. Aplicamos (1), (3), la suma cuatro de $h$ y las dos posibilidades de $p_i$ en (4).

En (2) y en ambas mitades de (4) se acotan simultáneamente los $F_{xi}$. Cada uno empieza en $[-v_x,v_x]$. Para una ecuación de suma $t$, si las sumas de extremos son $L,H$, se rechaza si $t$ queda fuera. Cada intervalo $[a,b]$ de esa ecuación se interseca con $[t-H+b,t-L+a]$, restando la contribución de los demás. Se repite mientras siga cambiando algún intervalo. Los filtros previos usan las mismas cotas, anticipando que una columna sin marcas pide suma entrante cero.

Con las simetrías y repeticiones indicadas en la [revisión](../review/2026-12-19-seis-horizontales.md), de 50 313 distribuciones de norma se comprueban 3617 perfiles y quedan 40, todos iguales salvo traslación y permutación horizontal. Todos los intervalos quedan reducidos a un punto. Esta es la tabla completa de las columnas marcadas. Cada una tiene dos marcas. Los bits se leen como máscaras decimales.

| $x$ | $h_x/2$ | $F_1/2$ | $F_2/2$ | $F_4/2$ | $F_8/2$ | $F_{16}/2$ | $F_{32}/2$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0  | 0 | −1 | −1 | 1 | −1 | 1 | −1 |
| 3  | 0 | −1 | −1 | 1 | −1 | 1 | −1 |
| 5  | 0 | −1 | −1 | 1 | −1 | 0 | 0 |
| 9  | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| 18 | 0 | −1 | −1 | 0 | 0 | 1 | −1 |
| 34 | 1 | 1 | 1 | 0 | 0 | 1 | 1 |

## 4. La contradicción solo necesita las columnas vecinas

[El último control](../paper/six_local.py) usa una variable booleana por arista considerada y dos por vértice de las seis columnas, para indicar marca positiva o negativa. La tabla que se compara con todas las salidas del paso anterior es exactamente la entrada de este control.

- En cada columna de la tabla hay $1+h_x/2$ marcas positivas y $1-h_x/2$ negativas, disjuntas. Se traslada la positiva de la columna cero a $z=0$.
- En cada punto marcado o sin marcar de esas columnas se impone el grado $6-y$. En todas sus columnas vecinas el grado es seis. En las demás no se impone nada.
- Para un valor tabulado de flujo $1$ o $-1$, los dos productos $\sigma_i y$ deben ser ese valor. Para cero deben ser opuestos.
- En cada cuadrado que toca una de las seis columnas se exige que no coincidan a la vez los signos de ambos pares de lados opuestos. En un cuadrado horizontal se exige además paridad impar.

Son condiciones necesarias sobre 1368 variables. La refutación llega a la cláusula vacía con comprobación explícita de cada inferencia por propagación unitaria. Por tanto el perfil no se realiza. Esto termina el caso de 1534.
