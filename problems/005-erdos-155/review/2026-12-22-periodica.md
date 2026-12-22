# Revisión de las bajas con traslaciones libres

22 de diciembre de 2026. Dos revisores con contexto nuevo. El primero examinó [la prueba en modelos periódicos](../proofs/periodica.md) en `55a74bc`, los programas, y después los cambios de redacción, el contraste y la sección 5. El segundo examinó la [extensión cúbica](../proofs/cubica.md) y su programa.

## Hipótesis y cálculos de Ruzsa

- La redacción inicial dejaba implícito que la regla de llegada siguiera siendo de Sidon. Sin ello $(A\setminus\{0,L\})\cup\{2\}$ da un contraejemplo con dos bajas. Se explicitó la hipótesis. También se aclararon el dominio de $G_D$, la unicidad cuando existe la terna y el motivo de que queden suficientes marcas sin usar.
- Se reprodujeron las dos tablas y se verificó la lógica de los grupos de bajas. El [segundo recorrido](../experiments/contraste_periodica.cpp) comprueba por orden directo los 53184 generadores de 219 primos. En cada caso seleccionado verifica las sumas modulares y obtiene las longitudes tomando el elemento de rango prefijado en cada rotación. Coinciden los seis ejemplos y los tres controles.
- Para las bajas, el segundo recorrido usa el rango $[a_{m-1-T}-R,a_T+R]$. Toda $B$ que conserva $m-T$ marcas contiene una marca al menos $a_{m-1-T}$ y otra a lo sumo $a_T$. Se generan ternas por diferencias, en orden creciente de sumandos si $2x<L$ y decreciente en otro caso. Se eligen las que no usan marcas ocupadas. El orden de candidatas pasa a ser $(k_x,-x)$.
- El segundo programa permite simultáneamente las dos bandas de altas periódicas. Para otra alta exterior aplica primero el filtro de grupos ya elegidos y después intenta una selección nueva con el complemento de $U_x$. **No se suman los dos costes.** Basta que uno obligue a superar el margen.

| $m$ | Candidatas | Mínimo $k_x$ | Máximo $P_x$ | Máximo $E_x$ | Máximo $P_x+E_x+2-k_x$ |
|---:|---:|---:|---:|---:|---:|
| 185 | 459 | 26 | 10 | 9 | −13 |
| 481 | 8083 | 75 | 27 | 10 | −51 |
| 1127 | 14282 | 178 | 55 | 1 | −137 |

Cambian los recuentos intermedios porque dependen de la selección. Los dos recorridos dan máximos negativos para los mismos valores de $T$. Se conservaron los dos programas del revisor en un solo archivo y se repitió la prueba en 20,4 segundos locales con tope de 45.

    c++ -std=c++20 -O3 -Wall -Wextra -pedantic experiments/contraste_periodica.cpp -o /tmp/ep155-contraper
    /tmp/ep155-contraper

## Cortes

Los cinco grupos cubren todos los índices borrados de 1 a $m-2$. El contraste directo para cada par $(i,j)$ consultó la pareja única $(u,w)$ de índices a la distancia cruzada y exigió $w<i$ o $u>i$. Se obtuvieron colisiones en los 11310572 pares. En orden de tamaños 185, 481, 983, 1127, 1134, 1153 y 492, fueron 68834, 462346, 2025914, 2582422, 2731365, 2933518 y 506173. El total de cada regla coincide con $2L-3m+3$ por telescopado.

## Extensión cúbica

- Se comprobó el álgebra y se añadió la identidad entera $bc=Ja+J+1$ para evitar una cancelación modular indebida. En la aplicación de la distribución se aclaró por qué se puede tomar el periodo como intervalo ambiente.
- Por aritmética polinómica independiente y comprobando irreducibilidad y orden por separado, de 12, 240 y 4032 parejas salen 0, 0 y 36 aciertos. Los 36 pasos son primitivos, 18 por valor de $\epsilon$.
- En el ejemplo se obtienen $\epsilon=0$, $h=4161$, $L=253823$ y 492 marcas. Las últimas cinco son 253373, 253561, 253814, 253821 y 253823. Las dos últimas de la extensión positiva son 261919 y 262013. Se verificaron las diferencias de las 491 marcas después de las tres bajas y las dos altas. Se añadieron y ejecutaron comprobaciones explícitas del testigo, los recuentos y el diámetro 253785.

No hay objeciones de validez pendientes a estos resultados parciales. Sin revisión por pares ni comprobación en Lean. La prioridad bibliográfica y el problema de los óptimos exactos permanecen abiertos.
