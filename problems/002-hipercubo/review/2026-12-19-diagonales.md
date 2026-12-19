# Revisión de la partición en dos y siete direcciones

**Hipótesis.** En la [prueba de las diagonales](../proofs/diagonales.md) los cuadrados verticales y horizontales son impares. Uno mixto puede ser par si tiene dos lados contiguos. Permitir vacíos o lados opuestos conservaría la primera ecuación binaria y la cuenta por filas de (3), pero invalidaría la cancelación por columnas y el cálculo de las incidencias elegidas de la sección 4.

**Paridad.** Las dos verticales pueden tener recuentos impares. Solo se usan su suma par y la paridad común de las siete horizontales. Una pareja diagonal está en una única clase de paridad de nueve bits, aunque sus dos vértices estén en filas distintas.

**Separación.** En la ecuación (2) es necesario sumar también en los vecinos de cada grupo. La hipótesis de distancia tres garantiza que ninguno de estos vecinos esté junto a otro grupo. La prueba obtiene esa distancia antes de usar (2), a partir de las dos columnas de peso uno.

**Normalización.** Al expandir $(f-2y)^2$, para $f=5-2d_v$, se obtiene $f^2-8(fy-y^2)/2$. Por eso el sumando que se añade a $-48$ en (3) es $(f^2-1)/8$, sin factor dos. La conclusión es que la suma por diagonal es uno módulo tres. No se restringe la paridad de cada $q_{P,z}$.

## Control reproducible

Desde la carpeta del problema ejecutar `python3 -B paper/diagonals.py`. Se comprueba lo siguiente.

- Las diferencias de bolas de peso doce. Hay 448 parejas de centros a distancia uno y 1344 a distancia dos. El [control de proyecciones](../paper/projection.py) comprueba por separado la clasificación de los soportes pequeños en ocho dimensiones.
- Las distribuciones de una a tres parejas diagonales en grupos conexos. Se prueban 726 combinaciones antes de las desigualdades. No se exige siquiera que dos parejas de una misma columna compartan la elección de uno o tres lados.
- Las identidades de las columnas, las proyecciones binarias y las cuentas por fila y por diagonal en un ejemplo con 640 cuadrados pares. Los signos horizontales se alternan entre filas vecinas y el cuadrado vertical se varía invirtiendo en un vértice por columna.

El control es independiente del argumento que separa los dos grupos de peso uno. La prueba es matemática, sin formalización completa en Lean.
