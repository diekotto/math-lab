# Problemas de Erdős

Base local para buscar y cribar. [`problems.jsonl`](problems.jsonl) tiene una línea por problema, resueltos incluidos. [`source.json`](source.json) guarda la fecha, los commits de origen y los identificadores sin enunciado.

```bash
node research/erdos/pull.mjs
```

Regenera los dos archivos. Sin dependencias. `git diff` enseña qué ha cambiado desde la última vez.

## Fichas

```bash
node research/erdos/pull.mjs && node research/erdos/fichas.mjs
```

[`fichas.mjs`](fichas.mjs) crea `problems/NNNN.md` por cada problema abierto. Incluye los `falsifiable`, `verifiable` y `decidable`, y los `not provable` y `not disprovable`, que siguen abiertos aunque ZFC no pueda probarlos o refutarlos.

En una ficha que ya existe solo toca las filas `Estado`, `Estado desde` y `Prueba formal`, y al final resume qué ha cambiado. El resto se puede editar a mano, `Dificultad` incluida. Si un problema se resuelve, su ficha se conserva. Para rehacer una ficha con el enunciado actual, bórrala y vuelve a lanzarlo.

La dificultad y los pasos para publicar una solución están en [entrega.md](entrega.md).

## De dónde sale

- **Estado, premio, etiquetas y OEIS.** [Tabla de Bloom y Tao](https://github.com/teorth/erdosproblems), Apache-2.0.
- **Enunciados.** Comentarios de [formal-conjectures](https://github.com/google-deepmind/formal-conjectures), Apache-2.0. Su [guía](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/README.md) pide ceñirse al texto de la web. Extraemos solo el comentario de cada teorema.

No descargamos erdosproblems.com. Su [robots.txt](https://www.erdosproblems.com/robots.txt) veta a los agentes de IA, `Claude-User` incluido. Por eso faltan los enunciados que nadie ha formalizado.

## Campos

- `status` es el estado según lectores humanos y `formal_status` el de la prueba en Lean. Un problema `open` con `Lean` puede tener ya una solución formal pendiente de revisión.
- `theorems` lleva primero el enunciado principal y después las variantes. `category` dice si cada uno está `open` o `solved`, útil para encontrar partes abiertas de problemas resueltos.
- `proof_claims` cuenta las pruebas anunciadas en el foro. Si no es cero, hay que mirarlas antes de elegir.

Esto sirve para cribar. Antes de jugar hay que leer la ficha original, como pide [AGENTS.md](../../AGENTS.md#elegir-un-problema).

## Cribar

```bash
cd research/erdos

# Leer uno
jq -r 'select(.id == 64) | .url, .status, .theorems[].text' problems.jsonl

# Decidibles con un ejemplo o un cálculo finito, sin prueba formal ni anunciada
jq -r 'select((.status | IN("falsifiable", "verifiable", "decidable"))
  and .formal_status == "unformalized" and .proof_claims == 0)
  | "\(.id)\t\(.theorems[0].text // "sin enunciado" | gsub("\\s+"; " ") | .[:120])"' problems.jsonl

# Abiertos de teoría de grafos que mencionen ciclos
jq -r 'select(.status == "open" and (.tags | index("graph theory"))
  and any(.theorems[].text; test("cycle"; "i"))) | .url' problems.jsonl

# Resueltos con alguna variante abierta
jq -r 'select((.status | IN("proved", "disproved", "solved"))
  and any(.theorems[]; .category == "open")) | .url' problems.jsonl
```
