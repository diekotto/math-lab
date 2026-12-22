# Revisión de ventanas de exponentes

22 de diciembre de 2026 · [Argumento](../proofs/rotaciones.md) · [Control](../experiments/rotaciones.py)

La revisión adversarial en contexto nuevo leyó las versiones `93296e7c` y `ae6edde9` sobre `d93965f` y los lemas de la curva y de los pasos primitivos. Se han corregido dos puntos en `5bd409f3`.

- Se exige explícitamente que después del borrado y traslado siga habiendo una regla de Sidon. El diámetro por sí solo no implica la traza. En efecto, con tercera marca a distancia 4 o mayor se ahorran tres unidades al borrar la segunda y usar exceso 1, incluso si hay una diferencia repetida.
- En la cuenta de exponentes se giran los sumandos con sus signos y repeticiones, sin hacer acarreos. Un acarreo por encima del último bit habría podido crear un índice adicional. El recuento por multiconjuntos se hace antes de cualquier transformación.

Se contrastó la extensión de las valoraciones con [Stacks, 10.50.2](https://stacks.math.columbia.edu/tag/00IA). Está incorporada la referencia. No se requiere separabilidad en el resultante. Se comprobaron las órdenes de los tres tipos de residuos, las alternativas de la ecuación (4), las posiciones obligatorias y la comparación entre los tres costes y $Q/k$.

El revisor reprodujo los 302 controles del ejemplo de grado tres. Como contraste auxiliar reconstruyó con $P=T^7+T^3+T^2+T+1$ los 127 lugares de residuo $y=1$ a partir de la fórmula de grados. Confirmó las cadenas de hasta seis bits y las posibilidades de (4) en 187500 elecciones de los parámetros. Comprobó la rotación con repeticiones y signos para 311696 multiconjuntos de hasta tres términos y $2\le k\le17$. Esos tanteos no se usan en la prueba general.

Sin objeciones de fondo tras las precisiones. La revisión interna no determina prioridad. Las ventanas no agotan los desplazamientos que podrían dar un corte válido.
