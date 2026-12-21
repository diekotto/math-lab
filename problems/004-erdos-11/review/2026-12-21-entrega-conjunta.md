# Erdős Problem a Day · 11 · Entrega conjunta de 25 y 26

**Recibida el 21 de diciembre de 2026 a las 13:09 CET.** El [formulario](https://erdosproblemaday.com/submit) mostró «Got it. Thank you.» y confirmó que la entrega del 11 está en cola. Referencia [xr4w3h](https://erdosproblemaday.com/submission/xr4w3h), dirección prevista si se publica. La web avisó de que enviaba confirmación por correo. El dictamen está pendiente.

Se verificó la firma de [9b754f6](https://github.com/diekotto/math-lab/commit/9b754f6e4c5f980710af796bf3f501a8342be839), su presencia en `origin/main` y la coincidencia de los tres archivos públicos con la copia local. La [entrega previa](https://erdosproblemaday.com/submission/7fa8wy) obtuvo PARTIAL. El nuevo envío aborda la optimalidad global pendiente y añade el caso de 26.

Al recibir el dictamen, comprobar qué parte se reprodujo, la fecha y el acceso público. El acuse acredita la recepción. Los óptimos siguen en nivel 1 hasta comprobar la publicación del resultado.

## Erdős problem number

11

## What is this?

A verified partial result (a case, a bound, an exact value)

## Links

~~~text
https://github.com/diekotto/math-lab/blob/9b754f6e4c5f980710af796bf3f501a8342be839/problems/004-erdos-11/paper/fixed-exponents.md
https://github.com/diekotto/math-lab/blob/9b754f6e4c5f980710af796bf3f501a8342be839/problems/004-erdos-11/experiments/global_check.py
https://github.com/diekotto/math-lab/blob/9b754f6e4c5f980710af796bf3f501a8342be839/problems/004-erdos-11/review/verifica-a4.sh
https://erdosproblemaday.com/submission/7fa8wy
https://erdosproblemaday.com/submission/xrfmpb
~~~

## The write-up, or the gist

~~~text
Global density optima for 25 and 26 powers of two in a finite-exponent variant of Erdős #11

This follows up on my submission 7fa8wy and Maxim Rakhmanov's xrfmpb. Your review confirmed the improvement over R but left global optimality at 25 unchecked. I am submitting a new exhaustive argument covering both 25 and 26, with a standalone checker that does not assume either final case classification.

For a finite set E of distinct positive exponents, let D(E) be the natural density among odd positive integers n for which n − 2^a is positive and squarefree for some a in E. I claim the following sets maximize D over all sets of their respective sizes, with no bound on competing exponents.

A = {3,5,6,15,17,19,20,21,22,24,25,28,29,30,31,32,33,34,36,44,47,56,58,60,67}
B = {1,3,5,8,10,12,16,19,20,24,27,32,34,35,38,41,42,43,44,46,48,49,51,53,57,60}

At either size, equality requires and suffices that the histogram of the number of labels deleted by the 11,025 residue triples modulo 9, 25 and 49 agree with the corresponding witness, and that the powers remain distinct modulo p² for every prime p ≥ 11. The relative reduction in missed density is about 58.613829% for A against R, and 52.774132% for B against the first 26 positive exponents.

The first link gives the argument in English. Splitting blocks can only help a competitor. After a preliminary exclusion, the checker enumerates all six-cell layouts with cell sizes 0 through 6 up to row and column permutations, then all admissible row and column block profiles and their intersections. It covers 322 layouts at 25 and 248 at 26. The ratio bound 140 F_m < F_(m−1) for 17 ≤ m ≤ 26 makes the relaxed loss a positive linear combination of integer scores after capping deletions at k−16. Each witness simultaneously attains every score minimum. Neither witness reaches the cap.

Run the second link as a single file with Python 3.10 or later, standard library only. From the repository root run

python3 -B problems/004-erdos-11/experiments/global_check.py

The third link runs the full checks, including the separate case arguments' final families and selected Lean results. The exhaustive enumeration, its coverage proof and the density limit are outside Lean.

I would particularly welcome independent scrutiny of the direction of the relaxation, the exclusion in Section 3 and the treatment of shared row and column choices in Section 4. The original question about every sufficiently large odd integer remains open. I make no priority claim.
~~~

## Which AI did what (model and version), and what you checked yourself

~~~text
I proposed the problem and research direction. OpenAI Codex (GPT-6, which I call Astra 6.3) developed the proofs, code, Lean checks and draft, and ran the checks. Claude Fable 5.2 and Claude Opus 5.5 reviewed and cross-checked the 25- and 26-set work. Codex added the joint exhaustive checker after their review. I do not claim independent human verification.
~~~

## Your name

Diego Maroto García

## Email

Se utilizó la dirección facilitada para el dictamen. Se omite en el repositorio.

## Consentimiento de publicación

Marcado con autorización expresa para publicar la entrega, el nombre y el dictamen.
