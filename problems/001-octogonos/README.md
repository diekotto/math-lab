# 001 · Calentamiento con octógonos · 14/100

¿Cuántos vértices hay que marcar como mínimo en la red de 11 × 11 para que **cada vértice, incluso uno marcado, tenga un vecino marcado**?

**Resultado local · 165 marcas.** [Demostración asistida por ordenador](proofs/once.md). Pendientes de revisión externa y de confirmar la novedad.

## Tablero

Coloca un cuadrado en cada celda de una cuadrícula de n × n. Sus cuatro vértices son norte, este, sur y oeste, unidos en ese orden y cerrando el cuadrado. Conecta cada vértice con el opuesto del cuadrado contiguo en esa dirección. Al cruzar un borde se vuelve por el opuesto.

Para n = 1 se añaden las dos diagonales del único cuadrado. Hay que marcar dos vértices porque el primero necesita un vecino. Para n = 11 hay 484 vértices de grado tres. Cada marca cubre tres vecinos, así que hacen falta al menos 162 marcas.

## Primera jugada y victoria

Reproducir los diez valores conocidos de [OEIS A394109](https://oeis.org/A394109). Cada vértice lleva una variable binaria que vale 1 si está marcado y 0 en caso contrario. El objetivo es minimizar la suma de todas las variables con una restricción por vértice. Las variables de sus tres vecinos deben sumar al menos 1.

Para ganar hay que exhibir una selección de tamaño L para n = 11, verificar su cobertura y demostrar que con L − 1 marcas o menos es imposible. Toca contrastar el óptimo con dos solvers distintos y conservar la evidencia que permita revisar la exclusión.

Si el valor sigue ausente y la prueba se sostiene, el primer paso editorial será proponer una ampliación de la secuencia. ¿Funciona el argumento para otros tamaños? Ahí podría haber un artículo.

## Entorno

Python 3.15 con las versiones fijadas en [`requirements.txt`](requirements.txt). Ejecuta estos comandos desde esta carpeta.

```bash
python3.15 -m venv .venv            # solo la primera vez
source .venv/bin/activate           # activa el entorno en esta terminal
pip install -r requirements.txt     # solo la primera vez o si cambia el fichero
python experiments/reproducir.py
python experiments/contraste.py
python experiments/once.py          # prueba para 11 × 11, solo biblioteca estándar
python experiments/contraste_once.py
deactivate                          # vuelve al Python del sistema
```

Con el entorno activo, `python` y `pip` son los de `.venv` y el prompt muestra `(.venv)`. Sin activarlo se puede llamar a `.venv/bin/python` directamente. Tras instalar o actualizar un paquete, regenera el fichero con `pip freeze > requirements.txt`.

[Hoja de ruta](roadmap.md) · [Diario](journal.md) · [Fuentes y revisión editorial](literature.md)
