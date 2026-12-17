# En la red de 11 × 11 el mínimo es 165

Usamos la [red cuadrada truncada con bordes opuestos conectados](../README.md). Numeramos las filas y columnas desde cero y operamos módulo 11. Cada cuadrado tiene dos parejas de vértices opuestos, la vertical (N, S) y la horizontal (E, O). Un vértice marcado tiene que tener un vecino marcado, igual que los demás.

## 165 bastan

En la primera fila marcamos los vértices indicados en cada cuadrado.

```text
NE   E   O   SO   S   N   NE   E   O   SO   S
```

Cada nueva fila es la anterior desplazada una posición a la izquierda, con vuelta por el borde. Así, la casilla (i, j) usa la entrada i + j de la banda. Hay 15 marcas por fila y 11 filas.

Para comprobarlo a mano basta leer la banda de forma circular.

- En NE y SO hay una marca de cada pareja. Cada vértice ve una marca dentro de su cuadrado.
- En E u O, la marca cubre N y S. La entrada anterior contiene E y la siguiente contiene O, que cubren O y E desde los cuadrados vecinos.
- En N o S, la marca cubre E y O. La entrada anterior contiene S y la siguiente contiene N, que cubren N y S desde arriba y abajo.

Esto incluye el paso de la última entrada a la primera. También se puede comprobar vértice a vértice con [el verificador](../experiments/once.py).

## Por qué basta excluir 164 sin parejas dobles

En un tablero de $n\times n$ con $n\ge 1$, los vértices se reparten en $2n^2$ parejas de opuestos. Un conjunto de marcas $T$ es **dominante total** si todo vértice tiene algún vecino en $T$. Llamamos **doble** a una pareja con ambos vértices en $T$ y escribimos $d(T)$ para el número de parejas dobles.

**Lema de intercambio.** Si $T$ es dominante total y $d(T)\ge 1$, existe un conjunto dominante total $T'$ con $|T'|\le |T|$ y $d(T')=d(T)-1$.

**Demostración.** Elijamos una pareja doble $\{v,w\}$. Ambos vértices tienen los mismos dos vecinos interiores, los de la otra pareja de su cuadrado. Sea $u$ el tercer vecino de $v$. Para $n=1$ se tiene $u=w$.

Retiramos $v$ y escribimos $T_1=T\setminus\{v\}$. Solo los vecinos de $v$ pueden perder cobertura. Los dos interiores siguen cubiertos por $w$, así que solo $u$ podría quedar descubierto.

- Si $u$ sigue cubierto, tomamos $T'=T_1$.
- Si $u$ queda descubierto, sus dos vecinos interiores $x$ e $y$ están fuera de $T_1$. Como forman una pareja vacía, podemos tomar $T'=T_1\cup\{x\}$ sin crear una pareja doble. Ahora $x$ cubre a $u$. El propio $x$ ya tenía un vecino en $T_1$, pues el único vértice descubierto era $u$.

En ambos casos $T'$ es dominante total. Retiramos una marca y añadimos a lo sumo una. La única pareja que deja de ser doble es $\{v,w\}$ y ninguna pasa a serlo. Esto prueba el lema.

Volvamos al tablero de 11 × 11. Supongamos que existe una solución $T$ con a lo sumo 164 marcas. Tras $d(T)$ intercambios obtenemos una solución $S$ sin parejas dobles y con $|S|\le |T|\le 164$.

Como cada marca de $S$ ocupa una pareja distinta, quedan $242-|S|$ parejas vacías. Solo necesitamos $164-|S|$ de ellas para llegar a 164 marcas. Añadimos una marca en cada una de las elegidas. Así conservamos la cobertura sin crear parejas dobles y quedan exactamente $242-164=78$ parejas vacías. Basta, por tanto, excluir configuraciones con **164 marcas en parejas distintas**.

## Lo que obliga a hacer una pareja vacía

En la fila i, sea Aᵢ el conjunto de columnas con la pareja vertical vacía y Bᵢ el de columnas con la horizontal vacía. Escribimos aᵢ y bᵢ para sus tamaños.

Si falta la pareja vertical, E y O solo pueden recibir cobertura desde fuera. Esto exige una marca horizontal a cada lado. Dos exigencias que recaigan en la misma pareja horizontal pedirían sus dos extremos distintos, algo que acabamos de excluir. Lo mismo vale en la otra dirección.

Por tanto, en cada fila deben ser disjuntos dos a dos los conjuntos de cada uno de estos dos grupos. Los desplazamientos de columnas son circulares.

| Conjuntos disjuntos | Restricción de tamaño |
|---|---|
| Aᵢ − 1, Bᵢ, Aᵢ + 1 | 2aᵢ + bᵢ ≤ 11 |
| Bᵢ₋₁, Aᵢ, Bᵢ₊₁ | bᵢ₋₁ + aᵢ + bᵢ₊₁ ≤ 11 |

Solo necesitamos que las restricciones sean necesarias. Si ni siquiera se pueden satisfacer, tampoco existe la solución original.

## Enumeración finita

Llamamos perfil a las dos listas de once tamaños. Por un giro de 90 grados podemos hacer que la suma de los bᵢ sea como máximo 39, la mitad de 78. Por traslación ponemos en la fila cero un mínimo de los bᵢ. Así b₀ ≤ 3. Admitimos empates.

**Primero enumeramos perfiles.** Al sumar las dos restricciones sobre las once filas, la holgura total es 22 × 11 − 3 × 78 = 8. El programa [once.py](../experiments/once.py) empieza por cada b₀ posible y cada b₁ entre b₀ y 11. Con dos tamaños consecutivos p, q elige el siguiente r y el tamaño vertical k de la fila central.

- b₀ ≤ r ≤ 11 − p.
- 0 ≤ k ≤ mín(⌊(11 − q)/2⌋, 11 − p − r).
- Se descuentan las holguras 11 − 2k − q y 11 − p − k − r. Si se agotan más de ocho unidades se corta esa rama, pues todos los descuentos son no negativos.

Para las dos últimas filas a comprobar se reutilizan b₀ y b₁ como valores de r. Se exige holgura final cero y suma horizontal a lo sumo 39. Quedan **247 perfiles**. No hemos identificado perfiles por reflexión ni eliminado todos los empates por rotación.

**Después colocamos las parejas vacías.** Empezamos por una fila con aᵢ máximo para reducir el trabajo. Enumeramos todos los Aᵢ de ese tamaño cuyos desplazamientos laterales sean disjuntos. Probamos todos los Bᵢ₋₁ disjuntos de Aᵢ y todos los Bᵢ que eviten sus desplazamientos.

Dados Bᵢ₋₁ y Bᵢ, probamos de nuevo todos los Aᵢ compatibles. Para cada uno, Bᵢ₊₁ puede ser cualquier subconjunto del tamaño prescrito fuera de Bᵢ₋₁ y Aᵢ. Se avanza una fila conservando los últimos dos conjuntos B. No se pierde información al olvidar Aᵢ porque solo aparece en las restricciones de esa fila. Tras once pasos exigimos recuperar exactamente los dos conjuntos B iniciales. **Ningún perfil admite cierre.** Esto excluye 164 y todo tamaño menor.

## Contraste y alcance

[contraste_once.py](../experiments/contraste_once.py) construye las aristas por distancia en el toro y comprueba la banda de 165. Luego CP-SAT enumera por su cuenta los perfiles mediante las desigualdades y el total de 78, sin usar la recursión de holguras. Se comprueba la igualdad de ambos conjuntos de perfiles.

Para cada perfil CP-SAT usa una variable por vértice, impone cobertura y representa cada pareja vacía mediante un indicador que, sumado a sus dos marcas, vale uno. Si se alcanza la igualdad en una restricción de fila, cada una de sus once columnas debe estar ocupada exactamente una vez en ese grupo. Añadimos estas igualdades para acelerar la búsqueda.

CP-SAT devuelve `INFEASIBLE` en los 247 casos. Como control positivo ambos métodos admiten el perfil de la banda de 165, con cuatro parejas verticales y tres horizontales vacías por fila. Un límite de tiempo agotado interrumpe el contraste sin certificar el resultado.

Es una demostración asistida por ordenador para este tamaño. Las dos búsquedas comparten la reducción matemática descrita arriba. La enumeración principal usa solo la biblioteca estándar de Python. La formalización en Lean y la revisión externa están pendientes.
