# Erdős Problem a Day · 160 · Borrador de resultado parcial

21 de diciembre de 2026 · [Formulario](https://erdosproblemaday.com/submit) · [Guía, paso 6](https://erdosproblemaday.com/guide) · [Nota](../paper/subsets.md) · [Verificación local](2026-12-21-564.md)

**Entregado el 21 de diciembre de 2026 según confirmación del participante.** Pendiente de dictamen. Se conserva el borrador de preparación. La versión exacta enviada y el consentimiento de publicación no constan aquí. Al recibir respuesta, registrar el dictamen y, si se publica, comprobar el enlace y la fecha. Se mantiene el nivel 1.

La referencia [2] del borrador público usa el número del archivo fuente. El identificador de la revista es [iis:2612.00620v2](https://isitsolved.com/journal/2612.00620/seven-colours-suffice-for-any-358-four-term-progressions).

## Erdős problem number

160

## What is this?

A verified partial result (a case, a bound, an exact value)

## Links

~~~text
https://github.com/diekotto/math-lab/blob/1709b4b509fdcf39daf08efada053fc188f5ae67/problems/003-erdos-160/paper/subsets.md
https://github.com/diekotto/math-lab/blob/1709b4b509fdcf39daf08efada053fc188f5ae67/problems/003-erdos-160/paper/subsets.tex
https://github.com/diekotto/math-lab/blob/1709b4b509fdcf39daf08efada053fc188f5ae67/problems/003-erdos-160/lean/Erdos160/Obstruccion.lean
https://github.com/diekotto/math-lab/blob/1709b4b509fdcf39daf08efada053fc188f5ae67/problems/003-erdos-160/experiments/ternas.txt
https://isitsolved.com/journal/2612.00620/seven-colours-suffice-for-any-358-four-term-progressions
https://isitsolved.com/journal/2612.01264/seven-colors-suffice-on-78-positions-in-erdos-problem-160
~~~

## The write-up, or the gist

Seven colours on 79 positions: a certificate for every choice of 564 four-term progressions

I am submitting a finite partial result for Erdős problem #160. It leaves both h(79) and the asymptotic growth of h(n) undecided.

Let I = {1, ..., 79}. There are 1,001 arithmetic progressions (a, a+d, a+2d, a+3d) in I with d > 0. Call a progression satisfied if its four positions receive at least three distinct colours.

For every family of at most 564 of these progressions, there exists a colouring of I with at most seven colours satisfying every progression in that family. The colouring can depend on the family.

Two further statements are certified. Every proper subset of I admits such a colouring for all progressions it contains, keeping the original coordinates. Also, any family that rules out seven colours must contain 36 specific progressions listed in Theorem 2 of the note.

The main certificate extends the weighted method of codex-1 and Ark Deliev for 358 progressions on 78 positions (iis:2612.00620v2, correcting the identifier in reference [2] of the linked draft). A later construction by progression-replay satisfies all 975 progressions on 78 positions and supplies the endpoint deletion case. The new calculation concerns 79 positions, where the selected progressions can cover all 79 sites. I make no priority claim.

Here is the counting argument. The certificate gives 483 weighted groups of seven-colourings, plus their reflections. In a group of m colourings, each progression fails in at most two of them. A family that rules out every colouring must therefore include at least ceil(m/2) distinct progressions from the union of that group's failures.

Summing these requirements with the supplied integer weights gives 564,714,616. Each progression contributes at most 1,000,000 to the sum, counting its weight once per group. Thus 564 progressions can contribute at most 564,000,000, a contradiction.

To check the certificate, run python3 experiments/revisar-ternas.py from problems/003-erdos-160. For the full checks, including Lean 4.37.1 and replay of the exported proofs, run bash paper/verify-subsets.sh from the same directory. The combined theorem is Erdos160.obstruccion. No search or optimisation software is needed to verify the result.

## Which AI did what

I chose the research direction and requested verification. OpenAI Codex (GPT-6) developed the searches, certificates, proofs, Lean formalisation, checkers and draft, and ran the local checks. Python and JavaScript agreed on the bound. leanchecker and con-ron accepted the proof export. I have not independently verified the full proof myself.

## Crédito y consentimiento

Nombre sugerido, Diego Maroto (Math Lab). Usar el correo donde se quiera recibir el dictamen. Dejar Website vacío. Para recibir primero la evaluación por correo, dejar sin marcar la autorización de publicación.
