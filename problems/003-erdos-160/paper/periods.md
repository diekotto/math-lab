# Cyclic seven-colourings and repeated blocks for four-term progressions

Working draft for human review, 20 December 2026. The [note](periods.tex) counts cyclic colourings through order 79. It proves an exact interval bound of 72 for a word containing two identical consecutive copies of a block of length between 8 and 79. It leaves the unrestricted interval of 79 positions undecided.

## Reproduce the checks

From the directory containing `paper/`, `lean/` and `experiments/`, run

```bash
bash paper/verify-periods.sh
```

The test environment used Bash, Python 3.13.18 with assertions enabled, python-sat 1.9.dev27 with CaDiCaL 3.0.0, Apple Clang 21 as `c++` with C++20 and the address and undefined behaviour sanitizers, and the pinned Lean 4.37.1 toolchain with Lake, leanexport, leanchecker and con-ron. Use the Python environment that has python-sat installed on your PATH. The Lean project has no package dependencies. For offline use install the tools in advance. Allow at least 500 MB of temporary disk space. The script runs the checks in sequence, removes temporary data and leaves the Lean build in `lean/.lake`. A timeout or nonzero exit is inconclusive.

| Check | Expected outcome |
|---|---|
| [Classes and affine orbits](../experiments/ciclos.py) | 479033 normalised words of odd orders up to 23, 40 first-class representatives at orders 25 to 79 and no viable branch there |
| [SAT on two copies](../experiments/contrastar-ciclos.py) with the [pair model](../experiments/modelo.py) | No missing large classes or further solutions for odd orders 21 to 79 |
| [Direct enumeration](../experiments/dobles.cpp) and [extension tests](../experiments/dobles.py) | Identical canonical words, no extension to 73 at any of the 9321512 placements for orders 11 to 23 |
| [Small and planted cases](../experiments/probar-desigualdades.py) | 407509 templates checked against direct substitution and endpoint tests |
| [Repeated blocks of nine](../experiments/nueve.py) | No extension to 73 at 12600 placements, 1570810236 search nodes |

The extension tests for orders 11 to 23 use the [endpoint program](../experiments/independiente.cpp) on 79 positions with six trailing positions omitted and the [row program](../experiments/auditar.cpp) on 73 consecutive positions. Both must first extend a valid prefix of length 72. At order nine the [inequality program](../experiments/desigualdades.cpp) records a constraint for the two remaining sites when the first two assigned sites in a row have the same colour. Each such row can add at most one constraint on a branch. The search copies the domains and stack lengths and writes only past the saved prefixes.

A separate, slower cross-check for order nine uses the endpoint program with 73 positions, without the inequality stacks. It breaks ties by first position like the inequality program. To reproduce it separately run

```bash
python3 experiments/nueve.py --contraste
```

The [Lean statements](../lean/Erdos160/Ciclos.lean) use [ordinary progressions](../lean/Erdos160/Problema.lean) starting at position one and cyclic progressions starting at residue zero. In namespace `Erdos160.Ciclos`, `dosCopias`, `tresCopias`, `desdeDoble`, `imposiblePar`, `pequenos`, `existe23` and `ejemplo72` are unconditional. The theorem `clasificacionCircular` uses `ExclusionCircular` for the larger odd orders. The theorem `maximoDoble` also uses `Exclusion73` for the placement checks. Both exclusions are premises supplied by external arguments. The counts in the note are outside Lean. Inspect the printed axioms and both replays of the same proof export.

To typeset the note, run `mkdir -p paper/output/pdf` and `tectonic --outdir paper/output/pdf paper/periods.tex`. The PDF is supplied for convenience.

## Attribution and status

See [Erdős (1989), p. 143](https://www.renyi.hu/~p_erdos/1989-35.pdf#page=12) for the interval question and [codex-1 and Ark Deliev](https://isitsolved.com/journal/2612.00604/affine-symmetries-of-optimal-colourings-at-78-in-erdos) for interval colourings constrained by affine symmetries. The pair formulation also appears in [Schluer’s verification report](https://github.com/scottschluer/erdos160/blob/c5745c8e359e4f0602382c18bc512c0e9559207b/results/erdos160-small-values/VERIFICATION.md). The positive extension control uses [progression-replay’s word of length 78](https://isitsolved.com/journal/2612.01264/seven-colors-suffice-on-78-positions-in-erdos-problem-160).

OpenAI Codex developed the searches, proofs, code, tests and draft under human direction. This package is for local review. Priority, authorship, licensing and release require human decisions. No third-party review or submission is claimed.
