# Revisión adversarial de A5 · 21 de diciembre de 2026

[Revisión de A5](2026-12-21-a5.md) · [Objetivo](../rutas/optimos.md#de-a4-a-a5) · [Contrastes de los árbitros](../experiments/revision-a5/README.md)

**Pregunta.** ¿Están en condiciones de publicarse como entrega parcial los resultados de A5 en el estado `b0170fd`?

**Dictamen.** Ningún árbitro encontró un error matemático que invalide un resultado. La nota **no** puede enviarse tal como está. Hay que rebajar `escalas.md` a esbozo y marcar como condicional todo lo que depende de él. También hay que precisar el alcance de Lean, certificar 42 primos y corregir afirmaciones exageradas y atribuciones. Estos cambios son de redacción y alcance. La evidencia matemática de los resultados centrales se sostiene.

## Método

- **Siete árbitros independientes**, uno por bloque. Cada uno leyó su bloque desde cero, con la instrucción de intentar rechazarlo, sin recibir las conclusiones del agente autor. Contrastaron las fuentes citadas con los PDF cuando pudieron. Las comprobaciones de código se hicieron con scripts propios que no reutilizan el código del repositorio. No modificaron el repositorio.
- **Verificación mecánica** en `b0170fd` con `review/verifica-a5.sh`, que encadena A3 y A4:
  - Pasan los 88 tests y se reproducen los certificados de 25 y 26.
  - `lake build` completa sus 39 trabajos y `#print axioms` solo muestra `propext`, `Classical.choice` y `Quot.sound`.
  - `leanchecker` y `con-ron --verified` aceptan 2957 y 4230 declaraciones.
  - En el sandbox hubo que redirigir `mktemp` a una carpeta escribible. El script no cambia.
- **Límite de la revisión.** Es una revisión interna asistida por IA, no una revisión por especialistas. No se repitió la búsqueda bibliográfica completa.

## Estado de cada resultado

| Resultado | Dónde | Estado tras la revisión | Bloquea la nota |
|---|---|---|---|
| Reducción del supremo a patrones finitos, sup = max | [digitos.md](../proofs/digitos.md) | Teorema. Lean cubre solo la parte finita | No |
| Ningún óptimo de 26 contiene uno de 25. Amplitud mínima 62 en 25 y 46 en 26 | [amplitud.md](../proofs/amplitud.md) §1–3 | Teorema. Depende de la clasificación de [optimo.md](../proofs/optimo.md) y [optimo26.md](../proofs/optimo26.md) | No |
| Variante sin máximo e «indecidibilidad» | amplitud.md §4–6 | Correctas sobre modelos modificados, no sobre A5 en base 2 | Rebajar títulos |
| Óptimos globales de 1 a 43, 60 y 84 | [finalistas.md](../proofs/finalistas.md), [convexidad7.md](../proofs/convexidad7.md), [equilibrio.md](../proofs/equilibrio.md) | Prueba asistida por ordenador. Lean solo cubre datos, desigualdades y `cola109` | No |
| Criterio de parada del certificado y ≤ s−1 cambios | [decision.md](../proofs/decision.md) | Teorema. §3 y §6 usan técnicas conocidas | Citar |
| Separación de histogramas del corte 7 hasta 121 | [separacion.md](../proofs/separacion.md) | Certificado en Python con enteros, sin Lean. Solo en el modelo relajado | No |
| Criterio por ciclos con perfiles fijos | [cruces.md](../proofs/cruces.md) | Teorema. Técnica de flujos conocida | Citar |
| Cola individual con órdenes para d impar | [comparador.md](../proofs/comparador.md) | Correcta. Cero discrepancias para d≤128 | No |
| R necesita dos cambios para mejorar y tres para el máximo | [intercambios.md](../proofs/intercambios.md) | Correcto. «Tres» depende de la optimalidad de 25. 42 factores solo son primos probables | **Sí**, faltan certificados |
| Extensión con exponentes fijos y la implicación de 6^j | [extensiones.md](../proofs/extensiones.md) | Teorema. Beukers–Schlickewei aplicado correctamente | Citar la versión publicada |
| Criterio de frecuencia de realización | [realizacion.md](../proofs/realizacion.md) §1–8 | Teorema, salvo las líneas 183–187 | Marcar 183–187 |
| Cocientes primos y dos centros | [cocientes-primos.md](../proofs/cocientes-primos.md) | Teorema condicional. Aplicación directa de Green–Tao | No |
| Límite de Fourier para una tabla | [fases.md](../proofs/fases.md) | Teorema con huecos de redacción | No |
| Dos factores | [dos-factores.md](../proofs/dos-factores.md) | Teorema condicional con prueba esbozada. Falta escribir §4 | Presentar como esbozo |
| Escasez o concentración si falta un máximo | [escalas.md](../proofs/escalas.md) | **Esbozo.** Los pasos analíticos delicados se afirman sin prueba | **Sí** |
| Subgrupos, compatibilidad, módulos y ternario | [subgrupos.md](../proofs/subgrupos.md), [compatibilidad.md](../proofs/compatibilidad.md), [modulos.md](../proofs/modulos.md), [ternario.md](../proofs/ternario.md) | La necesidad es correcta. La suficiencia hereda escalas. «Se decide» solo con un oráculo | Marcar como condicional |
| Aproximación relativa para todo k | [aproximacion.md](../proofs/aproximacion.md) | Teorema. El código solo se ejecuta completo para k≤3 | No |
| Exceso de la mejor lista en una caja | [cajas.md](../proofs/cajas.md) | Teorema con constantes inefectivas | Decirlo |
| Tasa principal de las consecutivas y del óptimo | [asintotica.md](../proofs/asintotica.md) | Correcta, pero puede ser vacía: γ>0 es la conjetura 3 de Granville–Soundararajan | **Sí**, por novedad frente a Towell |

## Bloqueantes antes de enviar

1. **`escalas.md` es un esbozo.** Las líneas 134–148, 175–199 y 203–209 afirman sin demostrarlos estos pasos:
   - las formas lineales con multiplicadores de varias capas;
   - la eliminación de los pesos ξ con malla y rectángulos;
   - la convergencia uniforme en τ.

   Hay que presentarlo como esbozo o reescribirlo y revisarlo de nuevo. Con él bajan a condicional:
   - la disyuntiva de [rutas/optimos.md:60](../rutas/optimos.md);
   - [realizacion.md:183-187](../proofs/realizacion.md);
   - la suficiencia de subgrupos.md:13;
   - los «da representante» de compatibilidad y módulos;
   - «verifican» en literature.md:53.
2. **Alcance de Lean.** Lean no certifica ningún óptimo, ni el lema del hueco, ni el caso de igualdad de `rectangulo25`, ni la cota que acota los cocientes de cruces. Comprueba los datos, las desigualdades, `reduccion`, `cola109`, `lucas`, `ordenes`, `paresResiduo` y `cambiosCorte`/`estabilizaCorte`. El mensaje del commit `2683fb4`, «Certify … optima … in Lean», es incorrecto y ya está publicado en `origin`. La nota debe tener una lista exacta de qué está formalizado.
3. **Primalidad en `factores-r.txt`.** 218 de los 260 factores son primos por Miller–Rabin determinista. Los 42 mayores, de hasta 105 cifras, solo como probables primos. No se pudo reproducir `fmpz.is_prime`. Hay que adjuntar certificados ECPP o de PARI.
4. **Novedad de la asintótica.**
   - La tasa de las consecutivas reproduce la prueba del teorema 6 y el lema 1 de Granville–Soundararajan, y puede solaparse con Towell, cuyo texto completo no se ha leído.
   - Lo propio parece ser la cota uniforme sobre todas las listas, la constante 4γ/π² y los criterios (3)–(5).
   - Hay que decir que γ>0 es exactamente su conjetura 3, abierta, y que con la hipótesis de su teorema 2 se obtiene γ>0,09.

## Correcciones de alcance y redacción

- **Mensaje del agente.**
  - «Si pudiéramos elegir óptimamente un tercer exponente» debe decir «si se alcanzara el supremo».
  - La «caracterización de los empates» es en realidad un **criterio de parada**. Solo se sabe que dos ganadoras de firmas distintas implicarían una relación racional no trivial entre los C_r. La equivalencia de decision §4 vale en el dominio amplio de histogramas, no para los realizables.
- **Tres sustituciones alcanzan el óptimo.** Es condicional a [optimo.md](../proofs/optimo.md), que está en nivel 1.
- **Amplitudes.** «46 y 62, respectivamente» se presta a leerlo al revés en rutas/optimos.md:53 y [2026-12-21-a5.md:12](2026-12-21-a5.md). Hay que escribir «62 en 25 y 46 en 26».
- **convexidad7.md:7.** Dice «para todo 1≤k≤120», pero solo se ha ejecutado hasta 43.
- **Contraste de 37 y 43.** Comparte `layouts` y `profiles` con `global_check.py`. Es una dependencia de confianza y hay que declararla. De 1 a 24 el único contraste es el antecedente de Rakhmanov.
- **ternario.md:13.** La imposibilidad es del modelo de marcas con g fijo. Para k=10, la línea 49 debe citar finalistas.md y no decision.md.
- **intercambios.md:49 y extensiones.md:129.** La primera usa «tablas saturadas» sin definirlas. La segunda dice «equivale», pero la equivalencia pasa por realizacion.md.
- **Notación.**
  - amplitud.md:67 dice «sin divisiones» donde debe decir «sin colisiones en la cola».
  - En modulos.md (2) el factor 2 se cuenta dos veces.
  - La restricción k≥4 de ternario.md:5 no está justificada.
- **Inefectividad.** Las constantes de cajas.md son inefectivas por el o(1) de Green–Tao.
- **Citas que corregir.**
  - Beukers–Schlickewei: la versión publicada es Acta Arith. 78 (1996) 189–199.
  - Towell: usar el DOI 10.5281/zenodo.25440462.
  - (1.8) de Green–Tao es su conjetura 1.4, deducida de la 1.2 con un esbozo.
- **Atribuciones que faltan.**
  - Olson (1969) y la constante de Davenport, en compatibilidad §5.
  - Los argumentos de tipo Rolle/Descartes para sumas exponenciales, en decision §3.
  - La computabilidad en el límite, en decision §6.
  - Los ciclos negativos con costes convexos separables, en cruces.
  - Davenport–Erdős, en realización. La parte incondicional de cocientes primos es una aplicación de Green–Tao.

## Comprobaciones independientes de los árbitros

- **Histogramas y fallos.**
  - Coinciden los histogramas de los testigos de 26 a 43, de las consecutivas en 42, 60 y 84, y de A, A′, B y B′.
  - Las reducciones de fallo coinciden con 4 decimales.
  - La tabla de cocientes u_i de cruces.md se reproduce exactamente.
- **Cola.** Factorizando 2^d−1 para d≤128, el único cuadrado de un primo ≥11 es 11² en d=110. `_individual` no da ningún falso «certificado» en 17 cortes.
- **Búsquedas.**
  - Recocido simulado de 27 a 43, 60 y 84: ningún rival bate al testigo. Es evidencia de apoyo, no una prueba.
  - Fuerza bruta de cruces en 341 listas: el ganador es único y coincide con el mínimo léxico.
  - Enumeración independiente del modelo ternario en 798 casos: coincide con `signos.orientar`.
- **Separación.** Los pesos quedan dentro de los intervalos de A3 en m≤29 y en 60, 100, 120 y 121.
- **Aproximación y asintótica.** La cota (1) se cumple en 60 modelos exactos y la sección 1 en un modelo truncado.
- **Fuentes leídas en PDF:**
  - Beukers–Schlickewei, teorema 1.1;
  - Conlon–Fox–Zhao, definiciones 2.6–2.13 y teorema 2.17;
  - Green–Tao, definición 1.5, conjeturas 1.2 y 1.4 y corolario 1.7;
  - Keller, (1) y teorema 1;
  - Granville–Soundararajan, pp. 1–9.

Los scripts se conservan sin curar en [experiments/revision-a5](../experiments/revision-a5/README.md).

## Qué no se ha comprobado

- El texto completo de Towell.
- La primalidad probada de los 42 factores grandes.
- Una reimplementación independiente de la separación y de las funciones `layouts` y `profiles`.
- Una enumeración exhaustiva independiente para k≥25.
- La revisión de los pasos de escalas.md que faltan.
- La revisión por especialistas.

## Siguiente jugada

Preparar la nota con tres niveles explícitos:

- **Teoremas:** digitos, amplitud §1–3, óptimos de 1 a 43, 60 y 84, decision, separacion en su modelo, cruces, extensiones, intercambios cuando estén los certificados, realizacion §1–8 salvo 183–187, cocientes-primos, fases, aproximacion y cajas.
- **Condicionales o esbozos:** dos-factores, escalas y lo que depende de ellos, y la asintótica como condicional a la conjetura 3.
- **Problemas abiertos y vías descartadas.**

Antes de enviarla hay que resolver los cuatro bloqueantes y repetir la búsqueda de novedad con los enunciados exactos.
