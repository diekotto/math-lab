# Diario · 17 de diciembre de 2026

## ¿Reproduce el modelo los diez casos conocidos?

La primera formulación usaba una disyunción por vértice. Con un hilo y cinco segundos por tamaño solo certificó los tres primeros óptimos. Al expresar las restricciones como sumas y activar la relajación lineal quedaron pendientes 8 y 10.

Para n par, numeramos norte, este, sur y oeste de 0 a 3. Coloreamos cada vértice según la paridad de fila + columna + dirección. Cada arista cambia de color, incluso al cruzar el borde. Las marcas de un color solo cubren vértices del otro. Desplazarse una celda intercambia los colores y conserva todas las aristas. Por eso podemos resolver una mitad y duplicar su mínimo. Para n impar el paso por el borde rompe el argumento.

En ambos casos podemos llevar una marca al norte del primer cuadrado mediante un giro y una traslación. En el caso par esta transformación conserva la clase de color si la marca elegida y su destino tienen el mismo color.

### Reproducción desde la raíz

Python 3.13.18, OR-Tools CP-SAT 9.15.6755, un hilo, cinco segundos por tamaño.

```bash
python3.13 -m venv /tmp/math-lab-001
/tmp/math-lab-001/bin/python -m pip install ortools==9.15.6755
/tmp/math-lab-001/bin/python problems/001-octogonos/experiments/reproducir.py
```

El solver devolvió `OPTIMAL` para los diez tamaños, con valores 2, 8, 12, 24, 35, 48, 68, 92, 108 y 138. Coinciden con [A394109](https://oeis.org/A394109). Esta prueba de referencia usa un solo solver y no incluye n = 11.

**Siguiente pregunta.** ¿Qué distancia hay entre la cota de 162 y la primera construcción que podamos verificar para 11 × 11?

## ¿Aguanta la reproducción un entorno y un modelo distintos?

Se fija la versión de Python en 3.15 y se configura el entorno en la carpeta del problema. OR-Tools 9.15.6755 no publica paquete para 3.15. La única versión instalable es 10.0.0rc1, una candidata a versión.

```bash
cd problems/001-octogonos
python3.15 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python experiments/reproducir.py
.venv/bin/python experiments/contraste.py
```

Python 3.15.3, OR-Tools 10.0.0rc1. `reproducir.py` devuelve `OPTIMAL` y los diez valores, con menos de un segundo por tamaño. `contraste.py` construye el grafo por distancias en el toro, sin la fórmula de vecinos, y comprueba que ambas construcciones coinciden y que todo vértice tiene grado tres. Resuelve el modelo sin el argumento de colores ni la marca fija, con los hilos por defecto, y verifica la cobertura de cada solución. Da los mismos diez valores en siete segundos en total. La fuerza bruta confirma n = 1 y n = 2.

**Qué queda probado.** Dos construcciones del grafo y dos modelos coinciden con la ficha para n = 1…10. Las cotas inferiores siguen dependiendo de un único solver, salvo n ≤ 2.

**Dudas abiertas.** Los atajos de `reproducir.py` ya no hacen falta para estos tamaños. Una versión candidata del solver no basta para defender el óptimo de n = 11.

## ¿Cuál es el mínimo en 11 × 11?

Partíamos de la cota 162. En 30 segundos, con cuatro hilos y una marca fija, CP-SAT encontró una construcción de 165 y dio cota inferior 164. Dos intentos directos de excluir 164 con restricciones de simetría y parejas terminaron en `UNKNOWN` tras 20 y 15 segundos. Esos intentos no demuestran la exclusión.

La primera fila del testigo permite construir todo el tablero por desplazamientos. En el patrón simplificado, 473 vértices tienen un vecino marcado y 11 tienen dos. La suma de coberturas es 495 = 3 × 165.

El cambio decisivo fue contar parejas vacías en lugar de elegir vértices. La [demostración](proofs/once.md) justifica por qué basta buscar 78 parejas vacías y cómo cerrar las filas al cruzar el borde.

Desde la carpeta del problema, con Python 3.15.3 y OR-Tools 10.0.0rc1 para el contraste:

```bash
.venv/bin/python -I -S experiments/once.py
.venv/bin/python experiments/contraste_once.py
```

La primera ejecución, sin paquetes externos, excluyó los 247 perfiles. CP-SAT generó el mismo conjunto y declaró los 247 inviables con el grafo geométrico. Ambos métodos aceptan el perfil de 165. También comprobamos que el verificador rechaza quitar la marca N del primer cuadrado, moverla al sur o sacarla del tablero.

**Resultado local.** El mínimo es 165 para la red definida. La revisión de la reducción matemática y la comprobación de novedad siguen abiertas.

**Siguiente pregunta.** ¿Podría una solución con dos marcas opuestas en un cuadrado escapar a nuestra reducción? Revisar ese paso antes de proponer el término a OEIS.

## 17 de diciembre de 2026 · ¿Se sostiene la auditoría?

La [segunda revisión interna](review/2026-12-17-contraste-auditoria.md) reproduce el mínimo 165 con el modelo directo sin parejas y con la enumeración. Se contrastaron además n = 8 y n = 9. La restricción n ≥ 3 del comentario sobre el intercambio es innecesaria y el número de trabajadores del solver es automático. Ninguna observación cambia el resultado para 11.

**Siguiente pregunta.** ¿Hay una referencia o propuesta previa para el término 11 fuera de la revisión pública 5 de A394109?

## 17 de diciembre de 2026 · ¿Estamos ya en el punto de Lean y de publicar?

La [tercera revisión](review/2026-12-17-tercera-revision.md) da por buena la segunda y añade dos comprobaciones. SCIP y HiGHS resuelven el modelo directo y dan 165 para n = 11, igual que CP-SAT. Sin el giro ni la traslación quedan 1815 perfiles y ninguno admite cierre.

**Qué queda probado.** Tres solvers de familias distintas y dos implementaciones de la enumeración coinciden en 165. La política de OEIS no exige Lean para añadir un término. Exige un autor humano que lo entienda y lo verifique.

**Dudas abiertas.** Lean no está instalado y el plan no estima el esfuerzo de formalizar la reducción. No hemos visto los borradores pendientes de A394109.

**Siguiente comprobación.** Repaso humano del modelo directo y de `directo_milp.py`. Después, decidir si Lean entra en esta partida o queda como reto aparte.

## 17 de diciembre de 2026 · ¿Se conocía el 165 bajo otro nombre?

La [búsqueda bibliográfica](literature.md) identifica nuestro tablero con el nanotoro romboidal $TRC_4C_8(R)[11,11]$. El resultado más cercano sobre dominación total usa una partición en grupos de seis, imposible con 484 vértices. No encontramos una referencia que determine el mínimo para este caso. La prioridad sigue abierta.

**Comprobación reproducible.** Desde esta carpeta, ejecutar `.venv/bin/python experiments/contraste_nanotoro.py`. Coinciden los vecinos de los 484 vértices y las 726 aristas con los modelos geométrico y por fórmula. Con la banda de 165 marcas, 473 vértices tienen un vecino marcado y 11 tienen dos. El recuento da $473+2\cdot11=495=3\cdot165$. La optimalidad depende de la [exclusión de 164](proofs/once.md).

**Siguiente comprobación.** Repasar a mano el modelo directo y seguir una hipotética solución de 164 marcas hasta su perfil y el cierre de la última fila. ¿Podría perderse alguna solución en el intercambio de parejas o al cerrar el toro?

## 17 de diciembre de 2026 · ¿Por qué bastan 165 y fallan 164?

La [revisión paso a paso](review/2026-12-17-paso-a-paso.md) sigue la cobertura de la primera fila, el intercambio de una marca doble y un perfil de 78 parejas vacías que cumple las desigualdades pero falla al colocar las parejas. Repetidos `once.py` y `sin_simetria.py`, quedan excluidos los 247 perfiles normalizados y los 1815 sin normalizar. El perfil de 165 sí cierra.

**Siguiente comprobación.** Repasar el ejemplo de la fila 0, reconstruir el intercambio y explicar por qué la vuelta exige las mismas columnas.

## 17 de diciembre de 2026 · ¿Aguanta el lema de intercambio tal como está escrito?

Se propuso y revisó el [lema de intercambio](proofs/once.md), válido para n ≥ 1. En el primer paso de cada conjunto con parejas dobles, [intercambio.py](experiments/intercambio.py) prueba todas las elecciones de pareja doble, de vértice retirado y de vértice añadido. Después sigue una sola trayectoria hasta eliminar las parejas dobles. En cada intercambio comprueba que el resultado domina, no tiene más marcas y tiene exactamente una pareja doble menos.

```bash
.venv/bin/python experiments/intercambio.py    # 30 s
```

**Qué queda probado.** Exhaustivo para n = 1 (11 conjuntos dominantes totales) y n = 2 (14 161). Para n = 3, 4, 5 y 11, 200 conjuntos al azar por tamaño, con hasta 207 parejas dobles, reducidos hasta cero sin ningún fallo. La demostración escrita no depende de este muestreo.

**Relleno aclarado.** Tras los intercambios, la solución $S$ deja $242-|S|$ parejas vacías. Al ocupar $164-|S|$ de ellas quedan exactamente 78.

**Siguiente comprobación.** Explicar por qué al cerrar las once filas deben coincidir las columnas de las dos filas iniciales, incluso si ya coinciden sus cantidades.

## 17 de diciembre de 2026 · ¿Qué pasa si solo coincide una fila al cerrar?

Se reconstruyeron las dos ventanas que cruzan el borde y se justificó por qué todo tablero válido vuelve al mismo par de conjuntos. El ejemplo inicial era hipotético. En la [revisión paso a paso](review/2026-12-17-paso-a-paso.md) queda un recorrido comprobado con 39 parejas vacías de cada orientación. Sus once pasos son válidos y recupera B₀, pero cambia B₁₀. Al cerrar queda descubierto S de la fila 10, columna 1.

**Siguiente comprobación.** ¿Se puede repetir el bloque de seis entradas de la banda y terminar con cinco, conservando la cobertura incluso al volver al principio?
