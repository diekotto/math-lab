# Fuentes · 18 de diciembre de 2026

## Pregunta y cotas

- **Erdős 86.** La [formalización del enunciado](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/86.lean) cuantifica sobre todo $\varepsilon>0$ y dimensiones suficientemente grandes. Remite a Erdős, *Problems and results in combinatorial analysis and combinatorial number theory* (1991), pp. 397–406. No se consultó el original y la ficha de erdosproblems.com no fue accesible. Nuestro objetivo finito procede de la tabla siguiente.
- **Zhou, Ma, Yang, Ren, Yang y Li.** [arXiv:2611.27284v3](https://arxiv.org/html/2611.27284v3), 15 de diciembre de 2026. Teorema 1.2, tabla 1 y §2. El máximo de 682 en $Q_8$ vale para subgrafos sin ciclos de cuatro, sin hipótesis de paridad. Al contar caras da $8f(9) \le 18 \cdot 682$, luego $f(9) \le 1534$. El artículo cita la construcción de Bil812 en [18]. No hemos reproducido los [certificados del artículo](https://github.com/zhelizhou/hypercube-c4).
- **Bil812 y agentes de DeepSeek Harness.** [An explicit 1532-edge C₄-free subgraph of the 9-dimensional hypercube](https://github.com/Bil812/erdos86-q9-c4), 2026, versión 1.1 según [18]. El repositorio atribuye el valor numérico a [Marinari, Parisi y Ritort](https://arxiv.org/abs/cond-mat/9410089) en 1994 y corrige su atribución inicial. No hemos verificado esa prioridad histórica. Sí comprobamos la lista explícita. Su antigua cota superior de 1584 queda superada por la versión 3 de Zhou y colaboradores.

## Datos de partida

La [lista original](https://github.com/Bil812/erdos86-q9-c4/blob/main/edges_q9_1532.txt) se conserva [en local](experiments/bil812/edges_q9_1532.txt) con [licencia MIT](experiments/bil812/LICENSE). Único cambio, finales de línea de CRLF a LF. SHA-256 comprobados al descargar.

| Versión | SHA-256 |
|---|---|
| Original | `d701bd189b9c79466089a2a1f8601c2fcbf82833f0a7c717938c35da1f52a8b1` |
| Local | `88a2a3b414126043547fb30fda18729a44a238bc5b5a2ea9889a5b18351b6d1d` |

## Vigencia y registro

Consultas en web, arXiv y GitHub con variantes de `2611.27284 Zhou Q9 1533 1534`, `1533 erdos86 hypercube 1532` y `fully frustrated 9-dimensional cube squares`. No localizamos una construcción de 1533 ni una exclusión posterior. La búsqueda de citas de la v3 no es exhaustiva. Hay que repetirla antes de alegar novedad.

[Palomar](https://palomar-registry.org/about) comprueba el enunciado y la prueba en Lean y aplica una revisión automática de interés, correspondencia y procedencia. El responsable decide si registra. La prueba de Bil812 usa `native_decide` según su README. No la hemos compilado. Según la página [How to submit](https://palomar-registry.org/how-to-submit), leída el 18 de diciembre de 2026, Palomar solo admite `propext`, `Classical.choice` y `Quot.sound` y rechaza `Lean.ofReduceBool`, así que no sería admisible tal cual. Admite formalizaciones hechas por IA si se declara el método. [SqueezeBench](https://github.com/leansolving/SqueezeBench/blob/main/docs/CONTRIBUTING.md) exige además informe y revisión humana de la PR. Ninguna de estas vías establece prioridad.
