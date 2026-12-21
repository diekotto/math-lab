# A5 · Qué ocurre si solo podemos cambiar algunas etiquetas

[Tablas de A2](digitos.md) · [Objetivo](../rutas/optimos.md) · [Verificador](../experiments/intercambios.py) · [Contraste](../experiments/test_intercambios.py)

**Resultado general.** La reducción a una familia finita de patrones sigue siendo válida aunque se fijen de antemano algunos exponentes. Esto permite preguntar por el mejor cambio de una, dos o más etiquetas. Una condición necesaria de una ganadora restringe los movimientos de una sola etiqueta en una sola base auxiliar.

**Resultado para 25.** La lista R del [revisor de Rakhmanov](https://erdosproblemaday.com/submission/xrfmpb) necesita **dos sustituciones para mejorar** y **tres para alcanzar el óptimo global**. Con dos, toda mejora obliga a retirar exactamente 21 y 23. La mejor reducción del fallo en ese entorno es del $58{,}5842891\,\%$ redondeado a siete decimales. Se alcanza introduciendo 57 y 395. Tras ese cambio basta sustituir 4 por 28 para alcanzar el óptimo global.

Contamos sustituciones como $|R\setminus A|$ sobre listas sin orden de 25 exponentes positivos distintos. El resultado vale sin limitar los exponentes introducidos y sin trasladar la parte de R que se conserva. El óptimo de tres cambios tiene la misma densidad que A y mejora el fallo de R aproximadamente un $58{,}613829\,\%$. Ni siquiera aceptando empates intermedios se puede mejorar R con cambios individuales.

## 1. Fijar una parte de los exponentes

Sean $C$ un conjunto de $k-r$ exponentes positivos distintos y $r\ge1$ el número de etiquetas libres, con $k\ge2$. Para cada primo auxiliar $q<k$ usamos exactamente la altura de A2,
$$
h_q=1+\lfloor(k-2)/(q-1)\rfloor .
$$
Las etiquetas fijas llevan sus propios exponentes como códigos en todas las bases y profundidades. En cada $q<k$ enumeramos las inyecciones de las etiquetas libres en los residuos módulo $q^{h_q}$ que no coinciden con ningún código fijo en ese módulo. Se pueden usar ceros en los dígitos superiores de los códigos libres. Para $q\ge k$ se asignan a las libres primeros dígitos distintos y ajenos a los de las fijas, lo que siempre es posible.

**Refinamiento.** Partimos de cualquier extensión entera de $C$. En cada nodo agrupamos por el siguiente dígito original. Mientras quede algún dígito sin ocupar y haya un grupo repetido con al menos una etiqueta libre, movemos una etiqueta libre de ese grupo al dígito sin ocupar. Esto conserva las fijas y nunca junta etiquetas que antes tenían distinto dígito dentro del nodo. Un hijo con dos o más etiquetas y alguna libre solo puede quedar cuando se ocupan los $q$ hijos, así que su tamaño baja al menos en $q-1$. Los hijos que solo contienen fijas pueden seguir siendo grandes. En ellos basta copiar todos los dígitos originales.

El [invariante de A2](digitos.md#2-refinamiento-simultáneo) vale para todas las parejas. Tras $h_q$ niveles, toda etiqueta libre está separada de las demás. Por tanto **la altura no depende de la amplitud de las fijas**, aunque algunas coincidan en muchos niveles. El teorema [reduccionFijas de Lean](../lean/Erdos11/Digitos.lean) comprueba el refinamiento por base manteniendo literalmente los códigos fijos. El teorema anterior sin fijas se deduce tomando todas las etiquetas móviles.

**Recíproco.** Para cualquier patrón de la familia y cualquier corte finito se aplican las congruencias chinas solo a las etiquetas libres, sumando múltiplos del módulo común hasta evitar las repeticiones y los exponentes fijos. Se recuperan todas las particiones del corte. Cada pareja con alguna etiqueta libre solo comparte factores de
$$
M_k=\prod_{q<k}q^{h_q-1}
$$
y para las fijas se usa su diferencia real. Por tanto solo hay finitos primos con colisión en cada patrón. Por refinamiento y por la cota $k/Y$ de la cola se obtiene
$$
\sup_{A\supset C,\ |A|=k}D(A)=\max_{P\text{ de esta familia}}D(P).
$$
También se conserva la condición de igualdad de A2, con las etiquetas fijas en su sitio. Para acotar el mejor resultado a distancia a lo sumo $r$ de una lista basta maximizar sobre sus subconjuntos $C$ de tamaño $k-r$. La reducción permite repeticiones de residuos en los cortes.

**Una pareja se puede fijar ya en A2.** Dada una tabla sin etiquetas fijas y una pareja $ij$, en cada corte se pueden fijar exactamente $a_i=1$ y $a_j=1+g_{ij}$. En cada potencia prima del corte las diferencias de los códigos y $g_{ij}$ tienen la misma valuación truncada. Una unidad local lleva la primera a la segunda, por división por la potencia común e inversión de la parte unidad. Tras una traslación se fijan los dos valores. Combinamos las transformaciones y levantamos solo el resto. Así el supremo general es el máximo de los supremos con una pareja fija $1,1+g$ entre los divisores $g$ de $M_k$. No se deduce que se alcance alguno de esos supremos.

## 2. Qué exige una ganadora en una base auxiliar

Para una tabla libre de A2 tomamos los periodos $d_p$ que dividen $M_k$. Son los únicos que pueden juntar etiquetas en la tabla. En una criba finita con cola individual y libertad completa de residuos podemos usar en su lugar todos los periodos explícitos. Fijemos una etiqueta $i$ y una base auxiliar $q$. Sea $r$ el mayor $v_q(d_p)$ entre las colisiones de $i$, con $r=0$ si no hay ninguna que use $q$.

Para cada $j\ne i$ sea $t_j$ el menor $v_q(d_p)>0$ entre los periodos considerados para los que la pareja no coincide pero sí coincide en todos los demás factores de $d_p$. Si no existe, ponemos $t_j=\infty$. Al cambiar solo los dígitos de $i$ en base $q$, las posiciones que introducen alguna colisión nueva con $j$ son exactamente los residuos de $c_q(j)$ módulo $q^{t_j}$, con el conjunto vacío para infinito. Son clases anidadas para un mismo $j$.

**Condición necesaria.** Todo residuo fuera de la clase original de $i$ módulo $q^r$ tiene que caer en al menos una de esas prohibiciones. De lo contrario el cambio separaría una pareja en un periodo sin juntar ninguna nueva. Aunque los códigos resultantes no fueran inyectivos, podemos refinarlos como en A2. En la tabla refinada los periodos que no dividen $M_k$ siguen sin colisiones y en los demás se conserva la mejora estricta. En el modelo finito basta realizar directamente los residuos. En ambos casos se contradice la optimalidad.

En particular, si $s_j=v_q(g_{ij})$, para cada $0\le t<r$,
$$
\sum_{j:\,s_j=t}q^{t+1-t_j}\ \ge\ q-1 .
$$
En efecto, cada una de las $q-1$ ramas que se separan de $i$ justo en el nivel $t$ debe estar cubierta. Solo sirven los $j$ de esa rama y cada prohibición cubre la fracción $q^{t+1-t_j}$ de ella. Para un corte se lee $s_j$ en la diferencia de residuos hasta la profundidad que use el corte. La mera suma puede contar coberturas repetidas.

**Un caso de exclusión.** Si $q<k\le2q-1$ y entre los periodos que dividen $M_k$ solo uno distinto $d=qb$ es múltiplo de $q$, cada clase de los códigos módulo $b$ debe usar tantos primeros dígitos de $q$ como sea posible. Si faltase uno y hubiera una repetición, se podría cambiar una de las dos etiquetas. Como $v_q(M_k)=1$, no hay otro nivel relevante. Cuando toda clase módulo $b$ tiene a lo sumo $q$ etiquetas, queda excluida toda colisión en $d$. Para $k=q+1$ y $b>1$ esto se cumple en las tablas saturadas de A2 porque alguna base divisora de $b$ ya usa más de un hijo en la raíz.

**Límite del criterio local.** En el corte en 7, si están ocupadas las 20 clases P y las 21 clases Q, cambiar una etiqueta sin añadir ninguna coincidencia obliga a conservar sus dos clases. En efecto, otra clase ya tiene una etiqueta distinta. Por tanto debe quedarse en el mismo residuo módulo 420. Pasa en A y B, en R y en las 25 consecutivas. Para distinguirlas hay que permitir intercambios que pierden en un periodo y ganan en otro, o mover varias etiquetas.

## 3. Todas las sustituciones de hasta dos exponentes en R

Tomamos
$$
R=\{1,2,4,5,\ldots,24,46,63\}.
$$
Hay $\binom{25}2=300$ maneras de elegir los dos retirados. Para cada elección, las sustituciones en el corte en 7 son pares de residuos $0\le x\le y<420$, incluyendo repeticiones. Son $300\cdot420\cdot421/2=26523000$ casos. También se incluyen los cambios de un solo exponente, pues podemos reponer el otro.

Usamos el fallo relajado, multiplicado por 11025, con los pesos $F_m$ de [A3](comparador.md). Es una cota inferior del fallo real en las mismas unidades. En R es exacto. Los últimos recuentos de R son $h_7=812$, $h_8=97$, $h_9=1$ y no hay más. Si $u_i$ acota $F_i/F_{i-1}$, como $u_{17}<1/140$ y las cotas decrecen,
$$
L(R)\le F_{16}+(97+812u_{17}+11025u_{17}^2)F_{17}
< F_{16}+104F_{17}<2F_{16}<F_{15}.
$$
En la última desigualdad se usa $2u_{16}<1$. Descartamos toda decena, dos o más nueves, o un nueve junto con al menos 104 ochos. Estas exclusiones siguen valiendo si solo hemos añadido uno de los dos exponentes. El número de resultados con **al menos** un número dado de eliminaciones no disminuye al añadir otro.

El [verificador](../experiments/intercambios.py) representa con 11025 bits el conjunto de resultados que eliminan cada etiqueta. Si $V_j$ marca los que ya eliminan $j$ y $B$ marca los que eliminan una etiqueta adicional, el nuevo conjunto es
$$
(V_j\setminus B)\cup(V_{j-1}\cap B).
$$
Para cada elección de los dos retirados se filtran primero los 420 residuos individualmente y luego todos los pares con repetición de los que quedan. Se obtienen 7582 casos con 39 histogramas distintos. El intervalo de A3 para la **diferencia** de histogramas frente a R separa los 38 distintos del original.

| Fallo relajado frente a R | Casos | Histogramas |
|---|---:|---:|
| Mayor | 7033 | 37 |
| Igual | 540 | 1 |
| Menor | 9 | 1 |

La fila de empate incluye los 300 casos en que reponemos exactamente los residuos de partida. Para la criba infinita un empate relajado solo prueba que es imposible mejorar a R.

Los nueve casos mejores retiran 21 y 23 y añaden uno de los pares siguientes, módulo 420.

$$
\begin{gathered}
(51,389),\ (57,395),\ (89,345),\ (95,351),\ (105,383),\\
(143,357),\ (177,269),\ (215,225),\ (231,263).
\end{gathered}
$$

Ninguno de esos pares repone uno de los dos residuos retirados. Esto descarta **toda** mejora con una sola sustitución. Los nueve dan el histograma, omitiendo los ceros finales,
$$
H=(420,1557,1215,444,1232,2982,2263,806,106).
$$
A3 certifica $L(A)<L(H)<L(R)$, donde A es el óptimo anterior. Por tanto tampoco se puede alcanzar el máximo global con dos cambios. Para la reducción frente a R se puede acotar cada producto escalar con los [pesos de separación](separacion.md) y un error de $2\cdot11025$ a escala $Q$. Al multiplicar por $10^9$ el porcentaje de mejora, las partes enteras de ambas cotas son 58584289104.

**Contraste.** El [segundo recorrido](../experiments/test_intercambios.py) usa directamente los residuos de $n$ y las progresiones $n\equiv2^x\bmod p^2$. Quita las dos etiquetas de la distribución original de R. Para los dos nuevos conjuntos de golpes $B,C$ cuenta por separado el coste de pasar de $j$ a $j+1$ en $V_j\cap(B\cup C)$ y de $j+1$ a $j+2$ en $V_j\cap B\cap C$. Usa los pesos de separación en vez de intervalos de diferencias. Recupera los tres recuentos y los mismos nueve pares. Los dos recorridos comparten el corte, el descarte de los resultados de coste excesivo y el espacio de candidatos.

## 4. Alcanzar las cotas con exponentes positivos

Las dos primeras parejas de la lista, tomadas tal cual, realizan $H$ en la criba infinita. En ambas listas, al sustituir además 4 por 28, se obtiene el histograma del [óptimo A](optimo.md) y tampoco hay colisiones adicionales. Por tanto son óptimos globales a distancia tres de R. Una de las dos listas es
$$
(1,2,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,24,28,46,57,63,395).
$$

**Verificación de las diferencias.** Sin el último exponente las diferencias no pasan de 62 y se usa el comprobador de A3. Entre las cuatro listas hay 33 diferencias grandes distintas con el último exponente. Para ellas se dan [260 enteros distintos](../experiments/factores-r.txt) de al menos 11, obtenidos de la [tabla 2− de Cunningham reformateada por Chai Wah Wu](https://github.com/postvakje/Reformatted-Cunningham-Project-tables/blob/main/pmain422_table2-.json). El verificador comprueba que son primos y para cada una de las 33 diferencias $d$ comprueba por división exacta
$$
2^d-1\mid 105^4\prod_{p\ \mathrm{del\ fichero}}p .
$$
Así ningún primo desde 11 puede aparecer al cuadrado. No se necesita confiar en que la tabla publicada esté completa. La primalidad de estos 260 factores se ha verificado con [FLINT 3.6.0](https://github.com/flintlib/flint/blob/v3.6.0/doc/source/fmpz.rst) mediante **fmpz.is_prime**, sin usar su prueba de probable primalidad como certificado. Esta parte no está formalizada en Lean.

Desde la carpeta del problema, con **python-flint 0.9.0** para la comprobación de primalidad,

~~~bash
python3 -B experiments/intercambios.py
python3 -B -m unittest discover -s experiments -p test_intercambios.py
~~~

El segundo comando solo requiere la biblioteca estándar y deja fuera la primalidad de esos factores. Se pueden verificar también con cualquier prueba independiente de primalidad, por ejemplo en SageMath con **all(ZZ(p).is_prime(proof=True) for p in open("experiments/factores-r.txt"))**.

Los otros siete pares son candidatos **por congruencia**, sin afirmación de que sus representantes mínimos realicen la mejora óptima. Por ejemplo, al introducir 345 se produce una colisión en 11 con 15, y 383 choca en 1093 con 19. El dato de un residuo módulo 420 nunca sustituye a la prueba de la cola.

Para cualquier representante de la mejor densidad a distancia dos, los residuos son necesariamente uno de esos nueve pares y la cola desde 11 es individual. Recíprocamente, esas condiciones y retirar 21 y 23 bastan. La necesidad usa la mejora estricta por separación de bloques en [A2](digitos.md#6-cuándo-se-alcanza-el-supremo) para excluir igualdad en presencia de una colisión.

## 5. Ni una sucesión de empates individuales permite salir de R

Consideremos los seis conjuntos de residuos que se obtienen dejando $R\setminus\{4,46\}$ fijo y añadiendo dos elementos distintos de $\{4,46,172,298\}$. Los seis tienen el histograma de R. En cada uno, al sustituir una etiqueta por cualquier residuo distinto del suyo, el fallo relajado nunca baja. Solo empatan los cuatro cambios que reemplazan uno de los dos elementos elegidos por uno de los dos disponibles. El verificador recorre los $6\cdot25\cdot419$ casos mediante los mismos descartes y las cotas de diferencias de la sección 3, encontrando 24 cambios dirigidos de empate.

También se entiende la simetría. Los cuatro elementos posibles comparten clase 4 módulo 21 y clase 4 módulo 6. Sus clases módulo 20 son $4,6,12,18$. En la parte fija estas cuatro clases están ocupadas respectivamente por $24,6,12,18$, todos de clase 0 módulo 6, cada uno en una clase individual módulo 21 de columna 0. Se pueden permutar las cuatro clases P y a la vez las correspondientes cuatro clases Q sin alterar las incidencias ni los tamaños. Por el teorema chino se induce una permutación de las 420 posibilidades para una sustitución.

Partimos de la lista real R. Cualquier cambio individual que no aumente el fallo real tiene que mantener el histograma dentro de esos seis estados, incluyendo la posibilidad de no cambiar el residuo. Además la cola debe seguir siendo individual, pues de lo contrario el fallo real superaría al relajado. Por inducción, **ningún camino de sustituciones individuales que no empeore puede mejorar R**, aunque los exponentes crezcan sin límite. No hace falta que los seis estados se realicen todos sin colisiones adicionales.

Esto refuta una estrategia para A5, la de aceptar como garantía de optimalidad que no exista una mejora individual, ni siquiera a través de empates. No excluye una estrategia con cambios simultáneos de tamaño acotado.
