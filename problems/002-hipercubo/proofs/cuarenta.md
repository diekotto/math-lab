# Cuarenta cuadrados pares como mínimo

**Teorema.** En cualquier subgrafo de $Q_9$ sin ciclos de longitud cuatro, si hay al menos 1533 aristas, **al menos 40 de los 4608 cuadrados** tienen cero o dos lados elegidos.

Se usa la [distancia mínima de ocho cambios](ocho-cambios.md), la [reducción a correcciones](treinta-y-dos.md#1-de-pocos-cuadrados-pares-a-pocos-cambios-de-arista) y la [exclusión de cambios alrededor de un cuadrado](siete-caras.md). Esta última incluye una tabla asistida por ordenador. No se usa la cota externa para $Q_8$.

## 1. Tamaño de una corrección

Si hay menos de cuarenta cuadrados pares, su número $s$ es a lo sumo 38 por paridad. Buscamos el conjunto mínimo $F$ de aristas cuyo cambio da un grafo impar. Escribamos $f=|F|$. Ya sabemos que $f\ge8$. Veamos que $f\le10$.

Al cortar en una dirección con el mínimo número $c$ de cuadrados pares transversales, las dos caras tienen $a\le b$ cuadrados pares, con $a+b+c=s$ y $c\le2s/9\le8$. Si las dos caras admiten correcciones de tamaños $u,v$, respectivamente, se puede usar una de tamaño $2u+c$. También se puede corregir con $u+v$ aristas internas más el lado menor de un corte de $Q_8$ de a lo sumo $u+v+c$ aristas. Son los [dos métodos de corrección](treinta-y-dos.md#1-de-pocos-cuadrados-pares-a-pocos-cambios-de-arista).

En $Q_8$ con hasta once cuadrados pares basta una arista y con hasta veinte bastan cuatro. Para el segundo dato, en la [reducción de veinte](veinte.md#1-la-clasificación-local) hay una corrección de a lo sumo cinco, cuyo tamaño es par cuando hay veinte cuadrados pares pues cada arista está en siete cuadrados. Para diecinueve el mínimo transversal es como máximo cuatro. Si ambas caras tienen cuadrados pares, tienen al menos seis cada una y la menor a lo sumo nueve. Si hay a lo sumo dos transversales basta el primer método. Con tres o cuatro, la cara mayor tiene a lo sumo diez, así que bastan una y dos aristas internas y a lo sumo un puente. Con una cara sin cuadrados pares basta el primer método.

Si $a\le11$, tenemos $f\le2+c\le10$. Si $c\le2$, basta $a\le19$ para tener $f\le8+c\le10$. Con $a\ge12$ y $b>20$ tenemos $a+c\le17$, luego $c\le5$. En ese caso $a\le14$ si $c\ge3$, y con catorce bastan dos aristas. Así $f\le4+c\le9$. Queda $b\le20$, donde $u+v+c\le16$. Un corte de $Q_8$ con a lo sumo 16 aristas tiene un lado de a lo sumo dos vértices. En efecto, para un lado de tamaño $j\le128$ la [cota de aristas internas](rigidez-1530.md#2-por-qué-las-dos-clases-no-pueden-tener-solo-pesos-unitarios) da al menos $j(8-\log_2 j)$ aristas del corte, más de 16 para $3\le j\le128$ por concavidad. El segundo método da $f\le4+4+2=10$.

## 2. Un grafo sobre los cambios

En cada cuadrado emparejamos tantos cambios como se pueda, con parejas disjuntas dentro del cuadrado. El grafo $J$ sobre las $f$ aristas de $F$ que enlaza esos pares es simple. Cada emparejamiento reduce en dos el recuento por incidencias. Por tanto

$$s=8f-2|E(J)|,\qquad |E(J)|\ge4f-19.$$

Un vértice del cubo toca como máximo cuatro cambios. En otro caso invertir los nueve en él reduce $f$ sin afectar a los cuadrados pares. Llamaremos estrella al conjunto de cambios incidentes en un punto.

- Un triángulo de $J$ es una estrella de tres. Tres aristas paralelas no son vecinas dos a dos en el cubo transversal. Dos paralelas y una que toca a ambas exigirían dos emparejamientos por una misma arista en un cuadrado. Tres direcciones distintas requieren que las tres aristas se toquen dos a dos, y el cubo es bipartito.
- Un cambio exterior a una estrella enlaza en $J$ con a lo sumo uno de sus miembros. En efecto, el cambio debe formar cuadrado con el centro de la estrella, y hay a lo sumo un cuadrado que contiene un punto y una arista que no pasa por él.
- Si ningún punto toca más de dos cambios en un subconjunto, el subgrafo de $J$ que inducen no tiene triángulos y dos de sus vértices tienen a lo sumo dos vecinos comunes.

Para la última afirmación, dos cambios que se tocan no tienen un tercer cambio por su encuentro y las demás coincidencias exigirían emparejarlo con ambos en el mismo cuadrado. Dos paralelos disjuntos solo pueden compartir los dos paralelos en posiciones intermedias si están a distancia dos en el cubo transversal. A distancia uno el único cuadrado común no permite usar el mismo cambio dos veces.

Quedan dos disjuntos de direcciones distintas. Un vecino común debe tocar a ambos o ser paralelo a uno y tocar al otro. Esto exige que sus extremos más próximos disten uno. Podemos escribir los cambios como $0,i$ y $k,kj$, usando conjuntos de coordenadas. Las posibles aristas comunes son $0,k$, $k,ki$ y $0,j$. La primera comparte con la segunda el cuadrado de la primera arista inicial, y con la tercera el de la segunda arista inicial. A lo sumo dos son vecinos comunes.

## 3. Una estrella como máximo

En un grupo de $n$ cambios sin estrellas de tres, el número $l$ de enlaces internos cumple

$$\sum_v\binom{d_v}2\le2\left(\binom n2-l\right),\qquad (2l/n)^2+2l/n\le2(n-1),$$

donde los grados son los del grafo de emparejamientos en el grupo. La primera desigualdad cuenta vecinos comunes en las parejas no enlazadas. La segunda usa Cauchy. Se obtienen las siguientes cotas, usando también la ausencia de triángulos.

| $n$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $l$ a lo sumo | 4 | 5 | 8 | 10 | 12 | 15 | 18 |

Para ocho la desigualdad permitiría trece. Entonces los grados tendrían que ser dos cuatros y seis treses por la primera desigualdad, con igualdad en cada pareja no enlazada. Cada vértice de grado tres tiene cuatro no vecinos con dos vecinos comunes cada uno. Sus tres vecinos aportan pues ocho continuaciones y han de incluir ambos vértices de grado cuatro. Pero estos no pueden ser vecinos de los seis de grado tres.

Así $|E(J)|\ge4f-19$ exige una estrella de tamaño máximo $p\in\{3,4\}$, con centro $x$. Retiramos sus cambios y suponemos que los $n=f-p$ restantes ya no contienen una estrella de tres. Sea $u$ el número de estos cambios que enlazan con la estrella. La tabla y $\binom p2+u+l\ge4f-19$ dan

| $f$ | $p$ | $n$ | $u$ como mínimo |
|---:|---:|---:|---:|
| 8 | 3 | 5 | 5 |
| 8 | 4 | 4 | 3 |
| 9 | 3 | 6 | 6 |
| 9 | 4 | 5 | 6 |
| 10 | 3 | 7 | 8 |
| 10 | 4 | 6 | 7 |

Las últimas tres filas son imposibles. Para las demás trasladamos $x$ a cero. Cada uno de esos $u$ cambios va de un punto $i$ de peso uno a un punto $ij$ de peso dos. Dos de ellos solo pueden enlazarse en $J$ si empiezan en el mismo $i$. Si terminan en la misma pareja, el cuadrado que los contiene ya se ha usado en su emparejamiento con la estrella. Si son paralelos con orígenes distintos, esos orígenes distan dos. Por ello sus enlaces internos forman un emparejamiento y hay a lo sumo $\lfloor u/2\rfloor$.

Si $u=n$ queda $|E(J)|\le\binom p2+n+\lfloor n/2\rfloor$. Con $u=n-1$ el cambio restante solo puede enlazar con un extremo por pareja de ese emparejamiento, pues no hay triángulos. Incluyendo esos enlaces queda $|E(J)|\le\binom p2+2(n-1)$. En las tres filas aplicables las cotas son inferiores a $4f-19$.

## 4. Dos estrellas

Tras retirar la primera estrella tomemos una segunda de tamaño máximo $q\ge3$ entre los cambios restantes, con centro $y$. Quedan $h=f-p-q$ aristas, ninguna por $x,y$. Sus enlaces internos son a lo sumo $\binom h2$ si $h\le3$ y cuatro si $h=4$. Este último caso solo ocurre con $p=q=3$, de modo que no hay estrella de cuatro y una de tres permite a lo sumo un enlace desde el cuarto cambio.

Según la distancia entre centros se añaden las siguientes cotas a las cuentas internas de los tres grupos.

1. Si son vecinos, hay a lo sumo $q$ enlaces entre estrellas y cada arista restante solo puede enlazar con una de las dos. En efecto, una arista que no pasa por los centros y tiene extremos vecinos de ambos es la opuesta a $xy$ en un cuadrado. Su enlace con cualquiera de las dos estrellas usa ese mismo cuadrado.
2. Si distan dos, hay a lo sumo dos enlaces entre estrellas, pues solo dos cambios por $y$ pueden alcanzar un vecino de $x$. Cada arista restante puede enlazar con ambas estrellas, pero entonces tiene un extremo vecino común de $x,y$, por paridad.
3. Si distan más, no hay enlaces entre estrellas y conservamos la cota de dos por cambio restante.

| $f$ | $p,q$ | Distancia 1 | Distancia 2 | Distancia mayor | Necesarios |
|---:|:---:|---:|---:|---:|---:|
| 8 | 4,4 | 16 | 14 | 12 | 13 |
| 8 | 4,3 | 13 | 13 | 11 | 13 |
| 8 | 3,3 | 12 | 13 | 11 | 13 |
| 9 | 4,4 | 17 | 16 | 14 | 17 |
| 9 | 4,3 | 15 | 16 | 14 | 17 |
| 9 | 3,3 | 15 | 17 | 15 | 17 |
| 10 | 4,4 | 19 | 19 | 17 | 21 |
| 10 | 4,3 | 18 | 20 | 18 | 21 |
| 10 | 3,3 | 17 | 20 | 18 | 21 |

En todos los casos que alcanzan la última columna, los cambios tocan un solo cuadrado común. A distancia uno, si hay un cambio restante, es el único y debe enlazar con alguna de las estrellas. Su extremo próximo forma un cuadrado con $xy$. A distancia dos, todos los cambios restantes deben enlazar con ambas estrellas y su extremo próximo pertenece al cuadrado de diagonal $xy$. Con $h=0$ basta un cuadrado que contenga a ambos centros.

Cada cuadrado par contiene un cambio y por tanto toca ese cuadrado común. La [exclusión de cambios alrededor de un cuadrado](siete-caras.md) lo impide, con lo que $s\ge40$.
