# Cotas explícitas para las dos puntas

Sea $c=2\sqrt2/3$. De [los teoremas de cortes](huecos.md) se deduce, sin umbral asintótico,
$$
\begin{aligned}
 F(N)&<\sqrt{N-1}+c(N-1)^{1/4}+4/9 &&(N\ge2),\\
 F(N+h)-F(N)&<\sqrt{(h-1)/2}+c((h-1)/2)^{1/4}+4/9
 &&(N\ge1,\ 2\le h\le N+1). \tag{1}
\end{aligned}
$$
La primera fórmula con $N$ en vez de $N-1$ vale también para $N=1$. La segunda con $h$ en vez de $h-1$ cubre $h=1$. La [cota efectiva de un quinto](efectiva.md) es más fuerte cuando su argumento es al menos $2^{22}$. La [cota asintótica](incrementos.md) hace que el último sumando tienda a cero. [Umaru](../literature.md#cardinalidad-y-tercer-término) tiene una verificación formal con el sumando $4/9$ para el argumento $N$ desde $10^7$, y Voskresenskii la extiende en Lean a todo $N\ge0$. Lo propio aquí es solo usar $N-1$ como argumento, con desigualdad estricta, y la versión para incrementos. La presente prueba de (1) es analítica.

Para la primera fórmula se toma una regla óptima de $F(N)\ge2$ marcas. Para la segunda, en una regla óptima de $F(N+h)$ marcas los primeros y los últimos $h$ enteros contienen al menos $d=F(N+h)-F(N)$ marcas cada uno. Compartirán a lo sumo un entero. Si $d\ge2$ elegimos $d$ marcas en cada uno y usamos el teorema 2 con $p=2$, $\gamma=1$. Las dos listas de diferencias son disjuntas porque ningún par está en ambos lados. Si $d\le1$ basta que $(h-1)/2\ge1/2$. Un solo paso de $F$ siempre vale cero o uno.

## Separación de fallos

Sean $1\le N_1<\cdots<N_t$ fallos de paso tres, $t\ge1$ y $F(N_1)\ge2t-1$. Escribimos $L=N_t-N_1$. Entonces
$$
 L>2\left(2t-c\sqrt{2t-2/9}\right)^2-2 . \tag{2}
$$
La forma expandida del lado derecho empieza por $8t^2-(32/3)t^{3/2}+(32/9)t$. [La prueba por traslaciones](traslaciones.md) mejora el coeficiente lineal a $64/9$ con resto asintótico. La [cota de un quinto](efectiva.md) tiene también mejor coeficiente para $t\ge1046$. Para dos, tres y cuatro siguen siendo preferibles los mínimos [12, 35](separacion.md) y [71](cuatro.md).

Por [los umbrales](separacion.md#umbrales), el último fallo tiene índice final $m=F(N_t)+2\ge F(N_1)+2t\ge4t-1$. Si $m_1=F(N_1)+2$, entonces $m-2t+1\ge m_1-1$, y
$$
 J_m-J_{m-2t+1}\le N_t+3-(N_1+1)=L+2 .
$$
Al borrar las primeras $2t-1$ marcas del óptimo final, el diámetro restante es al menos $J_{m-2t+1}-1$. Por tanto el diámetro de las primeras $2t$ marcas es a lo sumo $L+2$. Lo mismo vale en la otra punta. Las dos listas de $2t$ marcas comparten a lo sumo una marca. La cota de diámetros máximos da (2).

## Cuánto pueden ocupar los huecos de los extremos

De esas dos listas se pueden elegir cualesquiera $0\le j<4t-2$ huecos, incluso todos del mismo lado si caben. Al cortar en ellos quedan $p=j+2$ listas, con $4t$ marcas en total contando en cada lista su propia copia de una eventual marca compartida. Sus pares siguen siendo disjuntos. Si $G_j$ es la suma de los huecos elegidos, el teorema 1 implica
$$
 G_j <2(L+2)-4t\left(\sqrt{4t}-\sqrt{j+17/9}\right)^2 . \tag{3}
$$
En particular, si $L=8t^2-(32/3)t^{3/2}+o(t^{3/2})$, cada hueco de esas dos puntas mide como máximo
$$
 \left(\frac{16\sqrt{26}-64}{3}+o(1)\right)t^{3/2}.
$$
Son condiciones necesarias sobre el último óptimo. No exigen que huecos de ese tamaño existan, ni excluyen fallos aislados.

## Controles

En `python3 experiments/puntas.py` se enumeran todos los conjuntos de Sidon no vacíos en intervalos hasta 14. Se comprueban las dos desigualdades estrictas por cuadrados racionales en cada partición en bloques consecutivos que les corresponde. Se prueban aparte las dos puntas solapadas en una marca y (1) para los máximos y sus diferencias. El certificado del perfil se reproduce con `python3 experiments/perfil.py`.
