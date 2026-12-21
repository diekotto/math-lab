# A5 · Qué obligan a medir los óptimos de 25 y 26

[Objetivo](../rutas/optimos.md) · [Prueba de 25](optimo.md) · [Prueba de 26](optimo26.md) · [Verificación](../review/2026-12-21-a5.md)

Buscamos hasta dónde se puede deducir la existencia de representantes de la estructura de las tablas ganadoras. La **amplitud** de una lista de enteros es su máximo menos su mínimo. La amplitud mínima entre los óptimos de tamaño 25 es **62**. Al pasar a 26 baja a **46**. Ningún óptimo de 26 contiene un óptimo de 25.

Estos resultados se refieren a los periodos reales de 2. Al final construimos una [variante sin máximo](#4-una-variante-en-la-que-el-supremo-no-se-alcanza) para comprobar qué ingredientes de A2 pueden bastar para demostrar A5.

## 1. Dos testigos con el mismo éxito que A y B

$$
\begin{aligned}
A'={}&(1,2,4,6,8,12,14,20,21,28,29,30,31,34,35,36,37,38,39,40,43,45,47,53,63),\\
B'={}&(1,3,4,6,8,14,15,16,17,18,19,20,23,25,28,29,30,31,32,33,34,40,42,44,45,47).
\end{aligned}
$$

Por [recuento de los 11025 residuos](../experiments/test_decision.py), los histogramas de eliminaciones por 9, 25 y 49 son, omitiendo los ceros finales,

| Lista | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $A'$ | 420 | 1554 | 1224 | 435 | 1226 | 2986 | 2282 | 792 | 106 | 0 |
| $B'$ | 420 | 1452 | 1233 | 504 | 1051 | 2346 | 2691 | 1106 | 216 | 6 |

Coinciden respectivamente con los de A y B. Las diferencias no pasan de 62, así que la [comprobación de los 64 primeros exponentes](../experiments/verifica.py) garantiza que no hay colisiones para $p\ge11$. Por el [certificado conjunto](../paper/fixed-exponents.md) ambas listas son óptimas.

## 2. El rectángulo de 25

Escribimos P para los bloques módulo 20 y Q para los bloques módulo 21. En todo óptimo la relajación a partir de 11 es exacta y los refinamientos de P y Q no dividen ningún bloque. De lo contrario el [argumento de las dos etiquetas](digitos.md#6-cuándo-se-alcanza-el-supremo) daría una mejora estricta en el modelo relajado, que ya está acotado por el éxito de A.

La [clasificación de 25, sección 4](optimo.md#4-la-familia-final) obliga a tener cuatro etiquetas de la misma paridad en dos parejas Q, una en V y la otra en U. Hay dos parejas P que cortan a ambas. Esta conclusión depende solo de las exclusiones previas al desempate por momentos.

Ordenemos las parejas Q como $a<b$ y $c<d$. Ambas diferencias son múltiplos de 42. Si una excede 42 ya mide al menos 84. En otro caso las dos miden 42. El emparejamiento P cruzado exigiría que $20\mid d-a$ y $20\mid c-b$. Restando, $20\mid84$, imposible. El emparejamiento restante exige $20\mid c-a$. Por tanto la amplitud de las cuatro etiquetas es

$$
42+|c-a|\ge 42+20=62.
$$

Más precisamente, **hay dos exponentes de la misma paridad a distancia al menos 62**. Se alcanza la cota con las esquinas $1,21,43,63$ de $A'$. Si hay igualdad, las esquinas son esas mismas salvo traslación. Véase [rectangulo25](../lean/Erdos11/Amplitud.lean).

En particular, en 25 hay al menos dos parejas distintas de diferencia múltiplo de 42. En 26, por [las condiciones de igualdad](optimo26.md#7-cuándo-hay-empate), solo hay una. Las otras cuatro parejas Q mezclan paridades. Así queda excluido obtener un óptimo de 26 añadiendo un solo exponente a cualquier óptimo de 25, incluso después de trasladarlo o reflejarlo.

## 3. Dos cadenas de residuos en 26

Supongamos que un óptimo tiene amplitud a lo sumo 45. Por las [secciones 5 y 7 de la prueba de 26](optimo26.md#5-qué-fuerza-la-igualdad-en-seis), la pareja Q de U tiene la misma paridad. Su diferencia debe ser 42. Podemos trasladar y reflejar para ponerla en $0,42$ y dejar a su izquierda a lo sumo una unidad de las tres que sobran. Toda la lista está en $[-1,45]$. Aquí usamos solo diferencias, sin evaluar potencias de exponente negativo.

La clase U es 0 módulo 6 y tiene cuatro etiquetas. Las celdas superiores X e Y son 1 y 5 módulo 6, en algún orden. Toda pareja P de impares es XY. Cada clase P de pares contiene a lo sumo una etiqueta, salvo las dos parejas que tocan respectivamente 0 y 42. Están en las clases 0 y 2 módulo 20. Las 21 clases Q están ocupadas.

Sea $f_i$ el indicador de la presencia de $i$.

- **La etiqueta 18 es obligatoria.** La clase 19 módulo 21 exige 19 o 40. Si está 40, forma pareja P con 0 y por la igualdad de la sección 5 debe pertenecer a una pareja Q. Su único compañero posible es 19. Luego está 19. No puede estar 39, pues una pareja P de impares que contuviera 39 tocaría la clase 3 módulo 6. Para ocupar la clase 18 módulo 21 queda solo 18.
- **Hace falta una de 6 y 30 y otra de 12 y 36.** Sea $i=6$ o $12$. Para $j=i+1,i+2,i+3$ los números $j,j+20$ no pueden estar juntos. En el caso par su clase P no es 0 ni 2. En los dos casos impares uno es 3 módulo 6. En cambio la clase $j-1$ módulo 21 solo se puede cubrir con $j-1$ o $j+20$. Luego $f_j\le f_{j-1}$. Aplicado tres veces da $f_{i+3}\le f_i$. La siguiente clase Q exige $f_{i+3}+f_{i+24}\ge1$, luego $f_i+f_{i+24}\ge1$.

Con $0,18,42$ suman al menos cinco etiquetas en U, contradicción. La lista $B'$ alcanza 46. [pasoCadena26 y amplitud26](../lean/Erdos11/Amplitud.lean) comprueban las desigualdades a partir de estas condiciones.

## 4. Una variante en la que el supremo no se alcanza

**Contraejemplo al argumento puramente combinatorio.** Se pueden conservar los órdenes de 2 módulo **todos** los primos, la alternativa de levantamiento $d_p=t_p$ o $p t_p$, todos los periodos de los primos hasta 61 y todas las colisiones en diferencias impares, y aun así perder la existencia de máximo en 25. El máximo de 26 sobrevive. Esta variante altera los órdenes módulo cuadrados y **no refuta A5 para la base 2**.

Sea $t_p=\operatorname{ord}_{p}(2)$. Para cada entero par $n\ge62$ elegimos un primo $p_n$ de orden $t_{p_n}=n$. Existe por el [teorema de Bang y Zsigmondy](https://mathworld.wolfram.com/ZsigmondyTheorem.html) para $2^n-1$, pues $n>6$. Son distintos y $p_n>n$. Cambiamos el modelo de la criba solo en esos primos, usando $2^{p_n}$ en lugar de 2 como base local módulo $p_n^2$. Esta base es 2 módulo $p_n$ y tiene orden exactamente $n$ módulo $p_n^2$, pues el orden previo era $n$ o $p_n n$. El resto de bases locales sigue siendo 2. Son elecciones coherentes en cada corte por el teorema chino. No se afirma que procedan de una única base entera.

Por ejemplo, para 62 sirve $p_{62}=715827883$. Es primo y el orden ordinario es 62. Se tiene $2^{62}\not\equiv1\bmod p_{62}^2$ pero $(2^{p_{62}})^{62}\equiv1\bmod p_{62}^2$. El [control directo](../experiments/test_decision.py) detecta exactamente la nueva colisión entre 1 y 63 en $A'$.

Seguimos teniendo menos de $p^2$ bloques, solo finitos primos con colisión para cada diferencia y la cota de cola $k/Y$. Las pruebas de A2 siguen siendo válidas en este modelo. También se conserva la cota relajada de A y B, pues usa solo 3, 5 y 7 explícitamente.

1. **El supremo en 25 sigue siendo el éxito de A.** Tomemos una tabla de A2 que refine $A'$ en todos los módulos. Cada $g_{ij}$ divide una diferencia a lo sumo 62. No puede valer 62, pues $31$ no divide $M_{25}$. Así los periodos modificados no provocan ninguna colisión en la tabla. Tampoco las hay para los demás $p\ge11$. En los tres primos iniciales la tabla refina a $A'$. Alcanza por tanto la cota relajada. Cada corte se realiza por una lista, lo que prueba la afirmación sobre el supremo.
2. **No lo alcanza ninguna lista fija.** Para empatar habría que realizar la familia final del modelo relajado sin divisiones en la cola. La sección 2 exige una diferencia par $n\ge62$. Hay una colisión en $p_n$, y separar ese bloque mejora estrictamente el éxito. Contradicción.
3. **En 26 sigue habiendo máximo.** La lista $B'$ tiene amplitud 46 y ninguno de los cambios la afecta. En 25, incluso con una sola firma máxima, la [búsqueda de certificados](decision.md#2-búsqueda-sin-tener-que-construir-el-entero-gigante-de-a2) no terminaría para esta variante.

**Se pueden cambiar aún menos periodos.** Basta tomar $n=2r$ con $31\le r\le870$ o con $r$ primo mayor que 870. En efecto, para una diferencia par $2s\ge62$, si $s$ tiene un factor primo de al menos 31 elegimos ese factor. En otro caso multiplicamos sus factores primos uno a uno hasta alcanzar 31 por primera vez. El producto está entre 31 y $30\cdot29=870$ y divide a $s$. En ambos casos algún periodo elegido divide a la diferencia. Así basta una familia de órdenes de densidad natural cero. No se ha usado que los primos elegidos sean realmente de Wieferich.

Esto muestra por qué el paso de cada corte a una lista fija requiere información adicional sobre los levantamientos reales. Ni las clases de la criba inicial ni la escasez en densidad natural de los órdenes cambiados garantizan ese paso.

## 5. Qué ocurre si solo cambiamos un número finito de órdenes

**Proposición.** Para todo $H\ge62$ existe una variante con los mismos órdenes ordinarios $t_p$, el mismo supremo en 25 y una sola firma máxima en 25, donde sí hay óptimos de 25, pero todos tienen amplitud mayor que $H$. También aquí $B'$ es óptima en 26. La variante coincide con la de la sección 4 en todos los primos $p\le H$ si elegimos allí la construcción con todos los $n$ pares.

Conservamos las elecciones locales de la sección 4 para $p\le H$ y para los $p_n$ de los pares $62\le n\le H$. En **todos los demás** primos ponemos el orden largo $p\,t_p$. Siempre existe tal base local congruente con 2 módulo $p$. Si 2 ya da ese orden se conserva. Si no, $(2+p)^{t_p}\equiv 1+p\,t_p2^{t_p-1}\not\equiv1\bmod p^2$ porque $p\nmid 2t_p$.

Solo para esta proposición podemos alterar colisiones en diferencias impares grandes. Ningún cambio introduce una colisión para diferencias menores de 62 y $p\ge11$, pues el orden largo es múltiplo del real. La misma tabla que refina $A'$ vuelve a alcanzar la cota de 25 y toda ganadora debe alcanzar la igualdad en el [certificado conjunto](../paper/fixed-exponents.md#4-exhaustive-certificate), con el histograma de A y sin más colisiones. La suma de los recíprocos de los periodos converge por la [estimación para los órdenes largos](realizacion.md#6-dos-condiciones-aritméticas), con solo finitas excepciones. El criterio de realización se aplica a estos periodos y da representantes enteros. Por el rectángulo de la sección 2 y los $p_n$ conservados, ninguno puede tener amplitud a lo sumo $H$.

La variante sin máximo y las variantes con máximo son así indistinguibles en cualquier corte prefijado si $H$ se elige suficientemente grande. Es un impedimento para inferir la inexistencia a partir de un prefijo de órdenes. No excluye cotas de amplitud que aprovechen información específica de la base entera 2.

## 6. Si se permite una base local computable, la existencia es indecidible

Esta consecuencia precisa qué no se puede deducir de un programa que calcule los levantamientos primo a primo. Aun prometiendo que la base local es congruente con 2 módulo cada primo, que los tres primeros periodos son los reales, que en 25 el supremo es el de A y que solo hay una firma ganadora, **no hay un algoritmo uniforme que reciba tal programa y decida si se alcanza ese supremo**.

Dada una máquina con entrada fijada, si nunca se detiene usamos la variante de la sección 4 con todos los pares $n\ge62$. Si se detiene por primera vez en el paso $s$, usamos la sección 5 con $H=\max(62,s)$. Es una regla local computable. Para devolver la base en $p$ basta simular $p$ pasos. Si aún no se ha detenido, una eventual parada posterior dará $H\ge p$ y conservará la elección de la sección 4 en ese primo. Si se ha detenido, se conoce $H$. Para reconocer los primos especiales basta calcular $n=t_p<p$ y probar si $p$ es el menor primo de orden $n$, usando la misma elección en ambas variantes.

En esta familia hay máximo exactamente cuando la máquina se detiene. Un decisor uniforme resolvería el problema de la parada. En cambio la existencia se puede semidecidir aquí enumerando listas con el histograma de A y verificando sus diferencias. Para una diferencia $d$ solo hay que probar los $p$ que dividen $2^d-1$, ya que los órdenes ordinarios se han conservado.

La entrada de A5 es únicamente $k$ y su base es el entero 2 en todos los módulos. Esta reducción varía el programa que da la base local y no es una refutación de A5.
