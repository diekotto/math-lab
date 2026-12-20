# One missing position in Erdős problem 160

20 December 2026. Working draft for human review. The [note](holes.tex) determines the minimum palette after every single deletion through length 79. It also classifies the longest six-colour words with one gap and the longest seven-colour words with a singleton. The uninterrupted interval of length 79 remains undecided by these results.

## Reproduction

Start in the directory containing `paper/`, `lean/` and `experiments/`. The following [script](verify-holes.sh) runs the witness checks, builds the relevant Lean modules and replays the exported declarations with leanchecker and con-ron. It uses the supplied catalogues.

```bash
bash paper/verify-holes.sh
```

Four separate computations reconstruct the search results. Run each command on its own with assertions enabled and check for successful completion. The first two generate the 93 classes from scratch via five fixed gaps. The other two check the 29 smaller exclusions directly and regenerate the two additional regions of the six-colour table. Timing out does not count as verifying an exclusion.

```bash
python3 experiments/ausencias.py desigualdades
python3 experiments/ausencias.py auditar
python3 experiments/fronteras.py desigualdades
python3 experiments/fronteras.py auditar
```

The Python scripts compile the two C++20 programs into temporary directories and use up to three concurrent workers for the first problem and two for the second. Tested with Python 3.9.6, Apple Clang 21 as `c++`, Bash, Node.js 24.17.0, Lean 4.37.1 with Lake, leanexport, leanchecker and con-ron. Only the standard libraries are used. Preinstall the pinned Lean toolchain for offline verification. To rebuild the PDF, run `tectonic --outdir paper/output/pdf paper/holes.tex` with Tectonic 0.17.0 and the TeX resources available.

## Trust boundary

- [Fronteras.lean](../lean/Erdos160/Fronteras.lean) encodes each witness as two side lengths and a decimal integer. Pad with leading zeros to the sum of the lengths plus one. Ignore the zero at the gap. Theorem `suficiente` checks the upper bounds unconditionally. Theorems `criterio` and `clasificar` take the 48 exclusions in `Exclusiones` as an explicit premise. [SinUnPunto.lean](../lean/Erdos160/SinUnPunto.lean) supplies all 79 seven-colour witnesses.
- [Ausencias.lean](../lean/Erdos160/Ausencias.lean) encodes the ten classes of length 60 using 6 for the gap, and the five classes of length 59 using 6 as the singleton. Theorems `tope` and `dosEn59` use explicit catalogue completeness hypotheses. [Hueco.lean](../lean/Erdos160/Hueco.lean) gives the admissibility predicate on the original positions.
- [ausencias.py](../experiments/ausencias.py) checks the [93 classes](../experiments/huecos59.txt) and three shared regions. [fronteras.py](../experiments/fronteras.py) checks the other two regions, reconstructs the exclusions and checks their coverage. [desigualdades.cpp](../experiments/desigualdades.cpp) propagates inequalities from equal pairs. [auditar.cpp](../experiments/auditar.cpp) works with endpoints and the number of colours still possible. Both executions are required to reproduce the cross-check. The Lean kernels do not run either enumerator.
- [ausencias.mjs](../experiments/ausencias.mjs) independently recomputes the extensions, the singleton tests and all 70 failed further extensions. [fronteras.mjs](../experiments/fronteras.mjs) reconstructs all 3,160 witnesses. [omisiones.mjs](../experiments/omisiones.mjs) checks the full seven-colour deletion family. All use one-based coordinates.

## Status

OpenAI Codex developed the code, computations, proofs and draft under human direction. Authors, licence, novelty and any submission require human review. The package does not establish priority or external acceptance.
