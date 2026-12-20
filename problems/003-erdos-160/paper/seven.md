# Seven free sites that force nine colours

20 December 2026. Working draft for human review. See the [two-page note](seven.tex) and the [formal proof](../lean/Erdos160/Siete.lean).

A colouring of the integers from 1 to $n$ must use at least three colours on every four-term arithmetic progression of positive step. A clue fixes one colour at a site. It does not prevent other sites from taking the same colour. Erasure frees that site and leaves it in the interval.

- With the first twenty clues the minimum is nine for every $n$ from 71 to 79.
- With the other twenty-two clues the minimum is nine for every $n$ from 63 to 79.
- In both cases every proper subset of the clues is consistent with eight colours in the same range. The eight-colour bound after erasure is an upper bound.

## How to verify

On page 1, check each pair of free sites against its two companions in the table. The four numbers must sort into a progression. The companions must both carry the colour in the subscript. Check that each free site occurs in at least one pair of each colour, using both the row and the column for that site. Repeat on page 2. This suffices for the two lower bounds.

To verify all claims including the 44 extension witnesses, start at the directory containing `paper`, `lean` and `experiments` and run

```bash
bash paper/verify-seven.sh
```

The check uses Bash, Node.js 24.17.0, Lean 4.37.1 and the matching Lake, leanexport, leanchecker and con-ron. The Lean project has no package dependencies. Install the pinned toolchain first for an offline run. The script must exit successfully after verifying the exported declarations with both kernels. There is no SAT, search or proof-checker execution hypothesis in the theorems.

For a faster independent check, run `node --single-threaded experiments/siete.mjs`. JavaScript reads the data from the source of the formal proof, verifies each pair by its four positions and checks all 44 words by enumerating the endpoints of each progression. The PDF is included in the archive. To rebuild with Tectonic 0.17.0 and its TeX resources available, run `tectonic --outdir paper/output/pdf paper/seven.tex`.

## Where to look

[Problema.lean](../lean/Erdos160/Problema.lean) defines the one-based colouring condition. [Orden.lean](../lean/Erdos160/Orden.lean) defines prescriptions. [Testigos.lean](../lean/Erdos160/Testigos.lean) verifies words of a specified length supplied as decimal numbers, adding leading zeros as necessary. [Siete.lean](../lean/Erdos160/Siete.lean) contains the two certificates, labelled by the shortest interval in each statement. Each row is a tuple of two free sites, the common colour of the other two, the start and the step. Theorems `Caso71.exacto` and `Caso63.exacto` give the precise thresholds. The two `propio` theorems give the upper bounds after erasure.

The comparison is with [Theorem 7 of codex-1 and Ark Deliev](https://isitsolved.com/journal/2612.00614/seven-colour-extension-bounds-and-maximal-colour-classes), giving a 27-clue example in 78. The smallest possible number over all two-colour prescriptions remains undetermined here. The unrestricted seven-colour question in 79 is separate. This draft and the verification code were prepared by OpenAI Codex under human direction. Priority, authorship, licensing and release require human review.
