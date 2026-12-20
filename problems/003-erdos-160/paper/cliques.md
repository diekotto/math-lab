# Reproducing the two theorems on seven free sites

The note appears in [cliques.pdf](output/pdf/cliques.pdf). All progressions are ordinary four-term progressions with positive integral step. Prescribing two colours leaves both available at every free site.

## Full check

From the directory containing `paper`, `lean` and `experiments`, run

```bash
bash paper/verify-cliques.sh
```

Use Bash, Python 3.10 or later with assertions enabled, and a C++20 compiler supporting unsigned 128-bit integers. The Python code uses only the standard library. The project pins Lean 4.37.1 and needs that toolchain with Lake, leanexport, leanchecker and con-ron. The Lean project has no package dependencies. For an offline run install all tools first. The script runs the stages in sequence, with one Lean worker.

## Theorem 2 and the quick checks

The first command in the script, `python3 experiments/complementos.py`, checks the 18-clue data, the 62 maximal placements of minimal prescriptions and five small instances by brute force. On each line of [complementos.txt](../experiments/complementos.txt), x identifies the seven sites, a dot is another free site, and 5 and 6 are clues. The second word is a nine-colour extension. Maximal placement concerns adding sites at the two ends of the interval. This differs from maximality under adding clues.

The script then checks the Lean proof of Theorem 2, its table and its 19 colourings by reduction in the kernel. The [one-based definition](../lean/Erdos160/Problema.lean) is used in [the extension relation](../lean/Erdos160/Orden.lean). The file [Dieciocho.lean](../lean/Erdos160/Dieciocho.lean) contains the theorems `Caso69.exacto` and `Caso69.propio` in the namespace `Erdos160.Prescripcion.Siete`. The two independent kernel checks use an export that includes the pair argument. These claims have no search premise.

## Theorem 1

The final three commands can also be run separately.

```bash
python3 experiments/complementos.py complementos
python3 experiments/complementos.py componentes
python3 experiments/ampliar-marcas.py
```

The first two independently regenerate candidates, using assigned colours or equality components. They must reproduce the same 24 trimmed patterns after the shared minimality test. For each length the first table prints the number of minimal placements and the histogram of clue counts from 18 to 24. The final three columns count oriented seven-sets, eight-sets formed by two of them, and the largest number of candidate seven-sets in any such eight-set.

The last command checks uniqueness under superposition. Starting with the minimal cases, it enumerates all compatible prescriptions containing a seven-clique in two ways. It compares the totals and the full maximal families. It then finds and checks a nine-colour extension of every maximal prescription. The last table gives length, minimal count, total count, maximal count and largest number of clues. Expected totals are 396, 1,417,018 and 43,933. The finite enumeration is outside Lean. The local upper bound of nine is verified on actual words for all maximal prescriptions.

To rebuild the PDF, run `tectonic --outdir paper/output/pdf paper/cliques.tex` with Tectonic 0.17.0 and the necessary TeX resources. The note and code were prepared by OpenAI Codex under human direction. Priority, authorship, licensing and release require human review. The unrestricted seven-colour question in 79 is separate.
