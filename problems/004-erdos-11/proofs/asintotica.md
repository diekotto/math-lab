# A5 · Qué pierden las consecutivas para un tamaño arbitrario

[Objetivo](../rutas/optimos.md) · [Densidad](optimo.md) · [Casos exactos](convexidad7.md) · [Auditoría](../review/2026-12-21-a5.md)

Sean $f(A)=1-D(A)$, $C_k=\{1,\ldots,k\}$ y $f_k^*=1-S_k=\inf_{|A|=k}f(A)$. No suponemos que exista una lista que alcance el ínfimo. Usamos logaritmos naturales. Para cada primo impar $p$ escribimos $d_p=\operatorname{ord}_{p^2}(2)$.

Dado un conjunto finito $P$ de primos impares, elegimos para cada $p\in P$ una clase de exponentes módulo $d_p$. Sea $\gamma_P$ la menor fracción de exponentes fuera de la unión, calculada en el periodo común. Sea $\gamma=\inf_P\gamma_P$. Esta constante corresponde al problema de coberturas de [Granville y Soundararajan](https://dms.umontreal.ca/~andrew/PDF/wieferich.pdf#page=6). El [resumen de Towell](https://zenodo.4open.science/p/25440462) ya anuncia una tasa principal para fallos finitos en ventanas consecutivas. No hemos podido comparar el texto completo. Aquí la cota inferior de fallo es uniforme en **todas** las listas de $k$ exponentes, sin restricciones de amplitud, y contamos también los fallos que persisten indefinidamente.

**Resultado incondicional.** Para cada $k$ hay una cota racional calculable para $f(C_k)/f_k^*$, dada en (2). En particular

$$
\lim_{k\to\infty}\frac{-\log f_k^*}{k\log k}
=\lim_{k\to\infty}\frac{-\log f(C_k)}{k\log k}
=\gamma .
$$

Así, elegir las consecutivas pierde un factor $\exp(o(k\log k))$ en el fallo. Si $\gamma=0$, la afirmación solo da una escala superior para los dos logaritmos. No se afirma que el cociente de fallos tienda a uno.

**Resultado condicional más preciso.** Supongamos que el número de primos de Wieferich en base 2 de orden ordinario a lo sumo $T$ es $o(\sqrt T)$. No presuponemos demostrada esta hipótesis, que cuenta por orden y no por tamaño del primo. Entonces

$$
\log\frac{f(C_k)}{f_k^*}=o(k).
$$

Además, para $f=f(C_k)$ y para $f=f_k^*$ por igual,

$$
-\log f=\gamma k\big(\log k+2\log\log k+\log(4\gamma/\pi^2)-1\big)+o(k)
\tag{1}
$$

si $\gamma>0$, y $-\log f=o(k)$ si $\gamma=0$. La prueba distingue la parte de coberturas de la contribución de los primos individuales.

## 1. Dos números de supervivientes dan una cota para todo tamaño

Sea $m_P(A)$ el menor número de etiquetas de $A$ que quedan fuera de las clases elegidas para $P$. Al trasladar simultáneamente una elección que deja fracción $\gamma_P$, cada etiqueta queda fuera exactamente esa fracción de las traslaciones. Por tanto **para toda lista** $m_P(A)\le\lfloor k\gamma_P\rfloor$.

Definimos

$$
r_+=\lfloor k\gamma_P\rfloor,\quad
B=\sum_{\substack{p\notin P\\d_p<k}}\left\lceil k/d_p\right\rceil,\quad
r_-=\max(0,m_P(C_k)-B).
$$

Solo consideramos primos impares. La suma es finita y efectiva, porque si $d_p<k$ entonces $p^2$ divide algún $2^d-1$ con $1\le d<k$. Se puede sustituir $B$ por cualquier cota superior. Sean $Q$ los primos impares $p\notin P$ con $p^2>k$ y $I(r)$ la probabilidad de eliminar $r$ etiquetas mediante los primos de $Q$, cada uno con $p^2$ salidas y una distinta para cada etiqueta. Se cumple

$$
\left(\prod_{p\in P}p^{-2}\right) I(r_+)
\le f_k^*\le f(C_k)\le I(r_-).
$$

En efecto, para una lista cualquiera imponemos las salidas de $P$ de una traslación favorable a la eliminación. Cada clase de exponentes se obtiene con una salida de $n\bmod p^2$. Quedan a lo sumo $r_+$ etiquetas. Ignorar los demás primos fuera de $Q$ y separar los bloques en $Q$ solo reduce el fallo por [refinamiento](digitos.md#5-de-las-particiones-a-la-densidad). Para las consecutivas, tras fijar todas las salidas de $P$ y de los primos del sumatorio de $B$, quedan al menos $r_-$ etiquetas. En los demás primos los bloques ya son individuales porque $d_p\ge k$. Son un subconjunto de $Q$. Añadir los restantes como primos individuales solo aumenta la probabilidad de eliminar las etiquetas.

Sea $L$ el primo número $2k$ de $Q$. Para $0\le r<k$,

$$
\frac{I(r+1)}{I(r)}\ge1-(1-L^{-2})^k\ge k/(2L^2).
$$

Acoplamos las $r+1$ etiquetas y observamos el primer primo que elimina a cada una de las $r$ primeras, condicionado a que todas sean eliminadas. Dados esos $r$ índices distintos, en cada otro primo solo se excluyen las etiquetas cuya primera eliminación se fijó más adelante. Las restricciones son independientes por primo, pues el evento especificado es un producto de condiciones locales. En cada primo libre la probabilidad de eliminar a la nueva etiqueta es al menos $1/p^2$. Quedan al menos $k$ libres entre los primeros $2k$. La segunda desigualdad sigue por las dos primeras sumas de Bonferroni y $k<L^2$.

En particular $f_k^*>0$ y

$$
1\le \frac{f(C_k)}{f_k^*}\le
\left(\prod_{p\in P}p^2\right)(2L^2/k)^{r_+-r_-}.
\tag{2}
$$

No hay que estimar constantes trascendentes para usar esta cota. La [implementación de referencia](../experiments/escala.py) toma $P$ formado por los primos impares hasta un corte entero. Calcula la cobertura por uniones de máscaras en un periodo y en la ventana, y aprovecha el [certificado hasta 109](../lean/Erdos11/Cola109.lean) antes de recurrir a división por tentativa. El coste de enumerar las clases y factorizar los números de Mersenne puede hacerla impracticable. En el corte en 7 obtiene $\gamma_P=31/42$ y, para $k=60$, $r_-=r_+=44$. La cota 11025 para la razón en ese ejemplo es mucho más débil que la [igualdad exacta](equilibrio.md).

## 2. La parte de coberturas sin hipótesis

Tomamos $P$ formado por los primos impares hasta $\lfloor\log k\rfloor$. Entonces $\gamma_P\to\gamma$, $\sum_{p\in P}\log p=o(k)$ y $L=O(k\log k)$ por el [teorema de los números primos](https://pub.math.leidenuniv.nl/~evertsejh/ant16-7.pdf#page=4). Si $\gamma=0$, $r_+=o(k)$ basta para obtener $-\log f_k^*=o(k\log k)$ aplicando la cota de cocientes desde $I(0)=1$.

Supongamos $\gamma>0$. Entonces $\sum_p1/d_p$ converge, como en el [lema 1 de Granville y Soundararajan](https://dms.umontreal.ca/~andrew/PDF/wieferich.pdf#page=6). En cada nuevo primo se podría escoger una clase que cubra al menos $1/d_p$ de la parte aún libre. La divergencia haría tender a cero la fracción restante. En consecuencia $B\le2k\sum_{p\notin P}1/d_p=o(k)$.

Para cualquier elección de las clases de $P$, por inclusión y exclusión el número de supervivientes en $C_k$ difiere de $k$ multiplicado por la fracción periódica correspondiente en a lo sumo $2^{|P|}$. Cada intersección es vacía o una progresión aritmética. Como $2^{|P|}=o(k)$, ambos $r_\pm$ son $\gamma k+o(k)$. Por (2) el logaritmo del cociente de fallos es $o(k\log k)$. La estimación de $I$ de la sección 4 da el límite anunciado.

## 3. Qué mejora bajo la hipótesis sobre Wieferich

Sean $t_p=\operatorname{ord}_p(2)$ y $W(T)=\#\{p:d_p=t_p\le T\}$. Tomamos ahora en $P$ todos los primos de Wieferich de orden $t_p\le T=(\log k)^2$ y los primos impares **no** Wieferich $p\le Y=(\log k)^4$. Los de Wieferich con $t_p>T$ se dejan fuera de $P$ incluso si $p\le Y$. No es necesario que los primeros sean pequeños. Sus logaritmos son a lo sumo $T\log 2$, así que $\sum_{p\in P}\log p=o(k)$.

La hipótesis $W(T)=o(\sqrt T)$ da por franjas diádicas $\sum_{p\notin P,\ d_p=t_p}1/d_p=o(T^{-1/2})$. Para el resto $d_p=p t_p$. En $x<p\le2x$ los de $t_p>\sqrt x$ contribuyen $O(x^{-1/2})$. Para $n\le\sqrt x$ hay a lo sumo $n\log 2/\log x$ primos de la franja con $t_p=n$, pues todos dividen $2^n-1$. Su contribución conjunta al sumar en $n$ es $O(1/(\sqrt x\log x))$. Sumando franjas obtenemos

$$
\sum_{p\notin P}1/d_p=o(1/\log k).
$$

En particular $B=o(k/\log k)$ y $0\le\gamma_P-\gamma=o(1/\log k)$ por la cota de la unión.

Para contar una ventana de $k$ exponentes incluimos exactamente por inclusión y exclusión las $W(T)=o(\log k)$ clases de Wieferich. Para las demás usamos los dos cortes consecutivos de Bonferroni de órdenes $j$ y $j+1$, con $j=\lfloor\log\log k\rfloor$. Es decir, aplicamos Bonferroni dentro de la parte libre de las primeras clases. La diferencia entre los dos cortes en fracción periódica es a lo sumo

$$
\frac{(\sum_{p\le Y}1/p)^{j+1}}{(j+1)!}=o(1/\log k).
$$

En efecto, la intersección de las clases no Wieferich tiene módulo múltiplo del producto de sus primos distintos. Además $\sum_{p\le Y}1/p=O(\log\log Y)=O(\log\log\log k)$ por sumación parcial. El error al trasladar cada corte a la ventana es como máximo $2^{W(T)}(Y+1)^{j+1}=k^{o(1)}$ en número de etiquetas, contando las intersecciones. Así, uniformemente en todas las clases, $r_\pm=\gamma k+o(k/\log k)$.

Como se excluyen de $Q$ a lo sumo $o(\log k)$ primos adicionales por encima de $\sqrt{k}$, $L=O(k\log k)$ y (2) da el logaritmo $o(k)$ del cociente. Cuando $\gamma=0$ la cota de cocientes desde $I(0)$ termina la prueba. Para $\gamma>0$ falta precisar $I(r)$.

## 4. Coste de eliminar las etiquetas una a una

En ambos cortes anteriores $Q$ contiene todos los primos mayores que $\sqrt{k}$ salvo a lo sumo $o(\log k)$ excepciones. Sean $r\sim c k$ con $0<c\le1$ y $r\le k$. Definimos $E_j$ como el coeficiente de $z^j$ en $\prod_{p\in Q}(1+z/p^2)$. Entonces

$$
r!E_r\prod_{p\in Q}(1-r/p^2)\le I(r)\le r!E_r .
$$

La cota superior cuenta asignaciones inyectivas de un primo a cada etiqueta. Para la inferior exigimos que ningún otro primo toque las etiquetas, de modo que esas asignaciones son disjuntas. El logaritmo del producto vale $-o(k)$, pues hasta $2\sqrt k$ cada factor es al menos $1/(4k)$ y después basta sumar $2k/p^2$.

Elegimos $t>0$ con $\sum_{p\in Q} t^2/(p^2+t^2)=r$. La suma crece continuamente de cero a infinito. Por el teorema de los números primos,

$$
t\sim (2/\pi)r\log r,\qquad
\sum_{p\in Q}\log(1+t^2/p^2)=2r+o(k).
$$

Para detallar este paso, al tomar primero $t=A r\log r$ con $A>0$ fijo, las dos sumas divididas por $t/\log t$ convergen respectivamente a las integrales en $(0,\infty)$ de $1/(1+x^2)$ y $\log(1+x^{-2})$, de valores $\pi/2$ y $\pi$ por integración por partes. En un compacto interior se aplica el recuento de primos a intervalos. Por encima de $Mt$ se usan franjas diádicas y la cota $O(x^{-2})$, con error normalizado $O(1/M)$. Por debajo de $\epsilon t$ los primos hasta $\sqrt t$ aportan $O(\sqrt t\log t)$ sin normalizar, y en el resto las franjas diádicas dan error normalizado $O(\epsilon(1+|\log\epsilon|))$. Omitir los primos hasta $\sqrt k$ y las excepciones indicadas cuesta $o(k)$. Comparar dos constantes $A$ a ambos lados de $2/\pi$ y usar monotonía da las dos fórmulas en el $t$ elegido.

Sea $Z$ la suma de Bernoulli independientes de parámetros $t^2/(p^2+t^2)$, $p\in Q$. Se tiene

$$
\Pr(Z=r)=\frac{E_r t^{2r}}{\prod_{p\in Q}(1+t^2/p^2)}.
$$

Basta demostrar que su logaritmo es $-o(k)$. La varianza es a lo sumo $r$, así que algún entero $j$ a distancia como máximo $2\sqrt r$ de $r$ tiene probabilidad $\gg1/\sqrt r$. Para los índices intermedios, $(i+1)E_{i+1}/E_i$ es una media ponderada de las sumas $\sum_{p\in Q\setminus S}1/p^2$ sobre conjuntos $S$ de tamaño $i$. Está acotada superiormente por una constante e inferiormente por $\gg1/(k\log^2 k)$, pues quedan al menos $k/2$ de los primeros $2k$ primos de $Q$ para $k$ grande. El logaritmo de cada razón de probabilidades consecutivas es entonces $O(\log k)$. Pasar de $j$ a $r$ cuesta $O(\sqrt k\log k)=o(k)$ en el logaritmo.

Al sustituir y usar $\log r!=r\log r-r+o(k)$ resulta

$$
-\log I(r)=r\big(\log r+2\log\log r+\log(4/\pi^2)-1\big)+o(k).
$$

Con $r=\gamma k+o(k)$ se obtiene la tasa principal. Con $r=\gamma k+o(k/\log k)$ se obtiene (1). Esto compara el ínfimo con una lista explícita para todo tamaño. La precisión asintótica no convierte esa lista en un óptimo exacto.

## 5. Restricciones necesarias para una lista ganadora

Sea $A$ una lista óptima o una tabla ganadora de A2, interpretando sus etiquetas en el periodo de $P$ mediante el teorema chino. La [cota inferior de la sección 1](#1-dos-números-de-supervivientes-dan-una-cota-para-todo-tamaño) vale con $m_P(A)$ en lugar de $r_+$ para el fallo de $A$. Si $k\ge4$, se obtiene la condición finita

$$
\lfloor\sqrt k\rfloor^{\,r_- - m_P(A)}\le \prod_{p\in P}p^2 .
\tag{3}
$$

Cuando $m_P(A)\ge r_-$ es inmediata. En otro caso, $I(r+1)\le I(r)\sum_{p\in Q}1/p^2\le I(r)/\lfloor\sqrt k\rfloor$. Para probarlo se elige el primo que elimina la nueva etiqueta y se exige que todos los anteriores objetivos sean eliminados por los demás primos. Se suma sobre las elecciones. Comparando con el coste de las consecutivas resulta (3).

**Criterio para la tasa principal.** Sea $A_k$ una sucesión de listas de tamaño $k$ y amplitud $O(k)$. Entonces

$$
\frac{-\log f(A_k)}{k\log k}\longrightarrow\gamma
\quad\Longleftrightarrow\quad
\liminf_k m_P(A_k)/k\ge\gamma\quad\text{para todo }P\text{ finito}.
\tag{4}
$$

La necesidad vale incluso sin cota de amplitud y para tablas de A2. Si para algún $P$ fijo quedaran como máximo $(\gamma-\epsilon)k$ etiquetas en una subsucesión con $0<\epsilon<\gamma$, al imponer esas clases y aplicar la sección 4 se tendría una tasa superior a lo sumo $\gamma-\epsilon$ en ella. Para la suficiencia basta considerar $\gamma>0$. Si las amplitudes están acotadas por $Ck$, tras imponer $P$ todos los primos restantes con $d_p\le Ck$ pueden eliminar juntos a lo sumo $2Ck\sum_{p\notin P}1/d_p$ etiquetas, aumentando $C$ hasta al menos 1. Los demás son individuales. Se elige $P$ fijo con la cola de la suma arbitrariamente pequeña y se aplica la cota superior por $I$ de la sección 1 a las etiquetas restantes. Esto da el límite inferior $\gamma$ para la tasa, y la cota universal da el superior.

**Por qué importa la amplitud en el recíproco.** Tomemos $q$ el primer primo mayor que $k$, $p$ cualquier divisor primo de $2^q-1$ y $A_k=d_p C_k$. El orden ordinario de 2 módulo $p$ es $q$, así que $p>q$ y $d_p$ es $q$ o $pq$. Para cada corte fijo, ese multiplicador es finalmente unidad módulo el periodo común. Por tanto $m_P(A_k)=m_P(C_k)$ para todo $k$ suficientemente grande según $P$. En cambio una sola salida de $n\bmod p^2$ elimina todas las etiquetas y $-\log f(A_k)\le 2\log p<2q\log2=O(k)$. La tasa tiende a cero. Si $\gamma>0$, esto refuta el recíproco sin control de la amplitud.

## 6. Consecuencia para los residuos de los óptimos

Fijemos unas clases para $P$ y sea $U$ el conjunto periódico de exponentes no cubiertos, de fracción $\lambda$. Para una frecuencia racional $\alpha$ escribamos $\widehat U(\alpha)$ para la media de $\mathbf{1}_U(x)\exp(2\pi i\alpha x)$ en un periodo común. Si $\alpha$ no es entera,

$$
|\widehat U(\alpha)|\left|\frac1k\sum_{a\in A}\exp(2\pi i\alpha a)\right|
\le\lambda-\frac{m_P(A)}k.
\tag{5}
$$

En efecto, la función $t\mapsto k^{-1}\sum_{a\in A}{\bf1}_U(a+t)-m_P(A)/k$ es no negativa por traslación. El módulo de su coeficiente no constante no puede superar su media. Se obtiene (5) cambiando la variable de cada sumando. El argumento también vale para tablas.

Si $\gamma>0$, para cada primo impar $p$ existe un divisor $b>1$ de $d_p$ tal que **toda sucesión que alcance la tasa principal**, incluso sin cota de amplitud, satisface

$$
\frac1k\sum_{a\in A_k}\exp(2\pi i u a/b)\longrightarrow0
\qquad(\gcd(u,b)=1).
$$

Tomamos cortes crecientes con sus clases minimizadoras. Desde que incluyen $p$, la función de supervivencia vale cero en una clase módulo $d_p$. Al promediar por esas clases, la inversión de Fourier en el grupo de $d_p$ residuos exige que algún coeficiente no constante tenga módulo al menos $\gamma/(d_p-1)$. Hay una subsucesión con la misma frecuencia, digamos de denominador reducido $b$. Multiplicar las clases elegidas por una unidad del periodo común permite alcanzar cualquier frecuencia primitiva de ese mismo denominador, pues las unidades se proyectan sobre las unidades módulo $b$. Para cada corte fijo de la subsucesión tomamos primero el límite superior en $k$ de (5), usando la necesidad de (4). Después hacemos crecer el corte, de modo que $\lambda-\gamma\to0$. Esto prueba la afirmación para todos los $u$ y para cualquier elección de ganadores de A2.

Los denominadores forzados no están acotados. Para cada primo $q$ podemos tomar como $p$ un divisor de $2^q-1$, y otra vez $d_p$ es $q$ o $pq$. Todos sus divisores mayores que uno son al menos $q$. La conclusión no exige uniformidad en todos los módulos ni constituye una clasificación completa de los óptimos.

## 7. Una vía a la existencia sin identificar antes a los ganadores

Hay un vínculo directo entre la velocidad del fallo y la [realización de las tablas](realizacion.md). Bastaría construir, para tamaños arbitrariamente grandes, listas $A_k$ tales que, para **cada** $\eta>0$,

$$
\limsup_k \frac{(-\log f(A_k))(\log\log k)^\eta}{k\log k}>0 .
\tag{6}
$$

No hay que certificar la optimalidad de esas listas. Si se cumple (6), se realiza cada tabla de A2 para todo tamaño y en particular siempre existe un óptimo. Si solo se dispone de las consecutivas, (6) aplicada a ellas basta. No hemos probado (6).

**Prueba.** Si $\beta_m>0$ para algún $m$ en la [notación de los primos malos](realizacion.md#8-una-consecuencia-para-la-escasez-de-los-propios-óptimos), cada primo malo $\ell>m$ requiere un periodo $d_p=b\ell$ con $b\mid m$. Primos $\ell$ distintos requieren primos $p$ distintos, pues $\ell$ es el único factor primo de $d_p$ mayor que $m$. Como $p^2\mid 2^{b\ell}-1$, se tiene $p<2^{m\ell/2}$. Por tanto para $P$ formado por los primos impares hasta $k$,

$$
\sum_{p\in P}1/d_p\ge \frac1m
\sum_{\substack{m<\ell\le 2\log_2 k/m\\\ell\in\mathcal E_m}}1/\ell
\ \ge\ (\beta_m/m-o(1))\log\log\log k .
$$

Escoger en cada primo una clase que quite al menos $1/d_p$ de los supervivientes da $\gamma_P\le \exp(-\sum_{p\in P}1/d_p)$. En la sección 1 el coste logarítmico de imponer las salidas de $P$ es $O(k)$, $L=O(k\log k)$ y $r_+\le k\gamma_P$. La cota de cocientes desde $I(0)$ da para **toda lista**

$$
-\log f(A_k)\le -\log f_k^*
\ll_m k+k\log k\,(\log\log k)^{-\beta_m/m+o(1)} .
$$

Esto contradice (6) con $0<\eta<\beta_m/m$. Así, $\beta_m=0$ para todo $m$, y basta la [construcción con un factor primo por pareja](cocientes-primos.md). En particular, si $\gamma>0$, el resultado incondicional sobre la tasa daría (6). En ese caso hay una prueba más corta de la existencia, pues $\sum1/d_p<\infty$ da incluso [proporción superior positiva](realizacion.md#6-dos-condiciones-aritméticas).
