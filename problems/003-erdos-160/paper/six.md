# Six colours on 53 positions

Working draft for human review, 20 December 2026. The [note](six.tex) classifies extremal six-colourings for Erdős problem 160, studies extensions with a seventh colour and gives optimal adaptive and fixed equality tests. The known six-colour maximum is due to the work cited in the note. Seven colours on all 79 positions remain undecided.

## Reproduction

From the directory containing `paper/`, `lean/` and `experiments/`, run

```bash
python3 experiments/seis.py
python3 experiments/preguntas.py
```

These quick checks read the 198 words and certificates directly from the Lean sources. They check all words, repeat the extensions in two orders, reconstruct the binary tree, test the 22 comparisons and verify the integer lower bound. They do not prove that the catalogue is complete.

For a full replay including both independent enumerations and the formal checks, use the [script](verify-six.sh).

```bash
bash paper/verify-six.sh
```

The tested tools are Bash, Python 3.9.6 with assertions enabled, Apple Clang 21 as `c++` with C++20, Lean 4.37.1 with Lake, leanexport, leanchecker and con-ron. The Python and Lean files use their standard libraries only. Preinstall the pinned Lean toolchain for offline use. The full script runs on one worker. To typeset the note again, run `tectonic --outdir paper/output/pdf paper/six.tex` with Tectonic 0.17.0.

## What to inspect

1. [seis.py](../experiments/seis.py) compares the full sorted sets after renaming by first appearance. [desigualdades.cpp](../experiments/desigualdades.cpp) propagates inequalities from a fixed central block. [auditar.cpp](../experiments/auditar.cpp) starts without any assigned colours and reads rows by their endpoints. Both enumerate the known smaller cases first. Search logs and solver output are unnecessary.
2. [Seis.lean](../lean/Erdos160/Seis.lean) encodes the words as decimal integers in `datos`. Pad to 53 digits on the left. Theorems `colorea53`, `sinUna`, `hasta58` and `alcanza58` concern concrete data. For arbitrary inputs, `maximoSeis`, `unica58`, `maximoTramo` and `todoTramo` take the **explicit premise** `Exhaustiva datos`. The two C++ enumerations supply the evidence for that premise outside Lean.
3. [Preguntas.lean](../lean/Erdos160/Preguntas.lean) proves `alMenos198` and `alMenos99` and the two query optima `adaptativas` and `prefijadas` for the displayed catalogue without that premise. Theorem `minimos` extends the optima to all valid inputs given completeness. [preguntas.py](../experiments/preguntas.py) uses one-based positions and zero-based catalogue indices, as in the note. The test selection and weights are verified without a numerical optimizer.
4. The two Lean checkers replay the exported declarations. They do not verify the enumerators. See [Problema.lean](../lean/Erdos160/Problema.lean) for the positive-step predicate and [Controles.lean](../lean/Erdos160/Controles.lean) for the earlier 78-position example and the eight-colour control at 79.

## Status

OpenAI Codex developed the proofs, code, experiments and draft under human direction. Authors, licence and submission are pending human approval. These computations do not establish priority, peer review or acceptance.
