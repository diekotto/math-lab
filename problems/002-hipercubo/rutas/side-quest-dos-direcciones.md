**Pregunta pendiente de la ruta C.** Si todos los cuadrados pares tienen dos lados contiguos y cada uno toca al menos una de dos direcciones fijas, ¿pueden caber 1533 aristas?

# Dos direcciones que tocan todos los cuadrados pares

**En pausa desde el 19 de diciembre de 2026.** La [prueba de las diagonales](../proofs/diagonales.md) cubre el caso en que cada cuadrado par usa exactamente una de las dos direcciones. La [prueba con seis horizontales](../proofs/seis-horizontales.md) cubre 1534 incluso cuando permitimos tres direcciones. Ninguna resuelve la pregunta de arriba.

Para retomar, escribir $Q_9=Q_7\times Q_2$ y proyectar $y=6-d$ sumando las cuatro entradas de cada columna módulo dos. Se pierde la condición separada por diagonales. Como posible filtro, si $H$ es la matriz con signos de una fila horizontal y $a,b$ los signos de sus dos enlaces verticales, probar a usar

$$q_a=(3I+H)a-\mathbf1,\qquad q_a+q_b=-2(3I+H)y.$$

La segunda igualdad se deduce de $H^2=7I$ y $H\mathbf1+a+b=3\mathbf1-2y$. El primer vector describe los grados del lado opuesto al reflejar la fila usando los enlaces $a$. La idea es aprovechar el pequeño número de grados excepcionales en una cara de 682.

Hubo pruebas exploratorias de asignación de grados y signos. Quedaron perfiles sin decidir y la cobertura está sin auditar. No se usa ningún recuento provisional como certificado ni como filtro de la búsqueda en A. Retomar si se trabaja en la exclusión general o si una construcción concreta exige resolver esta cuestión.
