# A · Elegir las mejores k potencias

[Partida 004](../README.md) · [Hoja de ruta](../roadmap.md) · 68/100 · [A1](../review/2026-12-21-a1.md), [A2](../review/2026-12-21-a2.md), [A3](../review/2026-12-21-a3.md) y [A4](../review/2026-12-21-a4.md) comprobados · A5 pendiente

**Pregunta.** Dado cualquier entero $k\ge1$, ¿podemos producir un conjunto $A$ de $k$ exponentes positivos distintos que maximice $D(A)$ entre todos los conjuntos de ese tamaño? $D(A)$ es la densidad relativa entre impares positivos de los $n$ para los que algún $n-2^a$, con $a\in A$, es positivo y libre de cuadrados.

**Victoria.** Un algoritmo con prueba de terminación para todo $k$, que entregue los exponentes y una prueba comprobable de que ningún rival, por grande que sea, tiene mayor densidad. Se admite cualquier empate. Si para algún $k$ el supremo nunca se alcanza, demostrarlo refutaría la existencia de ese algoritmo. El óptimo en 26 es un avance parcial.

**Por qué 68.** Podemos comparar configuraciones sin recorrer todos los enteros. Quedan dos dificultades distintas, decidir comparaciones exactas y realizar el mejor patrón con exponentes enteros. La [ruta B](crecimiento.md) pregunta por cada impar individual y necesita un argumento adicional incluso si resolvemos A.

## Qué podemos garantizar para todo k

Escribamos $S_k=\sup_{|A|=k}D(A)$. Hay una referencia sencilla para contrastar cualquier optimización. Para un entero $Y\ge3$, consideremos solo los cuadrados de primos impares $p\le Y$. Sea $d_p$ el periodo de las potencias de dos módulo $p^2$ y $L$ el mínimo común múltiplo de esos periodos.

1. Enumerar los multiconjuntos de $k$ residuos de exponentes módulo $L$. Se admiten repeticiones porque exponentes distintos pueden coincidir en la criba. Levantar cada repetición a un entero positivo distinto sumando múltiplos de $L$.
2. Para cada patrón, contar la fracción de ternas o, en general, tuplas de residuos de $n$ módulo los $p^2$ en las que queda algún exponente. Por el teorema chino del resto, todos los resultados tienen el mismo peso. Sea $U_Y$ el máximo de esas fracciones y $A_Y$ un testigo levantado.
3. Por la [reducción de densidad](../proofs/optimo.md#1-del-infinito-a-tres-cuadrados), la probabilidad de perder al menos una etiqueta por los primos omitidos es a lo sumo $k\sum_{p>Y}p^{-2}\le k/Y$. Por tanto

$$
U_Y-k/Y\ \le\ D(A_Y)\ \le\ S_k\ \le\ U_Y.
$$

Para cualquier tolerancia racional positiva basta tomar $Y\ge k/\varepsilon$. Es una garantía aditiva, demasiado cara para distinguir fallos tan pequeños como los de 25. Además, $A_Y$ puede cambiar con $Y$. Este argumento no prueba que exista un máximo.

<a id="idea-para-la-comparación-exacta"></a>

## A2 · Reducción comprobada

**21 de diciembre de 2026.** La [prueba](../proofs/digitos.md) reduce $S_k$ al máximo de una familia finita de patrones que sirve para todos los cortes. La [comprobación en Lean](../lean/Erdos11.lean) llega hasta la comparación de fallos en cualquier criba finita. El paso al límite y el criterio de igualdad tienen [prueba escrita](../proofs/digitos.md#5-de-las-particiones-a-la-densidad). [Revisión y reproducción](../review/2026-12-21-a2.md).

Para cada primo auxiliar $q<k$ repartimos las etiquetas por los dígitos originales en base $q$, empezando por las unidades. En cada grupo de $s$ etiquetas usamos los dígitos libres para separar hasta tener $\min(q,s)$ hijos. Quien comparte $t$ dígitos nuevos compartía los $t$ originales, incluso si las ramas tienen distintas profundidades. Bastan $\lceil(k-1)/(q-1)\rceil$ niveles. Para $q\ge k$ usamos la propia etiqueta.

Cada pareja queda descrita por un entero $g_{ij}$ divisor de $M_k=\prod_{q<k,\ q\ \mathrm{primo}} q^{\lfloor(k-2)/(q-1)\rfloor}$. En el patrón choca en el primo de criba $p$ exactamente cuando $d_p\mid g_{ij}$. Para 25, el límite $M_{25}$ pasa de 193 cifras en el borrador a 26. Sigue siendo inviable construir $2^{M_{25}}-1$. Los primos sin colisiones también afectan a la densidad.

**Qué queda.** Por el teorema chino del resto, cada corte admite una lista exacta. Para alcanzar $S_k$ con una lista fija hay que igualar las particiones de algún patrón ganador en **todos los periodos** $d_p$. Exigirlo para todo módulo descartaría [testigos válidos ya con cuatro etiquetas](../proofs/digitos.md#7-dos-límites-de-la-realización).

## A3 · Comparador comprobado

**21 de diciembre de 2026.** El [comparador](../experiments/comparador.py) acepta listas o patrones de A2. Para contrastar un testigo con rivales relajados hay que certificar la tabla y la cola del testigo. Los [tres pasos](../proofs/comparador.md) son dominación por momentos, acotación de la diferencia con los cocientes y comparación de intervalos de fallo. Si ninguna prueba decide se devuelve «indeterminado».

Se recuperó la [optimalidad de 25](../proofs/optimo.md) usando su clasificación previa. [Dos cálculos](../review/2026-12-21-a3.md) sitúan la reducción de fallos de A frente a R cerca del 58,613829 %.

## A4 · Óptimo de 26 comprobado

**21 de diciembre de 2026.** La [prueba](../proofs/optimo26.md) fuerza dos celdas de cinco en la misma fila y seis ternas de nueve eliminaciones en todo candidato que pueda empatar. La [lista B](../experiments/certifica26.py) alcanza los mínimos de todos los momentos tras esos descartes. Se comprueba su cola sin presuponer una cota para los rivales. [Auditoría, contraste en 685 casos y alcance de Lean](../review/2026-12-21-a4.md).

## De A4 a A5

El [criterio de empate en 26](../proofs/optimo26.md#7-cuándo-hay-empate) separa dos problemas. Uno es realizar el histograma ganador sin colisiones adicionales. El otro es justificar que la igualdad de densidades exige la misma tabla. En 26 lo segundo funciona porque al final hay dominación simultánea de momentos. Con momentos cruzados ese argumento ya no decide.

Primero estudiar una condición suficiente para levantar un patrón de A2 a exponentes enteros preservando solo los periodos $d_p$. Para cada pareja, las congruencias exigidas fuerzan que la diferencia sea múltiplo del mínimo común múltiplo de los periodos en que debe chocar. Hay que evitar que entre un periodo nuevo al satisfacer todas las parejas a la vez. Comprobar la condición con B y con la [falsa igualdad al cambiar 44 por 464](../review/2026-12-21-a4.md#objeciones-y-controles). Después quedará probar la terminación en general, incluidos los empates. No se presupone que baste con repetir la clasificación de seis celdas.

## Plan de ejecución

| Hito | Trabajo | Criterio para marcarlo |
|---|---|---|
| A1 · Referencia pequeña | Calcular la criba hasta 7 por dos recorridos, residuos de $n$ módulo 11025 y uniones de bloques con periodos 6, 20 y 21. Incluir resultados vacíos con su multiplicidad. | Coinciden todos los histogramas de los controles de abajo, con suma 11025. |
| A2 · Reducción | Revisar el argumento de los dígitos, en especial las ramas que saltan niveles diferentes. Probar refinamiento para cada pareja y compatibilidad simultánea para cualquier corte finito. | Prueba legible con ejemplos degenerados, o contraejemplo mínimo que obligue a corregirla. |
| A3 · Comparador | Generalizar la [recurrencia de cocientes](../proofs/optimo.md#2-cuánto-cuesta-una-novena-eliminación) y los momentos. Usar bloques individuales solo cuando el primo tenga capacidad. Conservar más primos explícitos cuando sea necesario. | Recuperar el certificado de 25, rechazar un histograma alterado y devolver «indeterminado» si las cotas se cruzan. |
| A4 · Primer caso nuevo | Para 26, verificar antecedentes de nuevo, construir un candidato y buscar una cota universal en el modelo relajado. Intentar primero con 9, 25 y 49. Comprobar cada diferencia del testigo. | Lista y cota coincidentes o registro de los patrones que aún pueden ganarle y por qué. Solo la coincidencia cierra 26. |
| A5 · Generalidad | Probar que alguna configuración ganadora se realiza exactamente y que el comparador termina, incluidos empates. Explorar una construcción directa si la compresión resulta inútil. | Demostración para todo $k$ o refutación documentada. Una sucesión de casos comprobados no cierra este hito. |
| A6 · Verificación | Separar generador y verificador. Conservar testigo, cobertura de los rivales, podas, desigualdades enteras y comandos. Priorizar en Lean los lemas de reducción y la lectura del certificado. | Reproducción limpia, revisión adversarial y alcance explícito de cada comprobación. |

<a id="primer-control"></a>

**Primer control.** Para $k=1$ hay 9216 resultados sin eliminación y 1809 con una. Comparar después $\{1,2\}$ con $\{1,421\}$. La segunda lista repite un residuo módulo 420 y debe eliminar sus dos etiquetas juntas o ninguna. Concluir con las cuatro listas del [verificador de 25](../experiments/verifica.py), incluyendo los 106 casos de ocho eliminaciones y ninguno de nueve del óptimo. Comprobar también las clases de pares por las 420 diferencias módulo 420, fijando el primer exponente en 1 por traslación. Es una prueba del modelo truncado.

**A1 · 21 de diciembre de 2026.** [Los dos recorridos](../experiments/criba7.py) coinciden en todos los [controles](../review/2026-12-21-a1.md). Con este corte, desde cuatro exponentes ya es posible eliminar todos los fallos completos. Para comparar candidatos hay que conservar [el histograma entero](../proofs/criba7.md#límite-del-modelo).

**Presupuesto.** A1 y A4 se ejecutaron en local, sin dependencias ni nube. En A4 se [midió una muestra antes de la búsqueda](../review/2026-12-21-a4.md#tamaño-del-cálculo). Se alcanzó la cota relajada sin ampliar el cálculo. El límite de ese ensayo no fija un presupuesto para A5.
