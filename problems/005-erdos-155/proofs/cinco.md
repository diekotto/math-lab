# Cinco fallos de paso tres

**Proposición.** Para cinco fallos se cumple $N_5-N_1\ge121$. La [ampliación final](#ampliación-y-clasificación-de-la-igualdad) eleva la cota a 122. Las secciones previas dan 120 y 121. Hay dos pruebas de 121. Una usa el resultado de Shearer y fija el mayor diámetro. El [segundo recorrido](#ambos-diámetros-libres) cubre los dos diámetros sin usar el resultado externo.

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

## Ampliación y clasificación de la igualdad

**Teorema.** En realidad $N_5-N_1\ge122$. En caso de igualdad, sean $p=N_2-N_1$, $u=N_3-N_1$ y $v=N_4-N_1$. Se requiere
$$
p\in\{12,13\},\qquad 35\le u\le54,\qquad
71+\mathbf1_{u\ge51}\le v\le92.
$$
Los 872 repartos pasan el modelo de recortes simultáneos de [cuatro fallos](cuatro.md#los-repartos-de-71). En este modelo se eligen por separado los extremos de cada óptimo y no se exige extenderlos a reglas completas.

Para una supuesta amplitud $D-2$ las cotas del argumento de ambos diámetros libres son
$$
H(D)=(2,D-73,D-71,D-37,D-35,D-14,D-12,D-2,D).
$$
El caso $N_1=1$ daba al menos 124, de modo que basta $N_1>1$. Los topes crecen con $D$. Ejecutando el [recorrido de diámetros libres](../experiments/contraste_cinco.cpp) con 125 se obtienen 2095041176 listas izquierdas y pasan la suma de rangos 1980073408. Hay **tres** parejas. El menor $D$ admitido por sus recortes es el máximo de los términos de $C+(0,73,71,37,35,14,12,2,0)$. Los vectores ordenados por ese mínimo son

| $D$ mínimo | $C_1,\ldots,C_9$ |
|---|---|
| 124 | 2 8 32 52 70 100 111 114 124 |
| 125 | 2 8 25 45 76 86 98 114 125 |
| 125 | 2 12 30 61 70 84 113 116 125 |

Esto da la separación y fuerza en la igualdad, tras orientar,
$$
a=(0,1,5,32,52,70,100,111,114,124),\quad
b=(0,2,8,17,42,63,75,91,98,120).
$$
Como $a_9=124$, se tienen $m_i=m_5-2(5-i)$ y, al quitar las nueve primeras marcas, queda un óptimo de $m_1-1$ marcas. Por $C_7,C_5,C_3$ se obtiene $p\le13$, $u\le54$ y $v\le92$. Las cotas inferiores proceden de los dos, tres y cuatro primeros fallos, incluida la condición $u\le50$ cuando $v=71$.

En sentido inverso, para cualquiera de los $2(16\cdot22+4\cdot21)=872$ repartos, los topes de la quinta pareja son
$$
(2,122-v,124-v,122-u,124-u,122-p,124-p,122,124),
$$
que dominan el primer vector de la tabla. Para los dos y tres primeros fallos sirven los perfiles de recortes $(2,9,14)$ y $(2,9,17,30,37)$ de [la prueba anterior](cuatro.md), ya que $u-p\ge22$. Cuando $u\le50$ se tiene $v-u\ge21$ y sirve la segunda fila de recortes de cuatro fallos. Si $u\ge51$ entonces $v\ge72$, $v-u\ge18$ y se usan
$$
(0,1,9,16,26,47,60,71),\qquad(0,2,6,20,39,42,69,74)
$$
con vector $(2,9,20,39,47,69,74)$. Esto comprueba la suficiencia en el modelo.

### Reproducción ampliada

El recorrido de 125 tardó unos 801 segundos de reloj, con un núcleo y otras pruebas concurrentes. El [control de los repartos](../experiments/repartos_cinco.py) verifica las diferencias, los mínimos y todos los repartos, también los descartados.

~~~bash
set -euo pipefail
c++ -mcpu=native -std=c++20 -O3 -Wall -Wextra -Werror -pedantic experiments/contraste_cinco.cpp -o /tmp/erdos155-contraste-cinco
/tmp/erdos155-contraste-cinco 125 | python3 -B experiments/repartos_cinco.py
~~~

### Segunda comprobación de la cota y la unicidad

El recorrido de [diámetro fijado](../experiments/cinco.cpp) acepta ahora el diámetro de la lista larga como argumento. En los tres casos se imponen los mismos topes $H(124)$, incluso para diámetros menores. Combinado con la unicidad publicada por Shearer para el máximo 121 se obtiene otra comprobación hasta $D=124$.

~~~bash
set -euo pipefail
c++ -mcpu=native -std=c++20 -O3 -Wall -Wextra -Werror -pedantic experiments/cinco.cpp -o /tmp/erdos155-cinco
for longitud in 122 123 124; do
    /tmp/erdos155-cinco "$longitud"
done
~~~

| Diámetro | Largas desde 1 | Pares | Largas desde 2 | Pares |
|---|---|---|---|---|
| 122 | 172811684 | 0 | 145357795 | 0 |
| 123 | 190347603 | 0 | 178632611 | 0 |
| 124 | 208345278 | 1 | 175830727 | 0 |

La única pareja es la misma que en el barrido de ambos diámetros libres. El recuento en 122 cambia respecto al primer ensayo porque los topes intermedios son dos unidades mayores. Los tres recorridos seguidos tardaron 425 segundos de reloj con un trabajador. Hay una [restricción adicional sobre los fallos anteriores](anteriores.md) al prolongar la pareja única.
