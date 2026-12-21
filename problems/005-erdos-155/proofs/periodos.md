# Qué periodos obligan a una colisión al quitar una marca

**Teorema.** Sea $A=\{0=a_0<\cdots<a_{28}=L\}$ una regla de Golomb entera con $L\le587$. Para cualquier $x\in A$ pongamos $B=A\setminus\{x\}$. Al contar los residuos no nulos que faltan en las diferencias orientadas de $B$ se tiene
$$
 |M_P(B)|\ge
 \begin{cases}
  18 & (757\le P\le774),\\
  20 & (P\ge775).
 \end{cases} \tag{1}
$$
Por tanto, si las 756 diferencias orientadas de $B$ son distintas módulo $P$, necesariamente $P\ge777$. En efecto se necesita $P\ge757$ y entonces $|M_P(B)|=P-757$.

En un [fallo en 585](intervalos.md#la-frontera-de-585), al quitar el extremo del hueco dos quedaría un óptimo de 28 marcas y diámetro 585 al que se aplica esta obstrucción. Todo óptimo circular de periodo inferior a 777 quedaría excluido como recorte de ese fallo. De hecho, la [regla conocida de 28 marcas](../experiments/reglas.txt) tiene diámetro 585 y cubre los 756 residuos no nulos módulo 757. Habría por tanto **al menos dos óptimos inequivalentes** de 28 marcas, pues trasladar o reflejar conserva la propiedad modular. Para esta última deducción bastaría observar que al recorte le falta la distancia 2, que tampoco puede cubrir por su complemento $757-2>585$. La fuerza adicional de (1) es cuantificar la pérdida para cualquier baja, incluso sin suponer optimalidad.

## 1. Dos desigualdades sobre las posiciones

Definimos $b_i=L-a_{28-i}$,
$$
 T_k(a)=2\sum_{i=0}^{k-1}a_i-\sum_{i=0}^{k-1}a_{28-\lfloor i/2\rfloor},
 \qquad
 S=2\sum_{i=0}^{18}a_i-2\sum_{i=19}^{27}a_i.
$$
Los [certificados](../experiments/periodos.txt) demuestran
$$
 S>-2985,\qquad
 jT_k(a)+kT_j(b)>
 \begin{cases}
 -927kj & (k+j=19),\\
 -963kj & (k+j=18),
 \end{cases} \tag{2}
$$
para $1\le j\le k$. La verificación exacta está al final. Las cotas valen también si se invierte la orientación, intercambiando $a$ y $b$.

Sea $r$ el número de marcas recuperadas en el sentido de la [prueba de los residuos ausentes](residuos.md#1-qué-hace-falta-para-recuperar-una-diferencia), esto es, el número de $a\in B$ con $P-|x-a|$ una diferencia positiva de $B$. Nos bastarán
$$
 |M_P(B)|\ge 2(28-r)-2,
 \quad
 |M_P(B)|\ge 2(28-r)\quad\text{si no hay solapamiento de signos}. \tag{3}
$$
Si hay solapamiento, existen dos marcas sin recuperar, posiblemente iguales, cuya suma es $2x-P$ o $2x+P$. Una de ellas, $z$, satisface en ambos casos
$$
 2z\le 2L-P+2(L-x). \tag{4}
$$
En el primer caso se toma la menor. En el segundo, $2x+P\le2L$ implica $L-x\ge P/2$ y basta $z\le L$.

## 2. Recuperaciones a ambos lados de la baja

Si hay al menos $k$ recuperaciones por la izquierda, elegimos $k$ de ellas y sumamos $a+b+P-x=c$. Las $k$ marcas $a$ son distintas, las $k$ correspondientes $b$ también, y cada etiqueta $c$ interviene a lo sumo dos veces. Usando las $k$ primeras posiciones como cota inferior para cada lista de sumandos y las mayores dos veces como cota superior para las etiquetas,
$$
 T_k(a)+k(P-x)\le0.
$$
Si hay al menos $j$ recuperaciones a la derecha, el reflejo da $T_j(b)+j(P-L+x)\le0$. En conjunto
$$
 j T_k(a)+k T_j(b)\le-kj(2P-L).
$$
Cuando hay recuperaciones en ambos lados y $r\ge19$, se pueden escoger $k,j$ positivos de suma 19, invirtiendo la regla si hace falta para que $k\ge j$. Como $2P-L\ge927$, contradice (2). Cuando $P\ge775$ y $r\ge18$ basta la suma 18 y $2P-L\ge963$. En este caso de dos lados, (3) prueba (1).

## 3. Recuperaciones por un solo lado

Podemos orientarlas a la izquierda. Sea $\ell=L-x$. Las nueve mayores marcas de $B$ suman a lo sumo $\sum_{i=19}^{27}a_i+\ell$. De hecho, quitar $x$ en lugar de $L$ aumenta como mucho en $L-x$ la suma de cualquier cantidad fija de marcas máximas. Con la misma justificación las diez mayores suman a lo sumo $\sum_{i=18}^{27}a_i+\ell$.

**Veinte o más.** Para veinte recuperaciones elegidas, las dos listas suman al menos el doble de las veinte primeras marcas. Usando la cota de las diez mayores para las etiquetas, se tendría
$$
 0\ge S+2a_{19}-2a_{18}+20(P-L)+18\ell
 >-2985+20\cdot170>0.
$$

**Diecinueve.** Para diecinueve etiquetas sumamos las cotas de nueve y diez. Resulta
$$
 0\ge S-a_{18}+19(P-L)+17\ell.
$$
Si $P\ge775$ esto es imposible, ya que las once últimas marcas implican $L-a_{18}\ge55$, luego $a_{18}\le532$ y $-2985-532+19\cdot188>0$.

Para todo $P\ge757$ descartamos el solapamiento de signos si $r=19$. De haberlo, las dos listas de diecinueve sumandos evitan $z$ de (4). Cada una suma al menos las veinte primeras marcas menos $z$. Por tanto
$$
\begin{aligned}
 0&\ge S+2a_{19}-a_{18}-2z+19(P-L)+17\ell\\
  &>-2985+190-417+19\cdot170+15\ell>0,
\end{aligned}
$$
porque $a_{19}\ge\binom{20}2=190$ y $2L-P\le417$.

**Dieciocho.** Si $P\ge775$ y hay solapamiento, ambas listas evitan $z$ y suman cada una al menos las diecinueve primeras marcas menos $z$. Las etiquetas usan las nueve mayores dos veces como cota. Se obtiene
$$
 0\ge S-2z+18(P-L)+16\ell
 \ge S+19P-20L+14\ell>-2985+19\cdot775-20\cdot587=0 .
$$
En conclusión, para $P\ge757$ hay a lo sumo 19 recuperaciones, con signos disjuntos si son 19. Desde 775 hay a lo sumo 18 y los signos son disjuntos si son 18. Aplicar (3) prueba (1).

## 4. Certificación por sumas de diferencias

El [archivo de datos](../experiments/periodos.txt) contiene 19 bloques. El encabezado $18,0$ corresponde a $S$, los demás a $jT_k(a)+kT_j(b)$ para los dos índices indicados. Denotemos por $Q$ esa forma lineal y por $R$ el umbral estricto de (2).

Cada fila contiene un peso entero positivo y 29 dígitos hexadecimales. El dígito $d_i$ selecciona los pares $(i,i+1),\ldots,(i,i+d_i)$ en esa fila. Si hay $s$ pares, sus diferencias positivas distintas suman al menos $s(s+1)/2$. Sea $Z$ la suma de las diferencias de todas las filas multiplicadas por sus pesos y sea $U$ la suma ponderada de estos mínimos.

Para $\lambda=10^7$ se calcula $h$, el máximo entre cero y los coeficientes de $Z-\lambda Q$ en las 28 variables $a_{i+1}-a_i$. El coeficiente de la variable $i$ es el valor de la forma al sustituir las marcas por $i+1$ ceros seguidos de $28-i$ unos. Con las marcas reales de la regla se tiene entonces
$$
 \lambda Q\ge Z-hL\ge U-587h.
$$
El [verificador](../experiments/periodos.py) comprueba por enteros que $U-587h-\lambda R>0$ en todos los bloques. El menor margen es 4420762 y se leen 502 filas. Ninguna decisión de optimización es parte del argumento.

## Reproducción

Desde la carpeta 005, con Python 3.15.3 y biblioteca estándar, sin desactivar las aserciones,

    python3 -B experiments/periodos.py

Primero se contrasta el diámetro y la cobertura modular de la regla conocida. Como control del emparejamiento, se enumeran todas las reglas de diámetro 19 y de tres a siete marcas, todas las bajas y los periodos del 20 al 39. Se comprueban 44360 combinaciones por comparación con los residuos directos. El control no entra en la prueba de (1).

Para regenerar los pesos con Python 3.13.18, NumPy 2.5.5 y SciPy 1.18.1,

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 ../../.venv/bin/python experiments/dual_periodos.py > /tmp/periodos.txt
    cmp /tmp/periodos.txt experiments/periodos.txt

El generador separa desigualdades triangulares mediante el orden de las distancias fraccionarias, con un tope de 100 iteraciones por caso. Elige el diámetro 587 y reutiliza las filas aprendidas. El verificador admite el diámetro menor mediante $h\ge0$. Una versión diferente del optimizador puede producir otros pesos.
