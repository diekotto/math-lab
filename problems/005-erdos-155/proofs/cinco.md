# Cinco fallos de paso tres

**Proposición.** Para cinco fallos se cumple $N_5-N_1\ge121$. Hay dos pruebas. Una usa el resultado de Shearer y fija el mayor diámetro. El [segundo recorrido](#ambos-diámetros-libres) cubre los dos diámetros sin usar el resultado externo.

Sea $1\le N_1<\cdots<N_5$ con $F(N_i+3)\ge F(N_i)+2$ para cada $i$. Escribimos $m_i=F(N_i)+2$ y $G_m=J_m-1$. Usamos [los umbrales y recortes](separacion.md) y [la separación para cuatro fallos](cuatro.md). En particular $G_{m_i}=N_i+2$, $G_{m_i-1}=N_i$ y $m_{i+1}\ge m_i+2$.

## Índices pequeños

En una regla de $m\ge3$ marcas las $2m-3$ distancias de rango uno o dos suman tres veces el diámetro menos los dos huecos extremos. Por tanto
$$
3G_m\ge (2m-3)(2m-2)/2+3.
$$
Si $N_1=1$, ya sabemos que $m_2\ge9$, luego $m_5\ge15$. Se obtiene $G_{15}\ge127$ y $N_5-N_1\ge124$.

Si $N_1>1$, teníamos $m_1\ge9$. La desigualdad da $G_9\ge41$ y $G_{10}\ge52$. Las reglas
$$
(0,1,4,9,15,22,32,34),\qquad (0,1,5,12,25,27,35,41,44)
$$
dan $G_8\le34$ y $G_9\le44$. Ninguno de los dos incrementos puede valer dos. Así $m_1\ge11$ y $m_5\ge19$.

## La cota que se deduce de Shearer

En el óptimo final de $m=m_5$ marcas, tomamos las diez primeras y las diez últimas, medidas desde sus extremos respectivos. A lo sumo comparten una marca. Las dos listas $a,b$ empiezan por 0, sus primeros huecos son 1 y 2, y las 90 diferencias internas positivas son distintas en conjunto. Escribimos $C_j=\max_{i+h=j}(a_i+b_h)$. En particular
$$
\max(a_9,b_9)\le C_9\le G_m-G_{m-9}\le G_m-G_{m_1-1}=N_5-N_1+2.
$$

[Shearer, 1999, p. 4 y tabla 2](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1r31/pdf/#page=4) comunica que $M(2,9)=121$ y que la pareja óptima es única hasta las simetrías. La tabla da
$$
(0,4,13,45,46,69,94,109,116,121),\qquad
(0,3,19,21,29,57,87,101,107,118).
$$
Sus huecos exteriores son 4 y 5 en una y 3 y 11 en la otra. Así $\max(a_9,b_9)\ge122$, y se obtiene $N_5-N_1\ge120$. Aquí se utiliza el resultado informático previo, incluida la unicidad. Se comprobaron las diferencias y extremos del ejemplo. No se repitió la búsqueda de Shearer.

## La frontera de 122

Si la amplitud es 120, se fuerza la igualdad de los índices $m_i=m-2(5-i)$ y una de las listas termina en 122. La otra acaba antes porque su longitud es una de las diferencias. Para cada $s=1,\ldots,4$,
$$
C_{2s}\le N_5-N_{5-s},\qquad C_{2s+1}\le N_5-N_{5-s}+2.
$$
Restar la separación mínima de los $5-s$ primeros fallos da los límites
$$
(C_1,\ldots,C_9)\le(2,49,51,85,87,108,110,120,122).
$$

[El programa](../experiments/cinco.cpp) fija primero la lista larga $a$ con ambos huecos iniciales posibles. Para colocar $a_i$ respeta los topes de $C_i,C_{i+1}$ usando $b_0,b_1$. Los $9-i$ huecos que quedan hasta 122 suman al menos lo que suman las $9-i$ diferencias libres más pequeñas antes de colocar $a_i$. En cada paso se comprueban las distancias a las marcas anteriores y, por separado, a 122, incluida la posible igualdad con una distancia recién creada. Al principio se ocupan también las diferencias a 122 de las dos primeras marcas y el primer hueco de la lista corta.

Con $a$ completa se imponen los topes $b_i\le\min_{0\le j\le9-i}(H_{i+j}-a_j)$, con $H$ el vector anterior. Las posiciones de $b$ que quedan compatibles se actualizan como en [el recorrido por lados](cuatro.md#comprobación-finita). Al poner $x$ se añade la máscara de diferencias a las marcas ya presentes de $b$ y se eliminan todas las posiciones mayores a distancia ocupada de $x$. Una igualdad nueva $y-b_j=x-b_k$ con $y>x$ también cae así, pues $y-x=b_j-b_k$. Cada iteración descarta una posición candidata. Se para si faltan posiciones o si la menor sobrepasa el tope actual. Se usan desplazamientos de 0 a 127 en enteros de 128 bits sin signo. Los topes de la lista corta son no negativos por monotonía de $H$ y porque $a_j\le H_j$ para $j>0$.

## Reproducción

Con Apple Clang 21.0.0, un solo proceso, unos 68 segundos de ejecución. Desde la carpeta 005 se compila y ejecuta [el código](../experiments/cinco.cpp). En otras arquitecturas puede omitirse la opción de CPU.

~~~bash
set -euo pipefail
c++ -mcpu=native -std=c++20 -O3 -Wall -Wextra -Werror -pedantic experiments/cinco.cpp -o /tmp/erdos155-cinco
/tmp/erdos155-cinco
~~~

| Marcas | Diámetro | Largas desde 1 | Pares | Largas desde 2 | Pares |
|---|---|---|---|---|---|
| 4 | 14 | 7 | 1 | 5 | 1 |
| 6 | 37 | 859 | 5 | 799 | 2 |
| 8 | 73 | 301926 | 1 | 285006 | 2 |
| 10 | 122 | 160267282 | 0 | 134314762 | 0 |

Los tres primeros casos son controles con los topes de recorte simultáneos para cada tamaño, más restrictivos que solo pedir diferencias distintas. Las dos últimas columnas de pares en la fila de diez marcas excluyen la amplitud 120. Así $N_5-N_1\ge121$. No se afirma que la amplitud 121 se pueda realizar ni que la enumeración local verifique la unicidad en diámetro 121.

## Ambos diámetros libres

Se puede prescindir de la unicidad y de la cota inferior de Shearer. Si $N_5-N_1\le120$ y $N_1>1$ se tienen los mismos nueve topes $H$, ya que $m_{5-s}\le m_5-2s$ implica
$$
G_{m-2s}\ge G_{m_{5-s}},\qquad G_{m-2s-1}\ge G_{m_{5-s}-1}.
$$
Fijamos $a_1=1$, $b_1=2$ y dejamos que ambos diámetros sean cualesquiera hasta 122. Se exige $a_i\le H_i$, además $a_i\le H_{i+1}-2$ para $i<9$, y todos los topes mixtos al elegir $b$. Al iniciar la izquierda se descartan las posiciones 2 y 3 porque ambas repetirían la distancia 2 de la derecha. Se prolongan las dos listas como en el recorrido por lados pero formando cada conjunto de distancias nuevas directamente por restas.

Después de completar $a$, si $g$ es el hueco final de $b$ y $d$ la primera diferencia todavía libre, las 16 distancias de rango uno y dos de $b$ distintas de la inicial suman $3b_9-4-g\le3\cdot122-4-d$. Deben caber las 16 menores distancias libres. En el [contraste](../experiments/contraste_cinco.cpp) solo pasan 1234568494 de 1368315723 primeras listas. Ninguna permite una segunda lista. Los números de la [revisión independiente](../review/2026-12-22-cinco.md) se obtuvieron separando $a_2=4,5$ y $a_2\ge6$. El código conservado recorre la unión de ambas partes.

~~~bash
set -euo pipefail
c++ -mcpu=native -std=c++20 -O3 -Wall -Wextra -Werror -pedantic experiments/contraste_cinco.cpp -o /tmp/erdos155-contraste-cinco
/tmp/erdos155-contraste-cinco 122
~~~
