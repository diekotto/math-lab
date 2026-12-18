**Objetivo científico.** Crear y validar un método reutilizable para certificar cuántos puentes caben como máximo entre dos mitades sin cuadrados en una posición dada. Queremos que cualquiera pueda auditar tanto la construcción como su optimalidad sin volver a ejecutar la búsqueda. El máximo de todo el hipercubo es una pregunta distinta.

# F · Automatizar los certificados de puentes

## Separar la búsqueda de la comprobación

- [x] 2026-12-18 · [Justificar el certificado](../proofs/mitades.md#con-las-mitades-fijas). Si hay $m$ aristas comunes disjuntas y $256-m$ puentes compatibles, la cota y la construcción coinciden.
- [x] 2026-12-18 · [Comprobar los nueve cortes de Bil812](../journal.md) y [contrastar el emparejamiento en los 4096 subgrafos del cubo de dimensión tres](../experiments/contraste.py). El programa actual comprueba los puentes que ya trae el ejemplo.
- [x] 2026-12-18 · [Generar y verificar los certificados de 256 posiciones](../journal.md#18-de-diciembre-de-2026--los-256-desplazamientos) de una pareja fija. Se especifican el corte, la lista de origen y el desplazamiento.
- [x] 2026-12-18 · Conservar emparejamiento y puentes para [otras orientaciones](../journal.md#18-de-diciembre-de-2026--los-28-intercambios) y [otras ocho parejas](../journal.md#18-de-diciembre-de-2026--otras-ocho-mitades) con dos caras de 682 de Bil812.
- [ ] Escribir un verificador independiente. Debe comprobar las dos mitades, la pertenencia de cada par a ambas, la disjunción de extremos, las posiciones válidas y distintas de los puentes, la ausencia de cuadrados y la suma de tamaños. Probar que rechaza certificados manipulados.
- [ ] Contrastar en cubos pequeños con todas las elecciones de puentes. Probar en Lean que aceptar el certificado implica optimalidad para las mitades dadas.

## Cuándo hemos terminado

- [ ] Medir qué permite verificar el método frente a las herramientas previas y distinguir la aportación del uso conocido del teorema de König. Si solo automatiza nuestros ensayos, conservarlo como herramienta de las rutas A a D.
- [ ] Si aporta una capacidad nueva, [publicar](../roadmap.md#3-publicar-la-aportación) la especificación, el verificador, su prueba de corrección y ejemplos reproducibles de aceptación y rechazo.
