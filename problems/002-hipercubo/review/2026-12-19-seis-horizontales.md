# Revisión de las seis direcciones horizontales

**Alcance.** La [prueba de 1534](../proofs/seis-horizontales.md) permite que las tres direcciones verticales participen juntas en cuadrados pares. Exige que todo cuadrado par tenga dos lados contiguos elegidos. La suma de los dos signos que tocan cada columna de un cuadrado mixto se anula y también la de los cuatro de uno vertical. Un cuadrado par puramente horizontal rompería esa cancelación.

## Reproducción

Desde la carpeta del problema ejecutar con Python 3.10 o posterior y el entorno de Lean fijado en el repositorio.

```sh
set -eu
python3 -B paper/six.py
(cd lean && lake env python3 -B ../paper/six_local.py)
```

La primera parte tardó unos seis segundos y la segunda menos de uno. Se usó CaDiCaL 3.0.1 incluido en Lean 4.37.1. El certificado se genera en un directorio temporal, se comprueba y el directorio se limpia. No hay que instalar un paquete de SAT de Python. El uso de `lake env` localiza el ejecutable. La demostración no está formalizada en Lean.

## Cobertura de la proyección

- El núcleo en cada paridad se enumera sumando vecindarios de centros de la paridad opuesta con el último bit a uno. En la primera mitad esos generadores son los dieciséis vectores de la base canónica. Se recorren sus 65 536 sumas, incluyendo la vacía.
- Entre los 300 soportes de ocho hay 240 diferencias de vecindarios y 60 conjuntos que se obtienen emparejando los seis bits y haciendo variar cada par a la vez. Se verifica la igualdad de conjuntos con las dos listas completas. Con doce puntos se prueba separadamente el caso de paridad única. Las dos paridades con seis cada una requieren dos centros de paridades distintas.
- Con la proyección vacía, ordenar las posiciones por peso y luego por valor conserva una realización. Tras fijar las anteriores se pueden permutar los bits idénticos en ellas. En el vector ordenado mínimo, la posición siguiente usa los bits más bajos disponibles dentro de cada bloque. Si no, el intercambio reduce la lista al reordenarla. Se admiten varias unidades de norma en la misma columna.
- Los 50 313 repartos de norma incluyen repeticiones. De los 3617 perfiles que entran al ajuste de los intervalos, los 40 que pasan coinciden con traslaciones y permutaciones de la tabla. Toda su norma está en una paridad horizontal y los intervalos de las seis direcciones están determinados. En el programa se comparan los valores completos, incluidas las columnas y los signos.

## Control de la refutación

Se tradujeron las restricciones a 65 609 cláusulas sobre 1368 variables. Imponer grado seis menos la marca equivale a exigir exactamente siete verdaderos entre las nueve aristas, el indicador de marca positiva y la negación del de negativa. Para un cuadrado par horizontal se prohíben las ocho asignaciones de paridad par. En los demás cuadrados considerados se prohíben las cuatro asignaciones en que coinciden ambos pares de lados opuestos. Invertir todos los signos en las cláusulas de un cuadrado preserva ambas listas. En las sumas nulas se comprueban las cuatro elecciones de signos de las marcas en posiciones distintas.

El verificador ignora los borrados y comprueba cada nueva cláusula suponiendo falsos sus literales. Cada referencia anterior debe dejar un solo literal por imponer o dar la contradicción. Solo se acepta si llega a la cláusula vacía. La reproducción local comprobó 13 444 adiciones. La longitud puede cambiar al cambiar el solver. También se ensayó la fórmula con Glucose 4.2 y CaDiCaL 1.9.5, ambos con resultado insatisfacible. El verificador rechazó controles alterados con referencias negativas, pasos incompletos, reutilización de índices y ausencia de cláusula vacía.

La refutación certifica las cláusulas. Las hipótesis que ligan el grafo a ellas, la reducción de los soportes y los filtros de intervalos se justifican en el texto y en el primer programa. No se han pedido comprobaciones externas.
