# A lo sumo la mitad de las marcas de cualquier modelo perfecto de periodo 757

**Proposición asistida por ordenador.** Sea $A\subseteq[0,587]$ una regla de Sidon entera de 29 marcas con $0,1,585,587\in A$. Sea $B=A\setminus\{587\}$. Para todo conjunto $D$ de 28 elementos de $\mathbb Z/757$ cuyas diferencias orientadas de elementos distintos son todas diferentes, se cumple
$$
 |B\bmod 757\ \cap D|\le14. \tag{1}
$$
En particular, si hubiese [fallo en 585](intervalos.md#la-frontera-de-585), su recorte óptimo de diámetro 585 tendría que perder al menos la mitad de las marcas de **cualquier** regla circular de ese tamaño y periodo, permitiendo cualquier origen y orientación. La [regla conocida](../experiments/reglas.txt) es una de ellas. La proposición no presupone su optimalidad. La existencia de $A$ queda abierta. La [cota asintótica de dos tercios](interseccion.md) no se utiliza.

## 1. Qué modelos hay que comprobar

La equivalencia de estos conjuntos de diferencias de orden 27 es [conocida](../literature.md#modelos-de-periodo-757). Incluimos la reducción y un control pequeño para no tener que aceptar una clasificación externa.

Como $28\cdot27=756$, cada diferencia no nula aparece una vez. Para $g\in\mathbb Z/757$ sea $e_g$ el número de parejas $(a,b)\in D^2$ con $3a-b=g$. Se tiene
$$
 e_g\equiv1\pmod3,\qquad \sum_g e_g=784,\qquad \sum_g e_g^2=28^2+756.
$$
Para la congruencia contamos las cuádruplas $a_1+a_2+a_3-b=g$. Una rotación cíclica de las tres primeras entradas deja órbitas de tres o soluciones con las tres iguales. Fijados $a_1,a_2$, hay una posibilidad para $a_3-b$ salvo cuando $g=a_1+a_2$, en que hay 28. El total es congruente con $28^2$ módulo 3. Para el segundo momento, $3(a-a')=b-b'$ tiene $28^2$ soluciones con diferencias cero y una por cada una de las 756 diferencias no nulas, ya que 3 es unidad.

Por tanto $e_g-1$ son no negativos, suman 27 y sus cuadrados suman $27^2$. Solo uno es positivo. Con ese $g$ tenemos $3D=D+g$, de modo que $D-g/2$ es invariante bajo multiplicación por 3.

El 757 es primo y 3 tiene orden 9. Por ello un conjunto invariante de 28 marcas contiene el cero y tres órbitas de nueve puntos. Multiplicando por una unidad se puede exigir que una de ellas contenga el 1. De las $\binom{83}{2}=3403$ elecciones de las otras dos órbitas, sobreviven tres. Sus representantes mínimos son
$$
 (43,220),\qquad (68,193),\qquad (148,167).
$$
El [control por órbitas](../experiments/orden27.py) calcula directamente todas las diferencias y verifica que los tres conjuntos son múltiplos de la regla publicada centrada restando la media modular de sus 28 marcas. En total hay 84 múltiplos distintos de esa regla centrada. Al trasladarlos se dan exactamente 63588 modelos distintos, pues la media modular recupera la traslación.

## 2. Seleccionar quince coincidencias

El [recorrido](../experiments/mitad.cpp) genera las 84 clases de nuevo, esta vez comparando el mínimo lexicográfico entre las traslaciones de cada múltiplo que incluyen el cero. Se prueban las 757 traslaciones de cada representante.

Fijamos $E=\{0,1,585,587\}$. Para la copia estudiada todos los puntos de $D\cap(E\setminus\{587\})$ ya se cuentan. Para llegar a 15 seleccionamos exactamente las coincidencias que faltan entre $D\cap[2,584]$. Si hubiera más de 15 bastaría tomar un subconjunto. Las siguientes condiciones caracterizan las selecciones $C$ para las que $S=E\cup C$ es de Sidon.

1. Cada punto y cada pareja de puntos de $C$ son compatibles con $E$, lo que se comprueba directamente mediante sumas con repetición.
2. Para cada $p<q<r$ de $C$ ninguna de $p+q-r,p+r-q,q+r-p$ pertenece a $E$.

En efecto una colisión con una marca del extremo y tres marcas distintas de $C$ es exactamente la segunda condición. Si intervienen menos marcas distintas de $C$ la detecta la primera. Solo con marcas de $C$ es imposible por reducción modular. El programa selecciona en orden creciente. Al añadir el segundo índice de una terna prohibida, si se eligió el primero se excluye el tercero. Cada máscara de 32 bits representa a lo sumo 28 posiciones. Se corta una rama si quedan menos candidatas que coincidencias pendientes.

## 3. Cómo comprobar todas las extensiones

Dada la selección, sea $T$ el conjunto de sumas de dos marcas de $S$, con repetición. Una marca adicional $p$ es individualmente admisible si y solo si $2p\notin T$ y $p+a\notin T$ para todo $a\in S$. En efecto, son todas las sumas nuevas y no chocan entre sí. Las posiciones ya ocupadas tampoco pasan el test. La única posición interior omitida por encima de 585 es 586, que queda excluida por $2\cdot586=585+587$.

En una posible regla completa escribimos los cuatro primeros y últimos puntos hacia dentro como $(0,1,u,x)$ y $(0,2,v,y)$. Por la [desigualdad de perfiles](ausencia.md#extremos-de-un-posible-fallo),
$$
 u\ge4,\quad v\ge5,\quad 11\le u+v\le21,\quad x+y\le62,
 \qquad 82(2(u+v)-21)+74(u+v+x+y-36)\le2887.
$$
Aquí $u\ge4$ y $v\ge5$ porque las distancias 1 y 2 ya se usaron. Al sustituir $u+v\ge11$ se obtiene $x+y\le62$. Con $u+v\ge12$ ya se tiene $x+y\le59$, luego $x,y\le52$ porque ambos son al menos 7. Para $u+v=11$ solo cabe $(4,7)$, pues $(5,6)$ repite 4 y $(6,5)$ repite 5. Las seis primeras distancias en $(4,7)$ son $1,2,3,4,5,7$, de modo que $x\ge10$, $y\ge13$ y también $x,y\le52$. El tope $x+y\le62$ se alcanza en los filtros con las parejas $(0,1,4,10)$ y $(0,2,7,52)$, para las que sobran 67 unidades en la última desigualdad.

Las dos menores posiciones internas por cada lado, contando las ya seleccionadas y las admisibles de una en una, dan cotas inferiores para cada coordenada. Se puede truncar esas cotas en 53. Al sustituir una distancia mayor por 53 solo se debilita el filtro. El programa no exige expresamente las cotas individuales de 52. La rutina de mínimos compara con las dos posiciones ya seleccionadas más próximas por cada lado. Basta mirar esas dos porque se busca primero el mínimo y después el siguiente, que puede saltar a lo sumo una marca seleccionada. No se aplica el límite inferior $u+v\ge11$ a las estimaciones. Se descarta solo si superan un tope superior o si la expresión creciente supera 2887.

Cuando pasa el filtro, se prueban todas las formas de completar hasta 29 marcas en orden creciente de las **nuevas** posiciones de $[2,584]$. Al insertar una se añaden sus sumas y al volver se deshacen. Una posición descartada por una colisión no puede recuperarse añadiendo más marcas. Se corta cuando ni siquiera contando todas las opciones individuales restantes se llega a 29. Alcanzar 29 dispararía una aserción. El mayor tamaño visitado en esta fase fue 21, que no es una cota sobre otros dominios de búsqueda.

## 4. Reproducción

Desde la carpeta 005, con Python 3.15.3 y Apple Clang 21.0.0, ejecución determinista de un solo proceso, sin bibliotecas externas.

~~~bash
python3 -B experiments/orden27.py
python3 -B experiments/ausencia.py
c++ -std=c++20 -O3 -Wall -Wextra -Werror -pedantic experiments/mitad.cpp -o /tmp/erdos155-mitad
/tmp/erdos155-mitad < experiments/reglas.txt
~~~

El recorrido de intersecciones duró unos 14 segundos en local. Las cuentas impresas por orden son

| Clases | Copias | Nodos de selección | Selecciones | Pasan $u,v$ | Pasan $u,v,x,y$ | Nodos de extensión | Mayor tamaño visitado |
|---|---|---|---|---|---|---|---|
| 84 | 63588 | 185346074 | 10435201 | 2728828 | 1349752 | 40235007 | 21 |

La tabla de sumas usa índices de 0 a 1174 y una marca entera de turno por selección, inferior a $2^{31}$ incluso sumando los 583 turnos de preparación. Las inserciones dentro del mismo turno emplean entradas que estaban libres. Las cuentas acumuladas son de 64 bits. No se ha formalizado este recorrido en Lean.
