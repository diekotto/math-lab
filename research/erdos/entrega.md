# De la prueba a la web de Erdős

Consultado el 19 de diciembre de 2026.

## Qué cuenta como éxito

1. **Registrada.** Palomar comprueba la prueba en Lean y publica la entrada.
2. **En la tabla.** `formal_status` pasa a `Lean` en la [base de Bloom y Tao](https://github.com/teorth/erdosproblems).
3. **En la web.** Thomas Bloom la enlaza en erdosproblems.com.

El primer paso es automático. El segundo necesita que acepten una PR y el tercero depende del criterio de Bloom. Nadie de ese circuito certifica que el resultado sea nuevo.

## Dificultad

Puntuamos con la [escala del juego](../../README.md#dificultad-del-1-al-100) lo que cuesta resolver la pregunta abierta y llevarla hasta Palomar con una prueba en Lean. Es una estimación a ojo. El **reto parcial** es otra partida, con su propio nivel: puede registrarse, pero no resuelve el problema.

## Preparar

Palomar pide un repositorio público de GitHub con licencia y un commit fijo. Según sus [normas](https://github.com/PalomarRegistry/PalomarPolicy/blob/main/CONTRIBUTING.md), debe incluir:

- `Challenge.lean`, con el enunciado. Máximo 1000 líneas y 100 KiB.
- `Solution.lean`, con la prueba.
- `comparator.json`, con los teoremas que se comparan. Solo admite los axiomas `propext`, `Quot.sound` y `Classical.choice`.
- `formalization.yaml`, con autoría, fuentes, uso de IA y limitaciones. Autores y responsables tienen que ser personas.
- `lean-toolchain`, el Lakefile y `lake-manifest.json`.

Todos los archivos Lean usan `module` y tienen como mucho 10 000 líneas. Conviene partir del enunciado de formal-conjectures y comprobar que coincide con la ficha original.

## Verificar y validar

1. Pasar antes el flujo completo de Palomar en nuestro repositorio. Un `lake build` local no equivale.
2. Enviar repositorio y commit. Desde ese momento ambos quedan públicos, aunque después se retire el envío.
3. Comparator comprueba que la prueba corresponde al enunciado. La repiten el núcleo de Lean y otro independiente, `con-ron`.
4. Un modelo revisa si el enunciado formal refleja el informal, si la procedencia está clara y si el resultado daría para un artículo o una nota de investigación. Su objetivo es responder en una hora.
5. Con `neutral` decidimos si registrar. Con `revision_required` se corrige. Con `rejected` no hay apelación, y reenviar tiene una espera que crece con cada intento.

El registro es permanente. Un agente puede [enviar por API](https://submit.palomar-registry.org/llms.txt), pero antes debe enseñarnos el repositorio, el commit y la declaración de autoría. También necesita permiso expreso para registrar.

## Llevarla a Erdős

1. **Formal-conjectures.** PR que añade `formal_proof` con el enlace a Palomar. [Exige firmar el CLA de Google](https://github.com/google-deepmind/formal-conjectures/blob/main/CONTRIBUTING.md).
2. **Tabla.** PR que cambia `formal_status` en `data/problems.yaml`, declarando el uso de IA. El `informal_status` suele esperar a que la web recoja el resultado. Ejemplo: [la PR del 943](https://github.com/teorth/erdosproblems/pull/771), registrada en Palomar el 18 de diciembre e integrada el 19.
3. **Web.** Correo a Bloom, en la dirección que da la [guía de la tabla](https://github.com/teorth/erdosproblems/blob/main/CONTRIBUTING.md#discussion-of-potential-solutions-to-erdős-problems). Los comentarios y anuncios de pruebas en las fichas [están congelados desde el 6 de octubre](https://terrytao.wordpress.com/2026/10/06/changes-to-the-erdos-problems-web-site/).

Bloom dice que intentará enlazar pronto las formalizaciones correctas registradas en Palomar. Da prioridad a las que traen una explicación clara y pide que la escriba una persona, no una IA. Puede rechazar un envío que oculte el uso de IA o las ideas ajenas.

Cada envío, PR o correo necesita nuestra autorización expresa.
