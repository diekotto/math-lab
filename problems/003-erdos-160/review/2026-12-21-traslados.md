# Comprobación de los límites 32, 30 y 28

21 de diciembre de 2026 · [Argumento](../proofs/traslados.md) · [Criterio para cuatro colores](2026-12-21-escalones.md).

Se conservan los datos comprobados al pausar H134, H135, H138 y H139. Desde `experiments/` con Python 3.13, C++20 y GNU timeout, la reproducción local fue de 1,36 s y 21,86 s, respectivamente.

~~~bash
set -euo pipefail
gtimeout -k 2 45 python3 traslados28.py
gtimeout -k 2 105 python3 cinco79.py
~~~

## Testigos

- [cinco79.txt](../experiments/cinco79.txt) contiene 81 líneas con paleta global, longitud local, paso, inicio desde cero y lista completa. En esta tabla se permite invertir también el patrón. Basta la mitad izquierda de los comienzos, con el central si lo hay.
- [traslados28.txt.gz](../experiments/traslados28.txt.gz) contiene los 5533 traslados máximos que usan cinco etiquetas. Cada línea da paso e inicio en el patrón, paso e inicio en 79, longitud del traslado y lista completa. Ambos inicios parten de cero. En esta verificación importa el orden exacto de las cifras y se incluyen ambos lados. [traslados28.py](../experiments/traslados28.py) controla las progresiones de cuatro en la palabra y en cada testigo, descarta las ternas monocromas de la palabra y compara la cobertura con los pares de progresiones de los dos intervalos. Para los casos que usan hasta cuatro colores aplica el resultado anterior, cuya comprobación formal está [documentada aparte](2026-12-21-escalones.md#cobertura-en-lean).
- Las listas se obtuvieron con [desigualdades.cpp](../experiments/desigualdades.cpp) en modo `-DTEST -DEQUILIBRAR -DCENTRAR`, con `-DNUEVE` para nueve. La entrada es una plantilla con puntos en cada sitio libre y la salida un testigo o un guion. No se usa un guion del generador como demostración de imposibilidad.

## Cobertura de los casos negativos

[cinco79.py](../experiments/cinco79.py) genera las palabras internas por dos vías. A usa [desigualdades](../experiments/desigualdades.cpp) con cinco colores y B [opuestos](../experiments/opuestos.cpp) marcando todo el intervalo corto con dominio de cinco. Se comparan todas las palabras orientadas después de normalizar los nombres.

| Longitud | Palabras internas | Sin ternas monocromas, salvo inversión, que hay que vetar |
|---:|---:|---:|
| 29 | 70 529 | 920 |
| 30 | 27 622 | 220 |
| 31 | 6694 | Se descarta una ubicación completa |
| 32 | 1306 | Se descarta una ubicación completa |
| 33 | 360 | Ninguna ubicación consecutiva compatible |
| 36 | 0 | |

Para 29 y 30 se verifica que cada palabra representativa aparece en [vetos28.txt.gz](../experiments/vetos28.txt.gz) en una progresión de paso uno o dos. Una palabra invertida fallaría en la colocación reflejada y una renombrada en la misma ubicación. Para 31 y 32 se prueban todas las palabras en los inicios sin testigo, después de [eliminar por márgenes](../experiments/escalas18.py) las ternas monocromas prolongables. Para 33 se comprueba que ese filtro ya vacía la lista de paso uno. Este filtro y la reducción por simetrías se comparten entre los dos motores.

| Tipo de veto | Plantillas |
|:---|---:|
| Una por palabra de 29 o 30 | 1140 |
| Paso uno en 31 | 261 |
| Paso uno en 32 | 171 |
| Paso dos en 32 | 1309 |
| Total | 2881 |

Se reprodujo la exclusión de las 2881 plantillas con [desigualdades](../experiments/desigualdades.cpp) y con [independiente](../experiments/independiente.cpp), 7 909 742 y 8 367 245 nodos respectivamente. El segundo construye las filas por extremos y propaga por incidencia. Ninguno encontró una lista. Las posiciones positivas se comprueban directamente. Se ensayaron también las otras palabras en inicios ya cubiertos, sin usarlas en la prueba de los máximos.

## Qué queda pendiente

Resultado asistido por ordenador con archivos reproducibles. Falta una comparación bibliográfica específica de los tres enunciados y la revisión humana. La [nota sobre clases modulares](../literature.md#una-sola-progresión-de-26) motiva comparar las paletas locales con la global. No se ha establecido prioridad. El verificador de traslados y las nuevas exclusiones son externos a Lean. Si se retomara la formalización, la parte que necesita datos nuevos son los 5533 traslados de cinco colores. Para los demás se puede aplicar `Prescripciones.ocho` tras una permutación. Una formalización positiva por sí sola seguiría dejando los vetos fuera de Lean.
