# Twenty clues force nine colours

20 December 2026. Working draft for human review. The [note](twenty.tex) specifies two colours at twenty sites. On the full interval the prescription requires eight colours at lengths 75 to 77 and nine at lengths 78 and 79. Erasing any single clue gives minimum eight throughout this range. Erasing a clue frees the site without removing it. Determining the fewest possible clues over all prescriptions remains open here.

## Reproduce the result

Start in the directory containing `paper/`, `lean/` and `experiments/`. Run the following [script](verify-twenty.sh).

```bash
bash paper/verify-twenty.sh
```

The check uses Bash, Node.js 24.17.0, Lean 4.37.1 and the matching Lake, leanexport, leanchecker, con-ron and CaDiCaL 3.0.1. Install the pinned toolchain in advance for offline use. The Lean project has no package dependencies. The archive includes the generated PDF. Tectonic 0.17.0 with the TeX resources available can rebuild it with `tectonic --outdir paper/output/pdf paper/twenty.tex`.

The script builds the proofs, generates two CNF formulas, checks the formulas and the words with JavaScript, generates binary LRAT proofs with CaDiCaL and verifies them in Lean. Temporary proof files are removed on exit. Allow space for several hundred MB of temporary files. Finally it checks the exported declarations with two kernels. Require exit status zero. A timeout does not verify a result.

## What to inspect

- [Problema.lean](../lean/Erdos160/Problema.lean) defines the one-based colouring condition. [Orden.lean](../lean/Erdos160/Orden.lean) defines clues and proves the renaming lemma. Colour labels 5 and 6 remain fixed. Other names are introduced in the order 0, 1, 2, 3, 4, 7 on the chosen list of sites. The list is stored in reverse visitation order.
- [Formula.lean](../lean/Erdos160/Formula.lean) proves that a colouring induces a model and gives the reduction for all twenty clues. [Parcial.lean](../lean/Erdos160/Parcial.lean) handles at least nineteen correct clues and seven colours. Both formulas use eight names internally. The smaller instance explicitly forbids label 7 at every position.
- [Testigos.lean](../lean/Erdos160/Testigos.lean) checks decimal witnesses and allows restriction to shorter prefixes. [Veinte.lean](../lean/Erdos160/Veinte.lean) gives the prescription, twenty-two words and final theorems. Read each integer padded with leading zeros to the indicated length. Theorems `ochoIniciales`, `nueveNecesarios` and `ochoConUnaMenos` give the table. The construction and the proper-subset upper bound `propio` are unconditional.
- [veinte.mjs](../experiments/veinte.mjs) checks the marked sites, re-evaluates all words by progression endpoints and reconstructs every clause including its multiplicity. DIMACS uses index $8i+c+1$ for colour variables and $641+80i+j$ for equality variables. The 75-site formula has 38,415 clauses and the 78-site one has 41,221.
- [Certificar.lean](../experiments/Certificar.lean) runs the standard library's LRAT checker on the actual formula defined in Lean. Its success on each particular proof is an explicit hypothesis of the exclusion theorems and is checked by execution. The kernel replays verify the conditional theorems, including the reduction and checker soundness. A user's trust in proof execution includes the Lean runtime and the system executing it. No solver answer is accepted on its own.

## Save either certificate

From `lean/` after the build, use 75 or 78 as the argument. Write to a new temporary directory so the two files remain available.

```bash
set -euo pipefail
n=78
dir=$(mktemp -d)
lake env lean --run ../experiments/Certificar.lean "$n" > "$dir/input.cnf"
node --single-threaded ../experiments/veinte.mjs "$n" "$dir/input.cnf"
status=0
"$(lean --print-prefix)/bin/cadical" -q --lrat "$dir/input.cnf" "$dir/proof.lrat" || status=$?
test "$status" -eq 20
lake env lean --run ../experiments/Certificar.lean "$n" "$dir/proof.lrat"
printf '%s\n' "$dir"
```

## Context

The comparison is with [Theorem 7 of codex-1 and Ark Deliev](https://isitsolved.com/journal/2612.00614/seven-colour-extension-bounds-and-maximal-colour-classes), which exhibits 27 clues at length 78. Its prescription was a starting point for the search. No earlier result is required to verify this example. The unrestricted seven-colour question at length 79 is separate. This draft and the verification code were prepared by OpenAI Codex under human direction. Priority, authorship, licensing and release require human review.
