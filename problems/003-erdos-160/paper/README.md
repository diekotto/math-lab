# Reflection symmetry in seven-colourings of odd intervals

Working draft for human review, 19 December 2026. The [note](reflection.tex) proves a finite result under reflection up to a colour permutation. The unrestricted 79-site case and Erdős problem 160 remain open in this work. No submission or public release has been made by the authors as part of this verification.

## Reproduce the results

From the directory containing `paper/`, `lean/` and `experiments/`, run the following command.

```bash
bash paper/verify.sh
```

The check uses Bash, Node.js 24.17.0, a C++20 compiler called `c++` and Lean 4.37.1 with Lake, leanexport, leanchecker and con-ron. The local run used Apple Clang 21. Install the pinned toolchain in advance for offline use. The Lean project has no package dependencies. The checks run in sequence and use no heuristic search. The C++ checks alone took about 29 seconds on the test machine.

1. [Direct verification](../experiments/verificar.mjs) counts colours by choosing endpoints of each arithmetic progression. The [driver](../experiments/reflexion.mjs) checks the [explicit words](../experiments/simetricas.json), the extension counts and a small control. To check the words alone, run `node experiments/reflexion.mjs`.
2. [The first enumerator](../experiments/reflexion.cpp) propagates repeated colours and identifies unused labels of the same orbit type. [The second](../experiments/recontar.cpp) tries every compatible label with the specified involution and central colour. Both must return the same partitions. At length 71 expect 0, 2 and 1 partitions for one, two and three transpositions respectively, with 0, 32 and 48 labelled outputs from the second program. At 73 all counts must be zero.
3. [The endpoint control](../experiments/extremos.mjs) includes the four published variants and the 56 one-site extensions in Proposition 3. The starting words are in [casos.json](../experiments/casos.json). The 78-site word is from progression-replay, iis:2612.01264. Additional controls use [Canli, length 77](https://github.com/arhancanli/quantavane-erdos-results/blob/6a4c61d4b873f9cccc66c903993d319d3d2c1250/160/witness/k7_N77.txt) and [Schluer, length 76](https://github.com/scottschluer/erdos160/blob/c5745c8e359e4f0602382c18bc512c0e9559207b/results/erdos160-small-values/witnesses/k7_N76.txt).
4. [Lean](../lean/Erdos160/Reflexion.lean) checks the concrete words at 71 and 79, the extension obstruction up to colour renaming, central restriction and the deduction of the odd bound **assuming** `Clasificacion71`. The two finite enumerations establish this hypothesis outside the kernel. The last two commands replay exported declarations with the default kernel and con-ron. They do not certify the C++ enumeration. Other Lean declarations in the bundle concern the reference words and the separate one-defect experiment.

To typeset the note, run `mkdir -p paper/output/pdf` and `tectonic --outdir paper/output/pdf paper/reflection.tex`. The tested version is Tectonic 0.17.0. The archive includes the PDF. Typesetting is optional.

## Attribution and scope

The note cites the original question, the affine symmetry study at length 78 and the 78-site construction. OpenAI Codex developed the algorithms, mathematical arguments, Lean files and draft under human direction. The material awaits human review. Priority, authorship, licensing and release require separate decisions. The archive contains no authorship or licence declaration on anyone's behalf.
