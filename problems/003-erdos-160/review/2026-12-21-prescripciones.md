# Revisión de las prescripciones sobre una progresión

21 de diciembre de 2026 · H119, H121, H123 y H124 · [Enunciado y argumento](../proofs/prescripciones.md) · [Comandos](../experiments/README.md#prescribir-una-progresión-cualquiera).

## Verificación externa

**¿Podría faltar una orientación?** Los dos programas generan todas las palabras internas por primera aparición y comprueban el crecimiento por ambos extremos. Se elige el menor margen a la izquierda. Si son iguales se compara la palabra con la inversa después de renombrarlas. El orden de los nombres nuevos importa. Se normaliza de nuevo el sentido reflejado antes de hacer la comparación. Las listas completas no se agrupan entre sí.

**¿Hay colocaciones perdidas antes de 79?** [Python](../experiments/prescripciones.py) calcula los márgenes máximos de cada palabra. [C++](../experiments/contrastar-prescripciones.cpp) itera explícitamente todos los pares de márgenes que caben. Para cada patrón de longitud $m$ construye por extremos las progresiones de índices en $[-m,2m-1]$. Ese rango cubre toda fila con al menos tres marcas, pues su paso medido en índices es a lo sumo $(m-1)/2$. Una terna igual con una posición exterior marca como inadmisibles todos los márgenes que la contienen. El programa comprueba si se puede añadir un sitio al intervalo. Solo en 79 comprueba las ocho maneras de ampliar la progresión con una marca. Para $m=1$ ambos métodos usan la reducción a $d=1$.

| Intervalo | Con validez interna | Con ambas pruebas | Últimos antes de inversión | Representantes |
|---|---:|---:|---:|---:|
| 1 a 78 | 191 289 813 | 77 407 824 | 91 749 | 46 313 |
| 79 | 8 082 901 | 3 183 795 | 552 670 | 276 619 |
| Total | 199 372 714 | 80 591 619 | 644 419 | 322 932 |

**¿Se comprueban realmente las listas?** En cada línea se verifican longitud, paleta, marcas literales y todas las progresiones del intervalo. Se cuenta una sola vez cada plantilla salvo reflexión y cambio de nombres, incluidas las simétricas. Los verificadores deben alcanzar simultáneamente el final de los datos y el de las plantillas. Ambos rechazaron un nombre prescrito cambiado, cuatro cifras libres iguales en una fila, una lista corta y el color 8. C++ rechazó además el archivo sin el último testigo y el que contenía uno de más.

## Cómo se encontraron

En el primer recorrido de 79 se probaron los órdenes por grado y por índice con límites crecientes. Quedaron 2146 casos difíciles después de cinco variantes. Sobre los primeros 286 se midieron aciertos en 18 000 nodos como máximo, en cada versión. La selección de la muestra favorece a los órdenes que no se habían usado para seleccionarla.

| Elección de sitio | Colores por nombre | Menos usados primero |
|---|---:|---:|
| Menor dominio y desempate por grado y desigualdades | 0 | 161 |
| $24t-12\max(0,t-4)+\lvert2i+1-n\rvert-6u$ | 265 | 278 |

En la fórmula, $i$ empieza en cero, $t$ cuenta colores disponibles y $u$ mide la pila de desigualdades. Se cambia el orden sin prohibir ninguna cifra por su frecuencia. Con el segundo orden y preferencia por los menos usados se obtuvieron 2144 de los 2146 en 175 000 nodos por caso. Los dos últimos requirieron 197 224 y 343 167 nodos. Una vez disponibles todos los testigos se detuvo el primer recorrido. No se usó ningún corte para deducir una imposibilidad.

Para la reproducción se eligió el criterio más simple $16t+|2i+1-n|-2u$ con prioridad al nombre menos usado. En los primeros 286 dio 272 aciertos al mismo coste y en el ensayo de 175 000 nodos recuperó los 2146. [El control de propagación](../experiments/probar-desigualdades.py) pasó con el orden original, con `-DCENTRAR` y con `-DCENTRAR -DEQUILIBRAR`, 407 509 entradas por versión con AddressSanitizer y UndefinedBehaviorSanitizer.

**Dos certificados.** Para el primero se unieron los casos completados por los distintos métodos. La comprobación de Python tardó 31,13 s, la de C++ 2,48 s. Para el segundo se regeneraron desde cero con el criterio de 16, sin usar la primera tabla. En el Mac con Python 3.13.18 y Apple Clang 21 la generación tardó 241,94 s con un proceso. La verificación directa en Python duró 31,02 s y la de C++ 2,37 s, con el mismo recuento en todas las longitudes. SHA-256 del segundo archivo descomprimido, con salto de línea final, `5fc11aafaefee05393e9cfb9b850c838fcfd568fa21a825af4e242d987695a59`. El resumen permite identificar esta versión y la aceptación depende de los controles de contenido.

## Prueba formal

[Planos](../lean/Erdos160/Planos.lean) demuestra cómo comprobar muchas listas mediante tres enteros, con 80 bits por lista y un entero por bit del color. La máscara de cada paso ignora los comienzos que cruzarían al siguiente bloque. Los teoremas `colorea` y `conserva` comprueban el paso de esas operaciones a la definición original y a la igualdad de las cifras prescritas. Lean 4.37.1 los aceptó, con `propext`, `Classical.choice` y `Quot.sound`. Una prueba preliminar con 23 238 listas pasó los dos verificadores del núcleo. La [prueba posterior de cobertura](2026-12-21-escalones.md#cobertura-en-lean) une los datos de las cinco paletas a la reducción y descarga la premisa de cálculo para el teorema general y el máximo de 20.
