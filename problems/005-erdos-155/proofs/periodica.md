# Saltos de dos dentro de una regla periódica

**Teorema asistido por ordenador.** Para cada fila de la tabla hay una regla de $m$ marcas con extremos $0,1,L-2,L$ para la cual todo conjunto de Sidon $B\subset\mathbb Z$ con $|B|=m-1$ y diámetro a lo sumo $L-3$ exige al menos las bajas indicadas. Se permite cambiar de ventana libremente y usar **cualesquiera enteros** como marcas nuevas.

| $p$ | $g$ | $m$ | $L$ | Bajas como mínimo | Otro diámetro posible para $m$ |
|---:|---:|---:|---:|---:|---:|
| 199 | 149 | 185 | 34693 | 31 | 34033 |
| 499 | 349 | 481 | 231893 | 87 | 230022 |
| 1171 | 1057 | 1127 | 1292900 | 201 | 1262953 |

En los tres casos se pierde más de la sexta parte. La cota es sobre $|A\setminus B|$ en las coordenadas comunes. Por tanto incluye trasladar o reflejar la regla de llegada de la forma que más coincidencias produzca. Las bajas cuentan la marca que desaparece definitivamente y las que se sustituyen. No afirmamos que el mínimo sea el valor de la tabla. La última columna prueba que ninguno de estos ejemplos es óptimo en los enteros.

## 1. Dos óptimos consecutivos en el modelo

Sea $v=p(p-1)$ y
$$
 D=\{0\le j<v:g^j\equiv1+j(g-1)\pmod p\},\qquad A=D\cap[0,L].
$$
Es la forma normalizada de [Ruzsa](seis-marcas.md#3-un-determinante-entero-para-ruzsa), con $g$ primitivo. Tiene $p-1$ marcas y todas las diferencias orientadas de marcas distintas son distintas módulo $v$. Al comparar dos sumas iguales se recuperan la suma y el producto de los dos valores de $g^j$, y por tanto las dos marcas sin ordenar.

Fijado $D$, para $1\le b\le |D|$ llamamos $G_D(b)$ al menor diámetro entre las elecciones de $b$ marcas de $D+v\mathbb Z$ con diámetro menor que $v$. Todas son de Sidon. Si $D=\{z_0<\cdots<z_{n-1}\}$, prolongamos por $z_{i+n}=z_i+v$. Basta tomar marcas consecutivas desde cada inicio para obtener
$$
 G_D(b)=\min_{0\le i<n}(z_{i+b-1}-z_i).
$$
En cada fila se verifica
$$
 G_D(m)=L,\qquad G_D(m-1)=L-2.
$$
Así, todo conjunto de $m-1$ marcas y diámetro $R=L-3$ o menor contiene una marca de residuo exterior a $D$, sin importar su desplazamiento. Esta es la diferencia con el [ejemplo de 121 marcas](rigidez.md#4-ejemplo-finito-con-desplazamiento-libre), donde una selección periódica bastaba para ahorrar las tres unidades.

[La búsqueda](../experiments/periodica.py) recorre los primos $11\le p<1420$ y cada raíz primitiva. Para determinar $L$ antes de generar la copia, una pareja de diferencia 2 debe empezar en un $j$ con
$$
 g^j=2/(g+1),\qquad j=-1/(g+1)\pmod p.
$$
Esto se obtiene restando las ecuaciones de las marcas $j$ y $j+2$. Usamos un generador base, su tabla de exponentes y el teorema chino del resto para determinar $j$ y luego $L=j+2$. Se filtra por $171v/200\le L<v$ y $m\ge6$. La búsqueda da las tres primeras columnas y el diámetro de las filas de arriba y también los saltos restringidos
$$
 (p,g,m,L)=(1049,675,983,1014430),\ (1229,773,1134,1367382),\
 (1307,481,1153,1468487).
$$
Para estos tres últimos no hemos medido las bajas necesarias con desplazamiento libre.

La última columna de la tabla inicial se obtiene con otras reglas de Ruzsa, ahora $g^j=j\bmod p$. En orden de filas, los pares $(p,g)$ son $(191,19),(487,3),(1129,11)$ y los índices de inicio en la regla periódica son $22,432,58$ desde cero. El programa comprueba todas las diferencias modulares en las nueve reglas y los diámetros por recorrido circular. Tampoco se requiere optimalidad para las longitudes de control.

## 2. Bajas que exige cada posición

Supongamos que $B\subset\mathbb Z$ es de Sidon y tiene $m-1$ marcas, diámetro a lo sumo $R$ y $t=|A\setminus B|\le T$, donde $T$ es una unidad menos que la cota que se quiere probar. Tiene que conservar alguna marca, así que $B\subseteq[-R,L+R]$. Hay exactamente $t-1$ altas.

Recorremos cada entero $x$ del intervalo cuyo residuo sea exterior a $D$. Si $x\in B$, hay dos tipos de grupos de marcas de $A$ que obligan a una baja.

1. Un grupo individual $\{a\}$ si $|a-x|>R$.
2. Una terna $\{a,b,c\}$ con $a+b=x+c$ y las tres marcas en $[x-R,x+R]$. Se permite $a=b$. Como $x\notin A$, la igualdad de sumas es no trivial.

Seleccionamos grupos **disjuntos** y llamamos $k_x$ a su cantidad y $U_x$ a su unión. Si $k_x>T$ se descarta $x$. El programa incluye todos los grupos individuales y recorre $c$ con una tabla de las sumas $a+b$. Para elegir ternas se aplica la estructura de [las cadenas de colisiones](cadenas.md). Cada $c$ determina a lo sumo una terna y cada sumando también, pues $a-x=c-b$ determina una sola diferencia orientada. Se traza una flecha desde cada terna a la que usa su $c$ como sumando, si existe. Dos ternas distintas solo se intersectan mediante una flecha.

Se procesa primero cualquier terna sin flechas entrantes, descartando su sucesora si se elige aquella. Al quitar todas las hojas quedan ciclos dirigidos. En cada uno descartamos la primera terna y recorremos las demás, manteniendo las exclusiones de las hojas. El programa comprueba directamente que cada igualdad usada es correcta y que las ternas elegidas nunca comparten marca. Basta cualquier selección disjunta. No necesitamos que sea máxima.

## 3. Cuántas altas pueden coexistir

Entre las marcas exteriores de $B$ elegimos la última $x$ por orden creciente del par $(k_x,x)$. Existe por la sección 1. Quedan como máximo $s=T-k_x$ bajas de $A$ **fuera** de $U_x$.

- **Otras altas exteriores.** Para una $y$ anterior a $x$ se exige $|x-y|\le R$ y que a lo sumo $s$ de sus grupos sean disjuntos de $U_x$. Cada uno de esos grupos cuesta una baja adicional. Sea $E_x$ el número de candidatas que pasan ambas condiciones.
- **Altas periódicas.** Sean $b_0<\dots<b_{h-1}$ las marcas de $A\setminus U_x$. Se tiene $h-s\ge m-T-2k_x\ge m-3T>0$. Quedan una marca de $B$ entre las primeras $s+1$ y otra entre las últimas $s+1$. Así toda alta debe pertenecer a
$$
 [\max(x,b_{h-1-s})-R,\ \min(x,b_s)+R].
$$
Dentro de $[0,L]$ están ya todas las marcas periódicas posibles. Las de fuera no pueden entrar por los dos lados a la vez porque $R<L$. Sea $P_x$ el máximo de los recuentos en los dos lados del intervalo indicado. Bastan los representantes $D-v,D,D+v$.

Resultaría $k_x-1\le t-1\le1+P_x+E_x$. [El comprobador](../experiments/traslados.cpp) obtiene los siguientes datos.

| $m$ | $T$ | Exteriores con $k_x\le T$ | Mínimo $k_x$ | Máximo $P_x$ | Máximo $E_x$ | Máximo $P_x+E_x+2-k_x$ |
|---:|---:|---:|---:|---:|---:|---:|
| 185 | 30 | 209 | 26 | 5 | 19 | −8 |
| 481 | 86 | 2532 | 77 | 12 | 22 | −53 |
| 1127 | 200 | 3411 | 180 | 24 | 2 | −164 |

La última columna es negativa en los tres casos, lo que prueba la contradicción. La penúltima cuenta solo las posiciones anteriores a cada $x$ en el orden fijado.

## 4. Reproducción

Desde el directorio 005, con Python 3.15.3 y Apple Clang 21.0.0, sin dependencias, sin semillas y en un núcleo local

    python3 -B experiments/periodica.py
    c++ -std=c++20 -O3 -Wall -Wextra -pedantic experiments/traslados.cpp -o /tmp/ep155-traslados
    /tmp/ep155-traslados

Tiempos de control 2,2 y 11,1 segundos respectivamente, con límite de 45 segundos para el segundo. La construcción en C++ genera la regla directamente por la congruencia, comprueba los extremos y vuelve a comprobar el mínimo de $m-1$ marcas. Se usa aritmética entera. El producto al generar las marcas se ensancha a 64 bits. El resto de índices, sumas y posiciones está dentro del rango de 32 bits con signo en los tamaños de la tabla.

No hay límite por la izquierda ni por la derecha en el enunciado sobre $B$. Quedan abiertas la construcción de una sucesión infinita con esta rigidez y, para Erdős 155, la cuestión de los saltos de las longitudes óptimas sin restringir el modelo.

## 5. Cinco grupos de cortes

Las seis reglas de Ruzsa descritas en la sección 1 y el [ejemplo cúbico de 492 marcas](cubica.md) impiden a la vez todos los [cortes circulares](arcos.md) al borrar una marca interior y desplazar el prefijo en $P=L+j$, $j\ge1$, para ahorrar tres unidades. Esto incluye los dos índices extremos. La comprobación no usa las cotas de bajas del teorema.

Escribimos $A=(a_0,\dots,a_{m-1})$. Al borrar $a_i$ la condición de diámetro es $j\le a_{i+1}-a_{i-1}-3$. Sea $H$ el máximo de estos límites y $c=\lfloor m/5\rfloor$. Fijamos para cada grupo un prefijo de $u$ y un sufijo de $w$ marcas que siempre quedan a izquierda y derecha del corte respectivamente.

| Índice borrado | $u$ | $w$ | Límite para $j$ |
|---|---:|---:|---:|
| $1$ | $1$ | $m-c$ | $a_2-3$ |
| $2\le i<c$ | $2$ | $m-c$ | $H$ |
| $c\le i<m-c$ | $c$ | $c$ | $H$ |
| $m-c\le i\le m-3$ | $m-c$ | $2$ | $H$ |
| $m-2$ | $m-c$ | $1$ | $L-a_{m-3}-3$ |

Para cada entero $j$ desde 1 hasta ese límite, [el control](../experiments/extremos.py) encuentra una marca $x$ del prefijo y una $y$ del sufijo para las cuales $L+j+x-y$ es una diferencia positiva interna de uno de los dos bloques fijados. Esta diferencia también es la cruzada tras el traslado, lo que prueba la colisión.

    python3 -B experiments/extremos.py
    python3 -B experiments/cubica.py

El programa muestra el tamaño, $H$ y el número total de parejas $(i,j)$ que requerían exclusión. Las longitudes de dos huecos seguidos son al menos tres. El total es por tanto la suma de los límites exactos para cada índice.
