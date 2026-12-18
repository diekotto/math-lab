# En 11 × 11 no caben 164: segunda exclusión con pesos

La [prueba principal](once.md) descarta 164 marcas enumerando perfiles y cerrando filas. Aquí se descarta por otra vía, un argumento de coloreado sobre las fichas del [cuaderno](../review/2026-12-18-octogonos-a-mano.md#10-forman-siempre-los-excesos-una-línea-cerrada). Solo comparte con la prueba principal el [lema de intercambio](once.md#por-qué-basta-excluir-164-sin-parejas-dobles) y la lectura de las parejas vacías. Es una prueba asistida por ordenador, escrita y ejecutada en una sola sesión. Falta la revisión humana.

## Casillas, piezas y huecos

Por el lema de intercambio y el relleno basta excluir una solución de 164 marcas sin parejas dobles. Tiene 78 parejas vacías. Ponemos una ficha A en cada celda con la pareja vertical vacía y una B en cada celda con la horizontal vacía.

Usamos dos tableros de 11 × 11 **casillas**. La casilla f(i, j) representa la pareja horizontal de la celda (i, j) y g(i, j) la vertical. Son 242 casillas, una por pareja.

| Ficha | Casillas que ocupa | Por qué |
|---|---|---|
| A en (i, j) | f(i, j − 1), f(i, j + 1) y g(i, j) | Vacía la pareja vertical y exige una marca horizontal a cada lado |
| B en (i, j) | f(i, j), g(i − 1, j) y g(i + 1, j) | Vacía la pareja horizontal y exige una marca vertical arriba y abajo |

Llamamos **pieza** al trío de casillas de una ficha. Las [desigualdades de las fichas](once.md#lo-que-obliga-a-hacer-una-pareja-vacía) dicen que dos piezas nunca comparten casilla. Las casillas sin ocupar son los **huecos**, que el cuaderno llama parejas libres. Con 78 fichas quedan 242 − 3 · 78 = **8 huecos**.

## Pesos

Un **peso módulo p** asigna a cada casilla un resto módulo p de forma que las tres casillas de cada una de las 242 piezas posibles sumen cero.

**Lema.** Si p no es 3, en toda colocación de fichas los huecos suman cero para cualquier peso módulo p.

**Demostración.** Cada casilla pertenece a exactamente tres piezas. Para f(i, j) son A en (i, j − 1), A en (i, j + 1) y B en (i, j). Para g(i, j) son A en (i, j), B en (i − 1, j) y B en (i + 1, j). Al sumar el peso sobre las 242 piezas, cada casilla aparece tres veces y el resultado es cero. Como 3 tiene inverso módulo p, la suma de todas las casillas es cero. Las casillas ocupadas se reparten en piezas disjuntas y también suman cero. Lo que queda son los huecos. ∎

Trasladar un peso da otro peso. Por eso podemos mover el tablero hasta llevar un hueco a f(0, 0) o a g(0, 0) sin perder casos.

## El cálculo

[invariante_primos.py](../experiments/invariante_primos.py) obtiene por eliminación de Gauss todos los pesos módulo 23 y módulo 43. Forman espacios de dimensión 8 y 4. Cada peso de la base se comprueba contra las 242 piezas.

Después busca ocho casillas distintas, una de ellas en el origen, que sumen cero en los doce pesos. Guarda las sumas del origen con tres casillas más y las cruza con las de cada cuarteto de las 241 restantes. Examina 2 · 137 085 620 cuartetos, el número exacto de subconjuntos, y comprueba cada coincidencia con los doce pesos. **No hay ninguna.** Luego ninguna colocación deja ocho huecos y 164 marcas no bastan.

Tampoco hay conjuntos de 2 ni de 5. Esos casos ya los cubre el relleno, y se calculan como comprobación adicional.

```bash
.venv/bin/python -B experiments/invariante_primos.py    # 21 s
.venv/bin/python -B experiments/invariante.py           # 20 s
```

## De dónde salen 23 y 43

[invariante.py](../experiments/invariante.py) llega a la misma exclusión con una condición exacta. Permite fichas con cantidad entera, también negativa, y escribe cada desigualdad como una igualdad con un hueco que vale 0 o 1.

$$A_{izq}+A_{der}+B+d_f=1,\qquad B_{arriba}+B_{abajo}+A+d_g=1.$$

Al despejar B de la primera y sustituir en la segunda queda, para cada celda,

$$\text{(suma de A en las cuatro vecinas diagonales)}-A=1+d_g-d_f^{\,arriba}-d_f^{\,abajo}.$$

El operador de la izquierda tiene inversa racional q, calculada con fracciones exactas. Unos huecos admiten fichas enteras si y solo si 1/3 más la convolución de q con el lado derecho, sin el 1, es entera en todas las celdas. Si D es el mínimo común denominador de q, es una congruencia módulo D.

| Lado | 5 | 7 | 11 | 13 | 17 |
|---|---|---|---|---|---|
| D | 6 | 39 | 2967 = 3 · 23 · 43 | 1185 = 3 · 5 · 79 | 247 854 = 2 · 3 · 101 · 409 |

El factor 3 es el recuento de siempre, pues el número de huecos es congruente con 2n² módulo 3. Los demás primos son los únicos con pesos no nulos. Para la exclusión no hace falta justificar la elección de 23 y 43. Cualquier peso da una condición necesaria.

## Controles

- Los 11 huecos de la [banda de 165](once.md#165-bastan) cumplen las dos condiciones y dejan de cumplirlas al quitar uno.
- En 5 × 5 no hay conjuntos de 2 huecos y sí de 5. En 7 × 7 los hay de 5. [estructura.py](../experiments/estructura.py) obtiene los mismos mínimos resolviendo las fichas enteras con CP-SAT.
- En 11 × 11, con seis huecos y sin la parte módulo 3, deben aparecer las 1401 parejas de piezas disjuntas que tocan el origen. Las dos implementaciones las encuentran y coinciden en el total de 1593 conjuntos. Los 192 restantes son combinaciones de piezas con signo.
- El número de subconjuntos examinados coincide con el binomial correspondiente.

## Alcance y dudas

- Las dos implementaciones usan álgebra distinta, pero las escribió el mismo asistente el mismo día y comparten la idea de búsqueda. CP-SAT no cerró la relajación entera en 11 × 11 en 240 s, con mejor valor 11 y cota 5.
- El argumento no siempre es ajustado. En 7 × 7 las fichas con signo permiten 5 huecos y el mínimo real es 8.
- Para 17 × 17 habría que excluir 2, 5, 8, 11 y 14 huecos entre 578 casillas. Esta búsqueda no llega.
- Los coloreados y las teselaciones con signo son técnicas clásicas. No se ha buscado si alguien las aplicó a este grafo. No afirmamos novedad.

## Lo que sugiere para la familia 6k + 5

**Sin huecos, las A forman diagonales rectas.** Si no hay huecos, la igualdad anterior dice que una celda sin A tiene exactamente una vecina diagonal con A y una celda con A tiene exactamente dos. Esas dos son opuestas.

- Si estuvieran en la misma fila, serían dos A a distancia horizontal 2 y la casilla f intermedia quedaría ocupada dos veces.
- Si estuvieran en la misma columna, por ejemplo en (i − 1, j + 1) y (i + 1, j + 1), miramos la celda (i, j + 2), que las tiene a ambas como vecinas diagonales. Sin A tendría dos vecinas en vez de una. Con A estaría a distancia horizontal 2 de la celda de partida.

Repitiendo el argumento en la vecina, toda la diagonal está en A. [estructura.py](../experiments/estructura.py) enumera los patrones sin huecos. Hay 6 para los lados 3 y 9, 36 para 6 y 12 y ninguno para 4, 5 y 7. Todos son diagonales rectas.

**Ninguna cota por filas puede bastar.** El mismo script calcula el menor exceso de cobertura dentro de k filas consecutivas, entre todos los conjuntos dominantes totales.

| Lado | k = 1, 2, …, n |
|---|---|
| 5 | 0, 0, 1, 1, 5 |
| 7 | 0, 0, 1, 2, 2, 2, 8 |

Con n − 1 filas casi no se desperdicia nada. El coste aparece al cerrar el toro.

**Conjetura.** Para n = 6k + 5, ningún conjunto de menos de n huecos suma cero en todos los pesos. Con la [banda](../review/2026-12-18-octogonos-a-mano.md#8-qué-aporta-esto-al-11--11) daría a(n) = n(4n + 1)/3 para toda la familia. Está comprobada para 5 y 11. No conocemos un argumento general.
