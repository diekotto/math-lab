# Seven colours on every 77-point subset of the 80-point interval

Working draft for human review, 21 December 2026. The [note](eighty.tex) gives a finite result related to Erdős problem 160. The three exceptional pairs record the limits of this certificate. They may also admit seven colours. We have no conclusion for 79 consecutive points.

## Reproduction

From the directory containing `paper/`, `lean/` and `experiments/`, run

```bash
node --single-threaded experiments/ochenta.mjs
bash paper/verify-80.sh
```

The first command is a quick independent check. The second includes it and also builds the proof, exports the theorems and checks the export with leanchecker and con-ron. The [script](verify-80.sh) uses Bash, Node.js 24.17.0, Lean 4.37.1, Lake, leanexport, leanchecker and con-ron. The proof uses the Lean distribution alone. No search program, solver or search log is a dependency. Tectonic 0.17.0 can rebuild the PDF with `tectonic --outdir paper/output/pdf paper/eighty.tex`.

## What to check

[Ochenta.lean](../lean/Erdos160/Ochenta.lean) encodes 181 records in `datos`. A record consists of two indices and an integer. Pad it to 80 decimal digits with leading zeroes. Position 1 is the leftmost digit. Equal indices represent a single omission. Every failed progression must touch at least one of the recorded indices.

In namespace `Erdos160.Ochenta`, read `ColoreaEn` against the definition on page 1. The proof uses positive steps and original positions. Theorems `sinUno` and `sinDos` cover omissions outside `restantes` and `pendientes`, respectively. Theorem `recuentos` checks sizes, uniqueness and bounds on the indices. Theorem `sinTres` takes any ordered triple of missing indices. The proof of the graph step is `sinTriangulo`.

[The independent checker](../experiments/ochenta.mjs) verifies each record using the two endpoints of a progression. It then tries every three-point deletion, chooses a record and checks all surviving progressions by start and step. It also recovers the 16 and three exceptions directly from the record keys. To test a different file pass its path as the first argument.

## Status

The note cites prior work and gives attribution for search inputs. Local computational checks do not establish priority, peer review or acceptance for publication. OpenAI Codex assisted with the proofs, code, searches and writing under human direction. Authors, licence and any submission remain subject to human approval.
