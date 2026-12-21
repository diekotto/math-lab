# Un óptimo global para 26 exponentes positivos

21 de diciembre de 2026 · [Verificación y alcance](../review/2026-12-21-a4.md) · [Certificado](../experiments/certifica26.py) · [Desigualdades en Lean](../lean/Erdos11/Optimo26.lean)

**Teorema.** Para cualquier conjunto $A$ de 26 enteros positivos distintos sea $D(A)$ la densidad natural relativa entre los impares positivos de aquellos $n$ para los que algún $n-2^a$, con $a\in A$, es positivo y libre de cuadrados. Entonces $D(A)\le D(B)$ para

$$
B=\{1,3,5,8,10,12,16,19,20,24,27,32,34,35,38,41,42,43,44,46,48,49,51,53,57,60\}.
$$

No hay límite superior para los exponentes de $A$. Al final se da un criterio necesario y suficiente de empate. La cuestión de representar **todo** impar suficientemente grande con exponente variable permanece abierta.

## 1. Criba y testigo

Seguimos la [reducción de Rakhmanov](https://erdosproblemaday.com/submission/xrfmpb) y la [prueba de 25](optimo.md#1-del-infinito-a-tres-cuadrados). Cada primo impar $p$ elimina, con probabilidad $1/p^2$ por bloque, las etiquetas que comparten un residuo $2^a\bmod p^2$. Los demás resultados son vacíos. Los primos son independientes por el teorema chino del resto en cada corte finito. Las diferencias no positivas solo afectan a un intervalo finito y la contribución de los primos omitidos tiende a cero. Esto da existencia de la densidad. Dividir bloques dentro de la capacidad del primo solo puede **bajar el fallo**. Condicionados los otros primos, si quedan etiquetas, el fallo exige que estén juntas en un bloque.

Dividimos en individuales desde 11. Para B esto ya es exacto. Los 325 pares dan 56 diferencias distintas entre 1 y 59. [Lean](../lean/Erdos11/Cola26.lean) comprueba $p^2\nmid 2^d-1$ para todo $1\le d\le59$ y todo primo $p\ge11$. También se puede comprobar por [división hasta la raíz cúbica](../experiments/verifica.py).

Los órdenes de 2 módulo 9, 25 y 49 son 6, 20 y 21. Hay seis celdas módulo 6, dispuestas en dos filas por paridad y tres columnas por residuo módulo 3. Los bloques P de módulo 20 viven en filas, hasta diez por fila. Los bloques Q de módulo 21 viven en columnas, hasta siete por columna. Refinamos P y Q hasta llenar cada capacidad o dejar solo individuales. La relajación favorece al rival, aunque las divisiones se hagan sin construir exponentes nuevos.

Sea $h_j$ el número de ternas de residuos módulo 9, 25 y 49 que eliminan $j$ etiquetas. Incluimos los resultados vacíos con su multiplicidad. El [recuento directo](../experiments/criba7.py) y el [cálculo en Lean de B](../lean/Erdos11/Optimo26.lean) dan la primera fila. La segunda es un control con $I=\{1,\ldots,26\}$. Los demás términos son cero.

| Lista | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B |420|1452|1233|504|1051|2346|2691|1106|216|6|
| I |420|1458|1215|522|914|2672|2468|1106|236|14|

En B asignamos a las celdas los siguientes nombres.

| | Primera columna | Segunda | Tercera |
|---|---|---|---|
| Pares | X = 12, 24, 42, 48, 60 | Y = 8, 20, 32, 38, 44 | Z = 10, 16, 34, 46 |
| Impares | W = 3, 27, 51, 57 | V = 5, 35, 41, 53 | U = 1, 19, 43, 49 |

Las parejas P son $(20,60),(24,44),(8,48),(12,32),(1,41),(3,43)$. Las Q son $(3,24),(27,48),(32,53),(20,41),(1,43)$. El resto son individuales. Así B ya ocupa todos los bloques disponibles.

## 2. El precio de perder nueve etiquetas

Sea $F_m$ la probabilidad de eliminar $m$ etiquetas prefijadas con los primos individuales desde 11. Es positiva y decrece con $m$. El fallo relajado, multiplicado por 11025, es

$$
L(h)=\sum_{j=0}^{26} h_j F_{26-j}.
$$

Usamos la [recurrencia de cocientes](optimo.md#2-cuánto-cuesta-una-novena-eliminación) hasta 26. La [cuenta entera](../experiments/certifica26.py) da $140 F_{17}<F_{16}$ y $149 F_m<F_{m-1}$ para $18\le m\le26$. En concreto,

$$
L(B)\le 6 F_{17}+
\left(216+\frac{1106}{149}+\frac{9697}{149^2}\right)F_{18}
<6F_{17}+224F_{18}<8F_{17}<F_{16}.
$$

En adelante suponemos $L(h)\le L(B)$. Ninguna terna elimina diez o más etiquetas y $h_9\le7$. Si $h_9=7$, con $h_8\ge80$ ya perdería porque $149+80>224$.

## 3. Tamaños y parejas residuales

Fijar una celda de tamaño $d$ como resultado módulo 9 borra sus etiquetas de P y Q. Llamaremos residuales a esos bloques. Una celda de ocho o más permite llegar a diez eligiendo, si hace falta, dos etiquetas distintas fuera.

Para $5\le d\le7$, si algún bloque residual completa nueve eliminaciones, basta añadir una etiqueta externa mediante el otro primo para llegar a diez. Si completa ocho, las 18 etiquetas restantes deben estar en bloques distintos del otro primo, pues dos juntas darían diez. Saldrían 18 ternas de nueve, imposible. Por tanto los bloques residuales tienen tamaño a lo sumo $7-d$.

Esto excluye siete, pues quedan etiquetas. Con seis, todos los bloques residuales son individuales. Fuera de su columna caben a lo sumo 14 etiquetas en Q. La columna suma al menos 12, de modo que la otra celda también tiene seis. Cada una de ellas obliga a que la fila opuesta tenga a lo sumo diez etiquetas en P, contradicción.

Por tanto todas las celdas tienen tamaño a lo sumo cinco y hay al menos dos cincos. Al borrar un cinco quedan 21 etiquetas y solo caben individuales y parejas.

Sean $p,q$ los números de parejas residuales P y Q, $S$ el número de cruces de una pareja P y una Q con una única etiqueta común y $D$ el de cruces disjuntos. Esta celda aporta $D$ ternas de nueve y

$$
19(p+q)-S-4D
$$

ternas de ocho. En efecto, una pareja y una de las 19 etiquetas restantes determinan los dos resultados que cubren ese triple. Un cruce simple se cuenta dos veces. Un cruce disjunto cubre cuatro triples y debe quitarse por completo. Las parejas idénticas no cubren un triple juntas.

La fila opuesta tiene al menos 11 etiquetas y fuera de la columna hay al menos 16. Luego $p\ge1$ y $q\ge2$. Además $S\le 2\min(p,q)\le p+q$. Solo con dos cincos se obtiene $h_8\ge2\cdot18\cdot3-4h_9\ge80$. Con la sección 2 queda **$h_9\le6$**.

## 4. Dos cincos en la misma fila

**Una columna con dos cincos.** Las otras dos columnas suman 16, así que hay al menos dos parejas Q comunes a ambos recuentos. Para cada cinco elegimos las parejas P de la fila opuesta. En total son al menos $26-20=6$ parejas disjuntas. Al cruzarlas con las dos Q, los cuatro extremos Q invalidan a lo sumo cuatro cruces. Quedan al menos $12-4=8$ ternas de nueve. Imposible.

**Sin columna compartida.** Hay dos o tres cincos. Cada una de sus columnas suma a lo sumo nueve, por lo que hay al menos tres parejas Q en las otras dos columnas. Cada pareja P residual evita al menos una de esas tres. Así $h_9$ domina la suma de los números $p$ sobre los cincos.

- Con tres cincos en una fila, cada uno deja al menos una pareja P en la fila de 11. La fila de 15 aporta al menos cinco parejas residuales más entre los tres recuentos. En efecto, para un bloque P de tamaño $s\ge2$ con $x,y,z$ etiquetas en las tres celdas, al borrar cada una aporta en total $(y+z-1)_++(x+z-1)_++(x+y-1)_+\ge2s-3\ge s-1$. Aquí $v_+=\max(0,v)$ y cada residuo tiene tamaño a lo sumo dos. Sumando sale al menos $15-10=5$. En total $h_9\ge8$.
- Si hay cincos en ambas filas, tomamos uno de cada una. Las parejas P de sus filas opuestas ya suman al menos seis. Un tercer cinco aportaría al menos una más. Con exactamente dos, las filas suman 13 cada una y las columnas 9, 9 y 8. Para cada cinco, las tres parejas P de la fila opuesta y las tres Q exteriores aportan al menos tres cruces disjuntos. Para igualar tres, los seis extremos de esas Q deben tocar las tres P, todos en la fila opuesta. La pareja Q de la columna de ocho es común a ambos recuentos y no puede estar a la vez en ambas filas.

Quedan X e Y de cinco en la misma fila, con Z de cuatro. La otra fila tiene cuatro en W, V y U, como en la tabla de B. El argumento solo usa los nombres y los tamaños de las celdas.

## 5. Qué fuerza la igualdad en seis

Seguimos trabajando con el rival ya refinado de la sección 1. La fila inferior tiene dos parejas P. En Q hay dos parejas por columna de nueve y una en la de ocho. Los bloques implicados son individuales o parejas porque cada uno queda intacto al borrar al menos uno de los dos cincos. Los números de parejas se siguen de las capacidades agotadas.

Para cada cinco cruzamos las dos P inferiores con las tres Q de las otras columnas. Son doce cruces entre los dos recuentos. Cada extremo de las P puede impedir un cruce disjunto, o dos si toca la única Q de la tercera columna, contada dos veces. A lo sumo se descuentan $4+2=6$. Por tanto $h_9=6$ y todas las desigualdades son igualdades.

1. La Q de la tercera columna une dos etiquetas de U y toca a las dos P inferiores, una en cada extremo. Una pareja idéntica solo descontaría un cruce por recuento. Cada P tiene su otro extremo en W o V y este pertenece a una pareja Q.
2. Cualquier pareja P superior que sobreviviera al borrar X o Y evitaría al menos una de las tres Q exteriores y daría otra terna de nueve. Así cada bloque P superior deja a lo sumo una etiqueta al borrar X y también al borrar Y. Solo puede ser individual o una pareja XY. Hay cuatro parejas XY porque la fila suma 14.
3. Una Q interna de W sobrevive al borrar X y debe cortar las dos P inferiores. Lo mismo vale en V al borrar Y. Es la única posibilidad de añadir una Q al recuento exterior sin aumentar $h_9$.

No hay parejas P y Q idénticas. B cumple estas condiciones. Aún hay que comparar los demás términos. De hecho [tres histogramas distintos](../review/2026-12-21-a4.md#recuento-independiente) empatan en $h_9=6$ y $h_8=216$.

## 6. El desempate por momentos

Sea $M_i=\sum_j h_j\binom ji$. Si tras los primos individuales quedan $i$ etiquetas, forman un subconjunto uniforme por simetría. La probabilidad condicional de fallo es $M_i/(11025\binom{26}i)$. Todos los tamaños tienen probabilidad positiva. Basta asignar primos distintos a las etiquetas que se quieren eliminar y pedir que los demás no toquen ninguna, con producto positivo por la convergencia de $\sum_p 26/p^2$. Así la dominación de todos los momentos basta, con desigualdad estricta si algún momento mejora.

Fijado un resultado módulo 9 que borra $d$ etiquetas, quedan $m=26-d$. Con $p,q,S$ como en la sección 3, su contribución a $\sum_i M_i x^i$ es

$$
(1+x)^d\left[1225+73mx+
(m(m-1)+47p+23q)x^2+
((m-2)(p+q)-S)x^3+(pq-S)x^4\right].
$$

Es el [recuento de subconjuntos cubiertos](optimo.md#5-comparación-de-todos-los-momentos) sin parejas idénticas. Tras borrar una celda una pareja puede pasar a individual o desaparecer. No se crean parejas nuevas.

En las columnas de X e Y, indexadas por $i=1,2$, escribimos

- $t_i$ para el número de extremos de las P inferiores en W o V, respectivamente. Se cumple $t_1+t_2=2$.
- $b_i,e_i$ para el número de parejas Q internas de la celda superior e inferior, respectivamente.
- $\ell_i$ para el número de etiquetas de la celda superior que están a la vez en una pareja P y en una Q.

Ponemos $b=\sum b_i$, $e=\sum e_i$, $\ell=\sum\ell_i$ y $z=\sum t_i b_i$. Las dos Q de cada columna usan $2+b_i-e_i$ etiquetas superiores y $2-b_i+e_i$ inferiores. Por tanto

$$
\ell\le4+b-e,\qquad z\le b+e.
$$

Para la segunda desigualdad basta $t_i b_i\le b_i+e_i$. Es inmediata si $t_i\le1$. Si $t_i=2$, ambas etiquetas inferiores están en Q, luego $2\le2-b_i+e_i$.

Agrupamos los polinomios interiores por $d$. La tabla suma cada cantidad sobre los resultados indicados. Denotamos por $s$ la suma de $S$ en las cuatro celdas de tamaño cuatro.

| $d$ | Resultados | $\sum p$ | $\sum q$ | $\sum pq$ | $\sum S$ |
|---|---:|---:|---:|---:|---:|
| 0 | 3 | 18 | 15 | 90 | $3(4+\ell)$ |
| 4 | 4 | 20 | $15+b$ | $76+6b-z$ | $s\le8+3\ell+2b$ |
| 5 | 2 | 4 | $6+e$ | $12+2e$ | $6+2e$ |

- Sin borrar nada hay cuatro cruces inferiores y $\ell$ superiores.
- Al borrar Z quedan $(p,q,S)=(6,5,4+\ell)$. Al borrar U quedan $(4,4,\ell)$. Al borrar la celda inferior de la columna $i$ entre las dos primeras, quedan $p=6-t_i$, $q=3+b_i$. Hay $2(2-t_i)$ cruces inferiores, $\ell_{3-i}$ superiores en la otra columna y a lo sumo $2b_i$ superiores en la propia. Esto da las cuatro sumas de la fila central.
- Al borrar el cinco de la columna $i$ quedan las dos P inferiores y $3+e_i$ parejas Q. Los cruces son $2+t_{3-i}+2e_i$ por la sección 5.

En B se tiene $(b,e,\ell,s,z)=(0,0,4,20,0)$. Restemos sus coeficientes interiores a los de cualquier finalista. Los grados 0 y 1 no cambian.

| $d$ | Grado 2 | Grado 3 | Grado 4 |
|---|---:|---:|---:|
| 0 | 0 | $3(4-\ell)\ge-3b$ | $3(4-\ell)\ge-3b$ |
| 4 | $23b$ | $20b+20-s\ge15b+3e$ | $6b-z+20-s\ge2e$ |
| 5 | $23e$ | $17e$ | 0 |

Al multiplicar la fila central por $(1+x)^4$, solo su término $23b x^2$ ya cubre las dos posibles pérdidas de $3b$. Los demás sumandos de las filas de cuatro y cinco, con sus respectivos factores, son no negativos. Así **B minimiza simultáneamente todos los momentos entre los finalistas**. Esto no valía antes de los descartes, pues $M_2(B)=102366>102343=M_2(I)$.

El fallo de cualquier rival original es al menos el de su relajación y esta nunca mejora a B. B no requiere relajaciones. Queda probada la optimalidad global.

## 7. Cuándo hay empate

Una lista de 26 es óptima **si y solo si** se dan ambas condiciones.

1. Su histograma real en 9, 25 y 49 coincide con el de B.
2. Para todo par de exponentes distintos y todo primo $p\ge11$, se cumple $p^2\nmid 2^{|a_i-a_j|}-1$.

La suficiencia se lee en la fórmula de $L$. Para la necesidad, la [mejora estricta al separar dos etiquetas](digitos.md#6-cuándo-se-alcanza-el-supremo) se aplica también a nuestros refinamientos. En la lista original hay solo finitos primos con colisiones. Si se divide algún bloque, podemos hacer que los demás primos dejen exactamente dos etiquetas separadas por esa división, con probabilidad positiva. El fallo condicional baja de $1/p^2$ a cero. Si hay empate, no se ha dividido nada.

En la familia final todos los tamaños de supervivientes tienen peso positivo. La igualdad de fallos obliga a igualdad de todos los momentos y, por inversión triangular, de los histogramas. Equivalentemente, en la sección 6 el grado 2 fuerza $b=e=0$ y el grado 3 fuerza $\ell=4$ y $s=20$. Es decir, las cuatro Q de las primeras dos columnas son mixtas y sus cuatro extremos superiores están en parejas P. Esto caracteriza el empate sin afirmar unicidad de la lista.
