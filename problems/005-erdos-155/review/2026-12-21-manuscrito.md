# Revisión del borrador de cardinalidad

21 de diciembre de 2026 · [Manuscrito](../paper/sidon.tex) · [Reproducción](../paper/README.md)

Una lectura adversarial en contexto nuevo examinó las 524 líneas de la versión `25df826`. Se le facilitaron el enunciado original, los dos argumentos de diámetro, los recortes del 155 y la bibliografía. Es una prueba analítica sin dependencia de cálculos finitos. La revisión interna no determina prioridad ni supone revisión por pares.

## Objeciones y resolución

- El corolario 2, leído de manera aislada, solo exigía el valor límite de $B$. Para $p=\gamma=1$, fijar $s=n-4\sqrt{2n}/3+16/9$ y tomar la progresión de $n$ marcas equiespaciadas de cero a $ns$ da el valor exacto de $B$ y masa límite cero en $[0,1]$ a la escala normalizada, frente al $15/16$ predicho. Las diferencias se repiten. Se ha hecho explícita la exigencia de todas las hipótesis del teorema 1. Son las que permiten acotar la energía de las marcas de los extremos en (12).
- La cuestión de la existencia del perfil se formulaba sin restringir parámetros. Para $\gamma<1$ no hay reglas con dos marcas y para $\gamma$ no entera mayor que uno, sustituirla por $\lfloor\gamma\rfloor$ en el teorema fuerza $B\ge(\gamma/\lfloor\gamma\rfloor-1)n-O(\sqrt n)$. Se ha limitado la incógnita expresada en el texto al caso entero de Sidon.
- Se ha añadido la continuidad Lipschitz de $w*L$, consecuencia de acotar la variación de $w$ y la norma suprema de $L$. Así la integral de la derivada recupera el perfil también al cruzar el salto de $L$.

## Comprobaciones

La revisión repitió la deducción por Plancherel, la contracción de la oscilación del núcleo de renovación, el signo de las traslaciones, las pérdidas al restaurar la positividad de la ventana y el argumento para reglas cortas. Comprobó la uniformidad en $p,\gamma$, la convergencia fuerte por igualdad asintótica en Cauchy, la inversión de $Q$ y los índices de los recortes para los fallos. Las comprobaciones auxiliares con fracciones y conjuntos pequeños no se usan como premisas.

Se contrastaron el original de Erdős, el texto de Cintioli, el antecedente de Umaru y el resumen de Yu. El revisor no pudo consultar el PDF de Yu. La [lectura anterior del teorema 1](../literature.md) se mantiene separada. No quedaron objeciones matemáticas a la versión que exige explícitamente la condición de multiplicidad. Se recompiló el fuente modificado en limpio y se volvieron a inspeccionar las páginas 3 y 8.
