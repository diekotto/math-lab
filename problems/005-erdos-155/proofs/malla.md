# Familias de seis y siete marcas

Sea $\lambda_n(U)=1-\binom n2 B_n(U)/U$ con la [notación del límite](limite.md). Los certificados de malla de paso $1/70$ dan las dos filas siguientes. Todas las fracciones son exactas.

| $n$ | Cota inferior para todo $U$ | Cota superior del límite | Intervalo exterior para el límite |
|---|---|---|---|
| 6 | $1565533/69999979$ | $3478316242/118333333357$ | $(0.022364,0.029395)$ |
| 7 | $1577801/24999995$ | $7095609197/101428571459$ | $(0.063112,0.069957)$ |

Incluso las dos cotas inferiores superan las de [Ma y Yi, §§3 y 5](https://arxiv.org/pdf/2608.13739#page=7), los [óptimos de los dos programas límite de Shearer](comparacion.md) y el [límite de las restricciones de Fourier agregadas](frecuencias.md). La cota superior asegura la existencia de familias con pérdida menor para todo diámetro suficientemente grande, sin exhibir una familia óptima para cada diámetro.

## Prueba asistida por ordenador

El [archivo de costes](../experiments/malla-dual.txt) contiene dos filas de 71 enteros $w_0,\ldots,w_{70}$, por orden de $n$. El [comprobador de mínimos](../experiments/malla.cpp) fija la marca 0 y recorre sucesivamente todos los enteros desde la última marca, incluida, hasta 70. Al añadir una marca suma su coste frente a todas las anteriores. Así cada lista con empates se visita una sola vez y cada par se cuenta exactamente cuando se añade su segundo extremo. Los costes admitidos son como máximo $10^7$ por par y hay hasta 21 pares. La suma cabe en un entero con signo de 32 bits. Se comprueba que las cuentas coinciden con $\binom{70+n-1}{n-1}$.

| $n$ | Listas | Mínimo $m$ | Masa $P$ | Escala $L$ |
|---|---|---|---|---|
| 6 | 17259390 | 9999997 | 45942006846 | 10000000002 |
| 7 | 218618940 | 9999998 | 31444320754 | 10000000003 |

Dividir los costes por $m$ da un certificado dual. Por (2) y (3) de la [prueba del límite](limite.md), para todo $U$,
$$
        B_n(U)/U\le\alpha_n\le \frac{2\sum w_j-w_0-w_{70}}{140m}.
$$

En [seis marcas](../experiments/malla-6.txt) y [siete marcas](../experiments/malla-7.txt), cada fila contiene el peso entero y las $n$ marcas de una lista. La masa $P$ es la suma de los pesos. Si $C_j$ es la suma ponderada de las multiplicidades de distancia $j$, tomar $L=\max(2C_0,C_1,\ldots,C_{70})$. Al dividir por $L$ se cumplen las capacidades de la construcción por desplazamientos, que admite uno en la fila 70. Así
$$
                         \alpha_n\ge P/(71L).
$$
En ambos certificados $C_j<L$ para $1\le j\le n-1$. Se puede aumentar $P$ en $1/6$ añadiendo la lista $0,1,\ldots,n-1$, pues $(n-j)/6\le1$ para cada una de esas distancias. Por tanto $\alpha_n>P/(71L)$. Restar de uno las dos cotas multiplicadas por $\binom n2$ en el sentido que corresponde da los intervalos de la tabla.

## Cota inferior directa para diámetro finito

Esta segunda prueba del revisor prescinde del teorema de emparejamientos y da una corrección positiva. Sea $q$ la interpolación lineal de los pesos $q(j/70)=w_j$. Con el [redondeo común](limite.md#2-cota-superior-por-redondeo-común) aplicado a cada regla, la esperanza del coste de un par de distancia $d$ es $q(d/U)$. Por tanto
$$
             m B_n(U)\le\sum_{d=1}^U q(d/U).
$$
Sean $E=w_0-w_{70}$, $\Delta_j=w_{j+1}-2w_j+w_{j-1}$, $D=\sum_{j=1}^{69}\max(0,\Delta_j)$ y $r_j=\{jU/70\}$. Se cumple exactamente
$$
 \sum_{d=1}^U q(d/U)=U\int_0^1q(t)\,dt-\frac E2+
           \frac{70}{2U}\sum_{j=1}^{69}\Delta_j r_j(1-r_j).
$$
La suma trapezoidal es exacta para la parte afín. Para cada término $70\Delta_j(t-j/70)_+$ el único error procede de la celda que contiene el cambio de pendiente. Su área es la de un triángulo de base $1/U$ y altura $70\Delta_j r_j(1-r_j)/U$ con signo. Para pasar a la suma de extremos derechos hay que añadir $(w_{70}-w_0)/2$.

Para $U\ge s=\binom n2$ el término a restar de $U\int q$ es al menos $E/2-70D/(8s)$. Usando los valores $(E,D)=(1026848,110464)$ y $(846390,98013)$ resulta $1346960/3$ y $1529425/4$, respectivamente. Se puede sumar a las dos cotas inferiores de la tabla
$$
             \frac{6734800}{9999997\,U},\qquad
             \frac{32117925}{39999992\,U},
$$
respectivamente. Para $1\le U<s$ basta que $\lambda_n(U)=1$.

## Reproducción

Desde el directorio de la partida, ejecutar `python3 -B experiments/malla.py`. Requiere Python 3.10 o posterior, compilador `c++` de C++20 y la biblioteca estándar. Prueba local con Python 3.15.3 y Apple Clang 21.0.0, unos cuatro segundos. El [controlador](../experiments/malla.py) compila en una carpeta temporal con límite de un minuto, da otros dos minutos al recorrido y calcula las fracciones con enteros. Las entradas son certificados. No se necesita un optimizador para comprobarlas.

Para obtener los datos se usó generación de restricciones en un programa lineal temporal de 71 costes. En cada iteración se añadía por cada último índice una lista de coste mínimo si quedaba por debajo de uno. Se optimizaron por separado los pesos de la fila 70 iguales a $1/2$ y a 1. Se redondearon los costes a unidades de $10^{-7}$ y las masas a unidades de $10^{-10}$. Solo las desigualdades comprobadas tras el redondeo intervienen en el teorema. No se requiere optimalidad numérica.
