# Diario

## 21 de diciembre de 2026 · Elegir las 25 potencias

**Pregunta.** ¿Qué 25 exponentes positivos maximizan la proporción de impares representables? Elegimos la variante del [11](literature.md) sugerida al revisar el tablero. La 003 sigue en pausa.

**Primer intento.** Reprodujimos los dos histogramas de Rakhmanov y calculamos el del revisor R. Los momentos se cruzan. En vez de buscar un mínimo simultáneo global intentamos evitar que se eliminasen nueve etiquetas. La primera lista, obtenida cruzando las parejas de la segunda fila, fue 3, 5, 6, 15, 17, 18, 19, 20, 21, 22, 24, 25, 28, 29, 30, 31, 32, 33, 34, 44, 47, 48, 56, 58, 67. Da 110 ternas de ocho y ninguna de nueve. Sustituir 18 y 48 por 36 y 60 baja 110 a 106. La [prueba](proofs/optimo.md) explica por qué ese segundo patrón basta.

**Nivel 1 · comprobada localmente.** [Prueba asistida por cálculo entero](proofs/optimo.md) y [contrastes](review/2026-12-21.md). A maximiza D entre todos los conjuntos de 25 exponentes positivos y deja menos del 48 % de la densidad de fallos de R. La aportación frente al envío es la optimalidad global en 25. No hay afirmación de prioridad, validación formal ni publicación. La conjetura de Erdős permanece abierta.

Reproducción desde la raíz con Python 3.15.3, biblioteca estándar, sin azar. El cálculo local termina al cubrir las diferencias hasta 64, los cocientes hasta 25, las 11025 ternas por lista y los 1800 perfiles finales. Unos segundos a un núcleo, sin gasto externo.

```bash
python3 -B problems/004-erdos-11/experiments/verifica.py
python3 -B problems/004-erdos-11/experiments/contraste.py
```

Deben salir 37 histogramas, mínimos 11025, 45225, 93575, 114495, 85526, 39246, 10794, 1640, 106 y confirmación de órdenes, histogramas y cuadrados. [Siguiente comprobación](roadmap.md).
