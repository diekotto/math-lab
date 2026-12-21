# Dos y tres fallos con k = 3

**Proposición.** Sean $1\le N_1<N_2<N_3$ enteros tales que $F(N_i+3)\ge F(N_i)+2$. Entonces $N_3-N_1\ge35$. Para dos fallos se obtiene $N_2-N_1\ge12$ sin exigir que haya un tercero.

El argumento de umbrales sigue a [Yu, teorema 1, ecuaciones (1), (2) y (6)](../literature.md). La diferencia está en aplicar a seis marcas la condición de los dos huecos forzados. El mínimo de la tabla de [dos reglas sin esta condición](https://oeis.org/A010895) solo daría $34-2=32$.

## Umbrales

$J_m$ es el menor tamaño del intervalo que admite $m$ marcas. Para $m\ge3$, borrando por separado el primer y el último punto de un óptimo se ve que los dos huecos exteriores son como máximo $J_m-J_{m-1}$. Al ser enteros positivos distintos, el salto es al menos 2. Como $F(1)=1$, un fallo en $N\ge1$ exige exactamente dos umbrales en $[N+1,N+3]$, necesariamente
$$
J_{m-1}=N+1,\qquad J_m=N+3,\qquad m=F(N)+2.
$$
Y a la inversa, esas dos igualdades de umbrales bastan. Los extremos de cualquier óptimo de $m$ marcas tienen huecos 1 y 2, en algún orden.

Para cubrir los índices pequeños sea $L_j=J_j-1$. Contar distancias da $L_j\ge\binom j2$. Las reglas
$$
(0,1,3),\ (0,1,4,6),\ (0,1,4,10,12),\ (0,1,4,10,12,17)
$$
dan $L_3\le3$, $L_4\le6$, $L_5\le12$ y $L_6\le17$. Luego $L_j-L_{j-1}\ge3$ para $4\le j\le7$. El fallo de índice final 3 es $N=1$. Todo otro fallo tiene índice final al menos 8.

Los índices finales de dos fallos distintos aumentan al menos en dos. Si fueran consecutivos, $J_m-J_{m-2}=4$ para el segundo. Los primeros y últimos tríos de su óptimo tendrían diámetro a lo sumo 4, al borrar dos marcas de un lado o del otro. Darían seis distancias positivas distintas en $[1,4]$, imposible.

## Recortes

Para $t=2,3$ fallos, sea $m$ el índice final del último y $r=2t-1$. El primer índice final es a lo sumo $m-r+1$, así que
$$
J_m-J_{m-r}\le N_t-N_1+2.
$$
Si $N_1=1$, los índices del segundo y del eventual tercero son al menos 8 y 10. De $N= L_m-2$ obtenemos $N_2\ge26$ y $N_3\ge43$, suficiente. En adelante $N_1>1$. Tenemos $m\ge 8+2(t-1)\ge2r+1$. En el óptimo final orientamos la regla con hueco 1 a la izquierda. Llamemos $a_i,b_i$ a las distancias desde cada extremo hasta la marca situada $i$ posiciones hacia dentro, para $0\le i\le r$. Las dos listas empiezan por $(0,1)$ y $(0,2)$. Los dos grupos comparten como mucho una marca, nunca un par. Todas sus diferencias internas positivas son por tanto distintas en conjunto.

Borrando $i$ marcas por la izquierda y $s-i$ por la derecha quedan $m-s$ marcas, de donde
$$
C_s=\max_{0\le i\le s}(a_i+b_{s-i})\le J_m-J_{m-s}\quad (1\le s\le r).
$$
En particular $\max(a_r,b_r)\le C_r$. Para $r=3$ el mínimo de $\max(a_r,b_r)$ bajo las condiciones de diferencias y huecos es 14. Para $r=5$ es 37. Al restar 2 obtenemos 12 y 35.

## Verificación finita

Desde la carpeta 005, con Python 3.15.3 y sin dependencias, ejecutar

```bash
python3 experiments/tanteo.py
python3 experiments/alternos.py
```

Con cuatro marcas y tope 14 hay dos pares, ambos de máximo 14. Con seis marcas y tope 37 hay once, todos de máximo 37. Los topes incluyen todos los posibles contraejemplos. Tras orientar, los índices de las marcas y el orden creciente fijan de forma única ambas listas.

1. [Tanteo](../experiments/tanteo.py) recorre todas las colas crecientes. La máscara tiene tantos bits activos como pares si y solo si no hay repetición interna. Se descarta el hueco del extremo opuesto, que siempre será incompatible. El cruce comprueba la disjunción de las máscaras. [Recuentos](../ficha.md).
2. [Contraste](../experiments/alternos.py) alterna los dos lados empezando por sus dos primeras marcas. Añadir una marca nueva genera distancias diferentes entre sí porque las marcas anteriores son distintas. Solo se poda una repetición con las ya usadas. Toda pareja admisible pasa por todos sus prefijos, que son admisibles. Se comprueban tanto el mínimo como el número de parejas.

## Límite del modelo de recortes

Supongamos índices finales $m-4,m-2,m$ y separaciones $p=N_2-N_1$, $q=N_3-N_2$. Los cinco límites sucesivos para $C_s$ son $(2,q,q+2,p+q,p+q+2)$. Para $p=16,q=19$ sirve
$$
a=(0,1,4,15,31,37),\qquad b=(0,2,9,21,26,34).
$$
Se obtiene $(2,9,21,31,37)$. Para el fallo intermedio con separación 16 sirven $(0,1,6,14)$ y $(0,2,9,12)$ con $(2,9,14)$. Incluso los recortes mixtos descritos no bastan para elevar 35. Son perfiles necesarios. No se afirma que haya reglas óptimas que los realicen, ni que llegue a haber tres fallos.

## Si la amplitud es 35

Necesariamente $J_m-J_{m-5}=37$, y la monotonía estricta de los umbrales fuerza los índices $m-4,m-2,m$. Entre los once pares del [contraste](../experiments/alternos.py), $C_3\ge17$, así que $q\ge15$. Este mínimo para $q$ se alcanza en los recortes con $a=(0,1,5,11,23,37)$ y $b=(0,2,9,17,30,33)$, para los que $C=(2,9,17,30,37)$ y $p=20$. El mismo perfil de cuatro marcas del ejemplo anterior sirve para el fallo intermedio.
