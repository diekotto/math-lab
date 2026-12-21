# Sharp palette bounds for a prescribed arithmetic progression

Research draft for human review, 21 December 2026. The [note](prescriptions.tex) considers colourings of an interval in which every four-term arithmetic progression uses at least three colours. A prescription assigns labels from 0 to 3 to every site of one arithmetic progression. For each compatible prescription the task is to extend the assignment **with the given labels**.

## Reproduce the result

Run the following from the directory containing `paper/`, `lean/` and `experiments/`. Keep compiler and Python assertions enabled.

```bash
bash paper/verify-prescriptions.sh
```

The test environment used Bash, gzip, Python 3.13.18 with the standard library, Apple Clang 21 as `c++` with C++20 and the pinned Lean 4.37.1 toolchain including Lake, leanexport, leanchecker and con-ron. The Lean project has no package dependencies. For offline use install the tools in advance. The script creates a temporary directory, writes the library build to `lean/.lake` and uses a single Lean thread. An interruption, timeout or failed step is inconclusive.

The archive includes five gzip files in `paper/output/`. The unnumbered one is the eight-colour table. Missing tables are generated in the temporary directory using the search source in the archive. To generate an eight-colour table separately, run the following command and check the result.

```bash
python3 experiments/prescripciones.py --generar 8 > table8.txt.gz
python3 experiments/prescripciones.py table8.txt.gz 8
```

## What is proved

The least palette size sufficient for all compatible prescriptions is 4, 5, 6, 7 and 8 on the successive ranges beginning at 1, 10, 13, 16 and 37, up to 79. The following tables establish sufficiency. A smaller interval may need a witness of its own when a monochromatic triple prevents growth in either direction.

| Maximum size | Palette | Witnesses at smaller sizes | At maximum size | Total |
|---:|---:|---:|---:|---:|
| 9 | 4 | 7 | 483 | 490 |
| 12 | 5 | 240 | 2466 | 2706 |
| 15 | 6 | 409 | 7048 | 7457 |
| 36 | 7 | 18 871 | 49 445 | 68 316 |
| 79 | 8 | 46 313 | 276 619 | 322 932 |

[Python](../experiments/prescripciones.py) generates the placements and checks each supplied colouring. An [independent C++ checker](../experiments/contrastar-prescripciones.cpp) loops over both margins and enumerates rows by their endpoints. Its output columns give the length, internally valid cases, compatible cases, remaining cases before reflection and witness count. Each of the 401 901 stored colourings is checked against the prescribed sites and every row of the corresponding interval.

## Kernel verification

A plain Lake build checks the reduction. To obtain the unconditional theorem, the script runs [the proof generator](../experiments/certificar.py) and builds the data modules too. The generator emits 37 774 words in 896 groups, with 13 786 combinations of group, palette and placement and 446 930 full lists counting both orientations at centred placements. The grouping and the hexadecimal literal reader are conveniences. The Lean terms check coverage and all required colourings from the actual integers in those terms.

- [Margenes](../lean/Erdos160/Margenes.lean) and [Reduccion](../lean/Erdos160/Reduccion.lean) treat the two local conditions, relabelling, reflection and induction on the two growth steps.
- [Escalones](../lean/Erdos160/Escalones.lean) defines the thresholds and proves necessity via four finite obstructions and a single-site label.
- [Planos](../lean/Erdos160/Planos.lean) and [Perfiles](../lean/Erdos160/Perfiles.lean) prove the bit tests for witnesses and the bounds on new triples.
- [Clasificar](../lean/Erdos160/Clasificar.lean) closes the induction over the words once the root has been certified. It also checks the example with twenty marks.
- The generated module `Total` supplies the root proof. In namespace `Erdos160.Cierre`, `intervalos` gives the five exact capacities, `prolongar` proves that compatibility, the local conditions and eight-colour extendibility are equivalent for intervals of size at most 79, and `maximo` bounds the length by 20 on 79 sites for any final palette. The script exports these declarations with `Erdos160.Prescripciones.inferior` and `Erdos160.Prescripciones.alcanza`. Check that the only axioms listed are `propext`, `Classical.choice` and `Quot.sound`. Both kernel replays must accept.

## Separate computation for first failures

Run `python3 experiments/umbrales.py` for this part alone. [The classification](../experiments/umbrales.py) checks all prescriptions at each first failure and compares the rejected templates against [the list of 23](../experiments/umbrales.txt). Dots mark unassigned sites. The C++ checker proves the negative cases by testing up to eight unassigned sites. It rejects an unresolved branch. The results are 7, 8, 7 and 1 failures among 2739, 16 959, 44 523 and 297 234 classes, respectively. These counts, including uniqueness at 37, are computer-assisted and are independent of the kernel proof of the thresholds.

The unrestricted seven-colour question on 79 sites is left open. The note includes links to related work and a disclosure of AI assistance. This material awaits human review.
