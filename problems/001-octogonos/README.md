# 001 · Calentamiento con octógonos · 14/100

¿Cuál es el mínimo número de vértices que debemos marcar en la red de 11 × 11 para que **cada vértice, incluso uno marcado, tenga un vecino marcado**?

## Tablero

Coloca un cuadrado en cada celda de una cuadrícula de n × n. Sus cuatro vértices son norte, este, sur y oeste, unidos en ese orden y cerrando el cuadrado. Conecta cada vértice con el opuesto del cuadrado contiguo en esa dirección. Al cruzar un borde se vuelve por el opuesto.

Para n = 1 se añaden las dos diagonales del único cuadrado. Hay que marcar dos vértices porque el primero necesita un vecino. Para n = 11 tenemos 484 vértices de grado tres. Cada marca cubre tres vecinos, así que hacen falta al menos 162 marcas.

## Primera jugada y victoria

Reproducir los diez valores conocidos de [OEIS A394109](https://oeis.org/A394109). Para cada vértice usamos una variable binaria que indica si lo marcamos. Minimizamos la suma de las variables exigiendo que la suma sobre los tres vecinos de cada vértice sea al menos uno.

Ganamos al exhibir una selección de tamaño L para n = 11, verificar su cobertura y demostrar que con L − 1 marcas o menos es imposible. Contrastaremos el óptimo con dos solvers distintos y conservaremos la evidencia que permita revisar la exclusión.

Si el valor sigue ausente y podemos defender la prueba, la primera vía de publicación será proponer una ampliación de la secuencia. Para un artículo, investigaremos si el argumento se extiende a otros tamaños.

## Entorno

Python 3.15 con las versiones fijadas en [`requirements.txt`](requirements.txt). Desde esta carpeta:

```bash
python3.15 -m venv .venv            # solo la primera vez
source .venv/bin/activate           # activa el entorno en esta terminal
pip install -r requirements.txt     # solo la primera vez o si cambia el fichero
python experiments/reproducir.py
deactivate                          # vuelve al Python del sistema
```

Con el entorno activo, `python` y `pip` son los de `.venv` y el prompt muestra `(.venv)`. Sin activarlo se puede llamar a `.venv/bin/python` directamente. Tras instalar o actualizar un paquete, regenera el fichero con `pip freeze > requirements.txt`.

[Diario](journal.md) · [Fuentes y revisión editorial](literature.md)
