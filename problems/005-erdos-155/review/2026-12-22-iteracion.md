# Revisión de las palabras de seis pasos y de la iteración

22 de diciembre de 2026 · Commit examinado `83b6d0a` · [Palabras](../proofs/palabras.md) · [Iteración](../proofs/iteracion.md)

Dos revisores internos con contexto nuevo comprobaron por separado la estimación aritmética y la iteración. Volvieron a las [fuentes de la prueba de cinco octavos](../literature.md#involuciones-y-haces). Las pruebas pequeñas de control fueron temporales y no intervienen en los razonamientos analíticos.

## Estimación de la fase

- Se ha precisado que los exteriores son distintos módulo el periodo. La unicidad de la diferencia no nula se mantiene tras extender escalares porque una pareja de puntos regulares se recupera del producto en cada modelo.
- Se ha hecho explícita la reducción del polo doble aditivo en característica dos por invariancia de la traza absoluta bajo el cuadrado. El revisor comprobó por separado la cancelación en 1302 combinaciones binarias de Singer y 1245 de Bose para cuerpos de tamaños 2, 4, 8, 16 y 32.
- La fórmula de la derivada también se obtuvo en coordenadas ordinarias. Si el factor es cero y la raíz fija $z$ es finita no nula, toma la forma $(1-z/d_x)/L(z)$ con $L(z)$ fijo no nulo. Así solo un exterior puede cancelar el coeficiente anterior. En el cuerpo de ocho elementos se verificaron los siete polos simples de 8018 palabras de Singer y 3048 de Bose que pasaban los descartes.
- Para un prefijo dado la fracción de elecciones excluidas en el caso disperso es $O(q^{-1/5})$. Tras agrupar por las menos de $q^3$ homografías y aplicar Cauchy, los tres costes para la sexta potencia son $O(q^{-1/5}+q^{3/2}M^{-3}+q^{-1/4})$. Basta el exponente $1/30$ del texto. No se optimizan los umbrales de la partición.

## Iteración

- La aplicación de positividad necesita la norma de Fourier a lo sumo $(1+o(1))q^{1/200}$. El tope $q^{1/100}$ permite aplicar el lema de las palabras con coste total $O(q^{-7/300})$.
- El segundo revisor propuso reemplazar la cuenta de dos bajas y de las esquinas por rectángulos contenidos en la franja. Se adoptó la simplificación y el revisor comprobó la versión resultante. La medida inferior para la pareja de marcas conservadas puede tener signo, pero su densidad es de módulo a lo sumo uno. El error en el área al sustituir la condición sobre el resultado por la unión interior de rectángulos es a lo sumo $9\ell^2/4$ antes de los errores que tienden a cero con el cuerpo. Las constantes son independientes del intervalo. Se precisaron su dominio y las hipótesis del peso.
- La recurrencia crece por lo menos $1-3\alpha+\alpha^2$ mientras $0\le\lambda\le\alpha<(3-\sqrt5)/2$. Basta un número finito de pasos para cada subsucesión contradictoria. Al aplicar al recorte se usa que el diámetro de la regla grande es menor que el periodo y que tiene una marca más que el modelo.

No quedaron objeciones de validez abiertas. La revisión no da un umbral efectivo ni acredita prioridad, formalización o evaluación externa.
