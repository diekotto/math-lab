# Coste de repartir la búsqueda de 79

21 de diciembre de 2026 · [Estimación de un solo proceso](2026-12-21-coste.md) · [Medición](../experiments/paralelismo.py) · [Presupuesto EC2 para un día](2026-12-21-ec2.md)

Los 136 a 159 días correspondían a agotar el árbol de 79 con siete colores en un solo núcleo, con inversión y parámetros 19, 2, 1. Comprobar una lista propuesta cuesta solo 1001 filas. La prueba del parcial entregado también es independiente de esta búsqueda.

## Ensayo local

Apple M4, cuatro núcleos de rendimiento, seis de eficiencia y 16 GiB. Python 3.13.18, Apple Clang 21 y C++20 con optimización `-O3`. Desde la carpeta del problema ejecutar `python3 experiments/paralelismo.py 4 8 10`. En el portátil de 14 núcleos se pueden añadir 12 y 14. Esos dos valores no se han medido aquí.

Para cada número de procesos se usan las mismas 80 semillas desde 113314 hasta 113393, 1100 intentos por semilla y umbral 35 000 000 000. El guion compara por semilla las estimaciones y los nodos realmente visitados. Mide de principio a fin cada configuración, incluidos el arranque y el reparto de los procesos ya compilados. Repite las muestras solo para medir velocidad.

| Procesos | Segundos, dos pasadas | Millones de nodos/s | Aceleración |
|---:|:---|:---|:---|
| 1 | 17,627 y 17,330 | 2,69 y 2,73 | 1 |
| 4 | 5,280 y 5,076 | 8,98 y 9,34 | 3,34 y 3,41 |
| 8 | 3,040 y 3,035 | 15,59 y 15,62 | 5,80 y 5,71 |
| 10 | 2,696 y 2,585 | 17,58 y 18,34 | 6,54 y 6,71 |

Cada configuración visitó 47 395 048 nodos. En la primera pasada el informe de memoria de `time` falló después de emitir las cuatro medidas. La segunda completó también ese informe. Con 29,2 billones de nodos y el ritmo de diez procesos se proyectan 18,4 a 19,2 días continuos en el M4. Las dos pasadas solo miden variación a corto plazo. Faltan el rendimiento sostenido, el desequilibrio entre ramas, el registro de cobertura y la verificación de una posible exclusión.

## Qué faltaría para la búsqueda exacta

Las semillas distintas pueden solapar ramas y dejar huecos. Para agotar el árbol habría que generar una frontera de ramas disjuntas con el mismo orden de variables y las mismas simetrías del recorrido original. Asignar las ramas desde una cola común y subdividir las costosas. Conservar su ruta de decisiones y comprobar que cada nodo dividido tiene todos sus hijos cubiertos. Contrastar primero el reparto en 53 con seis colores y recuperar las 99 clases conocidas.

Una solución completa se comprueba directamente y permite detenerse. Una respuesta negativa necesita auditar las podas, el agotamiento de todas las ramas y la cobertura independiente. No hay un barrido de varios días autorizado ni en ejecución. Se mantiene la pausa de la partida.
