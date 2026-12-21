# Contrastes de la revisión adversarial de A5

[Revisión](../../review/2026-12-21-a5-adversarial.md)

Son los scripts que escribieron los siete árbitros el 21 de diciembre de 2026, conservados **tal cual**. No están curados. Algunos usan rutas absolutas al repositorio, otros reciben la carpeta `experiments` como primer argumento y otros dependen de archivos intermedios que no se conservan (`F.pkl`). Varios árbitros compartieron la carpeta `rev/`, así que la autoría por archivo es aproximada.

Sirven para auditar de dónde salen las comprobaciones independientes de la revisión. Ninguna afirmación del laboratorio depende de ellos. Para usarlos como evidencia reproducible hay que reescribirlos con el estilo de `experiments/`.

| Archivo | Qué contrasta |
|---|---|
| `rev/core.py`, `hist.py`, `dig.py`, `search.py`, `search2.py`, `eqtest.py`, `ucheck.py`, `fact.py` | Histogramas desde los residuos, fallos con F_m propios, cocientes u_i, recocido simulado de 27 a 43, 60 y 84, equilibrio con otros costes convexos, factorización de 2^d−1 |
| `rev/amp*.c`, `tail.sh` | Búsqueda abandonada de 26 listas con amplitud ≤45 y cola de 2^d−1 |
| `rev/check1.py`, `check2.py`, `check3.py` | Cota (1) de aproximación con fusiones exactas, sección 1 de la asintótica en un modelo truncado, asintótica de I(r) |
| `rev/chk.py` | Coprimalidad y primalidad de `factores-r.txt` (Miller–Rabin) |
| `rev/tern.py`, `mod6.py` | Enumeración independiente del modelo ternario frente a `signos.orientar` |
| `chk/c.py`, `lib.py` | Criterio p²∣R_m(n), elementos primos de B_m, órdenes de los divisores |
| `decision/chk_individual.py` | `_individual` frente a la factorización de 2^d−1 para d≤128 (7,5 min) |
| `decision/chk_cruces.py`, `chk_etapa.py` | Fuerza bruta de cruces y ganador único de `etapa` |
| `decision/chk_sec4.py`, `chk_sep.py` | Construcción de decision §4 y pesos de separación frente a los intervalos de A3 |
