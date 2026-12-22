# Antes de cinco fallos de amplitud 122

**Proposición.** Sean $N_1<\cdots<N_5$ fallos de paso tres con $N_5-N_1=122$. Si $N_0$ es cualquier fallo anterior a $N_1$, entonces
$$
N_1-N_0\ge134,\qquad N_5-N_0\ge256.
$$
Hay al menos un fallo anterior, pues $N=1$ lo es y $N_1>1$. Además, para $k=F(N_1)+2$,
$$
G_{k-1}-G_{k-2}\ge103,\qquad G_{k-1}-G_{k-3}\ge134.
$$
Aquí $G_j=J_j-1$. Es una condición sobre los umbrales precedentes. Estos resultados no afirman que ocurra la igualdad de [los cinco fallos](cinco.md#ampliación-y-clasificación-de-la-igualdad).

## Tener suficientes marcas

Ya sabemos que $k\ge11$. De la cota $3G_j\ge(2j-3)(j-1)+3$ por diferencias de rangos uno y dos salen, para $j=11,12,13,14$, las cotas inferiores $65,78,93,110$. Las siguientes reglas de $j-1$ marcas tienen diámetros $55,72,85,106$ respectivamente. Solo se necesita comprobar las diferencias. Los valores figuran también en la [tabla de reglas de Golomb](https://mathworld.wolfram.com/GolombRuler.html).
$$
\begin{gathered}
 (0,1,6,10,23,26,34,41,53,55),\\
 (0,1,4,13,28,33,47,54,64,70,72),\\
 (0,2,6,24,29,40,43,55,68,75,76,85),\\
 (0,2,5,25,37,43,59,70,85,89,98,99,106).
\end{gathered}
$$
Por tanto ninguno de esos cuatro saltos es dos y $k\ge15$. El último óptimo tiene $m=k+8\ge23$ marcas. Las doce primeras y las doce últimas comparten a lo sumo una.

## Dos prolongaciones

Las puntas forzadas de diez marcas, orientadas hacia dentro, son
$$
a=(0,1,5,32,52,70,100,111,114,124),\quad
b=(0,2,8,17,42,63,75,91,98,120).
$$
Sea $U$ el conjunto de sus 90 diferencias internas. Entre ellas están las de 1 a 18. Cualquier marca $x$ que se añada al final de una lista $t$ exige $(x-t)\cap U=\varnothing$ y hay que descartar también las repeticiones entre nuevas diferencias.

**Una más.** Si ambos diámetros fueran menores que 227, solo quedaría $a_{10}=208$ y $b_{10}\in\{206,213,224,225\}$. En esos cuatro casos se repite respectivamente 108, 138, 207 o 208. Luego $C_{10}\ge227$.

**Dos más.** Si ambos diámetros fueran menores que 258, los nuevos huecos de al menos 19 dan $a_{10},b_{10}\le238$. En la izquierda solo es posible 208 y a continuación 245 o 251. En la derecha, tras imponer 208 en la izquierda, queda $b_{10}\in\{227,235,237\}$. Las únicas continuaciones compatibles dentro de la derecha y con $U$ son las cuatro columnas de la tabla. Cada entrada es una distancia que se repite entre las dos puntas.

| Cola izquierda | 227, 246 | 227, 253 | 235, 254 | 237, 256 |
|---|---|---|---|---|
| 208, 245 | 244 | 245 | 193 | 193 |
| 208, 251 | 219 | 219 | 137 | 181 |

Así $C_{11}\ge258$. El [control por combinaciones](../experiments/anteriores.py) enumera independientemente las colas de cada lado hasta 258 incluido y las cruza por disjunción. Con una marca más hay 16 y 25 opciones y 124 parejas. Con dos hay 4 y 18 opciones y una sola pareja, formada por $(208,258)$ y $(227,246)$. En ella se alcanzan a la vez ambos mínimos para los recortes $C_{10}$ y $C_{11}$. Ejecutar `python3 -B experiments/anteriores.py` en 005.

## Umbrales

Por los recortes, $G_m-G_{m-j}\ge C_j$ para $j=10,11$. Como $G_m-G_{k-1}=124$, se obtienen las diferencias $227-124=103$ y $258-124=134$ del enunciado. Si existe $N_0$, su índice final $m_0$ satisface $m_0\le k-2$. Por tanto
$$
N_0=G_{m_0-1}\le G_{k-3}\le G_{k-1}-134=N_1-134.
$$
La segunda separación sale al sumar 122. Si $N_1-N_0=134$, la monotonía estricta fuerza $m_0=k-2$ y $C_{11}=258$. La única prolongación posible es entonces la indicada arriba. En ese caso $G_{k-2}=N_0+2$ y $G_{k-1}-G_{k-2}=132$. No se afirma que exista tal selección de seis fallos.
