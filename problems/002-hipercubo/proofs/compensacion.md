# Cuadrados pares que no se compensan

**Proposición.** Para cada vértice $x$ del cubo contemos con signo sus cuadrados pares. Suman uno los vacíos y los de dos lados contiguos si $x$ toca exactamente uno de ellos. Restan uno los de dos lados opuestos y los de dos lados contiguos si $x$ toca ambos o ninguno. Sea $c_x$ el resultado. En un subgrafo de $Q_9$ sin cuadrados completos, para **cada** clase de paridad $P$ se tiene

$$\sum_{x\in P}|c_x|\ \ge\ \begin{cases}
8 &\text{con 1533 aristas},\\
12 &\text{con 1534 aristas}.
\end{cases}$$

En particular, aunque haya centenares de cuadrados pares, basta que se compensen en una clase para descartar una mejora de 1532. El [ejemplo de 1528 aristas](../paper/balance.py) tiene 320 cuadrados pares entre las nueve direcciones y $c=0$ en todos los vértices. La cota es sobre la suma de valores absolutos, que puede incluir varias unidades en un vértice. La prueba usa la [cota de 682 en ocho dimensiones](../literature.md#pregunta-y-cotas).

## 1. Los grados determinan la suma

Sea $M$ la matriz simétrica con signos positivos en las aristas elegidas y negativos en las ausentes, y ceros fuera de las aristas del cubo. Escribamos $y_x=6-d_x$ y $\Delta=1536-m$, para $m$ aristas. La suma de $y$ en cada paridad vale $\Delta$. Los dos caminos de longitud dos que unen los extremos de una diagonal se cancelan en un cuadrado impar. En un cuadrado par dan exactamente dos veces la contribución indicada. Como $M\mathbf1=3\mathbf1-2y$,

$$c=(M^2-9I)\mathbf1/2=-(3I+M)y.$$

Fijemos $P$ y llamemos $Q$ a la otra clase de paridad. Con $a=\sum_Q y_x^2$, $L=\sum_P |c_x|$ y $N=\sum_P\max(0,-c_x)$ tenemos

$$\sum_P c_x=2a-6\Delta,\qquad L=2N+2a-6\Delta.\tag{1}$$

En particular $L$ es par y $a\equiv\Delta\bmod2$. Para $T=\{x\in Q:3\nmid y_x\}$ y $t=|T|$ se cumple $t\le a$, $t\equiv a\bmod3$. Cada vértice con exactamente un vecino en $T$ aporta al menos uno a $L$, por reducción módulo tres.

También usaremos una desigualdad de posición. Para **cualquier** origen $o$, con $|x|$ la distancia a él,

$$\sum_x |x|y_x\ge\Delta+12.\tag{2}$$

En efecto, sean $p_i$ las aristas en la dirección $i$ y $A_i,B_i$ los tamaños de las caras lejana y próxima al origen. La suma de $y$ en la lejana es $1536-2A_i-p_i\ge172-p_i$. Al sumar sobre $i$ sale (2).

## 2. Vecinos únicos de un conjunto de una paridad

**Lema.** En $Q_n$, $t$ puntos de una misma paridad tienen al menos $t(n-t)$ vértices con exactamente un vecino entre ellos.

Se procede por inducción desde $n=0$. Si una dirección divide el conjunto en partes de tamaños $b,d\ge2$, se pueden perder como mucho $d$ vecinos únicos de la primera cara y $b$ de la segunda. Así hay al menos

$$b(n-1-b)+d(n-1-d)-t=t(n-t)+2bd-2t.\tag{3}$$

Si ninguna dirección sirve, traslademos a cero los bits mayoritarios. Los soportes de los puntos son disjuntos. De las $nt$ incidencias con sus vecinos, como mucho $t^2$ llegan a vecinos repetidos. En paridad impar solo las $k$ unidades pueden compartir vecinos, y gastan a lo sumo $k+k(k-1)=k^2$ incidencias entre cero y las parejas. En paridad par solo pueden compartir vecinos el cero y los puntos de peso dos, gastando a lo sumo $4(t-1)\le t^2$ para $t>0$. Esto prueba el lema, incluido el caso inmediato de conjunto vacío.

En dimensión nueve, para $t=8,9$, salvo que todos sean vecinos de un mismo origen, se obtienen respectivamente al menos 16 y 10 vecinos únicos. En (3) se toma el mínimo en $b=2$ o $d=2$. Sin tal partición, en el caso impar bastan $k\le t-1$ y en el par los $4(t-1)$ anteriores.

## 3. Con 1533 aristas

Si $L\le6$, por (1) y la paridad de $a$ solo caben $a=7,9,11$. Para $1\le t\le8$ el lema da al menos ocho. Por congruencia y tamaño quedan tres posibilidades.

**$t=0$.** Se tiene $a=9$ y en $Q$ hay un único peso 3. Lo tomamos de origen. En $P$, $y$ difiere de $-M e_o$ en un vector de suma cero y norma $\ell^1$ a lo sumo dos, por (1) y la fórmula de $c$. La columna con signo cambiado aporta tres a (2). El vector adicional aporta a lo sumo $9-1=8$, insuficiente.

**$t=9$.** Son nueve pesos unitarios en los vecinos de un origen, por el lema. Aportan tres a (2). En la capa de peso dos cada unidad positiva de $y$ cuesta al menos una en $N$, pues $|(My)_x|\le2$. En las capas de peso cuatro, seis u ocho cuesta tres. Como $N=L/2\le3$, en $P$ se aporta a lo sumo $8N/3\le8$ a (2), imposible.

**$t=11$.** Si una dirección da un lado menor de tamaño $b=3,4,5$, solo ese lado ya asegura $b(8-b)-(11-b)\ge7$ vecinos únicos. Si no, tras trasladar a cero los bits mayoritarios, cada bit aparece a lo sumo dos veces. El peso total es a lo sumo 18. La paridad par exigiría al menos veinte. En paridad impar hay dos o tres puntos de peso al menos tres y los demás son unidades. Cada punto pesado tiene al menos seis vecinos de peso al menos cuatro. Puede compartir a lo sumo dos con cada otro punto pesado. Se obtienen al menos ocho vecinos únicos si hay dos puntos pesados y al menos seis si hay tres. En este último caso el peso total mínimo es 17, así que los tres son ternas. Solo faltan dos unidades y dos ternas a distancia dos deben compartir precisamente los dos bits de esas unidades ausentes. A lo sumo una pareja de ternas puede hacerlo, y quedan al menos $18-4=14$ vecinos únicos.

## 4. Con 1534 aristas

Si $L\le10$, entonces $a\in\{2,4,6,8,10\}$. El lema excluye $2\le t\le7$. Como los pesos en $Q$ suman dos, $t$ no es cero. Las únicas parejas $(a,t)$ que quedan son $(4,1),(8,8),(10,1),(10,10)$.

**$(4,1)$.** En $Q$ solo hay un peso dos. Sus nueve vecinos aportan al menos uno cada uno a $L$. Fuera de ellos, un peso no nulo en $P$ costaría al menos tres más. Tomando el peso dos como origen, la suma en (2) sería solo dos.

**$(8,8)$.** Son ocho pesos unitarios vecinos de un mismo origen. Los ocho vecinos únicos del conjunto están a distancia dos del origen. No puede haber ningún peso en $P$ a distancia mayor, pues costaría tres más en $L$. Como $y_o\ge-3$, el lado izquierdo de (2) es a lo sumo $2+2(2+3)=12$.

**$(10,1)$.** En $Q$ hay un peso tres en el origen y un peso menos uno en $v$. Por (1), $N\le1$. En $P$ tenemos

$$y=-M e_o+(M e_v-c)/3.$$

El último término es entero y no puede tener entradas positivas, pues exigirían $c_x\le-2$. El primer término aporta tres a (2) y en $Q$ la aportación es negativa.

**$(10,10)$.** Los pesos son unitarios y $N\le1$. Si una dirección da un lado menor de tamaño tres, cuatro o cinco, (3) asegura al menos doce vecinos únicos. Tras trasladar a cero los bits mayoritarios cada bit aparece a lo sumo dos veces. En paridad par el único perfil posible es cero y nueve parejas, con cada bit usado dos veces. De las $9\cdot7$ incidencias de parejas con ternas, como mucho $2\cdot9$ llegan a ternas repetidas, pues hay nueve pares de parejas con un bit común.

En paridad impar hay $h$ puntos de peso al menos tres y $10-h$ unidades, con $1\le h\le4$ porque el peso total es a lo sumo 18. Si $h\ge2$, hay al menos $6h$ incidencias de los puntos pesados con vecinos de peso al menos cuatro. Dos puntos pesados a distancia dos comparten al menos dos bits, necesariamente de las $h-1$ unidades ausentes. Cada bit se usa a lo sumo dos veces. Para $h=2$ no pueden compartir vecinos, y para $h=3,4$ a lo sumo una pareja puede hacerlo. Siempre quedan al menos doce vecinos únicos.

Quedan las nueve unidades y un punto $v$ de peso al menos tres. Todo peso positivo en $P$ necesita al menos dos vecinos en $T$, pues $N\le1$. Fuera del origen esto solo es posible a distancia dos. Si $|v|=3$, sus tres parejas pueden tener tres vecinos en $T$. En los demás puntos de peso dos hay solo dos y cada unidad positiva cuesta al menos uno en $N$. El total positivo en esa capa es a lo sumo $3+N$, pues cada unidad adicional en una pareja de $v$ cuesta tres. En (2) se llega a lo sumo a $2+2+2(3+N)\le12$. Si $|v|\ge5$, todas las parejas cuestan al menos una unidad por peso positivo y el total en (2) es a lo sumo $2+8+2N\le12$. Ambas cotas contradicen (2).

[Revisión y controles](../review/2026-12-19-compensacion.md).
