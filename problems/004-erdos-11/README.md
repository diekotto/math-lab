# 004 · Las mejores 25 potencias de dos

21 de diciembre de 2026 · [Erdős 11](https://erdosproblemaday.com/problem/11) · [Hoja de ruta](roadmap.md) · [Diario](journal.md) · [Fuentes](literature.md)

**[En pausa desde el 21 de diciembre de 2026](journal.md#pausa-de-la-partida-004).** A5 sigue abierto. La [revisión interna](review/2026-12-21-a5-adversarial.md) recoge los límites de las pruebas y las objeciones pendientes para una nota parcial sobre los obstáculos. La [entrega de 25 y 26](review/2026-12-21-entrega-conjunta.md) es anterior y se mantiene pendiente de dictamen.

Para un conjunto A de 25 enteros positivos distintos, D(A) es la densidad relativa entre impares positivos de los n tales que n − 2ᵃ es positivo y libre de cuadrados para algún a de A. **¿Qué conjunto maximiza D(A) sin límite sobre los exponentes?**

**Victoria.** Exhibir A y demostrar D(B) ≤ D(A) para todo B admisible, con verificación reproducible. Basta un óptimo. La pregunta original pide representar todo impar suficientemente grande permitiendo que el exponente dependa de n y queda abierta por separado.

**Mejora para 25 · nivel 2.** El [dictamen público de 25](https://erdosproblemaday.com/submission/7fa8wy) confirma una reducción de más del 52 % en la densidad de fallos respecto a la propuesta del revisor. La [prueba de optimalidad global](proofs/optimo.md) sigue en nivel 1. [Cómo reproducirlo](journal.md) · [Hipótesis](hypotheses.md) · [Revisión y límites](review/2026-12-21.md). Pendientes lectura humana y evaluación de novedad.

**También para 26 · nivel 1.** La [lista óptima B](proofs/optimo26.md) reduce la densidad de fallos un 52,77413245 % frente a las 26 consecutivas. Para empatar hay que igualar el histograma de B en 9, 25 y 49 y evitar todas las colisiones desde 11. [Reproducción, controles y alcance de Lean](review/2026-12-21-a4.md).

**[Nota conjunta en inglés](paper/fixed-exponents.md) · [Verificador autónomo](experiments/global_check.py).** La enumeración cubre los dos tamaños sin presuponer la clasificación de los finalistas.

## Tres rutas a partir de 25

| Ruta | Qué resolvería | Dificultad |
|---|---|---|
| [A · Óptimos para cualquier k](rutas/optimos.md) | Obtener y certificar una lista óptima para cada tamaño. Es la línea prioritaria. | 68/100 |
| [B · Crecimiento del primer fallo](rutas/crecimiento.md) | Probar que todo impar suficientemente grande tiene alguna representación. | 87/100 |
| [C · Coberturas de exponentes](rutas/coberturas.md) | Refutar la conjetura mediante una progresión infinita de excepciones. | 82/100 |

Las tres preguntas son independientes del dictamen sobre 25. Una lista fija siempre deja infinitos fallos. Resolver A por sí sola no cerraría B ni C.

**Avance en A.** Para cada tamaño, el [supremo se reduce a finitos patrones](proofs/digitos.md). La [parte finita se ha comprobado en Lean](review/2026-12-21-a2.md). El [comparador de A3](proofs/comparador.md) reproduce el certificado de 25 y [acota la reducción de fallos frente al revisor](review/2026-12-21-a3.md) en torno al 58,613829 %. La [revisión de A5](review/2026-12-21-a5.md) reúne óptimos globales de 1 a 43, 60 y 84 y un [algoritmo de aproximación relativa](proofs/aproximacion.md) para todo tamaño. La [lista R requiere dos cambios para mejorar y tres para llegar al máximo](proofs/intercambios.md). El [caso en el que solo queda libre un exponente](proofs/extensiones.md) exige resolver una condición aritmética adicional. A5 sigue abierto. Falta demostrar que en cada tamaño alguna ganadora se realiza con enteros y certificar el máximo incluso si empatan firmas distintas.

## Ficha inicial

**48/100 · 👤 Defensa humana.** La [revisión de Rakhmanov](https://erdosproblemaday.com/submission/xrfmpb) da un candidato mejor que cambiar 25 por 27. El reto es controlar todos los repartos de residuos y justificar el paso de la criba a la densidad. Primera jugada, reproducir los histogramas y probar si los momentos del candidato son mínimos simultáneos. [Erdős Problem a Day](https://erdosproblemaday.com/submit) revisa el material y ofrece publicar el dictamen con consentimiento.
