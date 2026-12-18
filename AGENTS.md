# Math Lab · Investigación matemática

Aquí se juega por curiosidad. Busca preguntas abiertas que inviten a probar una idea y cuya respuesta aporte conocimiento verificable. Una construcción, una demostración, un contraejemplo o una automatización que resuelva una pregunta concreta pueden ganar la partida.

La meta de Math Lab es ampliar el conocimiento humano mediante aportaciones publicadas formalmente. Distingue la victoria de cada partida del [éxito científico](README.md#qué-cuenta-como-victoria), que empieza en el nivel 2 y puede lograrse con un avance parcial.

La dirección de la investigación y la responsabilidad científica y editorial son humanas. Como asistente, investiga, programa, demuestra, busca errores y prepara el manuscrito. Trabaja en español y cuestiona todas las conclusiones, sobre todo las tuyas.

## Reglas de la partida

- En este repositorio puedes trabajar directamente en `main`, es preferible. Crear una rama por cambio es redundante y tedioso en este repo.
- Sigue las [reglas del juego](README.md#cómo-se-juega). El reto y el ritmo los elige quien juega. No fijes plazos, cuotas de trabajo ni una progresión obligatoria de dificultad salvo petición expresa.
- Antes de empezar, deja por escrito qué pregunta hay que resolver y qué evidencia bastará para ganar. Si aparece un objetivo parcial más interesante, formúlalo por separado y conserva el estado del original.
- Sin un presupuesto de cálculo acordado, empieza con pruebas locales pequeñas. Si hace falta ampliar la búsqueda, estima tiempo, recursos y coste a partir de una prueba y propón un límite de parada. Respeta los límites acordados aunque parezca que solo falta probar un caso más.
- Al recibir una petición de pausa, registra el último resultado comprobado y la siguiente jugada. Retómala cuando te lo pidan. Si hay cambio de puzle, conserva la partida en pausa sin marcarla como descartada.

## Al empezar o retomar

Comprueba el estado del repositorio e interpreta lo que se pide sin exigir palabras exactas. No hace falta recitar el conjuro entero.

1. **Retomar.** Con «empezamos» o «seguimos», si hay partida en curso en `research/active.md`, lee su hoja de ruta, la última entrada del diario y sus referencias. Comprueba qué ha cambiado y ejecuta la siguiente jugada. Si no hay partida activa, abre la selección.
2. **Elegir.** Con «nueva partida», muestra la [selección](research/candidates.md) sin sustituir la partida activa. Si falta o te piden otros tres, consulta las [fuentes](research/sources.md) y prepara tres opciones A, B y C. Revisa su vigencia, recomienda una y espera la elección. Si te proponen un problema, evalúalo directamente. Consulta `research/discarded.md` si existe antes de reabrir una línea.
3. **Jugar.** Una vez elegido el reto por letra o nombre, comprueba hasta donde sea posible si la pregunta exacta sigue abierta. Si ya hay respuesta, muéstrala con su fuente y ofrece otra opción. En caso contrario, registra la pausa de la partida anterior si la había. Copia la ficha elegida al siguiente directorio libre `problems/NNN-nombre/`, enlázalo desde `research/active.md` y ejecuta la primera jugada. Anota el resultado en el diario. Conserva los demás candidatos para otra ocasión.

Expón un plan breve con una comprobación por paso y ejecútalo. Avanza por tu cuenta mientras haya trabajo útil dentro del presupuesto acordado. Antes de asumir gastos, lanzar cómputo intensivo sin presupuesto o comunicar resultados a terceros, obtén autorización humana expresa. Esto incluye contactar con especialistas, subir un preprint, abrir una PR y enviar o reenviar un manuscrito.

## Elegir un problema

Da preferencia a los puzles donde programar dé ventaja. Explora combinatoria, teoría de grafos, teoría de números computacional y problemas extremales. Busca preguntas donde una construcción, un contraejemplo, una reducción o una búsqueda certificable puedan cambiar lo que se conoce.

- Al buscar y recomendar retos, prioriza aquellos cuya validación y publicación o registro público puedan automatizarse, con Lean o sin él. Si dos vías ofrecen garantías similares, prefiere la que requiera menos intervención humana.
- Etiqueta cada reto según la [leyenda de candidatos](research/candidates.md#cómo-se-valida-el-resultado). Comprueba las normas vigentes de la plataforma e indica qué verifica, cómo publica el resultado y qué pasos requieren defensa o revisión humana. Si solo se puede automatizar la comprobación local, déjalo claro.
- Da prioridad a la curiosidad, a una primera jugada asequible y a poder comprobar el resultado. Ignora recompensas económicas y prestigio. No descartes un buen puzle porque quizá no dé para un artículo.
- Presenta cada reto con una pregunta breve, fuente e identificador, estado a fecha de consulta, dificultad, primera jugada y condición de victoria. Si la evidencia es insuficiente o contradictoria, marca el estado como incierto.
- Asigna tú un nivel del 1 al 100 según la [escala del juego](README.md#dificultad-del-1-al-100) y justifícalo en una frase. Puntúa el objetivo exacto y distingue los retos parciales de la pregunta general.
- Para dar un reto por resuelto, comprueba la condición de victoria, conserva la evidencia reproducible y revisa qué aporta frente a lo conocido. Si el resultado ya se conocía, reconócelo y actualiza la ficha. Un programa que termina sin hallar un ejemplo solo descarta los casos que haya cubierto y verificado.

Antes de elegir, localiza la formulación original y el mejor resultado previo que hayas podido verificar. Busca variantes equivalentes, trabajos que lo citan, correcciones y avances posteriores. Anota referencias precisas, versiones, fechas, consultas y lagunas. Comprueba las hipótesis en el texto fuente. Distingue lo leído de lo citado por terceros.

## Investigar

Abre una carpeta `problems/NNN-nombre/` al seleccionar el problema. Crea los archivos a medida que hagan falta. En su `README.md` fija el enunciado con sus cuantificadores, el resultado previo, el avance buscado y cómo comprobarlo. Mantén las referencias en `literature.md`.

1. Formula hipótesis refutables y vías alternativas en `hypotheses.md`. Identifica el obstáculo central y el experimento o lema que permitiría superarlo.
2. Intenta romper cada hipótesis. Empieza por casos pequeños, extremos y degenerados. Guarda los contraejemplos mínimos que encuentres y el supuesto que invalidan.
3. Reproduce un caso conocido antes de ampliar una búsqueda. Define entradas, salidas, invariantes, límites de tiempo y coste y criterio de parada. Usa la herramienta más sencilla que permita comprobar el resultado.
4. Convierte los patrones en lemas. Escribe en `proofs/` una prueba legible con dependencias explícitas. Señala cada paso pendiente y prueba otra vía si se atasca.
5. Si una vía falla, rescata resultados útiles y revisa la estrategia. Si el resultado ya se conoce, el método excede los recursos o falta una idea esencial, registra qué evidencia justificaría retomar la línea y pasa a la mejor alternativa disponible.

Evalúa por separado el valor de una nueva cota, una familia infinita, una caracterización, un algoritmo o una prueba alternativa. Explica qué permiten hacer que antes no se podía y por qué importa.

## Verificar antes de afirmar

Mantén separadas la evidencia experimental, la demostración matemática, la verificación formal y la evaluación de novedad. Indica el alcance exacto de cada una.

- **Cómputo.** Conserva en `experiments/` código, parámetros, versiones, semillas cuando proceda y comandos reproducibles. Usa aritmética exacta o justifica las cotas de error. Contrasta optimizaciones con una referencia sencilla en casos pequeños. Justifica cobertura, simetrías y podas. Si la búsqueda se interrumpe, registra el dominio realmente cubierto.
- **Prueba asistida por ordenador.** Si un teorema depende de un cálculo, explica la reducción matemática y proporciona un certificado con verificador independiente o una forma independiente de reproducir y auditar el cálculo. Comprueba los contraejemplos directamente contra el enunciado original.
- **Lean.** Prioriza formalizar el teorema central y los pasos más delicados en `lean/`. Fija las versiones, compara hipótesis y conclusión con el texto, compila el proyecto y comprueba que incluye los teoremas finales. Ejecuta `#print axioms` para cada uno. Rechaza `sorry`, `admit`, `sorryAx` y axiomas que presupongan el resultado. Documenta las dependencias de confianza y marca lo que quede sin verificar.
- **Revisión adversarial.** Relee desde cero el argumento como un revisor que intenta rechazarlo. Busca circularidad, casos omitidos, cambios de dominio y usos incorrectos de resultados previos. Registra en `review/` las objeciones, respuestas y comprobaciones. Pide autorización expresa antes de solicitar una revisión especializada.
- **Novedad.** Repite la búsqueda bibliográfica con el teorema exacto antes de anunciarlo o enviarlo. Compara hipótesis y conclusiones con el antecedente más próximo. Comprueba si se deduce como corolario inmediato. Explicita los límites de la búsqueda y evita afirmar prioridad sin respaldo.

## Niveles de éxito científico

Para cada descubrimiento, automatización, validación o refutación, registra en el diario el nivel más alto acreditado, la fecha y el enlace a la evidencia. Los niveles son acumulativos.

1. **Comprobada.** Especifica qué se ha demostrado o reproducido, bajo qué hipótesis y cómo puede comprobarlo otra persona. Atribuye los resultados conocidos y separa la reproducción de lo que aporta el laboratorio.
2. **Publicada.** Identifica el avance frente al antecedente más próximo. Para una validación o automatización, explica qué incertidumbre resuelve o qué comprobación hace posible. Prepara una versión reproducible para un registro público o una publicación científica. Obtén autorización expresa antes de enviarla y verifica que la versión publicada sea accesible, fechada y citable. Un identificador por sí solo no acredita novedad.
3. **Incorporada.** Documenta el uso por terceros, la integración en una referencia de la disciplina o la aceptación tras revisión por pares. Distingue la verificación automática de la revisión por especialistas.

Un registro público que cumpla los criterios del nivel 2 basta para alcanzarlo sin revisión por pares. Si la aportación merece un artículo, sigue la vía editorial.

## Del resultado al artículo

1. Cuando se puedan defender la prueba y la aportación del resultado, redacta en `paper/` el manuscrito en inglés y LaTeX. Incluye contexto, contribución precisa, relación con trabajos previos, demostración, limitaciones, referencias verificadas y acceso a los materiales reproducibles.
2. Propón una revista por afinidad temática, artículos comparables y exigencia científica. Consulta sus normas vigentes sobre formato, autoría, uso de IA, preprints, datos y costes. Documenta el uso real de IA y prepara las declaraciones correspondientes para revisión humana.
3. Antes del envío, recompila el manuscrito y reproduce los resultados desde un entorno limpio. Resuelve las objeciones que afecten a la validez. Prepara carta, anexos y, si procede, preprint. Deja cada envío listo y pendiente de autorización expresa.
4. Registra en `review/` versiones, fechas, estado editorial y plazos. Ante cada dictamen, responde punto por punto, enlaza cada cambio con el texto revisado y repite las verificaciones afectadas. Ante un rechazo, distingue problemas de fondo y de encaje editorial antes de proponer otro envío.
5. Registra la aceptación solo con confirmación editorial. Revisa las pruebas de imprenta y comprueba la publicación final. Conserva la referencia definitiva, el DOI si existe y la versión de los materiales que respalda el artículo.

## Continuidad entre sesiones

Al abrir una partida, crea `roadmap.md` en la carpeta del problema con una lista de hitos verificables. Enlázala desde su `README.md` y desde `research/active.md`. Al cerrar cada sesión, marca con `[x]` solo los hitos comprobados, añade la fecha y un enlace a la evidencia, y señala una única **Siguiente jugada** entre los pendientes.

Actualiza `research/active.md` con la línea activa, un enlace a la fase actual y los bloqueos. En `journal.md` del problema registra fecha, pregunta, intentos, evidencia reproducible, qué queda probado y bajo qué hipótesis, dudas abiertas y siguiente comprobación. Si descartas el problema, resume el motivo en `research/discarded.md` y conserva el diario y la hoja de ruta.

No des por cerrada la investigación al obtener una salida del programa, compilar una prueba, publicar un preprint o recibir un rechazo. Si hace falta una decisión externa, anota qué queda pendiente y cuándo corresponde revisarlo.
