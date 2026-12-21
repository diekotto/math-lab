# A · Elegir las mejores k potencias

[Partida 004](../README.md) · [Hoja de ruta](../roadmap.md) · 68/100 · [A1 comprobado](../review/2026-12-21-a1.md) · A2 pendiente

**Pregunta.** Dado cualquier entero $k\ge1$, ¿podemos producir un conjunto $A$ de $k$ exponentes positivos distintos que maximice $D(A)$ entre todos los conjuntos de ese tamaño? $D(A)$ es la densidad relativa entre impares positivos de los $n$ para los que algún $n-2^a$, con $a\in A$, es positivo y libre de cuadrados.

**Victoria.** Un algoritmo con prueba de terminación para todo $k$, que entregue los exponentes y una prueba comprobable de que ningún rival, por grande que sea, tiene mayor densidad. Se admite cualquier empate. Si para algún $k$ el supremo nunca se alcanza, demostrarlo refutaría la existencia de ese algoritmo. Obtener un óptimo en 26 sería un avance parcial.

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

## Idea para la comparación exacta

**Borrador para revisar.** En vez de imponer una cota a los exponentes, comprimimos las particiones que inducen sobre $k$ etiquetas. Una colisión en $p$ ocurre cuando $d_p$ divide la diferencia de exponentes. Para comprobarla basta conocer las igualdades módulo cada potencia prima que divide $d_p$.

- Para cada primo auxiliar $q<k$, agrupar las etiquetas por los dígitos de los exponentes en base $q$, desde el menos significativo. Compartir los primeros $e$ dígitos equivale a coincidir módulo $q^e$. Dentro de cada grupo saltar los niveles en que todos sus miembros siguen juntos. Conservar cada separación con dígitos distintos para sus hijos. Cada paso reduce estrictamente el tamaño del grupo que sigue una etiqueta. A profundidad $k-1$ todas están separadas.
- Para $q\ge k$ dar un primer dígito distinto a cada etiqueta. En ambos casos dos etiquetas pueden separarse antes, nunca después. Al combinar las condiciones para los factores de $d_p$, cada bloque nuevo refina un bloque anterior. Por el argumento de [Rakhmanov](https://erdosproblemaday.com/submission/xrfmpb) la densidad solo puede mejorar. La capacidad se respeta porque cada módulo $d_p$ combina dígitos compatibles por el teorema chino del resto.
- Para $k\ge2$ solo quedan posibles colisiones si $d_p$ divide $M=\prod_{q<k,\ q\ \mathrm{primo}} q^{k-2}$. Todo primo de ese tipo satisface $p^2\mid 2^M-1$. Esto da finitud teórica. Calcular ese entero para 25 sería impracticable. Para $k=1$ solo hay una etiqueta.
- Hay finitos árboles etiquetados para cada $q<k$. Para cualquier combinación, se pueden copiar sus dígitos hasta los niveles que piden los $d_p$ con $p\le Y$, y tomar exponentes positivos distintos por el teorema chino del resto. Las densidades del patrón abstracto y del testigo difieren a lo sumo en $k/Y$. Así, si la reducción se confirma, el máximo entre los patrones abstractos coincide con $S_k$.

**Dónde puede fallar la estrategia.** Copiar cada prefijo finito puede requerir una lista distinta. Para certificar un testigo concreto hay que descartar cualquier colisión adicional que empeore su densidad. Para cada diferencia positiva $d$ de la lista, basta comprobar qué cuadrados de primos dividen $2^d-1$. Incluso con finitos patrones, comparar sus densidades exige controlar los infinitos primos que actúan individualmente. Dos intervalos solapados no certifican un empate.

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

**Presupuesto.** A1 se ejecutó en local, sin dependencias ni nube. Antes de enumerar familias para 26, medir tiempo y memoria de una muestra reproducible, estimar el coste total y proponer un límite de parada. Si la cota relajada se separa del testigo, identificar el primer supuesto que permite la ventaja antes de ampliar el cálculo.
