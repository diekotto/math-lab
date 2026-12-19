# Seis direcciones como mínimo

**Teorema.** En un subgrafo de $Q_9$ sin cuadrados completos con al menos 1533 aristas, los cuadrados pares usan al menos seis direcciones. Un cuadrado par tiene cero o dos lados elegidos, con cualquier disposición.

Es una prueba asistida por ordenador. Usa la [cota general de Zhou y colaboradores para $Q_8$](../literature.md#pregunta-y-cotas) y la [exclusión de dos caras impares](dos-mitades-impares.md). Para [hasta cuatro direcciones](direcciones.md) hay también una demostración directa. La cuenta local que sigue funciona sin la cota de grados ni la clasificación de las salidas de una cara.

## 1. Qué hay que enumerar

Supongamos que $m\ge1533$ y hay como máximo cinco direcciones implicadas. Escribamos $Q_9=Q_5\times Q_4$, con todas las direcciones implicadas en horizontal. Toda arista de un cubo de dimensión tres pertenece a dos de sus seis cuadrados, luego el número de cuadrados pares allí es par. En particular trasladar un cuadrado horizontal en vertical conserva su paridad. Basta determinar el patrón de cuadrados pares en un bloque horizontal de 32 vértices. Se repite en los 16 bloques.

Cada dirección contiene al menos $1533-2\cdot682=169$ aristas. Los 128 cuadrados de una pareja de direcciones contienen todas las aristas de esas dos direcciones y ningún lado aparece dos veces. A lo sumo $384-338=46$ de los cuadrados son pares. Por tanto **hay como máximo dos posiciones por pareja** en un bloque.

El [enumerador](../experiments/patrones_cinco.cpp) toma para cada pareja el subconjunto vacío, un elemento o dos de sus ocho posiciones. Son 37 opciones. Al completar las tres parejas de una terna, comprueba los cuatro cubos correspondientes. Para cada pareja se suman módulo dos sus dos posiciones en cada cubo, dando cuatro bits. La suma módulo dos de los tres vectores tiene que ser cero. Antes de completar la terna no se exige nada sobre ella. Al final se descartan los patrones en los que una dirección toca todos los cuadrados pares, incluido el patrón vacío. En ese caso las dos caras perpendiculares son impares.

| Pares en el bloque | Patrones | Clases |
|---:|---:|---:|
| 6 | 320 | 1 |
| 8 | 5360 | 6 |
| 10 | 34 560 | 24 |
| 12 | 213 920 | 106 |
| 14 | 697 600 | 248 |
| 16 | 1 755 520 | 562 |
| 18 | 4 894 720 | 1362 |
| 20 | 8 931 328 | 2450 |
| **Total** | **16 533 328** | **4759** |

Sobre la versión que requería cinco direcciones activas se han incorporado 240 patrones en una sola clase de ocho cuadrados por bloque. Es el caso de cuatro direcciones con dos parejas de bits, repetido en las dos posiciones del quinto bit.

La segunda columna cuenta antes de tomar simetrías. Para la tercera se usan las $32\cdot5!$ traslaciones y permutaciones de bits. Cada clase admite un cuadrado par por el origen en las direcciones 0 y 1. Si existe otro paralelo, las otras tres coordenadas se ordenan para que la posición sea 001, 011 o 111 según la distancia. Con posiciones numeradas de cero a siete, las máscaras de la primera pareja son por tanto 1, 3, 9 o 129. Para cada representante se marcan todas las imágenes así normalizadas. La clave concatena diez índices de seis bits sin pérdida. Se verifica por separado que al sumar los tamaños de las órbitas, 3840 dividido por el número de simetrías que fijan el representante, se recupera cada fila de la segunda columna.

## 2. Dos identidades por columnas

Para $v\in Q_5$ y $z\in Q_4$ sean $R_v(z)$ las direcciones horizontales ausentes en $(v,z)$ y $w_v(z)$ el número de aristas verticales ausentes allí menos dos. Así $-2\le w\le2$. Si $y_x=6-d_G(x)$,

$$y_{v,z}=|R_v(z)|+w_v(z)-1,\qquad \sum_x y_x=2(1536-m)\le6.$$

En cada columna, la matriz de adyacencia $H$ de $Q_4$ con signos $+1$ para arista elegida y $-1$ para ausente cumple $H^2=4I$. Los dos caminos hacia cada punto a distancia dos se cancelan por paridad impar. Como $H\mathbf 1=-2w$, para cada $v$

$$\sum_z(w_v(z)^2-1)=0.\tag{1}$$

Para cada arista horizontal $e=uv$ del bloque, sea $p_e(z)$ su signo en la fila $z$. También

$$\sum_z p_e(z)(w_u(z)+w_v(z))=0.\tag{2}$$

En efecto, para cada arista vertical $zz'$ los signos de los cuatro lados del cuadrado mixto tienen producto $-1$. Luego $(p_e(z)+p_e(z'))(H_u(z,z')+H_v(z,z'))=0$. Basta sumar y dividir por $-2$.

## 3. Un certificado con 832 enteros

Fijamos $L=100000$. Cada certificado propone coeficientes enteros $\beta_v$ por vértice, $J_e,t_e$ por arista y $c_{qe},a_{qv}$ por cada lado y cada esquina de los cuadrados del bloque. En total $32+2\cdot80+8\cdot80=832$. Los coeficientes pueden tener cualquier signo.

En un vértice $v$ orientamos cada arista $e$ de menor a mayor extremo, con $\epsilon_{ve}=1$ en el menor y $-1$ en el mayor. Identificamos $R$ con las aristas incidentes ausentes y escribimos $p_e=1-2[e\in R]$. Para un cuadrado $q$ por $v$, $B(q,v)$ denota sus dos lados incidentes en $v$. Definimos

$$\begin{aligned}
F_v(R,w)={}&L(|R|+w-1)+\beta_v(w^2-1)+w\sum_{e\ni v}J_e p_e\\
&+\sum_{e\in R}\left(\epsilon_{ve}t_e-\sum_{q\ni e}c_{qe}\right)
 +\sum_{q\ni v:\,B(q,v)\subseteq R} a_{qv}.
\end{aligned}$$

En un cuadrado con conjunto $S$ de lados ausentes usamos

$$F_q(S)=2\sum_{e\in S}c_{qe}-\sum_{v\in q:\,B(q,v)\subseteq S}a_{qv}.$$

En cada fila se anulan los $t$ por los dos extremos, los $c$ por contar el lado ausente en ambos extremos y los $a$ por contar la misma esquina dos veces con signos distintos. En la suma de las 16 filas también se anulan los términos de $\beta$ y $J$ por (1) y (2).

Por tanto, para un grafo admisible que tuviese ese patrón, necesariamente

$$16\left(\sum_v\min_{R,w} F_v(R,w)+\sum_q\min_S F_q(S)\right)
\le L\sum_x y_x\le 6L.\tag{3}$$

Se puede minimizar por separado porque cada configuración real participa en las listas locales. Hay $32\cdot5$ opciones por vértice. En un cuadrado impar se permiten uno o tres lados ausentes. En uno par se permiten dos o cuatro, incluyendo las dos parejas opuestas. Ningún cuadrado permite cero ausencias.

## 4. Comprobación

Desde la carpeta del problema, con Python 3.10 o posterior y un compilador C++20, ejecutar

~~~sh
python3 -B experiments/contraste_cinco.py
~~~

El [buscador de coeficientes](../experiments/coeficientes_cinco.cpp) suaviza los mínimos para buscar valores con L-BFGS y los redondea. No hace falta probar optimalidad ni estimar el error de redondeo. El [verificador](../experiments/contraste_cinco.py) recibe los enteros, reconstruye la geometría y calcula el lado izquierdo de (3) con enteros de precisión arbitraria. Para la dependencia en $w$ usa $\min_{-2\le w\le2}(\beta(w^2-1)+tw)=\min(-\beta,-|t|,3\beta-2|t|)$. Lee los patrones directamente del enumerador, exige un certificado por patrón y comprueba la salida de ambos programas.

En las 4759 clases el lado izquierdo de (3) **supera 600 000**. Esto da la contradicción. Los coeficientes concretos pueden variar con el compilador. En el [paquete de revisión](../paper/README.md) se incluyen los enteros verificados. Con `--leer paper/cinco.txt` se pueden comprobar de nuevo sin ejecutar el optimizador. Véanse la [revisión y las pruebas negativas](../review/2026-12-19-cinco.md).

Siguen pendientes los patrones con seis, siete, ocho o nueve direcciones. La desigualdad (2) solo se aplica tal cual a aristas cuyos cuadrados con las cuatro direcciones verticales son todos impares.
