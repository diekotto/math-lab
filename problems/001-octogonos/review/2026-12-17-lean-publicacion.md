# Cómo comprobar y comunicar el candidato a(11) = 165

17 de diciembre de 2026 · Plan interno. Suponemos el valor para diseñar la verificación. La corrección y la novedad siguen abiertas.

¿Qué tendría que comprobar Lean y qué se podría publicar si la prueba se sostiene? Queremos un enunciado sobre el grafo original, una forma de auditar la exhaustividad y criterios editoriales contrastados.

## Qué hace Lean

Imagina una función que promete devolver una solución con 165 marcas. Podemos ejecutarla y recorrer los 484 vértices para comprobar el resultado. ¿Cómo escribiríamos un test que nos asegurase que **ningún** programa podrá encontrar una solución con 164? Esa segunda pregunta exige justificar que se han cubierto todas las posibilidades.

Lean permite escribir tanto programas como afirmaciones matemáticas. Una afirmación es un tipo y una prueba es un objeto de ese tipo. Las tácticas son instrucciones que ayudan a construir ese objeto, por ejemplo dividiendo una afirmación en dos o aplicando un lema anterior. El núcleo de Lean comprueba que la prueba tiene el tipo que prometimos. Puede rechazar el trabajo de una táctica aunque la táctica diga que ha terminado.

Así se leería el objetivo. Es un esquema, sin definiciones ni prueba compilada.

```lean
(∃ S : Finset Vertice, Domina S ∧ S.card = 165) ∧
(∀ S : Finset Vertice, Domina S → 165 ≤ S.card)
```

- `Finset` es un conjunto finito sin repeticiones. `S.card` cuenta sus elementos.
- La primera línea dice que **existe** una selección que cubre todo y tiene 165 marcas.
- La segunda dice que **toda** selección que cubre todo tiene al menos 165 marcas.

La primera revisión humana va antes de la prueba. ¿Qué significa `Domina`? Debe decir «para **cada** vértice hay un **vecino distinto** marcado». Si por error permitimos que una marca se cubra sola, podemos obtener una prueba impecable sobre otro problema. También hay que cotejar los cuatro cruces del borde con el [tablero](../README.md). Lean desconoce qué quiso decir el autor de A394109.

## Cómo abordaríamos los octógonos

| Paso de [la prueba](../proofs/once.md) | Qué exigiríamos |
|---|---|
| Tablero | Dos coordenadas módulo 11 y cuatro direcciones. Revisar a mano los tres vecinos de un vértice de esquina y la simetría de las aristas. |
| Construcción | Generar la banda, contar las marcas y comprobar la cobertura de los 484 vértices, incluidos los marcados. Esto solo da la cota superior. |
| Reducción | Probar que de **cualquier** solución con 164 o menos se obtiene otra con 164 en parejas distintas. Cada intercambio conserva la cobertura y reduce el número de parejas dobles. Justificar también el relleno. |
| Perfiles | Deducir las disyunciones, justificar el giro, la traslación, la holgura y las podas. Probar que toda solución reducida aparece entre los casos examinados. Contar 247 casos por sí solo no demuestra eso. |
| Cierre | Probar que un tablero válido daría un recorrido de once pasos que recupera el mismo par de filas. Comprobar que ninguno lo hace. Para excluir basta esa implicación. |

Un **certificado** sería un fichero con pistas para reconstruir la comprobación. Por ejemplo, para un perfil y un par inicial de filas, Python podría listar los estados posibles después de cada paso. Lean comprobaría que el primer conjunto contiene el origen, que cada conjunto siguiente incluye **todos** los sucesores permitidos del anterior y que al final falta el origen. Por inducción, ningún camino vuelve al inicio. Hay que cubrir cada origen y cada perfil posible. Así un error de Python que omita un sucesor necesario haría fallar la comprobación. Primero mediríamos el coste en un solo perfil.

Para empezar usaríamos Lean 4 con Mathlib, fijando versiones con `lean-toolchain` y `lake-manifest.json`. Lake gestiona la compilación. Como primer hito elegiría la banda de 165, que ya obliga a revisar el modelo. Al final compilaríamos desde cero el módulo que contiene el teorema, leeríamos su enunciado y ejecutaríamos `#print axioms` para cada resultado final. Admitiríamos solo los axiomas estándar que hagan falta (`propext`, `Classical.choice`, `Quot.sound`). Rechazaríamos huecos como `sorry` o `admit`. Para cálculos pequeños probaríamos `decide +kernel`. Con `native_decide` también habría que confiar en el compilador.

Referencias oficiales de Lean sobre [instalación y Mathlib](https://lean-lang.org/install/manual/), [tácticas de decisión](https://lean-lang.org/doc/reference/latest/Tactic-Proofs/Tactic-Reference/) y [validación de pruebas](https://lean-lang.org/doc/reference/latest/ValidatingProofs/).

## Qué significa publicar

**Primero, comprobar qué aportamos.** La [ficha indexada](https://oeis.org/A394109/internal) y la [segunda auditoría](2026-12-17-contraste-auditoria.md) llegan hasta 138 para n = 10. En esta consulta solo pude leer la copia indexada de OEIS. Volver a consultar la ficha, su historial y posibles borradores antes de enviar. Buscar también por el nombre del grafo y por formulaciones equivalentes. Que falte un término en OEIS deja abierta la posibilidad de que ya aparezca en un artículo.

### Si la aportación es el término 11

1. Preparar una nota legible con la definición del grafo, la construcción, la exclusión, el código, las versiones y los comandos. Poder explicarla y reproducirla personalmente. Conservar evidencia de qué hizo la IA y qué comprobó el autor.
2. Elegir dónde alojar una versión estable. [Zenodo](https://help.zenodo.org/docs/deposit/create-new-upload/) permite reservar un DOI, un identificador permanente que se puede incluir en la nota. Depositar los materiales permite citarlos. La revisión científica es un trámite distinto. Si contemplamos una revista, comprobar primero su política de difusión previa.
3. Con autorización, entrar con cuenta personal en [A394109](https://oeis.org/A394109), revisar si hay ediciones pendientes y editar la entrada existente. Añadir el valor en Data, acreditar la ampliación en Extensions, enlazar la prueba y comprobar la tabla asociada. Guardar, marcar la edición lista para revisión y responder a los editores. Comprobar la ficha pública cuando se apruebe. Véanse las [instrucciones](https://oeis.org/Submit.html) y el [crédito de las extensiones](https://oeis.org/wiki/Extensions).

La [política de IA de OEIS](https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions) exige autoría y comprobación humanas. Prohíbe generar con IA el texto completo de comentarios, pegar respuestas de IA a los editores y aportar programas que el autor no entienda. Para pruebas asistidas por IA de conjeturas u observaciones empíricas existentes recomienda incluir verificación formal y enlazar los detalles. Aquí propondríamos ampliar datos. Esa cláusula no establece Lean como requisito universal para añadir un término. Por el peso de la búsqueda en la exclusión, procuraría incluirlo.

### Si la aportación sirve para más tableros

Preguntaría qué podrá hacer otro investigador con el método. ¿Podemos demostrar una cota para una familia infinita o dar un algoritmo que resuelva una colección de casos antes fuera de alcance? Una buena prueba formal refuerza la confianza en el resultado. La novedad e interés del método requieren su propia justificación.

Una revista a considerar **si conseguimos ese alcance** sería *The Electronic Journal of Combinatorics*. [Alanko y colaboradores (2011)](https://doi.org/10.37236/628) usaron programación dinámica para obtener valores en rejillas de hasta 29 × 29. Es una comparación de alcance editorial. Estudiaron dominación ordinaria en otra familia de grafos.

1. Revisar antecedentes, aportación y política de la revista antes de difundir un preprint. Un preprint es una versión pública previa a la evaluación. Las [normas de envío](https://www.combinatorics.org/ojs/index.php/eljc/about/submissions) exigen originalidad y exclusividad. En las páginas consultadas no encontré una regla explícita sobre preprints ni un formato obligatorio de depósito de código.
2. Preparar el manuscrito autocontenido en inglés, en LaTeX, con referencias, prueba legible, materiales reproducibles y descripción del uso de IA. La revista exige que el autor reescriba con sus palabras las pruebas obtenidas con IA y responda por cada paso. Comprobar las demás condiciones, incluida la restricción de envíos de los últimos tres meses para cada autor.
3. Con autorización, enviar el PDF por la web. El editor puede rechazarlo en la selección inicial o pedir informes a especialistas. Responder punto por punto, revisar la prueba y repetir las verificaciones afectadas. Tras la aceptación, entregar fuentes y anexos en el formato de la revista y comprobar la versión publicada. La [política editorial](https://www.combinatorics.org/ojs/index.php/eljc/about/index) indica que publicar y leer es gratuito.

## Apunte experimental previo a la pausa

¿Basta mirar unas pocas filas sin exigir el cierre? En [tramos.py](../experiments/tramos.py) agrupé los perfiles por desplazamientos cíclicos e inversión simultánea del orden de ambas listas. Estas operaciones solo renombran las filas o intercambian la anterior y la siguiente en las disyunciones. Desde cada fila con tamaño vertical máximo, el ensayo olvida el origen y busca el primer paso sin estados posibles. Toma el menor de esos pasos si lo hay.

Con Python 3.15.3, desde la carpeta del problema, `.venv/bin/python -S experiments/tramos.py` dio 61 clases para los 247 perfiles. En 54 bastaron dos pasos y en una cuatro. En las otras seis el ensayo recurrió al cierre original. Aceptó el control de 165. Reutiliza [once.py](../experiments/once.py). Es una medida exploratoria del trabajo, sin verificación formal ni independencia del programa original.
