**Objetivo científico de la partida 002.** Determinar si el hipercubo de dimensión nueve admite 1533 aristas sin completar ningún cuadrado. Queremos publicar una respuesta verificable o un avance que cambie lo que se sabe o se puede comprobar, aunque la pregunta siga abierta.

# Romper todos los cuadrados · Hoja de ruta

**Ruta A en curso · 19 de diciembre de 2026.** [Último resultado](journal.md#19-de-diciembre-de-2026--dos-direcciones-frente-a-siete) · [Enunciado](README.md) · [Antecedentes](literature.md)

## 1. Elegir una ruta

El máximo está entre 1532 y 1534 según las [cotas de partida](literature.md#pregunta-y-cotas). Cada fila tiene su propia hoja de ruta. Son alternativas. Basta con que una aporte conocimiento y alcance el [nivel 2](../../README.md#qué-cuenta-como-victoria).

| Ruta | Qué resolvería | Estado |
|---|---|---|
| [A · Construir 1533](rutas/construir-1533.md) | Sí caben. Junto con B fijaría el máximo en 1533. | En curso |
| [B · Descartar 1534](rutas/descartar-1534.md) | La cota superior baja a 1533. | Pendiente |
| [C · Descartar 1533](rutas/descartar-1533.md) | El máximo es 1532. También resuelve B. | Pendiente |
| [D · Construir 1534](rutas/construir-1534.md) | Se alcanza la cota superior. También resuelve A. | Pendiente |
| [E · Validar 1532 en Lean](rutas/validar-1532.md) | Una prueba formal conecta la lista conocida con el enunciado matemático. | Comprobaciones locales superadas |
| [F · Automatizar los certificados de puentes](rutas/certificar-puentes.md) | Otros pueden verificar el máximo para dos mitades dadas. | Nueve parejas de caras de Bil812 |

A y C son incompatibles, igual que B y D. Si aparece una construcción que contradice una exclusión, auditar las dos antes de seguir. E y F tienen que justificar su aportación propia, incluso si funcionan perfectamente.

## 2. Recolocar una mitad

- [x] 2026-12-18 · [Certificar los 256 desplazamientos del corte 0](journal.md#18-de-diciembre-de-2026--los-256-desplazamientos). Solo la identidad admite 168 puentes. Las otras posiciones admiten como máximo 138.
- [x] 2026-12-18 · [Comprobar los 28 intercambios con sus desplazamientos](journal.md#18-de-diciembre-de-2026--los-28-intercambios). El mejor de los 7168 casos solo alcanza 144 puentes.
- [x] 2026-12-18 · [Probar otras ocho mitades altas](journal.md#18-de-diciembre-de-2026--otras-ocho-mitades). El máximo de las 2048 posiciones fue 141 puentes.
- [x] 2026-12-18 · [Reconstruir el corte y acotar los cambios pequeños](journal.md#18-de-diciembre-de-2026--variar-el-corte). Cambiar de uno a siete vértices deja como máximo 680 aristas en la mitad alta original.
- [x] 2026-12-18 · [Clasificar los cambios de ocho vértices](journal.md#18-de-diciembre-de-2026--ocho-vértices). Solo uno conserva 682 aristas y su máximo es 160 puentes.
- [x] 2026-12-18 · [Acotar los cambios de nueve vértices](journal.md#18-de-diciembre-de-2026--nueve-vértices). El máximo de la mitad alta es 680.
- [x] 2026-12-18 · [Probar los repartos 4 + 6 y 5 + 5](journal.md#18-de-diciembre-de-2026--diez-vértices). Dos cambios de 5 + 5 conservan 682 y admiten 158 y 160 puentes.
- [x] 2026-12-18 · [Probar las 492 extensiones y el reparto 5 + 6](journal.md#18-de-diciembre-de-2026--once-vértices). Tres extensiones conservan 682 y admiten 159 puentes.
- [x] 2026-12-18 · [Probar las 734 extensiones y los repartos de doce](journal.md#18-de-diciembre-de-2026--doce-vértices). Dos extensiones alcanzan 158 puentes y un tercer cambio de 6 + 6 alcanza 160.
- [x] 2026-12-18 · [Probar las 732 extensiones y los repartos de trece](journal.md#18-de-diciembre-de-2026--trece-vértices). Seis cambios de 6 + 7 conservan 682 y admiten como máximo 159 puentes.
- [x] 2026-12-18 · [Probar las 1457 extensiones y los repartos de catorce](journal.md#18-de-diciembre-de-2026--catorce-vértices). Siete extensiones conservan 682 y admiten como máximo 158 puentes.
- [x] 2026-12-18 · [Probar las 1692 extensiones y los repartos de quince](journal.md#18-de-diciembre-de-2026--quince-vértices). Cuatro extensiones de 7 + 8 conservan 682 y admiten 157 puentes.
- [x] 2026-12-18 · [Probar las 964 extensiones y los tres repartos de dieciséis](journal.md#18-de-diciembre-de-2026--dieciséis-vértices). Cuatro cambios conservan 682. Uno da un [segundo grafo de 1532 no isomorfo al de Bil812](proofs/mitades.md#un-segundo-testigo-de-1532).
- [x] 2026-12-18 · [Revisar la cota de 1532 para cuadrados impares](review/2026-12-18-cuadrados-impares.md), ya demostrada por Wang, y [comprobar dos empates con puentes mixtos](review/2026-12-18-contraste-cuadrados-impares.md).
- [x] 2026-12-18 · [Excluir dos mitades con cuadrados impares](proofs/dos-mitades-impares.md) incluso con puentes mixtos, sin recurrir a la cota general de Zhou. El barrido se detuvo al iniciar 21. Su exhaustividad no interviene en la prueba.
- [x] 2026-12-18 · [Excluir hasta cuatro retiradas desde cualquier óptimo impar](proofs/rigidez-1532.md) sin limitar las direcciones ni la paridad de las nuevas aristas.
- [x] 2026-12-19 · [Excluir el giro de tres coordenadas](proofs/giro-tres-coordenadas.md) sin imponer paridad y [comprobar la otra distribución de cortes de los óptimos impares](experiments/testigos_directos.py).
- [x] 2026-12-19 · [Limitar las desviaciones de grado](proofs/grados.md) sin simetría ni paridad. Con 1533 aristas al menos 448 vértices tendrían grado seis.
- [x] 2026-12-19 · [Excluir los cuadrados pares confinados a cuatro direcciones](proofs/direcciones.md) combinando recuentos por dirección y paridades de grados.
- [x] 2026-12-19 · [Excluir una alteración en las salidas de una cara cualquiera](proofs/salidas.md) desde cualquier grafo de cuadrados impares.
- [x] 2026-12-19 · [Excluir los patrones de hasta cinco direcciones](proofs/cinco.md). Las dos identidades de las columnas permiten comprobar las 4759 clases con aritmética entera.
- [x] 2026-12-19 · [Excluir las mejoras que conservan las aristas de dos direcciones](proofs/dos-direcciones.md) en seis ejemplos no isomorfos de 1532 y determinar los empates.
- [x] 2026-12-19 · [Clasificar todos los grafos de 1531 con cuadrados impares](proofs/rigidez-1531.md) por su único óptimo vecino.
- [x] 2026-12-19 · [Probar que hacen falta al menos 32 cuadrados pares](proofs/treinta-y-dos.md) y al menos seis cambios desde cualquier grafo impar.
- [x] 2026-12-19 · [Clasificar las extensiones impares de las caras impares de 682](proofs/extensiones.md) y decidir si dos caras de un óptimo impar de 1532 admiten otros puentes.
- [x] 2026-12-19 · [Clasificar las caras extremas de ocho dimensiones con hasta catorce cuadrados pares](proofs/caras.md) y acotar los grados si una dirección cubre todos los cuadrados pares.
- [x] 2026-12-19 · [Excluir los cortes mínimos con a lo sumo catorce cuadrados pares por cara](proofs/169.md). [Control de las desigualdades locales en Lean](lean/Hipercubo/Puentes.lean).
- [x] 2026-12-19 · [Construir una cara de 682 con veinte cuadrados pares](proofs/veinte.md) y subir a 22 o 17 los mínimos requeridos en una de las caras de 682 o 681, respectivamente.
- [x] 2026-12-19 · [Excluir siete direcciones con una cara impar en cada una](proofs/siete-caras.md). La prueba permite cambios arbitrarios alrededor de [varios cuadrados separados](proofs/siete-caras.md#6-varios-cuadrados-separados).
- [x] 2026-12-19 · [Acotar el desequilibrio en cada clase de paridad](proofs/compensacion.md) y construir un ejemplo de 1528 con 320 cuadrados pares que se compensan.
- [x] 2026-12-19 · [Excluir el grado nueve con 1534 y acotar el entorno de cualquier grado siete](proofs/grados-altos.md). Con 1534 y sin cuadrados vacíos ni de lados opuestos quedan solo dos perfiles de grados.
- [x] 2026-12-19 · [Forzar ocho direcciones activas con 1534 si $Z-O\le1$](proofs/proyecciones.md).
- [x] 2026-12-19 · [Forzar siete direcciones activas con 1533 si $Z\le O$](proofs/siete-direcciones.md).
- [x] 2026-12-19 · [Excluir las involuciones con puntos fijos, las traslaciones cortas y el giro de siete bits](proofs/simetrias-fijas.md).
- [x] 2026-12-19 · [Clasificar las referencias impares de 1530 y contar sus extensiones desde caras de 682 con excepciones separadas](proofs/rigidez-1530.md).
- [x] 2026-12-19 · [Subir a 40 cuadrados pares](proofs/cuarenta.md) y a [ocho cambios desde cualquier grafo impar](proofs/ocho-cambios.md).
- [x] 2026-12-19 · [Excluir tres retiradas desde los niveles impares 1531 y 1530](proofs/tres-retiradas.md).
- [x] 2026-12-19 · [Excluir 1533 y 1534 si los cuadrados pares tienen dos lados contiguos y cruzan una partición de dos direcciones frente a siete](proofs/diagonales.md).
- [x] 2026-12-19 · [Excluir 1534 si tres direcciones tocan todos los cuadrados pares y estos tienen lados contiguos](proofs/seis-horizontales.md).
- [ ] **Siguiente jugada** · [Ruta A](rutas/construir-1533.md). Para 1533, estudiar si dos direcciones pueden tocar todos los cuadrados pares de lados contiguos aunque haya cuadrados pares entre ellas.

Al explorar una idea lateral, anotar en el [diario](journal.md) qué paso de la ruta podría resolver y qué observación permitiría decidir si merece la pena seguir. Antes de ampliar el cálculo, estimar recursos con una muestra y proponer un límite de parada.

## 3. Publicar la aportación

Aplicar estos pasos a cada resultado por separado. Registrar en el diario el nivel acreditado, la fecha y la evidencia.

- [x] 2026-12-19 · Nivel 1 para las [restricciones generales y las familias especiales](paper/README.md). [Reproducción del manuscrito y los certificados](journal.md#19-de-diciembre-de-2026--manuscrito-de-cuadrados-pares). Sigue pendiente la respuesta general.
- [ ] **1 · Comprobada.** Contrastar la conclusión con el enunciado, intentar refutarla y reproducir la evidencia desde una copia limpia. Documentar hipótesis y límites.
- [ ] **2 · Publicada.** Comparar la aportación con los antecedentes más recientes. Explicar qué cambia, acreditar las fuentes y preparar prueba, datos, código y declaración de uso de IA. Elegir registro o revista y comprobar sus normas. Con autorización expresa, enviar y verificar que la versión pública sea reproducible, fechada y citable.
- [ ] **3 · Incorporada.** Documentar uso por otros investigadores, integración en una referencia o aceptación tras revisión por pares. Si hay dictámenes, responder y repetir las verificaciones afectadas.

**Posibles destinos consultados el 18 de diciembre de 2026.** [The Electronic Journal of Combinatorics](https://www.combinatorics.org/ojs/index.php/eljc/about) exige una contribución original y sustancial, con comprobación humana de los argumentos obtenidos con IA. [Annals of Formalized Mathematics](https://afm.episciences.org/page/aims-and-scope) exige novedad matemática o una idea nueva sobre el uso de asistentes de prueba. Sus [instrucciones](https://afm.episciences.org/page/instructions-for-authors) exigen autoría humana del manuscrito y declaración del uso de IA en el texto y el código.
