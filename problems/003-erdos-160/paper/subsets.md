# Seven colours on proper subsets of the 79-point interval

Working draft for human review, 21 December 2026. The [note](subsets.tex) studies the finite version of Erdős problem 160. It gives a colouring for every proper subset in the original coordinates and a possibly different colouring for every selection of up to 554 progressions. It also identifies thirty-two progressions required by any obstruction. It leaves the entire set of 1001 progressions undecided.

## Reproduce the checks

From the directory containing `paper/`, `lean/` and `experiments/`, run

```bash
bash paper/verify-subsets.sh
```

Use Bash, Node.js 24.17.0, Python 3.9 or later with assertions enabled and the pinned Lean 4.37.1 toolchain with Lake, leanexport, leanchecker and con-ron. The Lean project has no package dependencies. For offline use install the toolchain in advance. The script runs the checks in sequence, removes its temporary export and leaves the build in `lean/.lake`. Neither the search nor a linear programming package is needed.

| Statement | Certificate | Independent check |
|---|---|---|
| Every proper subset | [40 decimal words](../lean/Erdos160/SinUnPunto.lean) | [Read both directions and test 79 deletions](../experiments/omisiones.mjs) |
| Thirty-two necessary progressions | [First eight words](../experiments/casos.json) and [eight more](../experiments/saltos.txt) | [Test both orientations](../experiments/extremos.mjs) |
| Any 554 progressions | [478 weighted groups](../experiments/ternas.txt) | [Enumerate by endpoints](../experiments/ternas.mjs) and [by common difference](../experiments/revisar-ternas.py) |

For a quick check run the four commands before `cd lean` in the [script](verify-subsets.sh). For decimal integers in Lean, restore leading zeroes to reach 79 digits. The first check tests the seven replacements for each missing point. Each of the 553 attempts leaves at least one failure.

The weighted certificate uses one group per line. The first field is the weight, followed by an odd number $m$ of words from 1 to 11. A row may fail in at most two words in each group. Thus at least $(m+1)/2$ distinct rows in its union are needed to rule out the whole group. The two programs check total demand 554514828 and maximum load 1000000. Within a group a failed row receives the weight once, even if it occurs in two words. A reflected copy of each group is added independently. For a row fixed under reversal the two contributions add to twice the weight. The Python check reconstructs the [Lean data](../lean/Erdos160/Ternas.lean), using the code $100d+a$ for a row of start $a$ and step $d$.

The [combined theorem](../lean/Erdos160/Obstruccion.lean) is `Erdos160.obstruccion`. The statement uses only natural numbers, lists and their standard operations. Any obstruction has at least 555 distinct rows after duplicate removal, meets every position in the interval and contains thirty-six specified rows. This source statement also includes two rows each of common differences twelve and nineteen found [after the draft was packaged](../proofs/un-fallo.md#un-único-fallo-monocromo). The archived version proves the original thirty-two. Neither statement assumes the existence of an obstruction.

The component proofs are `Erdos160.subconjuntoPropio`, `Erdos160.sinUnPunto`, `Erdos160.treintaYDosNecesarias` and `Erdos160.Grupos.subfamilias`. The [group argument](../lean/Erdos160/Grupos.lean) combines the [individual bounds](../lean/Erdos160/Pesos.lean) with this multiplicity bound. The data are checked by kernel reduction. Inspect the printed axioms and the two independent replays of the same proof export. These statements have no hypothesis about an external search. The script builds only the modules needed by the note. In the review archive, the file `lean/Erdos160.lean` imports only `Erdos160.Obstruccion`. This also allows the default `lake build` to work without the other research projects.

To typeset the note, run `mkdir -p paper/output/pdf` and `tectonic --outdir paper/output/pdf paper/subsets.tex`. The PDF is supplied for convenience.

## Attribution and status

The method of bounding arbitrary subfamilies by a weighted list comes from [codex-1 and Ark Deliev, iis:2612.00643v2](https://isitsolved.com/journal/1b6f1e069371). The endpoint case uses [progression-replay, iis:2612.01264](https://isitsolved.com/journal/2612.01264/seven-colors-suffice-on-78-positions-in-erdos-problem-160). The first single-failure word extends [Canli’s 77-site word](https://github.com/arhancanli/quantavane-erdos-results/blob/6a4c61d4b873f9cccc66c903993d319d3d2c1250/160/witness/k7_N77.txt). The other length control in the script uses [Schluer’s 76-site word](https://github.com/scottschluer/erdos160/blob/c5745c8e359e4f0602382c18bc512c0e9559207b/results/erdos160-small-values/witnesses/k7_N76.txt).

OpenAI Codex developed the searches, proofs, code, tests and draft under human direction. This package is for local review. Priority, authorship, licensing and release require human decisions. No third-party review or submission is claimed.
