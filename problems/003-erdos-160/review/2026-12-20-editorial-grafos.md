# Revisión editorial de la nota de grafos

20 de diciembre de 2026 · [Versión de trabajo](../paper/graphs.tex) · [Pruebas reproducidas](2026-12-20-rutas.md#reproducción-del-paquete) · [Antecedentes](../literature.md#direcciones-y-progresiones)

## Revista que estudiaría primero

[*Theory of Computing Systems*](https://link.springer.com/journal/224/aims-and-scope) incluye complejidad computacional y algoritmos de grafos. El resultado defendible ante esa audiencia sería la reducción para paleta fija en un conjunto numérico de diámetro casi lineal, con una coloración adicional suministrada y con grado acotado. Hay dos comparaciones útiles para juzgar el nivel de exigencia.

- [*Complexity of the (Connected) Cluster Vertex Deletion Problem on H-free Graphs*](https://link.springer.com/article/10.1007/s00224-024-10161-3) combina NP-completitud en una familia restringida y cotas condicionales de tiempo bajo ETH.
- [*On the Complexity of the Smallest Grammar Problem over Fixed Alphabets*](https://link.springer.com/article/10.1007/s00224-020-10013-w) conserva la dificultad al fijar un alfabeto finito. En nuestro problema el parámetro fijo es la paleta. La relación es de método, no una dependencia de ninguna demostración.

No se puede deducir de esas publicaciones que el resultado tenga prioridad o vaya a ser aceptado. Revisar especialmente la [comparación con Meeks, Treglown, Edwards y Noble](../literature.md#complejidad-en-subconjuntos), el paso de direcciones a tipos y la hipótesis usada para cada cota temporal. Falta que una persona con capacidad de asumir el argumento lo contraste de principio a fin.

## Requisitos para decidir el canal

- [Normas de la revista](https://link.springer.com/journal/224/submission-guidelines). Investigación original, revisión con identidad de los revisores oculta y sin otra evaluación simultánea sustancialmente coincidente en revista o congreso. Tras un rechazo, el editor jefe tendría que invitar a reenviar. Hay reglas específicas para ampliar publicaciones de congreso.
- Se exige LaTeX con las fuentes editables y el PDF. La plantilla de Springer es una recomendación. Subir los archivos de composición juntos sin subdirectorios. El ZIP de comprobación, con la estructura de Lake, sería un suplemento separado. Comprobar la compilación del sistema al final.
- Título, autores, afiliación y correspondencia reales, resumen de 150 a 250 palabras, de cuatro a seis palabras clave, citas numéricas entre corchetes, referencias consecutivas y DOI en forma de enlace. Añadir disponibilidad de datos, contribuciones, financiación y conflictos con información comprobada. La nota local lleva numeración y formato propios y hay referencias didácticas que conviene sustituir por trabajos publicados.
- [Costes y modalidades](https://link.springer.com/journal/224/how-to-publish-with-us). La modalidad de suscripción no tiene cargo de publicación. La página indicaba 2690 EUR por la opción de acceso abierto, a determinar al aceptar el artículo. Se propone la primera. Ningún gasto acordado.
- [Preprints según la editorial](https://support.springernature.com/en/support/solutions/articles/6000258807-preprints). Permite un preprint público antes o durante la revisión. Un registro que se presenta como revista requiere aclarar su condición antes de usarlo con el mismo texto. No enviar a varios canales sin comprobar sus reglas.
- La [carta ética de DMTCS](https://dmtcs.episciences.org/page/ethical-charter) limita la IA en la redacción a asistencia de lenguaje y legibilidad. El borrador tiene una participación generativa mucho más amplia. No proponemos enviarlo allí.

## Participación de IA y autoría

Contrastar las normas de la revista con la [guía de IA de Springer Nature](https://group.springernature.com/gp/group/ai/ai-guidance-for-researchers-editors-reviewers). El uso sustantivo en investigación se describe en métodos o sección equivalente. La guía pide además una declaración al final, con el uso en la redacción y responsabilidad humana, e indica documentar versiones, fechas, instrucciones y alcance. Hay que declarar íntegramente el uso real. No se aplica la excepción que la revista señala para corrección lingüística de texto humano. La IA no reúne los criterios de autoría.

La participación de una herramienta llega aquí hasta proponer y desarrollar argumentos, buscar objeciones, producir los programas y las pruebas Lean, repasar las fuentes y redactar la nota. No dar por hecho que la dirección del proyecto baste para cumplir los criterios de autoría. Antes de decidir, comprobar las contribuciones intelectuales humanas, guardar el registro pertinente de instrucciones y versiones sin datos privados y aclarar si la revista admite este grado de intervención. No atribuir a nadie una validación que todavía no ha hecho.

### Texto de trabajo en inglés

**Methods.** On 20 December 2026, OpenAI Codex was used under human direction to develop the constructions and proof arguments, search for counterexamples and related literature, implement the examples and Lean proofs, and draft the manuscript. The task arose from an investigation of colourings of four-term arithmetic progressions. The checks include exhaustive small instances and verification of the Lean export by two kernels. The routing argument, estimates and complexity implications require mathematical review in addition to the formal checks.

**Data and code availability.** The accompanying verification archive contains the Lean sources, pinned toolchain, two Python scripts, and reproduction instructions. All finite examples are generated from inputs specified in these files. The mathematical statements about arbitrary graphs do not depend on sampling.

**AI use declaration, incomplete.** OpenAI Codex generated mathematical arguments, code, formal proofs and manuscript text as described in Methods. The authorship, human verification and accountability statements remain pending.

Antes de presentar nada hay que completar y autorizar las declaraciones, el alcance exacto de la comprobación humana, la versión y los materiales que se compartirían. La versión de la declaración anterior no es una declaración de conformidad.

## Decisión pendiente

La [nota para revisión](../paper/graphs.md) es interna. Revisar primero la prueba y la novedad. Si pasan, acordar responsabilidad, canal, licencia y materiales. Obtener autorización expresa para cada contacto o entrega. No se ha iniciado ninguna comunicación externa.
