# A rare colour in a window of 53 positions

Working draft for human review, 21 December 2026. The [note](singletons.tex) proves a sharp upper bound of 65 when a seven-colour word satisfying the four-term progression rule has a window of length 53 with at most one copy of a letter. It classifies the extremal words, gives optimal equality queries on them and implies a restriction on a hypothetical solution at 79. The unrestricted case at 79 remains undecided here.

## Quick reproduction

From the directory containing `paper/`, `lean/` and `experiments/`, run

```bash
bash paper/verify-singletons.sh
```

[The direct checker](../experiments/solitarias.py) reads the four words from Lean, checks their progressions, windows and possible one-letter extensions, then reconstructs the equality tests. The script runs both search codes on small cases with exhaustive controls. It builds the formalization, exports the selected theorems to leanchecker and calls con-ron in verified mode. The Lean project has a reduced root importing only the modules needed here.

## Independent enumerations

Use a fresh scratch directory for the two different methods. Both start from all oriented blocks of length eleven on six letters, distinguished up to renaming. They place that block at different sites. Each uses six workers. Run these commands separately, keeping the same directory. With GNU coreutils on macOS, `gtimeout -k 2 1700` before either Python command enforces a wall-clock limit of 1700 seconds. A timeout is inconclusive.

```bash
scratch=$(mktemp -d)
python3 experiments/dos-marcas.py desigualdades 53 "$scratch"
python3 experiments/dos-marcas.py auditar 53 "$scratch"
```

[The controller](../experiments/dos-marcas.py) compares the full files if an output already exists. In the output each line has a single 6 with index at least 27, starting from 1. The other six letters are renamed by first appearance. The expected number of lines is 1,195,625 with no duplicates. The SHA-256 digest of the sorted lines, each terminated by a newline, is `751d6abf6a2cc05209e2a0e41a6585fd0e00d73fb68f9c5e800d4879108ac67e`.

Next check the frequency statistics and run the two extension algorithms. The last step compares their output with the actual words checked by Lean.

```bash
python3 experiments/dos-marcas.py liberar 53 "$scratch" > "$scratch/levels.txt"
python3 experiments/solitarias.py "$scratch/levels.txt"
```

[The Python extension](../experiments/marca.py) checks new end rows and deduplicates all intermediate levels. [The C++ extension](../experiments/recortes.cpp) checks the initial words, then grows left before growing right. The first algorithm must reproduce the complete table on page 2. Both must produce exactly the four words at length 65 and no word at 66.

## Scope of verification

[The Lean proof](../lean/Erdos160/Solitarias.lean) isolates the assumption `Erdos160.Solitarias.Catalogo` for completeness with exactly one occurrence in a window of length 53 at length 65. The two enumerations and extension checks establish it externally. The absent case uses a sliding window and requires no further enumeration. [The equality-test proof](../lean/Erdos160/Comparaciones.lean) works on the eight readings unconditionally. Extending those answers to the entire extremal family uses completeness.

Tested with Python 3.13.18 with assertions enabled, Apple Clang 21 as `c++` in C++20 mode, Bash, Lean 4.37.1, Lake, leanexport, leanchecker and con-ron. The Python and Lean files use the standard libraries only. Preinstall the pinned Lean toolchain for offline use. To typeset the note, run `tectonic --outdir paper/output/pdf paper/singletons.tex` with Tectonic 0.17.0.

OpenAI Codex assisted with the mathematics, software, checks and text under human direction. Authors, licence and any submission require human approval. These computations establish no claim of priority or peer review.
