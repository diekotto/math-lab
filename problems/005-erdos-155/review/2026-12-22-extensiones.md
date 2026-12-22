# Estado de las extensiones en la pausa

22 de diciembre de 2026 · [H43](../hypotheses.md#h43--extender-las-cuatro-puntas) · [Derivación y podas](../proofs/extensiones.md)

**Registro provisional.** Los dos recorridos acabaron el diámetro exacto 163 sin restricciones sobre las puntas. El de máscaras acabó también 164 con los topes de seis fallos. Ninguno encontró una pareja en esas ejecuciones. El otro recorrido de 164 se detuvo por petición de pausa. No se cuenta ninguna parte de esa ejecución. El tanteo anterior de 163 con límite interno de 620 segundos tampoco cuenta. Falta revisar el código en contexto nuevo y documentar los controles inferiores definitivos antes de elevar las cotas.

## Filas terminadas

Python 3.15.3, Apple Clang 21.0.0, arm64, C++20. SHA-256 abreviado de las fuentes de [inserción directa](../experiments/extensiones.cpp) 8223640020b2, [máscaras](../experiments/contraste_extensiones.cpp) aad09fcacf66, [controlador](../experiments/extensiones.py) 6d62b728952a y [pesos](../experiments/triangulos.txt) 7c3355a86a7d. El verificador imprimió en cada caso la fila de certificado 12, 76, 12206, 161, 162, 162. Los dos recorridos superaron los controles positivos de las dos parejas del controlador.

Las columnas tras el programa son número de marcas, diámetro exacto, tope (cero si se omite), parte desde cero, número de partes, nodos iniciales antes de repartir, cuentas por nivel desde la primera división, soluciones y segundos de pared. Las cuatro partes del primer árbol de 163 cubren $395+395+395+394=1579$ nodos iniciales. Los 2511 del segundo corresponden a otra partición.

~~~text
extensiones 12 163 0 0 4 1579 395 6497 62132 365441 1485241 9869082 24946632 50753057 68001876 82006208 13329862 212553 401 0 0 0 0 0 465.44 s
extensiones 12 163 0 1 4 1579 395 6207 51971 255387 940663 6394824 16895249 35286569 48681507 59321817 10168195 174163 385 1 0 0 0 0 315.5 s
extensiones 12 163 0 2 4 1579 395 5893 49046 265738 1117634 7419086 20205393 43328368 60484707 73490126 13080664 237957 515 0 0 0 0 0 419.09 s
extensiones 12 163 0 3 4 1579 394 6040 53072 286712 1063478 7120768 17147200 33971346 44794662 53948022 8554271 131426 233 1 0 0 0 0 312.01 s
contraste_extensiones 12 163 0 0 1 2511 2511 25007 214074 1173406 4669036 32044372 81159610 164019664 218994485 261097822 41830910 295879 34 0 0 0 0 0 385.98 s
contraste_extensiones 12 164 164 0 1 802 802 9508 92771 858871 3976316 24193237 54560098 99903072 82733472 75600329 9614152 68409 4 0 0 0 0 0 182.52 s
~~~

## Para retomar

Desde la carpeta 005. Cada orden es una ejecución independiente. El controlador impone un máximo de 1650 segundos por ejecución. Se puede separar la segunda búsqueda de 164 pendiente en cuatro partes para que la próxima parada pierda menos trabajo. La primera columna identifica el programa.

~~~bash
python3 -B experiments/extensiones.py extensiones
python3 -B experiments/extensiones.py contraste_extensiones
python3 -B experiments/extensiones.py extensiones 12 162 0
python3 -B experiments/extensiones.py contraste_extensiones 12 162 0
python3 -B experiments/extensiones.py extensiones 16 311 0
python3 -B experiments/extensiones.py contraste_extensiones 16 311 0
python3 -B experiments/extensiones.py extensiones 12 164 164 0 4
python3 -B experiments/extensiones.py extensiones 12 164 164 1 4
python3 -B experiments/extensiones.py extensiones 12 164 164 2 4
python3 -B experiments/extensiones.py extensiones 12 164 164 3 4
~~~

Para reproducir una fila ya terminada se pasan al controlador el programa y sus cinco primeros enteros. Las salidas pueden variar en tiempo. Comprobar la aritmética de los costes, las colisiones y los topes contra el enunciado antes de formular una mejora. Hasta entonces se conserva el resultado de [H42](../proofs/triangulos.md#de-seis-a-diez-fallos).
