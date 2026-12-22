# Separación logarítmica con enteros en Lean

Sea $1\le N_1<\cdots<N_t$ una selección cualquiera de fallos de paso tres. Usamos $h_j=N_t-N_{t-j+1}+2$. En [Lean](../lean/Erdos155.lean), `N 1` es el último fallo y `N j` el que empieza el tramo de $j$ fallos. Todas las desigualdades enmarcadas están probadas en Lean con enteros. Las interpretaciones asintóticas de (2) y (3) se hacen a mano.

## 1. Potencias de dos

Sea $u\ge1$ entero con $2\cdot4^u\le t+1$. Pongamos $T=4^u$, $j_i=T/2^i$ para $0\le i<u$. Entonces
$$
 \boxed{(4u-1)^2 T^2<6\sum_{i=0}^{u-1}4^i h_{j_i}.}               \tag{1}
$$
En particular
$$
 \boxed{\exists\,0\le i<u:\quad (4u-1)^2 j_i^2<6u h_{j_i}.}         \tag{2}
$$
La razón $h_{j_i}/j_i^2$ en (2) es mayor que $8u/3-4/3$. Para el mayor $u$ admisible este último umbral es $(4/(3\log 2))\log t+O(1)$. Hay solo $u$ tamaños que considerar.

Para cada $i$ ponemos $a=2^i$ y tomamos las filas $(d,j_i)$ con $a\le d<2a$. Son válidas porque $a\le j_i$ y los rangos no se repiten. Sean $Y=\sum(2j_i-d)$ y $K=\sum d h_{j_i}$ sumando sobre estas filas. Se cumple
$$
 2Y=4uT-4^u+2^u>(4u-1)T,\qquad
 2K=\sum_{i=0}^{u-1}(3\cdot4^i-2^i)h_{j_i}
     \le 3\sum_{i=0}^{u-1}4^i h_{j_i}.
$$
En efecto $2\sum_{d=a}^{2a-1}d=3a^2-a$ y los rangos cubren de 1 a $2^u-1$. Por [la desigualdad entera de los rangos](rangos.md), $2Y(2Y+1)\le4K$, lo que da (1). Si fallase (2), al multiplicar cada cota por $4^i$ y sumar se contradice (1).

## 2. Tamaños inversamente proporcionales al rango

También se puede conservar el coeficiente principal 2 de [la cota por ventanas](raiz.md) con una lista explícita de fracciones. Para enteros $1\le D\le T$, $D^2\le S$, $2T\le t+1$ ponemos
$$
 j_d=\min(T,\lfloor S/d\rfloor),\qquad
 Y=\sum_{d=1}^D(2j_d-d),\qquad
 Z=\sum_{d=1}^D d j_d^2 .
$$
Entonces
$$
 \boxed{\exists\,1\le d\le D:\quad Y^2 j_d^2<Z h_{j_d}.}          \tag{3}
$$
De hecho $d\le j_d$ y por la misma prueba $Y^2<\sum d h_{j_d}$. Si fallase (3), al multiplicar por $d$ y sumar se tendría $Z\sum d h_{j_d}\le Y^2 Z$, contradicción.

**Ejemplo verificado.** Para $t\ge127$, $T=64,S=128,D=10$ se tiene $Y^2=314721$, $Z=34967$, luego $Y^2-9Z=18>0$ y
$$
 \boxed{\exists\,j\in\{12,14,16,18,21,25,32,42,64\}:\quad h_j>9j^2.}
$$
No se sabe si hay 127 fallos. El [ejemplo de 25 y 100](rangos.md#1-prueba) deja dos únicos tamaños a cambio de exigir al menos 199 fallos.

**Interpretación asintótica.** Para $T=\lfloor(t+1)/2\rfloor$, $S=2T$ y $D=\lfloor\sqrt S\rfloor-1$, todos los tamaños de (3) son al menos $\lceil\sqrt t\rceil$ si $t$ es grande. Basta usar $k^2/(k-1)\ge k+1$ con $k=\lfloor\sqrt S\rfloor$. Si $H_D=\sum_{d=1}^D 1/d$, solo hay que truncar el primer tamaño de $S$ a $S/2$. El redondeo de los demás cuesta $O(D)$ en $Y$ y $O(SD)$ en $Z$. Por tanto
$$
 Y=2S(H_D-3/4)+O(\sqrt S),\qquad
 Z=S^2(H_D-3/4)+O(S^{3/2}).
$$
El cociente $Y^2/Z=2\log t+4\gamma_E-3+o(1)$ tiene el coeficiente 2, aunque su sumando constante es inferior al de la prueba con las cuentas de ventana. Aquí $\gamma_E$ es la constante de Euler.

## 3. Comprobación

Desde `lean/` se ejecuta `LEAN_NUM_THREADS=1 lake build` con Lean 4.37.1. [Bloques.lean](../lean/Erdos155/Bloques.lean) contiene la construcción de las filas y las identidades de sumas. En [el módulo de entrada](../lean/Erdos155.lean) los teoremas `sumaGeometrica`, `separacionGeometrica`, `separacionHiperbola` y `tramos127` aplican las desigualdades a la función extremal de Sidon. Sus listas de axiomas solo contienen `propext`, `Classical.choice` y `Quot.sound`. La prueba en Lean no depende de la construcción de las listas con distancias repetidas, de la cota con constante $2{,}262033\ldots$ ni de un programa externo de cálculo.
