# A5 · Qué hace que termine la búsqueda de un certificado

[Objetivo](../rutas/optimos.md) · [A2](digitos.md) · [A3](comparador.md) · [Realización](realizacion.md) · [Código](../experiments/decision.py)

**Resultado.** Hay un procedimiento de búsqueda de certificados con un criterio exacto de terminación para cada $k$. Necesita que se alcance el supremo y que los ganadores de A2 compartan un vector racional. Puede haber muchos ganadores y muchos empates entre perdedores. No se ha demostrado que esas condiciones valgan para todo $k$.

## 1. Una firma racional que no cambia al ampliar la cola individual

Sea $Y\ge\max(1,\lfloor\sqrt{k}\rfloor)$. En el modelo de A3 los primos impares hasta $Y$ aportan el histograma $h_j$ del número de eliminados. A partir de ahí cada primo actúa con bloques individuales. Escribamos

$$
U=\prod_{p^2\le k}p^2,\quad
P_r(Y)=\prod_{\substack{p\le Y\\p^2>k}}(p^2-r),\quad
C_r=\prod_{p^2>k}(1-r/p^2).
$$

En estos productos $p$ es primo impar y $k$ se mantiene fijo. Para $0\le r\le k$ contamos subconjuntos de **supervivientes**,

$$
m_r(h)=\sum_{j=0}^k h_j\binom{k-j}r,\qquad
v_r(h,Y)=\frac{m_r(h)}{U P_r(Y)}.
$$

Por inclusión y exclusión, la densidad de éxito del modelo es

$$
D^*(h,Y)=\sum_{r=1}^k(-1)^{r+1}v_r(h,Y)C_r.
$$

En efecto, cada subconjunto que llega intacto al corte sobrevive a los primos posteriores con probabilidad $\prod_{p>Y}(1-r/p^2)$. Al incorporar un primo individual al corte se multiplica $m_r$ por $p^2-r$ y el vector $v$ no cambia. Coincide con los coeficientes de [A2](digitos.md#qué-queda-de-la-parte-infinita) cuando la cola ya es exacta.

La masa y el primer momento fijan $v_0$ y $v_1$ para cada $k$. Llamamos **firma** a $(v_2,\ldots,v_k)$. A igual corte, dos firmas son iguales si y solo si lo son las tablas enteras, por inversión binomial. Para comparar cortes distintos se pueden llevar al mayor añadiendo primos individuales. Firmas iguales prueban igualdad de densidades. El recíproco exigiría descartar la cancelación exacta de una forma lineal en $C_2,\ldots,C_k$.

Para listas y tablas de A2 se llama firma exacta a la que se obtiene después de la última colisión. Hay finitos primos con colisión. La firma de una lista depende solo de sus particiones efectivas, aunque las diferencias cambien.

## 2. Búsqueda sin tener que construir el entero gigante de A2

Un certificado consta de una lista $A$, un corte $Y$ y una precisión $N\ge Y$.

1. Demostrar que en $A$ no hay colisiones para $p>Y$ y calcular $h(A,Y)$. Para cada diferencia positiva $x$ basta que $2^x-1$ no tenga divisores cuadrados de primos mayores que $Y$. Siempre se puede usar un $Y$ con $(Y+1)^2>2^x-1$ para cada diferencia. La prueba por división de A3 permite cortes mucho menores.
2. Enumerar los histogramas de todos los multiconjuntos de $k$ residuos módulo $L=\operatorname{mcm}_{p\le Y}d_p$. Si no hay primos se usa $L=1$. Se puede trasladar un residuo a cero. Las repeticiones son necesarias, pues una misma clase admite representantes positivos distintos. El cálculo solo usa el corte.
3. Para cada histograma $h$ aceptar la igualdad de tabla o demostrar $D^*(h(A,Y),Y)>D^*(h,Y)$ con los momentos o los intervalos racionales de [A3](comparador.md). Rechazar el certificado si queda un solo caso indeterminado o mejor.

El éxito del modelo de un rival es una cota superior para su éxito verdadero, porque en la cola solo se han separado bloques. El testigo tiene cola exacta. Por tanto **cada certificado aceptado prueba optimalidad para todos los exponentes**.

Se ensayan en orden creciente de cota todos los certificados finitos, aumentando también la precisión. Basta ensayar listas que contengan el 1 por traslación. En cada etapa se puede usar un único límite para los exponentes y la precisión si se vuelven a probar todos los cortes anteriores. El código expone una etapa finita. Es una referencia para tamaños pequeños, con un coste combinatorio prohibitivo al crecer $L$.

**Criterio.** Esta búsqueda termina para el tamaño $k$ si y solo si se cumplen ambas condiciones.

- Existe una lista que alcanza $S_k$.
- Todas las tablas de A2 que alcanzan $S_k$ tienen la misma firma exacta.

**Necesidad.** Un certificado aceptado ya da la lista. Para cualquier tabla ganadora $P$, [A2 realiza el corte](digitos.md#3-realizar-un-corte-finito) y su histograma participa en el paso 2. La relajación de $P$ da al menos $S_k$ y el certificado le da a lo sumo $S_k$. No puede haber una colisión de $P$ fuera del corte. Separarla mejoraría estrictamente el éxito por el [argumento de las dos etiquetas](digitos.md#6-cuándo-se-alcanza-el-supremo), válido también para una tabla porque tiene solo finitos primos con colisión y en cada uno sobra un residuo. Por el paso 3 todas las ganadoras tienen el histograma del testigo al corte y por tanto su firma.

**Suficiencia.** Tomamos un testigo y un corte que contenga todas sus colisiones y las de toda la familia finita de A2. Su existencia basta. No hay que conocer de antemano el corte. Cada rival del paso 2 se levanta a enteros y se refina por A2. En la cola tanto el rival relajado como el refinamiento son individuales. Si hay un cambio en el corte, el refinamiento gana estrictamente. Por tanto el rival relajado o bien pierde estrictamente frente al testigo o bien coincide en sus particiones del corte con una tabla ganadora. En este último caso la hipótesis de firma común le da el mismo histograma que al testigo, que también coincide en particiones con una ganadora. Quedan finitas comparaciones estrictas. Para cada una los intervalos se separan para todo $N$ suficientemente grande por [A3, sección 4](comparador.md#4-si-todavía-se-cruzan-las-cotas). Podemos tomar una precisión común. Para $k=1$ la firma está vacía y todas las listas empatan.

Este criterio concierne al certificado descrito. Si existiera un empate máximo con firmas distintas, una prueba simbólica adicional podría reconocerlo. El fracaso de esta búsqueda no refutaría por sí solo la ruta A.

## 3. Cuántas veces puede cambiar el orden de los cortes

Hay una cota incondicional aun si existe una cancelación exacta. Fijado un corte común después de la última colisión de dos modelos, enumeramos los primos restantes $p_1,p_2,\ldots$ y ponemos

$$
f_r(n)=\prod_{a=1}^n(1-r/p_a^2).
$$

La diferencia de éxitos truncados es una combinación $\sum_{r=2}^k b_r f_r(n)$ con coeficientes racionales, por la misma inclusión y exclusión. Sean $s$ los coeficientes no nulos. Si $s=0$ todas las tablas posteriores coinciden. En otro caso, al borrar los ceros de la secuencia de diferencias quedan **a lo sumo $s-1\le k-2$ cambios de signo**.

En efecto, dividimos por $f_t(n)>0$ con $t$ el primer índice no nulo. Para la secuencia resultante $z_n$,

$$
z_{n+1}-z_n=
-\frac{\sum_{r>t}(r-t)b_r f_r(n)}{(p_{n+1}^2-t) f_t(n)}.
$$

El denominador es positivo. Con un solo sumando no hay cambios. Por inducción, con $s>1$ los incrementos cambian de signo a lo sumo $s-2$ veces. Entre cada dos valores de signo opuesto hay un incremento con el signo del segundo. Una subsecuencia alternante de $s+1$ valores forzaría $s$ incrementos alternantes, imposible.

Además la secuencia tiene signo estricto constante a partir de algún punto. Por inducción los incrementos son finalmente de signo estricto constante, así que $z_n$ acaba siendo estrictamente monótona. Esto incluye el caso en que el límite vale cero.

**Consecuencia.** Al optimizar solo en los cortes sobre la familia finita de A2, con un orden fijo para desempatar, la tabla elegida se estabiliza y su límite es una ganadora. El umbral a partir del que no hay colisiones nuevas se puede acotar por $2^{M_k}$, aunque es impracticable. Saber cuántos cambios como máximo quedan no dice si ya vimos el último. La estabilización por sí sola no certifica una parada.

## 4. Qué pediría comparar todas las tablas de A3

Una petición más fuerte es decidir siempre el signo, incluido cero, para cualquier par de histogramas enteros no negativos que pase los dos controles de A3. No se exige que procedan de exponentes. **Ese problema equivale a decidir uniformemente si $\sum_{r=2}^k a_r C_r=0$ para vectores racionales arbitrarios.**

Una prueba de cero basta por la sección 1. Cuando se descarta el cero, las aproximaciones racionales de productos deciden el signo. En sentido contrario, limpiamos denominadores y tomamos $a_r$ enteros, $k\ge2$. El vector nulo es trivial. Sea $S=\sum_{r=2}^k2^r|a_r|$. Elegimos un primo $\ell>64(k+1)S$ congruente con 1 módulo $8k!$ por [Dirichlet](https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf#page=1). Por [reciprocidad cuadrática](https://math.mit.edu/classes/18.782/2023sp/LectureNotes3.pdf#page=1) y el suplemento para 2, todo $2\le r\le k$ es cuadrado no nulo módulo $\ell$. De nuevo por Dirichlet elegimos un primo impar $p>\sqrt{k}$ en una clase raíz para cada $r$. Tomamos $Y$ que incluya todos esos primos, de modo que $\ell\mid P_r(Y)$ para cada $r$.

Definimos diferencias de momentos de supervivientes $b_0=b_1=0$ y $b_r=(-1)^{r+1}a_rP_r(Y)/\ell$ para $r\ge2$. Su inversión binomial

$$
z_{k-j}=\sum_{r=j}^k(-1)^{r-j}\binom rj b_r
$$

es entera y conserva masa y primer momento. Si $V=\prod_{p\le Y}p^2$, se tiene $|z_i|\le VS/\ell<V/(64(k+1))$.

Queda insertar este vector con signo entre dos histogramas positivos. Hacemos $Y$ lo bastante grande para que $\lfloor V/(32(k+1))\rfloor\ge V/(64(k+1))$ e incluimos al 3. Ponemos esa parte entera en cada casilla de $h$. La suma exigida de supervivientes es $k\prod_{p\le Y}(p^2-1)$, entre $kV/2$ y $8kV/9$ por la unión y el factor de 3. La reserva ha gastado a lo sumo $V/32$ unidades de masa y $kV/64$ supervivientes. La suma que falta está entre cero y $k$ veces la masa restante. Podemos realizarla con resultados de $k$ y cero supervivientes y, si hace falta, un único resultado intermedio por división euclídea. Tanto $h$ como $h+z$ pasan los dos controles. Por construcción,

$$
D^*(h+z,Y)-D^*(h,Y)=\frac{1}{U\ell}\sum_{r=2}^k a_r C_r.
$$

Esto demuestra la equivalencia para el dominio amplio. **No** demuestra que todos esos pares sean realizables, que haya una relación no trivial ni que la decisión sea imposible. Para un único $k$ el espacio de relaciones racionales tiene una base finita que se podría incorporar al algoritmo si se conociera. Eso no proporciona esas bases uniformemente en $k$.

## 5. Qué hipótesis son suficientes

La [admisibilidad](realizacion.md) de todos los $m$, o cualquiera de las [condiciones con cocientes primos](cocientes-primos.md) para todos los tamaños, garantiza representantes de todas las tablas de A2. Si además se dispone de una decisión efectiva de las relaciones de la sección 4, se puede optimizar sin la hipótesis de firma única. Se comparan las finitas tablas de A2, se elige cualquiera de las máximas y se enumeran listas hasta realizarla. Para que el certificado sea verificable, cada igualdad no trivial usada necesitaría su correspondiente justificación.

La búsqueda de la sección 2 necesita menos. Basta una lista óptima y una sola firma entre las ganadoras. La [comprobación conjunta](../paper/fixed-exponents.md) para 25 y 26 impone precisamente la igualdad de histograma en el modelo relajado al 7 y los dos testigos carecen de colisiones posteriores. Las mismas exclusiones cubren las tablas de A2 porque cada una se realiza al 7. Así se cumplen las dos condiciones en ambos tamaños. La comprobación conjunta evita enumerar todos los multiconjuntos módulo 420.

## 6. Sin ninguna hipótesis, una respuesta que se corrige un número acotado de veces

El procedimiento [provisionales](../experiments/decision.py) mantiene una lista concreta o el símbolo $\bot$. En el límite entrega un óptimo si existe y $\bot$ si ninguno alcanza el supremo. El número de cambios de respuesta, contando la salida inicial desde $\bot$, está acotado por

$$
2\,\tau(M_k)^{\binom{k}{2}},
$$

donde $\tau$ cuenta divisores positivos. No hace falta factorizar $2^{M_k}-1$. El procedimiento trata también los empates con firmas distintas.

**Filtro.** Para una lista entera de cola ya certificada en el corte usamos el [perfil por parejas](realizacion.md#1-un-conjunto-de-múltiplos-por-pareja), formado por los mínimos comunes múltiplos $L(|a_i-a_j|)$. Si algún componente no divide a $M_k$, la lista no es óptima. En efecto, el refinamiento de A2 tiene $g_{ij}\mid M_k$ y separa una de las coincidencias, lo que mejora estrictamente el éxito. El perfil determina todas las particiones en los periodos efectivos, luego determina la firma exacta. Pasado el filtro hay a lo sumo $\tau(M_k)^{\binom{k}{2}}$ firmas.

**Etapas.** Empezamos sin candidatos. En el paso $n\ge k$ recorremos las listas crecientes de $k$ exponentes en $[1,n]$ que contienen el 1 y cuya cola individual se certifica en $Y=n$. Usamos los intervalos de fallo de A3 con precisión $n$.

1. Por cada firma nueva que pase el filtro guardamos su primera lista al final de la cola de candidatos. Una firma descartada nunca vuelve a entrar.
2. Descartamos una firma si su cota inferior de fallo supera la cota superior de cualquier lista examinada. Las listas que no superan el filtro también pueden servir para comparar.
3. Damos provisionalmente la primera lista no descartada, o $\bot$ si no queda ninguna.

Cada firma puede entrar y salir a lo sumo una vez. Una traslación permite empezar en 1 y toda lista fija de esas características acaba apareciendo en cada paso, por la cota de tamaño de la sección 2. Ninguna firma óptima se descarta. Toda firma que no sea óptima tiene un rival entero estrictamente mejor, incluso si el supremo no se alcanza. Los intervalos de las dos listas se separan a partir de algún paso finito. Como solo entran finitas firmas, la respuesta acaba siendo la anunciada.

Esto distingue dos estabilizaciones. La de la sección 3 produce una **tabla** máxima que podría no realizarse. La de esta sección, cuando hay óptimos, produce una **lista entera** aunque otros empates máximos no admitan representantes. Ninguna dice cuándo parar. En particular $\bot$ en una etapa finita no certifica que no haya solución.

## 7. Un corte en el que sí se pueden decidir todas las igualdades

Para el corte en 7 se ha [certificado por aritmética entera](separacion.md) el signo de las diferencias entre histogramas de masa 11025 hasta el límite de capacidad del modelo individual. Este certificado da un [optimizador finito](convexidad7.md) sin casos indeterminados en su dominio. En [1 a 37](finalistas.md) y [38 a 43](convexidad7.md#5-resultados), así como en [60 y 84](equilibrio.md), se cumplen las dos condiciones de la sección 2 con listas reales. Al ampliar el corte cambian los productos de la cola y la masa de los histogramas. No se ha probado una cota de separación para los nuevos datos.

## 8. Para los empates bastaría una lista finita de identidades comunes

La sección 2 se puede debilitar sin pedir que todas las relaciones racionales sean decidibles. Definimos las constantes independientes del tamaño

$$
B_r=\prod_{p^2>r}(1-r/p^2),\qquad r\ge2.
$$

Para convertir una diferencia de firmas de tamaño $k$ en un vector sobre estas constantes basta multiplicar cada diferencia $v_r-v'_r$ por

$$
(-1)^{r+1}\left(\prod_{r<p^2\le k}(1-r/p^2)\right)^{-1}
$$

y completar con ceros. Consideremos únicamente los vectores obtenidos entre **dos máximos** del mismo tamaño. Si se conocen finitas identidades racionales verificadas entre los $B_r$ que generan todos esos vectores, basta aceptar en el paso 3 de la sección 2 las igualdades que pertenezcan al espacio generado. La pertenencia se decide por eliminación racional. El resto de la prueba es idéntico. Bajo esa hipótesis la búsqueda termina para cada tamaño en el que exista un representante óptimo.

En particular bastaría un límite fijo $r_0$ tal que, en cualquier empate máximo, las firmas coincidan para $r>r_0$, junto con una base certificada de las relaciones hasta $r_0$. También bastaría que solo hubiera finitos tamaños con empates máximos de firmas distintas y se certificaran esos empates. No se conoce ninguna relación necesaria de ese tipo, ni una cota $r_0$ para todos los tamaños. El resultado aclara por qué encontrar una sola igualdad excepcional no impediría por sí mismo un algoritmo general.
