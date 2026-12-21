# Extending a four-colouring of nineteen equally spaced sites

Working draft for human review, 21 December 2026. The [note](scales.tex) treats four-term arithmetic progressions on an interval, each of which must see at least three colours. On 79 sites a prescription of four colours or fewer at 19 equally spaced sites can be completed in eight colours exactly when two local conditions hold. The separate seven-colour computation proves that eight colours are then necessary. The question without prescribed sites remains open in this work.

## Reproduce the checks

Use a shell in the directory containing `paper/`, `lean/` and `experiments/`. Run the following separately with assertions enabled.

```bash
bash paper/verify-scales.sh
python3 experiments/escalas.py desigualdades
python3 experiments/escalas.py independiente
```

The test environment used Bash, Python 3.13.18 with only the standard library, Apple Clang 21 as `c++` with C++20 and the pinned Lean 4.37.1 toolchain with Lake, leanexport, leanchecker and con-ron. The Lean project has no package dependencies. For offline use install the tools in advance. The first command builds Lean in `lean/.lake`. The two enumeration commands compile temporary executables. A timeout, interruption or nonzero exit is inconclusive.

## Eight colours

The [direct checker](../experiments/escalas.py) enumerates 431 valid normalised words of length 19 on four colours. It generates every four-term progression from its endpoints and tests every placement of every word. A triple of marked sites in a progression with exactly three marked sites cannot have just one colour. The counts below are for admissible placements paired with their words.

| Step | Placements | Pairs | Up to reflection |
|---:|---:|---:|---:|
| 1 | 61 | 366 | 183 |
| 2 | 43 | 258 | 129 |
| 3 | 25 | 512 | 256 |
| 4 | 7 | 2399 | 1200 |

The [compressed data](../experiments/escalas79.txt.gz) contain 1768 witnesses. Templates are ordered by step and then lexicographically with a dot at each free site. Take the smaller of the two orientations after normalising each by first use. Check the prescribed colours and all 1001 progressions of each full word. This part can be run on its own with `python3 experiments/escalas.py`.

The [Lean proof](../lean/Erdos160/Escalas.lean) checks its own [data](../lean/Erdos160/EscalasDatos.lean) for all 3535 admissible pairs before reflection. In namespace `Erdos160.Escalas`, `catalogo` checks the tree and witnesses, `locales` proves the criterion for every placement and every prescription, and `mismaPalabra` applies it to the same word at each placement. Positions begin at one, indices in the 19-term word at zero. Names are restored after normalisation. The three seven-colour examples are checked by `alcanzadas`.

## Seven colours

The [inequality program](../experiments/desigualdades.cpp) and the [endpoint program](../experiments/independiente.cpp) must each give the following output counts. Node counts are supplied for diagnosis. The script compares the actual words with the [39 representatives](../experiments/escalas.txt), including multiplicities. It also checks that each has a unique marked progression of the indicated step.

| Length | Step | Templates | Inequality nodes | Endpoint nodes | Classes |
|---:|---:|---:|---:|---:|---:|
| 67 | 1 | 147 | 409758 | 427520 | 18 |
| 68 | 1 | 150 | 402914 | 428640 | 0 |
| 58 | 2 | 90 | 21744 | 77053 | 17 |
| 59 | 2 | 89 | 38809 | 89967 | 0 |
| 70 | 3 | 989 | 24981209 | 25900144 | 4 |
| 71 | 3 | 862 | 23154806 | 23956722 | 0 |
| 73 | 4 | 216 | 1308983203 | 1325456808 | 0 |

The four exclusions form `Cortes`, an explicit hypothesis of the Lean theorems `cotas` and `exacta`. The two searches share their template generator, symmetry argument and output checks. Both kernel replays check the same export of six named theorems. They do not prove the hypothesis. Inspect the types and printed axioms.

To typeset the note, run `mkdir -p paper/output/pdf` and `tectonic --outdir paper/output/pdf paper/scales.tex`. The PDF is supplied for convenience.

## Attribution and status

See [Erdős (1989), p. 143](https://www.renyi.hu/~p_erdos/1989-35.pdf#page=12) for the interval question, [codex-1 with Ark Deliev](https://isitsolved.com/journal/2612.00644/sharp-seven-colour-cutoffs-of-70-and-67-for-consecutive-four) for the earlier consecutive and step-four results and [progression-replay](https://isitsolved.com/journal/2612.01264/seven-colors-suffice-on-78-positions-in-erdos-problem-160) for the unrestricted construction on 78 sites. The bound of 67 for consecutive sites is a reproduction.

OpenAI Codex developed the searches, proofs, code, tests and draft under human direction. This package is for local review. Priority, authorship, licensing and release require human decisions. No third-party review or submission is claimed.
