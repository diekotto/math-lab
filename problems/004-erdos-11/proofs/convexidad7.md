# A5 · Optimización exacta en el corte en 7 y óptimos globales de 38 a 43

[Casos de 1 a 37](finalistas.md) · [Separación](separacion.md) · [Optimizador](../experiments/convexidad7.py) · [Listas y segunda prueba](../experiments/contraste43.py)

**Resultado asistido por ordenador.** Para $38\le k\le43$ el [generador](../experiments/construye7.py) produce una lista de $k$ exponentes globalmente óptima. Empatar equivale a reproducir el histograma ganador por 9, 25 y 49 y no tener colisiones en los primos posteriores. Junto con los casos anteriores, las consecutivas son óptimas exactamente en $1,\ldots,24$, 30, 36, 42 y 43 dentro del intervalo comprobado.

**Alcance del algoritmo.** En el modelo con cola individual desde 11 el procedimiento de las secciones 1 a 3 determina el único histograma máximo para todo $1\le k\le120$. Termina por finitud, sin garantía de coste práctico. La prueba para los tamaños nuevos requiere además testigos con la cola correcta. No se afirma que existan en ese modelo para todos los tamaños. Desde 111 es imposible.

## 1. De la densidad al coste entero

Usamos la misma organización en seis celdas, dos filas P y tres columnas Q de la [prueba anterior](finalistas.md#1-qué-se-minimiza). Escribimos $w_j=f_{k-j}$ con los enteros del [certificado de separación](separacion.md). El coste $L(h)=\sum_j w_jh_j$ ordena exactamente las densidades de fallo del modelo, incluidos los empates. El optimizador exige que $w$ sea positivo, estrictamente creciente y convexo. Esto se puede verificar una sola vez en el vector completo. Aunque los pesos no son los fallos reales, su orden es suficiente para **todas** las comparaciones de histogramas completos.

La referencia inicial es el coste $L_0$ de las consecutivas. Sean $J$ el mayor índice con $w_J\le L_0$ y $m=k-J$. Si $m>0$ fijamos

$$
U=J-1-\mathbf1_{\{m\ge21\ \text{o}\ (m+1)w_J>L_0\}} .
$$

Las [cotas para celdas y bloques](finalistas.md#2-tres-límites-para-descartar-rivales) vuelven a aplicarse, esta vez con coste entero. Ninguna unión de una celda con un bloque P o Q puede superar $U$ en un óptimo y ninguna celda puede superar $U-1$. Si $m=0$ se permiten ambos tamaños hasta $k$. Se recorren las disposiciones con las mismas simetrías de filas y columnas.

## 2. Dos cotas por convexidad

Fijadas $d$ eliminaciones, si hay que repartir $z$ eliminaciones adicionales entre $t$ salidas con coste convexo $f$, la suma mínima es

$$
B(f,d,z,t)=(t-b)f(d+a)+b f(d+a+1),\qquad z=ta+b,\ 0\le b<t.
$$

Se omite el último término cuando $b=0$. Mover una unidad de una casilla a otra al menos dos unidades menor nunca encarece y acaba en un reparto equilibrado.

**Antes de elegir bloques.** Dada una salida del 3 y una de P que en conjunto eliminan $d$ etiquetas, Q tiene 21 clases y 28 salidas adicionales vacías. Si se permite que las $k-d$ etiquetas restantes se repartan libremente por esas clases, el coste para las 49 salidas es al menos

$$
G(d)=28w_d+B(w,d,k-d,21).
$$

Esta función de $d$ es convexa. El segundo término es $21\widetilde w((20d+k)/21)$, con $\widetilde w$ la interpolación lineal de $w$ entre enteros. Por tanto, si el 3 ha eliminado una celda de tamaño $e$, cada fila con $z$ etiquetas restantes cuesta al menos $B(G,e,z,10)$. Se añaden las cinco salidas vacías de P con coste $G(e)$ cada una. Se suman las seis celdas y las tres salidas vacías del 3. También se hace el cálculo en orden inverso con las tres columnas de siete, las 20 clases de P y sus cinco salidas vacías. Basta que una de las dos cotas supere el coste disponible para descartar la disposición.

**Después de elegir un bloque.** Para cada bloque P fijado $b$ y cada salida del 3, calculamos las $d$ eliminaciones de su unión. Si en las tres columnas quedan $z_1,z_2,z_3$ etiquetas, la cota para Q es ahora

$$
28w_d+\sum_{s=1}^3B(w,d,z_s,7).
$$

Se suman las nueve salidas del 3. Así cada bloque, incluso el vacío, tiene un coste inferior independiente del resto. Para Q se usan las dos filas P de diez y las cinco salidas adicionales. Se incluyen las salidas vacías con las multiplicidades de la [prueba de 1 a 37](finalistas.md#cuántos-resultados-debe-pagar-una-línea). Cada sentido por separado da una cota para el coste total.

## 3. Enumerar solo los perfiles que todavía pueden ganar

En cada línea hay $n$ bloques no vacíos, el mínimo de su capacidad y el número de etiquetas de la línea. Se generan todos los vectores de bloque no nulos contenidos en la línea y compatibles con $U$, dejando una unidad para cada uno de los otros $n-1$ bloques. Se ordenan por el coste inferior $c(b)$ de la sección 2.

Para el vector de etiquetas restantes $v$ y $t$ bloques pendientes, se calcula por recurrencia el mínimo de la cota,

$$
D(v,t)=\min_{0<b\le v}\{c(b)+D(v-b,t-1)\}.
$$

Aquí $b$ recorre los vectores admisibles no nulos, con desigualdad por coordenadas. Solo se permite terminar con $v=0$. Los valores que exceden el tope actual se pueden sustituir por el tope más uno. Para el mínimo se puede detener el recorrido cuando $t c(b)$ alcanza el mejor valor ya visto. En todo multiconjunto se puede elegir primero un bloque de coste mínimo. Si ese bloque ya se estudió, la llamada recursiva sin restricción de orden ya cubrió el resto. Si aún no se estudió, todos los bloques cuestan al menos $c(b)$.

Se añaden las salidas vacías y se reserva el mínimo de cada una de las otras líneas de la misma familia. Con el margen que queda se enumeran en orden todos los vectores de la línea. Se admiten repeticiones. La misma recurrencia, sin exigir orden, da una cota para la parte pendiente. Una vez hallada una combinación completa se puede bajar el tope a su coste.

Para cada pareja de perfiles P y Q se calcula el mejor cruce por el [teorema de los ciclos](cruces.md). En el [código aditivo por celdas](finalistas.md#3-de-las-celdas-a-los-costes-de-fila) se sustituye cada código $x$ por

$$
11026^{k+1}L(x)+x,
$$

usando como histograma parcial las cifras de $x$ en base 11026. Toda la masa es 11025, por lo que la parte baja conserva el histograma completo sin acarreos. Con la misma terna Q en ambas filas basta sumar los dos mínimos de fila. Se minimiza sobre las ternas y disposiciones. Todo lo que se ha descartado estaba dominado o superaba una cota de un candidato válido del modelo. La separación impone un único histograma óptimo.

## 4. Un segundo certificado para 38 a 43

El [contraste](../experiments/contraste43.py) recibe seis listas fijas, usa los 11025 residuos de $n$ y comprueba la cota de amplitud 109 de [Lean](../lean/Erdos11/Cola109.lean). La aritmética de las listas también se comprueba por diferencias en el generador. El contraste usa las siguientes decisiones independientes del primer cálculo.

- Calcula intervalos de $F_m$ por la [cola de A3](comparador.md), incorporando en orden descendente los primos desde 4000 hasta 11 por $F'_m=((p^2-m)F_m+mF_{m-1})/p^2$, con redondeo hacia fuera a escala $10^{150}$. Usa los extremos inferiores, que comprueba positivos, crecientes en eliminaciones y convexos, contra el extremo superior del testigo. Esto basta para la poda. No usa los multiplicadores de separación.
- Comparte el recorrido de disposiciones. Solo equilibra P antes de Q en la primera cota. Para las líneas vuelve a generar los perfiles de [A4](../experiments/global_check.py) sin la recurrencia de la sección 3, les asigna costes inferiores y descarta los que superan la cota del testigo incluso sumándoles los mínimos de las demás líneas. Reparte las etiquetas de una en una cíclicamente.
- Para cada pareja de perfiles calcula por programación dinámica la corrección del código en una celda. Asigna un bloque P cada vez. Si el vector restante de las columnas es $r$, prueba cada $v\le r$ cuya suma sea el número de etiquetas de ese bloque en la celda, añade su cambio de código y continúa con $r-v$. Cada matriz factible aparece. No utiliza los ciclos.
- Comprueba que el testigo alcanza **todos** los mínimos de puntos $T_i$ de la [prueba anterior](finalistas.md#4-certificar-sin-recorrer-el-producto-de-las-filas), con $t=200$. Los calcula sobre los códigos de las filas y minimiza cada coordenada por separado con la misma terna de columnas. En los seis casos $k-J\ge27$ y $200u_i<1$ para $27\le i\le43$, como también [comprueba Lean](../lean/Erdos11/Puntos.lean). Para todo rival con grado a lo sumo $J$, esos puntos tienen coeficientes estrictamente positivos en el fallo. Los de mayor grado ya están excluidos por la cota de coste.

**Por qué basta el mínimo de código en la programación dinámica.** Dos cruces de la misma celda de tamaño $c$ solo pueden diferir en pares de bloques cuya intersección es positiva en alguno de los dos. Hay a lo sumo $2c$ pares y por cada uno cambian a lo sumo ocho resultados. En las disposiciones supervivientes se verifica $16c<200$. Después de tachar los resultados comunes quedan menos de 200 en cada lado. La primera cifra diferente empezando por arriba domina a todas las menores tanto en base 11026 como al calcular cualquier $T_i$ que la incluya. Los demás puntos empatan. Así el menor código alcanza todos los mínimos de puntos del cruce. Este razonamiento no compara perfiles distintos.

## 5. Resultados

La segunda prueba deja una sola disposición por tamaño, salvo permutaciones de filas y columnas. Se indican los números de perfiles que sobreviven en cada línea antes de los cruces. La reducción del fallo se calcula con los pesos certificados, frente a las consecutivas, y se redondea a cuatro decimales. No interviene en la prueba.

| $k$ | Celdas por filas | Perfiles de P | Perfiles de Q | Reducción |
|---:|---|---|---|---:|
| 38 | 6, 6, 7 / 6, 6, 7 | 12, 12 | 9, 9, 1 | 16,1884 % |
| 39 | 6, 6, 7 / 6, 7, 7 | 12, 4 | 9, 4, 1 | 7,8222 % |
| 40 | 6, 7, 7 / 6, 7, 7 | 4, 4 | 9, 2, 2 | 3,7671 % |
| 41 | 6, 7, 7 / 7, 7, 7 | 4, 1 | 7, 4, 4 | 7,4808 % |
| 42 | 7, 7, 7 / 7, 7, 7 | 1, 1 | 16, 16, 16 | 0 % |
| 43 | 7, 7, 7 / 7, 7, 8 | 94, 166 | 6, 6, 71 | 0 % |

Cada lista alcanza el óptimo relajado y tiene cola individual real. Una colisión adicional empeora estrictamente el fallo. Por consiguiente la optimalidad y el criterio de empate valen frente a listas de enteros positivos distintos sin cota de amplitud.

Para reproducir ambos recorridos desde el directorio de la partida,

~~~bash
cd experiments
python3 -B -m unittest -v test_convexidad7
python3 -B contraste43.py
~~~

El verificador general de la [auditoría](../review/2026-12-21-a5.md) incluye ambos cálculos.
