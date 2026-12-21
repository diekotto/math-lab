# Seven colours under 2678 elementary constraints

Working draft for human review, 21 December 2026. The [note](conditions.tex) separates each of the 1001 progressions on the 79-point interval into four triple and three pair constraints. Each selection of up to 2678 of the 6266 distinct constraints has a seven-colouring. The colouring may depend on the selection. The result leaves the simultaneous problem open.

## Check the data

Run from the directory containing `paper/`, `lean/` and `experiments/`. Use Node.js 24.17.0 and Python 3.9 or later with assertions enabled.

```bash
node --single-threaded experiments/causas.mjs
python3 experiments/revisar-causas.py
```

Each line of the [certificate](../experiments/causas.txt) contains a positive weight and 79 decimal digits from 0 to 6. Preserve leading zeroes. Test each word and its reversal separately. Count a violation of the same triple in two rows only once per orientation. The [JavaScript check](../experiments/causas.mjs) constructs the constraints by row endpoints. The [Python check](../experiments/revisar-causas.py) starts from equal-coloured pairs and compares the exceptions and witnesses with the [Lean data](../lean/Erdos160/Condiciones.lean). Neither check uses a search engine or a linear programming package.

| Quantity | Expected value |
|---|---:|
| Lines before reversal | 2640 |
| Total weight after reversal | 267833333312 |
| Largest constraint load | 100000002 |
| Guaranteed selection size | 2678 |
| Distinct constraints witnessed as single violations | 56 |

Of the 56 constraints, 48 concern triples and eight concern pairs. Thirty-six belong to a single progression each, giving 34 distinct required progressions. The remaining 20 each occur in two progressions. Two of these alternatives already include a required progression. The other eighteen pairs are disjoint from one another and from the required rows. The proof of `dosFilas19` adds two mandatory rows of step 19. Each of the two words fails precisely the seven conditions in one of these rows, with all fourteen conditions outside the table.

## Check the proof

```bash
bash paper/verify-conditions.sh
```

This [script](verify-conditions.sh) repeats the data checks, builds the required modules, exports the theorems and replays the proof with `leanchecker` and `con-ron --verified`. Use the pinned Lean 4.37.1 toolchain with Lake and leanexport. No external Lean packages are required. The temporary export is removed on exit. The review archive restricts the top-level import to `Erdos160.Universo`.

The [bit masks](../lean/Erdos160/Mascaras.lean) check all progressions of one step together. The theorem `Erdos160.Mascaras.todas` proves that a fully marked step satisfies the row test. For a step with any unmarked position, the proof checks the rows individually. The input words, weights and exceptions are unchanged.

The main namespace is `Erdos160.Causas`. In [Causas](../lean/Erdos160/Causas.lean), `equivalencia` relates the constraints to the original progression condition. In [Universo](../lean/Erdos160/Universo.lean), `recuento`, `sinRepetir` and `exacto` check the count, uniqueness and membership. In [Condiciones](../lean/Erdos160/Condiciones.lean), `seleccion`, `obstruccion` and `distintas` give the bound and the necessary constraints. The results `verificadas`, `separadas`, `alternativas`, `testigo19` and `dosFilas19` in Universo certify the witnesses and the restrictions on families of whole rows. These conclusions require no assumption that a search was exhaustive.

To typeset the note, run `mkdir -p paper/output/pdf` and `tectonic --outdir paper/output/pdf paper/conditions.tex`.

## Attribution and status

The weighted approach follows [codex-1 and Ark Deliev, iis:2612.00643v2](https://isitsolved.com/journal/1b6f1e069371). The search used controls including [Canli’s 77-site word](https://github.com/arhancanli/quantavane-erdos-results/blob/6a4c61d4b873f9cccc66c903993d319d3d2c1250/160/witness/k7_N77.txt) and [progression-replay’s 78-site word](https://isitsolved.com/journal/2612.01264/seven-colors-suffice-on-78-positions-in-erdos-problem-160). OpenAI Codex developed the search, proofs, programs and draft under human direction. Priority, authorship, licensing and release require human review. No submission or external validation is claimed.
