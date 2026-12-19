**Objetivo científico de la partida 002.** Determinar si el hipercubo de dimensión nueve admite 1533 aristas sin completar ningún cuadrado. Queremos publicar una respuesta verificable o un avance que cambie lo que se sabe o se puede comprobar, aunque la pregunta siga abierta.

# Romper todos los cuadrados · Hoja de ruta

**[En pausa · 19 de diciembre de 2026](journal.md#19-de-diciembre-de-2026--pausa-de-la-partida-002)** · [Cambio de ruta](journal.md#19-de-diciembre-de-2026--de-construir-a-descartar) · [Punto de reanudación de A](journal.md#19-de-diciembre-de-2026--pausa-de-la-ruta-a) · [Enunciado](README.md) · [Antecedentes](literature.md)

## 1. Elegir una ruta

El máximo está entre 1532 y 1534 según las [cotas de partida](literature.md#pregunta-y-cotas). Cada fila tiene su propia hoja de ruta. Son alternativas. Basta con que una aporte conocimiento y alcance el [nivel 2](../../README.md#qué-cuenta-como-victoria).

| Ruta | Qué resolvería | Estado |
|---|---|---|
| [A · Construir 1533](rutas/construir-1533.md) | Sí caben. Junto con B fijaría el máximo en 1533. | En pausa |
| [B · Descartar 1534](rutas/descartar-1534.md) | La cota superior baja a 1533. | Resultados parciales |
| [C · Descartar 1533](rutas/descartar-1533.md) | El máximo es 1532. También resuelve B. | En pausa con resultados parciales |
| [D · Construir 1534](rutas/construir-1534.md) | Se alcanza la cota superior. También resuelve A. | Pendiente |
| [E · Validar 1532 en Lean](rutas/validar-1532.md) | Una prueba formal conecta la lista conocida con el enunciado matemático. | [Prueba local verificada](review/2026-12-19-solucion.md). Pendiente comparar antecedentes |
| [F · Automatizar los certificados de puentes](rutas/certificar-puentes.md) | Otros pueden verificar el máximo para dos mitades dadas. | Nueve parejas de caras de Bil812 |

A y C son incompatibles, igual que B y D. Si aparece una construcción que contradice una exclusión, auditar las dos antes de seguir. E y F tienen que justificar su aportación propia, incluso si funcionan perfectamente.

## Al retomar · Descartar 1533

**[Ruta C · Descartar 1533](rutas/descartar-1533.md#plan)** · Cada hito lleva su comprobación en la hoja de la ruta.

- [ ] **Siguiente jugada** · Leer `verify.py` y `analytic/compact/replay.sh` de la [revisión ya identificada](journal.md#19-de-diciembre-de-2026--de-construir-a-descartar) antes de medir el coste de una refutación.
- [ ] [Reproducir los certificados de 682](rutas/descartar-1533.md#plan) con un verificador propio y anotar si clasifican las caras de 682.
- [ ] Escribir el reparto de ocho dimensiones con sus dependencias y recalcular la cota.
- [ ] Plantear el mismo reparto en nueve dimensiones y buscar pesos enteros que excluyan 1533.
- [ ] Cerrar los dos casos del corte, 682 + 682 y 682 + 681.
- [ ] Auditar la exclusión de forma independiente y revisar la novedad.

<a id="2-recolocar-una-mitad"></a>

## 2. Construir 1533 aristas

**[Ruta A · Construir 1533](rutas/construir-1533.md)**

- [x] 2026-12-18 · [Verificar los cortes y los cambios de ocho a veinte vértices ensayados](rutas/construir-1533.md#intentos-y-resultados). Los ejemplos que empatan en 1532 no ganan puentes. [Dos caras impares](proofs/dos-mitades-impares.md) cierran esa familia para todo tamaño de cambio, independientemente de la cobertura del barrido.
- [x] 2026-12-19 · [Comprobar seis testigos de 1532](proofs/dos-direcciones.md) y [construir una cara de 682 con veinte cuadrados pares](proofs/veinte.md).
- [x] 2026-12-19 · [Probar 616 parejas con una cara de 681 que ya no admite otra arista](journal.md#19-de-diciembre-de-2026--parejas-con-una-cara-de-681). Máximo de 167 puentes, faltan tres.
- [x] 2026-12-19 · [Construir y comprobar 1532 con 320 cuadrados pares](proofs/testigo-320.md). En el corte 2 se alcanzan 682 + 682 + 168.
- [x] 2026-12-19 · [Conseguir 169 puentes a costa de dos aristas interiores](journal.md#19-de-diciembre-de-2026--169-puentes-y-dos-conflictos). Total de 1531, con desequilibrio 24 en cada paridad para las dos parejas de 681.
- [x] 2026-12-19 · [Formalizar la ruta A en Lean](review/2026-12-19-solucion.md) y demostrar que el verificador reconoce las soluciones en orden creciente. Control positivo con tres grafos de 1532 y negativo para el umbral de 1533.
- [x] 2026-12-19 · [Cruzar 525 caras de 682](journal.md#19-de-diciembre-de-2026--cruce-de-525-caras-de-682). El máximo es 168 puentes. Ninguna pareja de la muestra gana la partida.
- [x] 2026-12-19 · [Probar en Lean la equivalencia de la ruta A con un certificado de tamaño exacto](review/2026-12-19-solucion.md#de-cualquier-solución-al-certificado-exacto), sin hipótesis de orden sobre la solución original.
- [x] 2026-12-19 · [Reunir 1052 caras de 682 en órbitas distintas](journal.md#19-de-diciembre-de-2026--construir-caras-desde-siete-dimensiones) y reconstruir 57 extensiones de 1532 a partir de las 82 caras añadidas en la primera etapa.
- [x] 2026-12-19 · [Variar los puentes de la cara de 206 y reconstruir 1532](journal.md#19-de-diciembre-de-2026--la-cara-de-206-y-el-falso-1533). El valor 1533 de la relajación viola la condición de estrella en 17 caras de dimensión tres.
- [x] 2026-12-19 · [Verificar 1080 grafos de 1531 con los nueve mínimos](journal.md#estrellas-compatibles) y [780 intercambios en la partición por niveles](journal.md#construcciones-con-605-en-el-exterior). El mejor grafo comprobado sigue teniendo 1532.
- [x] 2026-12-19 · [Elegir conjuntamente el exterior y los enlaces](journal.md#19-de-diciembre-de-2026--elegir-a-la-vez-el-exterior-y-los-enlaces). Máximo de 924 en las 240 zonas locales. La prueba usa enteros y dos simetrías verificadas.
- [x] 2026-12-19 · [Combinar 13 ternas de exteriores distantes](journal.md#combinar-exteriores-distantes) y [localizar las 400 decisiones](journal.md#cuatrocientas-decisiones) que mantienen el máximo en 1532 para las 240 posiciones del ciclo.
- [x] 2026-12-19 · [Reconstruir el nivel 4 junto con los enlaces](journal.md#cambiar-los-enlaces-y-el-nivel-4). El máximo se mantiene en 1532 con las capas del nivel 3 fijas.
- [ ] En pausa · [Elegir conjuntamente las capas de los niveles 3 y 4](rutas/construir-1533.md#plan-de-construcción). Comprobar la compatibilidad de los caminos entre capas durante la construcción. En la posición 3 se necesitan 903 aristas de las 1360 que tocan esos niveles.
- [ ] [Comprobar y preparar la entrega de las 1533 aristas](rutas/construir-1533.md#cuándo-hemos-terminado).

Los resultados sobre [descartar 1534](rutas/descartar-1534.md) y [descartar 1533](rutas/descartar-1533.md#resultados-parciales) tienen sus propias hojas de ruta. La [extensión de las dos direcciones](rutas/side-quest-dos-direcciones.md) queda en pausa.

Al explorar una idea lateral, anotar en el [diario](journal.md) qué paso de la ruta podría resolver y qué observación permitiría decidir si merece la pena seguir. Antes de ampliar el cálculo, estimar recursos con una muestra y proponer un límite de parada.

## 3. Publicar la aportación

Aplicar estos pasos a cada resultado por separado. Registrar en el diario el nivel acreditado, la fecha y la evidencia.

- [x] 2026-12-19 · Nivel 1 para las [restricciones generales y las familias especiales](paper/README.md). [Reproducción del manuscrito y los certificados](journal.md#19-de-diciembre-de-2026--manuscrito-de-cuadrados-pares). Sigue pendiente la respuesta general.
- [ ] **1 · Comprobada.** Contrastar la conclusión con el enunciado, intentar refutarla y reproducir la evidencia desde una copia limpia. Documentar hipótesis y límites.
- [ ] **2 · Publicada.** Comparar la aportación con los antecedentes más recientes. Explicar qué cambia, acreditar las fuentes y preparar prueba, datos, código y declaración de uso de IA. Elegir registro o revista y comprobar sus normas. Con autorización expresa, enviar y verificar que la versión pública sea reproducible, fechada y citable.
- [ ] **3 · Incorporada.** Documentar uso por otros investigadores, integración en una referencia o aceptación tras revisión por pares. Si hay dictámenes, responder y repetir las verificaciones afectadas.

**Posibles destinos consultados el 18 de diciembre de 2026.** [The Electronic Journal of Combinatorics](https://www.combinatorics.org/ojs/index.php/eljc/about) exige una contribución original y sustancial, con comprobación humana de los argumentos obtenidos con IA. [Annals of Formalized Mathematics](https://afm.episciences.org/page/aims-and-scope) exige novedad matemática o una idea nueva sobre el uso de asistentes de prueba. Sus [instrucciones](https://afm.episciences.org/page/instructions-for-authors) exigen autoría humana del manuscrito y declaración del uso de IA en el texto y el código.
