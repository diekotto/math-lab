# Colouring four-term progressions in finite sets of integers

[Six-page note](output/pdf/graphs.pdf) · [LaTeX source](graphs.tex) · [Verification script](verify-graphs.sh)

All progressions have four distinct terms and positive integral step. Keep original distances when a point is missing. In Theorem 1 there are no prescribed colours. In Theorem 2 every prescribed point has the same colour. The second construction is independent of the first.

## Reproduction

Run from the root of the archive.

```bash
bash paper/verify-graphs.sh
```

The check uses Bash, Python 3.10+ without optimisation, and the Lean 4.37.1 toolchain with Lake, leanexport, leanchecker and con-ron. The Python script has no third-party dependencies and the Lean project has no package dependencies. Install the toolchain before an offline check. The script builds the entry point `Erdos160.Union`, including all eight modules. The archive is a self-contained subset of the larger project. Use the specified build target.

The quick check `python3 experiments/realizar.py` matches all progressions to the private words up to length six. It then verifies the two words on p. 1, all three-colour assignments on twelve sites and the four-vertex projection. The six edge steps are 1, 23, 254, 22, 253 and 231. The set has 64 sites and 108 progressions. The 63 nonempty labelled subgraphs produce 1554 valid three-colour assignments in total.

## Mathematical checks

For Theorem 1, inspect `Admite` and `intervalos` in [Union.lean](../lean/Erdos160/Union.lean) in the namespace `Erdos160.Geometria`. The bound is expressed using the number of edges and degree bound. Follow the imports back through [Copias](../lean/Erdos160/Copias.lean), [Proyeccion](../lean/Erdos160/Proyeccion.lean), [Pieza](../lean/Erdos160/Pieza.lean), [Iguales](../lean/Erdos160/Iguales.lean), [Privadas](../lean/Erdos160/Privadas.lean) and [Ramsey](../lean/Erdos160/Ramsey.lean). The finite Ramsey and monochromatic corner proofs are included. The graph definition and Theorem 2 are in [Grafo.lean](../lean/Erdos160/Grafo.lean). Its main theorems are `tres`, `tresNecesarios`, `equivale` and `salto`.

The export requests 27 theorems. The declared axioms are limited to propositional extensionality, classical choice and quotient soundness. The two checkers run on the same export. These checks do not certify priority, publication or computational complexity classes. The effective algorithm, degree reduction, NP membership and standard graph hardness result are treated in the text. No external search certificate is needed for either representation theorem.

To rebuild the note with Tectonic 0.17.0 and its TeX resources, run `tectonic --outdir paper/output/pdf paper/graphs.tex`. The note and code were prepared by OpenAI Codex under human direction. Authorship, licensing and release require human review. The case of 79 consecutive integers remains separate.
