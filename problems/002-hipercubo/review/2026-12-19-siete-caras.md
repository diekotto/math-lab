# Auditoría de las siete caras

**Alcance.** La [prueba](../proofs/siete-caras.md) permite que los cuatro vértices del cuadrado central cambien todas sus aristas. No se restringe la dirección de las retiradas. Para la reducción basta que las otras siete caras, una por cada bit fijo del cuadrado, sean impares.

## Reproducción

Desde el directorio del problema, con un compilador C++20 y Python 3.10 o posterior.

```sh
set -eu
directorio=$(mktemp -d)
c++ -O3 -std=c++20 -Wall -Wextra -pedantic paper/square.cpp -o "$directorio/square"
"$directorio/square"
python3 -B paper/square.py
```

La primera cuenta es 24 321. Las filas `Local` se usan solo para varios cuadrados. Cubren los precios de hasta doce y cuentan como retirada central únicamente un lado de la referencia que ya está prohibido por las salidas elegidas. Entre los cuatro disponibles se pueden conservar los de la referencia, pues como máximo son tres.

Para un solo cuadrado, las columnas de las filas numéricas son pérdida de la referencia respecto de 1533, grados centrales ordenados, cota exterior y multiplicidad. Las multiplicidades suman 28 536 para pérdida uno y 128 para pérdida dos.

## Intentos de refutación

- **¿Se puede perder una extensión al fijar los signos?** Todas las caras se orientan con el mismo punto de referencia y sus intersecciones son conexas. En el cuadrado solo se fija la posición del lado excepcional por simetría. Las siete columnas exteriores pueden ordenarse antes de elegir las nuevas salidas.
- **¿Se está suponiendo que los lados centrales disponibles se eligen todos?** La cantidad disponible solo acota la ganancia. Se recorren también las pérdidas menores de la referencia hasta uno. Las otras dos relajaciones, que los mínimos por fila puedan lograrse simultáneamente y que baste la congruencia para la masa de los siguientes niveles, amplían el dominio.
- **¿Se puede romper la tabla según el orden de las ramas?** Se repitió la cuenta con otra implementación provisional que además identificaba la reflexión del cuadrado que preserva el lado excepcional. No aparecieron perfiles adicionales. La comprobación que se conserva evita esa simetría y todas las comparaciones de coma flotante.
- **¿Es correcta la orientación de la ecuación de energía?** [square.py](../paper/square.py) obtiene los signos y grados de seis óptimos y seis inversiones, y compara directamente los dos lados de la identidad en las 55 296 posiciones. En los doce ejemplos verifica también las cotas geométricas de los dos últimos casos.

- **¿Se puede aplicar el cálculo a cuadrados separados?** Con distancia tres, dos primeras capas nunca se tocan, pero las segundas sí pueden solaparse con las primeras. Por eso el argumento de la sección 6 solo carga masa exterior mediante las direcciones libres. Se comprobó el mínimo de la norma en el retículo para las dos orientaciones, con todas las entradas enteras de norma uno o dos. También se contrastó que añadir la tabla local no cambia ninguna multiplicidad de la tabla de un solo cuadrado.

El programa de las posiciones comprueba ejemplos. La cobertura de la tabla depende del recorrido exhaustivo de [square.cpp](../paper/square.cpp) y de las deducciones del texto. No hay formalización completa en Lean.
