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

Diego fija Python 3.15 y el entorno en la carpeta del problema. OR-Tools 9.15.6755 no publica paquete para 3.15. La única versión instalable es 10.0.0rc1, una candidata a versión.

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
