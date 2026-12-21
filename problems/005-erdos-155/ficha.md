# Erdős 155

| Metadato | Valor |
|---|---|
| Estado | open |
| Estado desde | 2025-08-31 |
| Prueba formal | unformalized |
| Dificultad | 84/100 · problema completo |
| Premio | no |
| Temas | additive combinatorics, sidon sets |
| OEIS | [A143824](https://oeis.org/A143824), [A227590](https://oeis.org/A227590), [A003022](https://oeis.org/A003022) |
| Nota | — |
| Fuentes | [Ficha](https://www.erdosproblems.com/155) · [Lean](https://github.com/google-deepmind/formal-conjectures/blob/ea085ee0475d03a3d69f2dd007a0fb1fcb1ce60a/FormalConjectures/ErdosProblems/155.lean) |

## Enunciado

### `erdos_155` · open

Is it true that for every $k \geq 1$ we have
$$
F(N + k) \leq F(N) + 1
$$
for all sufficiently large $N$?

## Tanteo del 21 de diciembre de 2026 · Antes de la elección

¿Permite la forma de los extremos mejorar la separación conocida de tres fallos para $k=3$?
La prueba de viabilidad consiste en reproducir el caso de dos fallos y agotar los pares
de extremos de seis marcas hasta encontrar la primera longitud compatible.

[Erdős, p. 38, (9)](https://hrj.episciences.org/125/pdf#page=5) fija $k$ antes de elegir el umbral.
La variante (10) es más fuerte. La [tabla de Bloom y Tao](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml)
y [Erdős Problem a Day](https://erdosproblemaday.com/problem/155) lo mantienen abierto.
👤 **Defensa humana** · [El formulario](https://erdosproblemaday.com/submit) admite parciales,
con dictamen asistido por IA y publicación opcional. No acredita revisión por pares.

Sea $J_m$ el menor tamaño del intervalo que admite $m$ marcas con todas las distancias
positivas distintas. Entonces $F(N)\ge m$ si y solo si $N\ge J_m$.
Ganar el 155 equivale a demostrar que $J_m-J_{m-1}$ tiende a infinito o
encontrar infinitos saltos acotados por una misma constante. Controlar varios
saltos juntos aún permite saltos pequeños aislados. De ahí el nivel.

### Caso de prueba

Seguimos el teorema 1 y la desigualdad (6) de [Yi Yu, 1 de diciembre, pp. 1–4](https://zenodo.org/records/24718802).
Para $N\ge64$, un fallo significa $F(N+3)\ge F(N)+2$. Al borrar una marca
exterior de una regla óptima de $m\ge3$ marcas, cada uno de los dos huecos
exteriores mide a lo sumo $J_m-J_{m-1}$. Son distintos, así que el salto es al
menos 2. Por tanto un fallo exige $J_{m-1}=N+1$, $J_m=N+3$ y huecos 1 y 2.
Dos fallos distintos no pueden tener índices finales consecutivos. Dos saltos
de 2 darían $J_m-J_{m-2}=4$, imposible porque los dos tríos extremos
aportarían seis distancias distintas de valor a lo sumo 4.

Para tres fallos $64\le N_1<N_2<N_3$, sea $m$ el índice final del tercero.
Entonces $J_{m-5}\ge N_1+1$ y $J_m=N_3+3$. Hay al menos 13 marcas
porque $F(64)\ge7$ por las potencias de dos. Al borrar las cinco primeras
marcas o las cinco últimas, se ve que cada grupo extremo de seis tiene diámetro
a lo sumo $J_m-J_{m-5}\le N_3-N_1+2$.

Sin imponer los huecos, [A010895](https://oeis.org/A010895) da 34 como mínimo
del mayor diámetro de dos reglas de seis marcas con las 30 distancias distintas.
Con huecos 1 y 2, el mínimo local es **37**, de modo que **$N_3-N_1\ge35$**
frente a 29 en Yu. La pareja $(0,1,4,15,31,37)$ y $(0,2,9,21,26,34)$
alcanza 37 en este modelo. Eso no demuestra que existan tres fallos.

Ejecutar `python3 problems/005-erdos-155/experiments/tanteo.py` desde la raíz (Python 3.15.3).
Se orientan los extremos hacia dentro y se prueban todas las colas crecientes,
descartando repeticiones y el hueco reservado al otro extremo. El bit de índice
$d$ registra la distancia $d$. Se cruzan todos los pares con máscaras disjuntas.

| Marcas por extremo | Tope | Izquierdas | Derechas | Pares | Mínimo |
|---|---|---|---|---|---|
| 4 | 14 | 28 | 21 | 2 | 14 |
| 6 | 37 | 5459 | 4596 | 11 | 37 |

El control de cuatro marcas reproduce la cota 14 de Yu, que da separación 12.
Un segundo recorrido local alternando marcas con un conjunto de distancias
reprodujo ambos recuentos de pares y mínimos. Sin formalizar ni revisar para
publicación. Consultas sobre «Erdős Problem 155», «spacing bounds» y «difference
triangle sets» en [aiXiv](https://aixiv.online/problems/erdos-155), buscador y OEIS.
Prioridad sin determinar. Si se elige, estudiar qué restricciones adicionales
imponen los tres fallos a la vez al borrar marcas por ambos extremos.
