# Cyclic seven-colourings and repeated blocks for four-term progressions

Working draft for human review, 21 December 2026. The [note](periods.tex) counts cyclic colourings through order 79. It proves an exact interval bound of 72 for a word containing two identical consecutive copies of a block of length between 6 and 79. It establishes that six is sharp, gives the maximum for each possible period from seven to 23, and classifies all 58 longest words up to colour permutations and reversal. It leaves the unrestricted interval of 79 positions undecided.

## Reproduce the checks

From the directory containing `paper/`, `lean/` and `experiments/`, run the three checks separately. The first includes the circular classification and the Lean export. The other two independently generate the maximal words and check the coverage hypothesis for every period in the table.

```bash
bash paper/verify-periods.sh
python3 experiments/dobles72.py desigualdades
python3 experiments/dobles72.py independiente
```

The test environment used Bash, Python 3.13.18 with assertions enabled, python-sat 1.9.dev27 with CaDiCaL 3.0.0, Apple Clang 21 as `c++` with C++20 and the address and undefined behaviour sanitizers, and the pinned Lean 4.37.1 toolchain with Lake, leanexport, leanchecker and con-ron. Use the Python environment that has python-sat installed on your PATH. The Lean project has no package dependencies. For offline use install the tools in advance. The extension programs use up to eight workers each. The shell script runs its checks in sequence and leaves the Lean build in `lean/.lake`. A timeout or nonzero exit is inconclusive.

| Check | Expected outcome |
|---|---|
| [Classes and affine orbits](../experiments/ciclos.py) | 479033 normalised words of odd orders up to 23, 40 first-class representatives at orders 25 to 79 and no viable branch there |
| [SAT on two copies](../experiments/contrastar-ciclos.py) with the [pair model](../experiments/modelo.py) | No missing large classes or further solutions for odd orders 21 to 79 |
| [Direct enumeration](../experiments/dobles.cpp) and [extension tests](../experiments/dobles.py) | Identical canonical words, no extension to 73 at any of the 9321512 placements for orders 11 to 23 |
| [Small and planted cases](../experiments/probar-desigualdades.py) | 407509 templates checked against direct substitution and endpoint tests |
| [Repeated blocks of nine](../experiments/nueve.py) | No extension to 73 at 12600 placements, 1570810236 search nodes |

The [maximal-word checks](../experiments/dobles72.py) must both match the [entire Lean table](../lean/Erdos160/Dobles.lean). Each entry is a decimal numeral, a block length and its first start in one-based indices. Restore leading zeros to the indicated maximum length. The runs compare the actual words with the table after normalising both orientations by first use and taking the lesser of the two. A digest alone does not determine success.

| Block length | 7 | 9 | 11 | 13 | 15 | 17 | 19 | 21 | 23 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Maximum length | 72 | 72 | 69 | 66 | 66 | 64 | 66 | 68 | 72 |
| Classes up to reversal | 11 | 9 | 2 | 4 | 5 | 19 | 75 | 16 | 38 |

At period seven, ten placements in 70 sites give 487 classes and then 127 and 11 after successive extensions. The final count covers all placements in 72 sites. At every other period the two searches enumerate at the stated maximum directly. Both programs reject any one-site extension of a listed word.

The separate exclusion tests at length 73 for orders 11 to 23 use the [endpoint program](../experiments/independiente.cpp) on 79 positions with six trailing positions omitted and the [row program](../experiments/auditar.cpp) on 73 consecutive positions. Both must first extend a valid prefix of length 72. At order nine the [inequality program](../experiments/desigualdades.cpp) records a constraint for the two remaining sites when the first two assigned sites in a row have the same colour. Each such row can add at most one constraint on a branch. The search copies the domains and stack lengths and writes only past the saved prefixes.

A separate, slower cross-check for order nine uses the endpoint program with 73 positions, without the inequality stacks. It breaks ties by first position like the inequality program. To reproduce it separately run

```bash
python3 experiments/nueve.py --contraste
```

The [Lean statements](../lean/Erdos160/Ciclos.lean) use [ordinary progressions](../lean/Erdos160/Problema.lean) starting at position one and cyclic progressions starting at residue zero. In namespace `Erdos160.Ciclos`, `dosCopias`, `tresCopias`, `desdeDoble`, `imposiblePar`, `pequenos`, `existe23` and `ejemplo72` are unconditional. The theorem `clasificacionCircular` uses `ExclusionCircular` for the larger odd orders. The theorem `maximoDoble` also uses `Exclusion73` for the placement checks. These are explicit hypotheses supplied by the external arguments.

In [Erdos160.Dobles](../lean/Erdos160/Dobles.lean), `cinco` proves validity of the length-73 example at period five. The declarations `distintas`, `invariantes`, `controles`, `ejemplos` and `alcanza` check the 179 representatives, their counts, 358 distinct orientations, the lack of extensions and attainment in each period. The signatures encode a length followed by 40 equality tests using the first and last 32 sites. The theorem `porPeriodo` uses only `Dobles.Catalogo` for completeness of the table. The theorems `maximo` and `umbral` also use `ExclusionCircular`. The external circular counts, the search logic and the equivalence of the two computations remain outside the kernel. Inspect the printed axioms and both replays of the same proof export.

To typeset the note, run `mkdir -p paper/output/pdf` and `tectonic --outdir paper/output/pdf paper/periods.tex`. The PDF is supplied for convenience.

## Attribution and status

See [Erdős (1989), p. 143](https://www.renyi.hu/~p_erdos/1989-35.pdf#page=12) for the interval question and [codex-1 and Ark Deliev](https://isitsolved.com/journal/2612.00604/affine-symmetries-of-optimal-colourings-at-78-in-erdos) for interval colourings constrained by affine symmetries. The pair formulation also appears in [Schluer’s verification report](https://github.com/scottschluer/erdos160/blob/c5745c8e359e4f0602382c18bc512c0e9559207b/results/erdos160-small-values/VERIFICATION.md). The positive extension control uses [progression-replay’s word of length 78](https://isitsolved.com/journal/2612.01264/seven-colors-suffice-on-78-positions-in-erdos-problem-160).

OpenAI Codex developed the searches, proofs, code, tests and draft under human direction. This package is for local review. Priority, authorship, licensing and release require human decisions. No third-party review or submission is claimed.
