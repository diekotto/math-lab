# A3 · Comparar densidades con cotas racionales

21 de diciembre de 2026 · [Ruta A](../rutas/optimos.md) · [Código](../experiments/comparador.py) · [Revisión y reproducción](../review/2026-12-21-a3.md)

Para $k\ge1$ fijo queremos decidir qué lista o [patrón de A2](digitos.md) tiene mayor densidad $D$. Trabajamos con el fallo $\mu=1-D$, que queremos **minimizar**. La decisión puede ser «primera», «segunda», «empate» o «indeterminado». Un intervalo que toca el cero no demuestra un empate.

## 1. Qué se compara

Sea $Y$ el corte explícito, elevado como mínimo a $\lfloor\sqrt k\rfloor$. Salvo indicación expresa, los primos son impares. Para $p\le Y$ se conserva la partición real. Una pareja $i,j$ está junta cuando $2^d\equiv1\bmod p^2$, donde $d$ es $|a_i-a_j|$ para listas y $g_{ij}$ para patrones. El [lema de A2](digitos.md#4-qué-módulos-pueden-juntar-etiquetas) permite usar el mismo cálculo.

Cada bloque tiene peso uno entre los $p^2$ residuos y se incluye el vacío con peso $p^2$ menos el número de bloques ocupados. Las uniones se cuentan por máscaras de etiquetas, acumulando los pesos de las que coinciden. El histograma $h_j$ cuenta las tuplas que eliminan $j$ etiquetas. Debe cumplir

$$
\sum_j h_j=M=\prod_{p\le Y}p^2,\qquad
\sum_j jh_j=k\left(M-\prod_{p\le Y}(p^2-1)\right).
$$

La segunda igualdad cuenta los impactos por etiqueta. Ambas son necesarias, y todavía puede haber errores. Para certificar un testigo se recalcula la tabla entera.

Para $p>Y$ el **modelo relajado** trata cada etiqueta como un bloque individual. Queda al menos un residuo vacío porque $p^2>k$. Esta condición vale también si el corte solicitado era menor. La relajación favorece a la lista, pues [refinar solo reduce los fallos](digitos.md#5-de-las-particiones-a-la-densidad). Por tanto

- Una victoria estricta del modelo de A sobre el de B se traslada a las densidades reales si la cola de A es individual. B puede tener colisiones.
- Para trasladar un empate de histogramas hay que justificar ambas colas. Si las diferencias de todas las parejas coinciden entre los dos datos, las particiones coinciden directamente para todo primo.
- Sin esa justificación, sigue disponible la cota $h_k/M\le\mu\le h_k/M+(1-h_k/M)/Y$. Cuando queda alguna etiqueta, fijamos una de ellas antes de revelar los demás primos. Para fallar tiene que caer esa etiqueta, con probabilidad a lo sumo $\sum_{p>Y}p^{-2}\le1/Y$.

### Cómo se acredita una cola individual

Para cada $d>0$ distinto se comprueba que ningún $p>Y$ cumple $p^2\mid 2^d-1$. Se retiran todas las potencias de los primos explícitos. El cálculo de A5 conserva la prueba de A3 para los pares y aprovecha los órdenes para los impares.

- Para $d=2e$ usamos $(2^e-1)(2^e+1)$, dos factores impares coprimos. En cada uno se prueban los divisores impares desde 3.
- Para $d$ impar se toma, por cada divisor propio $t\mid d$, el máximo común divisor $w$ del resto actual con $2^t-1$. Se divide el resto por $w$, se comprueba que el resultado es coprimo con $w$ y se exige recursivamente el certificado de $t$ al mismo corte. Esto garantiza que cada trozo retirado es libre de cuadrados y que no repite ningún factor de los demás. Todo factor primo $p$ que queda al final tiene orden ordinario $d$ porque ningún divisor propio sirve. Así $d\mid p-1$ y, al ser $d$ impar, $2d\mid p-1$. Basta probar $1+2d,1+4d,\ldots$

Se prueban los divisores en orden creciente mientras su cubo no supere el resto. Si aparece dos veces se rechaza. Si aparece una, se divide. Un compuesto no puede dividir el resto después de haber retirado sus factores primos, todos ellos en la sucesión usada. Al salir quedan a lo sumo dos factores primos con multiplicidad. Basta descartar un cuadrado perfecto distinto de 1.

Por coste, el código de división de prueba se limita a $d\le128$ para $d$ par y $d\le87$ para $d$ impar. Superar ese límite deja la cola sin certificar en esta función. La [búsqueda por etapas](decision.md#2-búsqueda-sin-tener-que-construir-el-entero-gigante-de-a2) admite además la cota trivial de tamaño para diferencias arbitrarias. Para $Y=7$ hay una [prueba independiente en Lean](../lean/Erdos11/Cola109.lean) en todo el intervalo $1\le d\le109$. En 110 ya hay una colisión en 11.

## 2. Momentos

Sea $S$ el conjunto de primos posteriores al corte. Escribamos $F_m(S)$ para la probabilidad de que esos primos individuales eliminen $m$ etiquetas prefijadas, con $F_0=1$. Usaremos también conjuntos obtenidos al retirar de $S$ finitos primos. Para el modelo,

$$
L(h)=M\mu_{\rm mod}(h)=\sum_{j=0}^k h_j F_{k-j}(S).
$$

Si se revelan primero los primos de $S$, las etiquetas supervivientes, condicionadas a que queden $t$, son un subconjunto uniforme por simetría. Sean $w_t$ las probabilidades de esos tamaños. Por el [argumento de Rakhmanov](https://erdosproblemaday.com/submission/xrfmpb),

$$
L(h)=\sum_{t=0}^k \frac{w_t}{\binom{k}{t}} M_t(h),
\qquad M_t(h)=\sum_j h_j\binom jt.
$$

Cada $w_t$ es positivo. Basta asignar un primo distinto a cada una de las $k-t$ etiquetas que se quieren eliminar y pedir que todos los demás no eliminen ninguna. Cada condición finita tiene probabilidad positiva y, después de un corte $T>2k$ que contenga esos primos, la probabilidad de algún golpe es menor que $1/2$. El mismo argumento da $F_m>0$.

Por tanto el signo común de las diferencias de momentos, si hay alguna estricta, decide la comparación. La transformación es triangular con diagonal uno, así que la igualdad de todos los momentos equivale a igualdad de histogramas. La implicación inversa desde igualdad de densidades no se presupone.

## 3. Cocientes y diferencias con signo

Generalizamos la [cuenta de 25](optimo.md#2-cuánto-cuesta-una-novena-eliminación). Para $m\ge2$ y $p\in S$, sea $G_i=F_i(S\setminus\{p\})$. Por condicionamiento en $p$ y por la unión sobre el primo que elimina la última etiqueta,

$$
p^2 F_{m-1}(S)=(p^2-m+1)G_{m-1}+(m-1)G_{m-2},
\qquad F_m(S)\le \sum_{p\in S}G_{m-1}/p^2 .
$$

Si $G_{m-1}\le uG_{m-2}$, entonces $G_{m-1}/(p^2 F_{m-1})\le u/(p^2u+(m-1)(1-u))$. La inducción debe valer al retirar **cualquier** conjunto finito de primos. Usamos en cada paso todos los primos mayores que $Y$ para mayorar la suma, también los retirados.

Fijamos $N\ge\max(Y,2)$ y $u_0=1$. Una cota uniforme de $F_m/F_{m-1}$ es

$$
u_m=\min\left(1,\left\lceil\frac1N\right\rceil_*+
\sum_{Y<p\le N}\left\lceil\frac{u_{m-1}}
{p^2u_{m-1}+(m-1)(1-u_{m-1})}\right\rceil_*\right).
$$

Aquí $\lceil x\rceil_*$ redondea hacia arriba a múltiplos de $10^{-9}$. Para $m=1$ queda la cota de la unión. El sumando crece con $u_{m-1}$ y nunca excede $1/p^2$. Esto justifica el resto $1/N$ y el redondeo hacia fuera. Además $F_m\le F_{m-1}$.

Para $\delta_j=h_j-g_j$ sea $J$ el mayor índice con diferencia no nula. Empezamos con $a=b=\delta_0$. Para $j=1,\ldots,J$ reemplazamos

$$
a\gets\delta_j+\min(0,u_{k-j+1}a),\qquad
b\gets\delta_j+\max(0,u_{k-j+1}b).
$$

Por inducción, el intervalo encierra $\sum_{i\le j}\delta_i F_{k-i}/F_{k-j}$. Al pasar de $j-1$ a $j$ se multiplica el valor anterior por un cociente positivo a lo sumo $u_{k-j+1}$. El divisor final $F_{k-J}$ es positivo. Por eso $b<0$ certifica mayor densidad de la primera lista y $a>0$ de la segunda, bajo las condiciones de la sección 1. La misma cuenta admite pesos como $100h-46g$.

## 4. Si todavía se cruzan las cotas

Se pueden incorporar los primos individuales $Y<p\le N$ sin recorrer todas las tuplas. Con $j$ etiquetas ya eliminadas hay $p^2-k+j$ elecciones que no cambian su número y $k-j$ que lo aumentan en uno. Para cada primo,

$$
h'_j=(p^2-k+j)h_j+(k-j+1)h_{j-1},\qquad h_{-1}=0 .
$$

Es también la razón por la que se pueden reservar para el final todos los primos explícitos que de hecho actúen individualmente. Sea $H$ la tabla ampliada. Queda acotar

$$
\mu_{\rm mod}=\frac{\sum_{m=0}^k H_{k-m}F_m(p>N)}{\sum_j H_j}.
$$

### Cuánto pesa la cola

Escribimos $x_p=p^{-2}$, $T=\sum_{p>N}x_p$ y $Q=\sum_{p>N}x_p^2$. Para $s=2,4$,

$$
E_s=\zeta(s)\prod_{p\le N}(1-p^{-s})
=\prod_{p>N}(1-p^{-s})^{-1}.
$$

**Este producto finito incluye el 2.** La igualdad resulta de desarrollar las series geométricas y usar factorización única. Para $s=2$ obtenemos $w=F_1=1-1/E_2$. Para ambos exponentes,

$$
1-1/E_s\ \le\ \sum_{p>N}p^{-s}\ \le\ E_s-1.
$$

La izquierda es la cota de la unión y la derecha retiene los términos primos del producto expandido. Además $T\le1/N$.

Usamos sumas racionales hasta $N$ para $\zeta(s)$. Si $R_s$ es su resto, $a=1/(N+1/2)$ y $v=1/(4(N+1)^2)$, las cotas son

$$
\frac{a^3}3\frac{(1-v)^3}{1+v/3}\le R_4\le\frac{a^3}3,\qquad
a-\frac{R_4}{4(1-v)}\le R_2\le a-\frac{R_4}4.
$$

En efecto, para $j>N$ y $v_j=1/(4j^2)$,

$$
\frac{(j-1/2)^{-3}-(j+1/2)^{-3}}3
=\frac{1+v_j/3}{(1-v_j)^3}j^{-4},
\qquad
\frac1{j-1/2}-\frac1{j+1/2}=j^{-2}+\frac{j^{-4}}{4(1-v_j)}.
$$

Sumar y usar $0<v_j\le v$ da ambas relaciones. Los extremos de $1-1/E_s$ y el superior de $E_s-1$ se redondean hacia fuera a múltiplos de $N^{-6}$ para limitar el tamaño de las fracciones.

### Cuántas asignaciones se cuentan dos veces

Sea $B_m$ la suma de $\prod_{i=1}^m x_{p_i}$ sobre las tuplas ordenadas de $m$ primos **distintos** mayores que $N$. Es el número esperado de formas de asignar un primo que la elimine a cada una de $m$ etiquetas fijadas. Si una etiqueta recibe dos golpes, puede haber varias asignaciones para un mismo fallo.

Para $m\ge2$, pongamos $c=\binom m2$ y $b=1/(N+1)^2$. El peso de todas las tuplas, permitiendo repeticiones, es $T^m$. Cada igualdad entre dos posiciones pesa $QT^{m-2}$. La intersección de dos igualdades distintas pesa a lo sumo $bQT^{m-3}$. Si comparten una posición usamos $\sum x_p^3\le bQ$. Si son disjuntas usamos $Q^2\le bQT$. Por la unión y la primera corrección de Bonferroni,

$$
cQT^{m-2}-\binom c2 bQT^{m-3}\le T^m-B_m\le cQT^{m-2}.
$$

Para $m=2$ se omite la corrección y $B_2=T^2-Q$. Cortamos en cero cualquier cota inferior negativa de una masa. En la implementación se usan extremos inferiores para los términos positivos de una cota inferior y superiores para los que se restan, y al revés para la superior.

Para $m\ge1$ tenemos

$$
B_m-\frac m2 B_{m+1}\le F_m\le
\min\left(B_m,\ B_m-\frac m2 B_{m+1}+\frac{m^2}4 T^{m+2}\right).
$$

Para probarlo, trabajemos primero con finitos primos. Si las $m$ etiquetas reciben $n_1,\ldots,n_m$ golpes, hay $C=\prod_i n_i$ asignaciones. Si falta alguna, $C=0$. En caso de fallo completo sea $e=\sum_i(n_i-1)$ el número de golpes extra. Entonces

$$
C(1-e/2)\le1\le C(1-e/2+e(e-1)/4).
$$

Para $e=0,1$ hay igualdad. Para $e\ge2$ la izquierda no es positiva y el paréntesis derecho es al menos $1/2$, con $C\ge2$. En esperanza los tres términos $C,Ce,Ce(e-1)$ dan $B_m,m B_{m+1},m^2 B_{m+2}$, tomando cero cuando falta una etiqueta. Para los dos últimos se escogen, además de la asignación, uno o dos primos extra distintos y ordenados y cualquiera de las $m$ etiquetas para cada uno. Se usa $B_{m+2}\le T^{m+2}$ y se pasa al límite por convergencia de las sumas positivas.

En particular $w$ está entre $T-(T^2-Q)/2$ y esa cantidad más $T^3/4$. Una sustitución de las cotas ya obtenidas para $T,Q$ estrecha el intervalo de $T$ antes de calcular los $B_m$. Para $F_0$ se usa 1 y para $F_1$ el intervalo directo de $w$.

Si los intervalos de fallos se separan, el menor gana. Si ninguna prueba decide, devolvemos «indeterminado». Para modelos exactos con fallos distintos esta última prueba separa las densidades para algún $N$ suficientemente grande, pues $0\le F_m\le T^m\le 1/N$ para $m>0$. El procedimiento ejecutado usa un $N$ finito y no presupone que los fallos sean distintos.

## 5. Qué se recupera en 25

Para el [testigo A y la lista R del revisor](optimo.md) se comprueban todos los pares fuera de 7. El [certificado](../experiments/certifica25.py) da $u_{17}=7119126/10^9<1/140$ y $u_m<1/149$ para $18\le m\le25$. De las tablas se obtiene

$$
L(A)<112F_{17},\qquad L(R)>237F_{17},\qquad 100L(A)<46L(R).
$$

La tercera desigualdad usa la diferencia ponderada, conservando las cancelaciones. Las dos primeras recuperan los descartes de la [prueba de 25](optimo.md#2-cuánto-cuesta-una-novena-eliminación), incluso con 112 en lugar de 113. Una sola terna de nueve o más cuesta al menos $F_{16}>140F_{17}$. Conservamos la clasificación original, más amplia. En sus 1800 casos, A minimiza simultáneamente todos los momentos. Hay 37 histogramas distintos y los otros 36 pierden estrictamente en el modelo.

Con $N=4000$, la sección 4 y un [segundo cálculo por productos de Euler](../review/2026-12-21-a3.md#contraste-por-productos-de-euler) certifican

$$
0.4138617064 < \frac{1-D(A)}{1-D(R)} < 0.4138617067 .
$$

Es una reducción de entre el **58,61382933 % y el 58,61382936 % de los fallos**. No es un incremento de esa magnitud en la densidad de aciertos, que en ambas listas está muy cerca de uno. El comparador reutiliza la clasificación de rivales de 25. No proporciona una clasificación para 26 ni una prueba de terminación en todos los empates.
