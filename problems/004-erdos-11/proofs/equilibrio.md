# A5 · Un criterio de optimalidad por equilibrio y los tamaños 42, 60 y 84

[Objetivo](../rutas/optimos.md) · [Corte en 7](finalistas.md) · [Comprobaciones en Lean](../lean/Erdos11/Equilibrio.lean) · [Auditoría](../review/2026-12-21-a5.md)

**Teorema.** En cada tamaño $k=42,60,84$ los exponentes consecutivos son globalmente óptimos. Una lista empata exactamente cuando tiene su mismo histograma de eliminaciones por 9, 25 y 49 y carece de colisiones para $p\ge11$. La prueba es independiente de la enumeración de perfiles, del certificado de separación y del algoritmo de ciclos. En 42 da otro camino al [resultado anterior](convexidad7.md).

La herramienta principal es un criterio para cualquier coste convexo en una criba de tres periodos. La alineación de los módulos importa. La última sección comprueba cuándo el criterio fuerza el óptimo en la criba infinita.

## 1. Teorema para tres periodos

Sean $r,s,a,b$ enteros positivos con $r,s\ge2$ y $\gcd(ra,sb)=1$. Consideramos tres particiones de las etiquetas por los residuos de los exponentes, llamadas C, P y Q, de periodos respectivos $rs,ra,sb$. Cada una tiene una salida por residuo y puede tener salidas vacías adicionales. Se suman con multiplicidad los costes $w_j$ de todos los resultados triples, donde $j$ es el número de etiquetas de la unión y $w$ tiene diferencias primeras no decrecientes.

Los residuos de C son celdas de $r$ filas y $s$ columnas por el teorema chino. Los bloques P pertenecen a filas, $a$ por fila. Los bloques Q pertenecen a columnas, $b$ por columna. No se suponen bloques no vacíos.

**Criterio.** Supongamos que todas las celdas tienen el mismo tamaño $z$ y que $a\mid z$. Entonces los $k=rsz$ exponentes consecutivos minimizan el coste entre **todas** las listas con esas celdas, para cualquier $w$ convexo. Si $w$ es estrictamente convexo, todos los mínimos tienen el mismo histograma.

**Regla de equilibrio.** Dados $n$ enteros de media $x$, la suma de sus costes es al menos $n\widetilde w(x)$ para la interpolación lineal de $w$ entre enteros. Esta interpolación es convexa y hay igualdad cuando los enteros difieren a lo sumo en uno.

Fijamos una salida Q de una columna $t$. Sean $q_i$ sus tamaños por fila y $x=\sum_i q_i$. Para una salida Q adicional vacía se toma cualquier columna y $x=0$. Ponemos $e$ igual al número de salidas adicionales vacías de P. Acotamos la suma sobre P y C para esta salida Q.

**C vacía adicional.** Los $ra$ bloques P añaden en total $k-x$ eliminaciones a las $x$ ya efectuadas. La cota es

$$
e w_x+ra\widetilde w\big(x+(k-x)/(ra)\big).
$$

**C en una columna distinta de $t$.** Fijamos esa columna y sumamos sobre las $r$ filas de C. En todos los casos ya se han eliminado $D=z+x$ etiquetas. Entre las $ra$ opciones P en la misma fila que C se añaden en total $r(s-1)z-x$ etiquetas. En las otras opciones P cada fila aparece $r-1$ veces sin perder nada por C. Por tanto la cota es

$$
re w_D+ra\widetilde w\big(D+(r(s-1)z-x)/(ra)\big)
+(r-1)ra\widetilde w\big(D+(k-x)/(ra)\big).
$$

**C en la columna $t$.** Sea $i$ la fila de C. Quedan $v_i=x-q_i$ eliminaciones de Q fuera de C y se han eliminado $D=z+v_i$ etiquetas. P añade $(s-1)z$ en su fila coincidente, sumando sus $a$ salidas. En las demás añade en total $(r-1)sz-v_i$. Para $v=v_i$ obtenemos la cota

$$
G(v)=e w_D+a\widetilde w\big(D+(s-1)z/a\big)
+(r-1)a\widetilde w\big(D+((r-1)sz-v)/((r-1)a)\big),\quad D=z+v.
$$

La sucesión $G$ es convexa al ser suma de funciones convexas de argumentos afines. Los $v_i$ suman $(r-1)x$, así que las $r$ elecciones de fila cuestan al menos $r\widetilde G((r-1)x/r)$. Se interpola la sucesión de **valores enteros del argumento** de $G$.

Las tres cotas son convexas en $x$. Sumamos con las multiplicidades de C y equilibramos los $b$ valores de $x$ de cada columna Q, cuya suma es $rz$. Esto completa la cota inferior.

**Por qué hay igualdad en las consecutivas.** Cada bloque P tiene $sz/a$ etiquetas y en cada celda de su fila tiene $z/a$, porque el periodo conjunto de C y P es $rsa$. Las etiquetas de un bloque Q avanzan de $sb$ en $sb$, paso coprimo con $ra$. Por tanto sus números de etiquetas en las clases P difieren a lo sumo en uno, y también sus números $q_i$ por fila, aplicando el mismo argumento módulo $r$. Los tamaños $x$ de Q difieren a lo sumo en uno.

En el primer equilibrio P se resta a un tamaño constante la intersección con Q. En el segundo, en el grupo coincidente con la fila de C se resta además la constante $z/a$ y en el otro grupo se repiten $r-1$ veces los mismos tamaños. En el tercero los bloques de la fila coincidente pierden exactamente $z/a$, pues allí Q está incluida en C. El resto vuelve a restar intersecciones equilibradas con Q. Así se cumplen con igualdad los tres recuentos, el equilibrio de los $v_i$ y el de los tamaños de Q.

Para el empate, si $w$ es estrictamente convexo se puede variar cualquiera de sus coordenadas en ambos sentidos lo bastante poco sin perder la convexidad. La lista consecutiva sigue siendo mínima en cada perturbación. Una lista que empatase en $w$ con una coordenada distinta del histograma ganaría en una de esas perturbaciones. Esto prueba el criterio.

## 2. Qué paga una eliminación más

Volvemos al modelo de la [prueba de 1 a 37](finalistas.md#1-qué-se-minimiza). C tiene periodo 6 y los otros dos periodos son 20 y 21. Hay tres, cinco y veintiocho salidas vacías adicionales, respectivamente. Usamos $w_j=F_{k-j}$ para la cola individual de los primos desde 11. El coste es el fallo multiplicado por 11025. Es estrictamente convexo. En efecto $F_i-2F_{i+1}+F_{i+2}$ es la probabilidad de eliminar $i$ etiquetas y conservar otras dos especificadas. Es positiva asignando primos distintos a las primeras y evitando las dos restantes en todos los demás primos.

Estas son las cuentas de las consecutivas. Sean $J$ el mayor número de eliminaciones, $m=k-J$ y $h$ su histograma.

| $k$ | $J$ | $m$ | $h_J$ | $h_{J-1}$ | $t$ | Coste en unidades de $F_m$, menor que |
|---:|---:|---:|---:|---:|---:|---:|
| 42 | 12 | 30 | 72 | 1020 | 200 | 78 |
| 60 | 16 | 44 | 612 | 972 | 300 | 616 |
| 84 | 23 | 61 | 128 | 624 | 400 | 130 |

Se comprueban [los histogramas y las tres desigualdades de cocientes en Lean](../lean/Erdos11/Equilibrio.lean). Por la [recurrencia de A3](comparador.md), $tF_i<F_{i-1}$ para $i\ge m$ en cada fila, y en 60 también para $i=43$. Basta comprobar la cota en el primer índice porque las cotas son decrecientes en sentido amplio. La última columna usa $h_J+h_{J-1}/t+11025/t^2$.

Así, todo rival que mejore o empate a las consecutivas cumple estas restricciones en el modelo relajado.

- En 42 no puede alcanzar 13 eliminaciones y hay a lo sumo 77 resultados de 12.
- En 60 no puede alcanzar 18 y hay a lo sumo dos resultados de 17.
- En 84 no puede alcanzar 24 y hay a lo sumo 129 resultados de 23.

## 3. Por qué las seis celdas están equilibradas

En esta sección distinguimos los bloques por sus periodos, antes de elegir qué familia se llama P. Toda unión de una celda con un bloque de **cualquiera** de los otros dos periodos tiene tamaño a lo sumo $U$, donde $U=10,14,19$ en los tres casos respectivamente. En efecto, si la unión tiene tamaño $D$, alguna clase de la tercera familia añade al menos $\lceil(k-D)/21\rceil$. Para $D=U+1$ ya se supera el máximo permitido y la suma no disminuye al aumentar $D$.

Si una celda tiene tamaño $d$, los veinte bloques del periodo 20 suman $k-d$ etiquetas fuera de ella y cada uno añade a lo sumo $U-d$. Por tanto $k-d\le20(U-d)$. Las cotas de $d$ son 8, 11 y 15 respectivamente, una unidad por encima de la media. En adelante usamos que si $n$ casillas suman $v$ y ninguna supera $u$, al menos $v-n(u-1)$ alcanzan $u$.

**42.** Si $d=8$, de las 34 etiquetas restantes al menos $34-20=14$ bloques del periodo 20 añaden dos cada uno. Para cada uno de ellos quedan 32 etiquetas y al menos $32-21=11$ bloques del periodo 21 añaden otras dos. Se deben al menos $14\cdot11=154$ resultados de 12 eliminaciones. Es imposible.

**60.** Si $d=11$, al menos $49-40=9$ bloques del periodo 20 añaden tres. Para cada uno de ellos quedan 46 etiquetas y al menos $46-42=4$ bloques del periodo 21 añaden otras tres. Son al menos 36 resultados de 17, también imposible.

**84.** Si $d=15$, los diez bloques del periodo 20 de la paridad opuesta añaden a lo sumo cuatro cada uno. La otra fila de paridad tiene a lo sumo 40 etiquetas y la propia tiene al menos 44. En la propia hay por tanto dos celdas de 15. La otra fila no puede contener otra de 15 porque obligaría a que la propia tuviera a lo sumo 40.

Para cada una de las dos celdas de 15, su columna módulo 3 contiene a lo sumo $15+14=29$ etiquetas. En las otras dos columnas quedan al menos 55 etiquetas en catorce bloques del periodo 21, cada uno de los cuales añade a lo sumo cuatro. Al menos $55-42=13$ añaden cuatro. Para cada uno de ellos quedan 65 etiquetas repartidas en veinte bloques del periodo 20, así que al menos $65-60=5$ añaden otras cuatro. Hay al menos $2\cdot13\cdot5=130$ resultados distintos de 23 eliminaciones, uno más de los permitidos.

En cada caso la exclusión de la celda grande obliga a que todas sean iguales.

## 4. Aplicación y cola real

Con las celdas ya fijadas se aplica el criterio de la sección 1.

| $k$ | $z$ | Periodo P | Periodo Q | $r$ | $s$ | $a$ | $b$ | $z/a$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 42 | 7 | 21 | 20 | 3 | 2 | 7 | 10 | 1 |
| 60 | 10 | 20 | 21 | 2 | 3 | 10 | 7 | 1 |
| 84 | 14 | 21 | 20 | 3 | 2 | 7 | 10 | 2 |

De este modo se alcanza la cota de todos los rivales en la relajación. Las consecutivas tienen amplitud a lo sumo 83, cubierta por el [certificado hasta 109](../lean/Erdos11/Cola109.lean). Luego alcanzan la misma cota para los periodos reales. Toda colisión posterior empeora estrictamente el fallo por [A2](digitos.md#6-cuándo-se-alcanza-el-supremo), lo que completa el criterio de empate.

Para otros tamaños la alineación $a\mid z$ o la exclusión de celdas desiguales puede fallar. En particular una lista que equilibre todas las clases por separado puede perder frente a otra, como ya ocurre en 25.
