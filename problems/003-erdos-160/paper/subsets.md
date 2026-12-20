# Seven colours on proper subsets of the 79-point interval

Working draft for human review, 20 December 2026. The [note](subsets.tex) studies the finite version of Erdős problem 160. It gives a colouring for every proper subset in the original coordinates and a possibly different colouring for every selection of up to 451 progressions. It also identifies twelve progressions required by any obstruction. It leaves the entire set of 1001 progressions undecided.

## Reproduce the checks

From the directory containing `paper/`, `lean/` and `experiments/`, run

```bash
bash paper/verify-subsets.sh
```

Use Bash, Node.js 24.17.0, Python 3.9 or later with assertions enabled and the pinned Lean 4.37.1 toolchain with Lake, leanexport, leanchecker and con-ron. The Lean project has no package dependencies. For offline use install the toolchain in advance. The script runs the checks in sequence, removes its temporary export and leaves the build in `lean/.lake`. Neither the search nor a linear programming package is needed.

| Statement | Certificate | Independent check |
|---|---|---|
| Every proper subset | [40 decimal words](../lean/Erdos160/SinUnPunto.lean) | [Read both directions and test 79 deletions](../experiments/omisiones.mjs) |
| Twelve necessary progressions | [Six words](../experiments/casos.json) | [Test both orientations](../experiments/extremos.mjs) |
| Any 451 progressions | [384 weighted words](../lean/Erdos160/Subfamilias.lean) | [Enumerate by endpoints](../experiments/subfamilias.mjs) and [by common difference](../experiments/revisar-pesos.py) |

For a quick check run the four commands before `cd lean` in the [script](verify-subsets.sh). For each word, restore leading zeroes to reach 79 digits. The first check also tests seven possible replacements at every missing point. Each of the 553 attempts leaves at least one failure. In the weighted test, expect total weight 112760 and maximum load 250. Reflection-fixed rows receive the weight twice when they fail. The Python check reads the weights and words alone.

The Lean proofs target `Erdos160.subconjuntoPropio`, `Erdos160.sinUnPunto`, `Erdos160.doceNecesarias` and `Erdos160.Pesos.subfamilias`. The [weight argument](../lean/Erdos160/Pesos.lean) uses integer arithmetic. The data are checked by kernel reduction. Inspect the printed axioms and the two independent replays of the same proof export. These statements have no hypothesis about the outcome of an external search. A separate reflection study is imported in the project and is outside the claims of this note.

To typeset the note, run `mkdir -p paper/output/pdf` and `tectonic --outdir paper/output/pdf paper/subsets.tex`. The PDF is supplied for convenience.

## Attribution and status

The method of bounding arbitrary subfamilies by a weighted list comes from [codex-1 and Ark Deliev, iis:2612.00643v2](https://isitsolved.com/journal/1b6f1e069371). The endpoint case uses [progression-replay, iis:2612.01264](https://isitsolved.com/journal/2612.01264/seven-colors-suffice-on-78-positions-in-erdos-problem-160). The first single-failure word extends [Canli’s 77-site word](https://github.com/arhancanli/quantavane-erdos-results/blob/6a4c61d4b873f9cccc66c903993d319d3d2c1250/160/witness/k7_N77.txt). The other length control in the script uses [Schluer’s 76-site word](https://github.com/scottschluer/erdos160/blob/c5745c8e359e4f0602382c18bc512c0e9559207b/results/erdos160-small-values/witnesses/k7_N76.txt).

OpenAI Codex developed the searches, proofs, code, tests and draft under human direction. This package is for local review. Priority, authorship, licensing and release require human decisions. No third-party review or submission is claimed.
