**Objetivo científico de la partida 002.** Determinar si el hipercubo de dimensión nueve admite 1533 aristas sin completar ningún cuadrado. Queremos publicar una respuesta verificable o un avance que cambie lo que se sabe o se puede comprobar, aunque la pregunta siga abierta.

# Romper todos los cuadrados · Hoja de ruta

**En pausa desde el 18 de diciembre de 2026.** [Punto de retorno](journal.md#18-de-diciembre-de-2026--pausa-de-la-partida) · [Enunciado](README.md) · [Antecedentes](literature.md)

## 1. Elegir una ruta

El máximo está entre 1532 y 1534 según las [cotas de partida](literature.md#pregunta-y-cotas). Cada fila tiene su propia hoja de ruta. Son alternativas. Basta con que una aporte conocimiento y alcance el [nivel 2](../../README.md#qué-cuenta-como-victoria).

| Ruta | Qué resolvería | Estado |
|---|---|---|
| [A · Construir 1533](rutas/construir-1533.md) | Sí caben. Junto con B fijaría el máximo en 1533. | Elegida para retomar |
| [B · Descartar 1534](rutas/descartar-1534.md) | La cota superior baja a 1533. | Pendiente |
| [C · Descartar 1533](rutas/descartar-1533.md) | El máximo es 1532. También resuelve B. | Pendiente |
| [D · Construir 1534](rutas/construir-1534.md) | Se alcanza la cota superior. También resuelve A. | Pendiente |
| [E · Validar 1532 en Lean](rutas/validar-1532.md) | Una prueba formal conecta la lista conocida con el enunciado matemático. | Comprobaciones locales superadas |
| [F · Automatizar los certificados de puentes](rutas/certificar-puentes.md) | Otros pueden verificar el máximo para dos mitades dadas. | Nueve cortes comprobados |

A y C son incompatibles, igual que B y D. Si aparece una construcción que contradice una exclusión, auditar las dos antes de seguir. E y F tienen que justificar su aportación propia, incluso si funcionan perfectamente.

## 2. Recolocar una mitad

- [ ] **Siguiente jugada** · [Ruta A](rutas/construir-1533.md). Probar los 256 desplazamientos por XOR de la mitad alta del corte 0 de Bil812. ¿En alguna posición caben 169 puentes en vez de 168?

Al explorar una idea lateral, anotar en el [diario](journal.md) qué paso de la ruta podría resolver y qué observación permitiría decidir si merece la pena seguir. Antes de ampliar el cálculo, estimar recursos con una muestra y proponer un límite de parada.

## 3. Publicar la aportación

Aplicar estos pasos a cada resultado por separado. Registrar en el diario el nivel acreditado, la fecha y la evidencia.

- [ ] **1 · Comprobada.** Contrastar la conclusión con el enunciado, intentar refutarla y reproducir la evidencia desde una copia limpia. Documentar hipótesis y límites.
- [ ] **2 · Publicada.** Comparar la aportación con los antecedentes más recientes. Explicar qué cambia, acreditar las fuentes y preparar prueba, datos, código y declaración de uso de IA. Elegir registro o revista y comprobar sus normas. Con autorización expresa, enviar y verificar que la versión pública sea reproducible, fechada y citable.
- [ ] **3 · Incorporada.** Documentar uso por otros investigadores, integración en una referencia o aceptación tras revisión por pares. Si hay dictámenes, responder y repetir las verificaciones afectadas.

**Posibles destinos consultados el 18 de diciembre de 2026.** [The Electronic Journal of Combinatorics](https://www.combinatorics.org/ojs/index.php/eljc/about) exige una contribución original y sustancial, con comprobación humana de los argumentos obtenidos con IA. [Annals of Formalized Mathematics](https://afm.episciences.org/page/aims-and-scope) exige novedad matemática o una idea nueva sobre el uso de asistentes de prueba. Sus [instrucciones](https://afm.episciences.org/page/instructions-for-authors) exigen autoría humana del manuscrito y declaración del uso de IA en el texto y el código.
