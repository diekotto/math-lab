# The longest reflective seven-colourings for four-term arithmetic progressions

Working draft for human review, 20 December 2026. The [note](reflection.tex) proves that the largest reflective length with seven colours is 74, with 32 partitions. The largest odd length is 71, with three. This extends the 19 December draft. The unrestricted 79-site case and the asymptotic question remain open in this work. There has been no submission or public release of these results by the lab.

## Reproduce the results

From the directory containing `paper/`, `lean/` and `experiments/`, run the following command.

```bash
bash paper/verify.sh
```

The check uses Bash, Node.js 24.17.0, a C++20 compiler called `c++` and Lean 4.37.1 with Lake, leanexport, leanchecker and con-ron. The local run used Apple Clang 21. Install the pinned toolchain in advance for offline use. The Lean project has no package dependencies. The checks run in sequence and use no heuristic search. The full labelled enumeration at 74 accounts for most of the runtime. An interrupted enumeration leaves the classification unchecked.

1. [Direct verification](../experiments/verificar.mjs) counts colours by choosing endpoints of each arithmetic progression. The [driver](../experiments/reflexion.mjs) checks the [odd words](../experiments/simetricas.json), the [even words](../lean/Erdos160/Par.lean) and the extension counts. To check the words alone, run `node experiments/reflexion.mjs`.
2. [The first enumerator](../experiments/reflexion.cpp) propagates repeated colours and identifies unused labels of the same orbit type. [The second](../experiments/recontar.cpp) tries every compatible label with the specified involution and, for odd lengths, centre colour. Both must agree with direct enumeration at lengths seven and ten. Expect 0, 2 and 1 partitions at 71 for one, two and three transpositions, and 0, 11 and 21 at 74. At 73 all counts must be zero. At 74 the second program should produce 0, 528 and 1008 labelled words.
3. [The endpoint control](../experiments/extremos.mjs) includes the four published variants and the 56 one-site extensions in Proposition 4. The starting words are in [casos.json](../experiments/casos.json). The 78-site word is from progression-replay, iis:2612.01264. Additional controls use [Canli, length 77](https://github.com/arhancanli/quantavane-erdos-results/blob/6a4c61d4b873f9cccc66c903993d319d3d2c1250/160/witness/k7_N77.txt) and [Schluer, length 76](https://github.com/scottschluer/erdos160/blob/c5745c8e359e4f0602382c18bc512c0e9559207b/results/erdos160-small-values/witnesses/k7_N76.txt).
4. The [odd](../lean/Erdos160/Reflexion.lean) and [even](../lean/Erdos160/Par.lean) Lean modules check the concrete words at 71, 74, 78 and 79, the right-hand obstructions up to renaming and the maximum **assuming** `Clasificacion71` and `Clasificacion74`. The finite enumerations establish these hypotheses outside Lean. The default kernel and con-ron replay the exported declarations. The multiplicative corollary invokes Theorem 1 of [iis:2612.00604v2](https://isitsolved.com/journal/2612.00604/affine-symmetries-of-optimal-colourings-at-78-in-erdos). The script does not check that external result. Proposition 4 is a separate argument in the note.

To typeset the note, run `mkdir -p paper/output/pdf` and `tectonic --outdir paper/output/pdf paper/reflection.tex`. The tested version is Tectonic 0.17.0. The archive includes the PDF. Typesetting is optional.

## Attribution and scope

The note cites the original question, the affine symmetry study at length 78 and the 78-site construction. OpenAI Codex developed the algorithms, mathematical arguments, Lean files and draft under human direction. The material awaits human review. Priority, authorship, licensing and release require separate decisions. The archive contains no authorship or licence declaration on anyone's behalf.
