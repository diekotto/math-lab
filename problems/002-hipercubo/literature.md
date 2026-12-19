# Fuentes · 18 de diciembre de 2026

## Pregunta y cotas

- **Erdős 86.** La [formalización del enunciado](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/86.lean) cuantifica sobre todo $\varepsilon>0$ y dimensiones suficientemente grandes. Remite a Erdős, *Problems and results in combinatorial analysis and combinatorial number theory* (1991), pp. 397–406. No se consultó el original y la ficha de erdosproblems.com no fue accesible. Nuestro objetivo finito procede de la tabla siguiente.
- **Zhou, Ma, Yang, Ren, Yang y Li.** [arXiv:2611.27284v3](https://arxiv.org/html/2611.27284v3), 15 de diciembre de 2026. Teorema 1.2, tabla 1 y §2. El máximo de 682 en $Q_8$ vale para subgrafos sin ciclos de cuatro, sin hipótesis de paridad. Al contar caras da $8f(9) \le 18 \cdot 682$, luego $f(9) \le 1534$. El artículo cita la construcción de Bil812 en [18]. No hemos reproducido los [certificados del artículo](https://github.com/zhelizhou/hypercube-c4).
- **Bil812 y agentes de DeepSeek Harness.** [An explicit 1532-edge C₄-free subgraph of the 9-dimensional hypercube](https://github.com/Bil812/erdos86-q9-c4), 2026, versión 1.1 según [18]. El repositorio atribuye el valor numérico a [Marinari, Parisi y Ritort](https://arxiv.org/abs/cond-mat/9410089) en 1994 y corrige su atribución inicial. No hemos verificado esa prioridad histórica. Sí comprobamos la lista explícita. Su antigua cota superior de 1584 queda superada por la versión 3 de Zhou y colaboradores.

## Familia de cuadrados impares

- **Lujia Wang.** [The frustration index of fully frustrated hypercubes](https://arxiv.org/abs/2611.14906), arXiv:2611.14906v1, 11 de noviembre de 2026. Teorema 1.4, $F_9=772$, equivalente a un máximo de 1532 aristas cuando todo cuadrado tiene uno o tres lados. Proposición 5.4, la cota espectral se alcanza exactamente en las potencias de cuatro. Leídas las páginas 1 a 3 y 11 a 14. Preprint sin revisión por pares acreditada aquí. [Comparación con nuestra prueba](review/2026-12-18-cuadrados-impares.md#es-nuevo).
- **Marinari, Parisi y Ritort.** [cond-mat/9410089](https://arxiv.org/pdf/cond-mat/9410089), 1994, p. 4 y nota 2. Recocido hasta $-380$ frente a la cota $-384$ en $D=9$, es decir 1532 frente a 1536. No lo proponen como óptimo. En $D=8$ exhiben el valor equivalente a 682. Leído.
- **Derrida, Pomeau, Toulouse y Vannimenus.** [Fully frustrated simple cubic lattices and the overblocking effect](https://www.lps.ens.fr/~derrida/PAPIERS/1979/f-frustr-79.pdf#page=4), J. Physique 40 (1979), 617–626. Consultado el argumento de campos enteros de las pp. 620–621, citado por Wang para (1.1). Con $n=8$ y $r=3$ se obtiene la cota por grados de nuestra sección 1.
- **Minamo Minamoto.** Consultada la fuente de la versión 5 del autor. El [teorema sobre cuadrados impares](https://github.com/minamominamoto/c4free-hypercube/blob/main/c4free_hypercube_v5.tex#L178-L185) da 132, 304 y 682 en dimensiones seis a ocho. Explica [el redondeo de la energía](https://github.com/minamominamoto/c4free-hypercube/blob/main/c4free_hypercube_v5.tex#L1571-L1615) y [pregunta por 1536 en dimensión nueve](https://github.com/minamominamoto/c4free-hypercube/blob/main/c4free_hypercube_v5.tex#L3332-L3338). Wang cita arXiv:2603.29127v5 y responde esa pregunta.

**Consulta del 18 de diciembre de 2026 sobre la igualdad.** Para la [rigidez de los óptimos](proofs/rigidez-1532.md) se buscaron «ground states», «optimal switchings», «classification», «residual», «1532» y «772» junto con «fully frustrated hypercube». En [Wang, §5](https://arxiv.org/abs/2611.14906) el lema sobre vectores enteros mínimos del espacio propio negativo caracteriza norma cuadrada 18 para dimensión nueve. Esa posibilidad se excluye para las configuraciones de signos del problema. La igualdad que analizamos tiene norma cuadrada 24. No localizamos ahí la descripción de sus grados ni una cota sobre los intercambios sin restricción de paridad. Pendiente de contraste bibliográfico más amplio.

## Datos de partida

**Consulta del 18 de diciembre de 2026.** Para la [exclusión de dos mitades](proofs/dos-mitades-impares.md) se buscaron combinaciones de «1533», «1532», «Q9», «odd-square», «fully frustrated», «opposite facets», «bridges» y «682». El [teorema 1.4 de Wang](https://arxiv.org/abs/2611.14906) exige paridad impar en todos los cuadrados. Nuestra proposición solo la exige dentro de dos caras opuestas. El [material de Zhou y colaboradores](https://github.com/zhelizhou/hypercube-c4/tree/main/q8) prueba la cota de 682 y aporta un testigo. No se halló allí una clasificación de todos los grafos de 682 ni una exclusión de puentes mixtos. La búsqueda no acredita prioridad.

La [lista original](https://github.com/Bil812/erdos86-q9-c4/blob/main/edges_q9_1532.txt) se conserva [en local](experiments/bil812/edges_q9_1532.txt) con [licencia MIT](experiments/bil812/LICENSE). Único cambio, finales de línea de CRLF a LF. SHA-256 comprobados al descargar.

| Versión | SHA-256 |
|---|---|
| Original | `d701bd189b9c79466089a2a1f8601c2fcbf82833f0a7c717938c35da1f52a8b1` |
| Local | `88a2a3b414126043547fb30fda18729a44a238bc5b5a2ea9889a5b18351b6d1d` |

**Segundo archivo de Bil812.** El 19 de diciembre se leyó [q9b_spin_6.txt](https://github.com/Bil812/erdos86-q9-c4/blob/main/q9b_spin_6.txt), objeto Git `09687edecf10008dee6e940225e7806df94fa9ea`. También es una lista de aristas. La [copia local](experiments/bil812/q9b_spin_6.txt) conserva la licencia MIT y cambia CRLF por LF. SHA-256 original `3870b0d4f05f7779a40b01a009b0b66909b20716719407e4b0bd78b48de0e17e` y local `5d005f70f204e7a1f073eb233498d7d7d8a63851035d63660f0cd18ea5b04c7f`. Se verificaron los 4608 cuadrados, los tamaños por dirección y los 7708 ciclos de seis. Este archivo ya exhibía las dos direcciones de 172. Nuestro [certificado](experiments/testigos_directos.py) con esa distribución tiene 7726 ciclos de seis.

## Simetría de una terna

El 19 de diciembre de 2026 se buscaron «Q9», «1532», «1533», «1534», «hypercube», «C4-free», «cyclic permutation», «three-cycle» y «symmetry» en distintas combinaciones. La [prueba del giro](proofs/giro-tres-coordenadas.md) usa el teorema 1.2 de [Zhou y colaboradores](https://arxiv.org/abs/2611.27284v3) y su cuenta de estrellas. No encontramos una cota específica para esta simetría. Esto no establece prioridad ni excluye que se deduzca de un argumento más general.

## Desviaciones de grado en nueve dimensiones

El 19 de diciembre de 2026 se volvió a leer el lema 2.4, la sección 5 y los apartados B.1 a B.5 de [Zhou y colaboradores](https://arxiv.org/abs/2611.27284v3). El artículo usa un reparto entre cuadrados en dimensión ocho para excluir 683. La [cota para los grados](proofs/grados.md) adapta ese argumento a nueve, donde hay siete direcciones transversales a un cuadrado. Se buscó «1533», «1534», «Q9», «empty squares», «opposite squares», «stability», «degree» y «variance» junto a «C4-free hypercube». No se localizó la desigualdad $V<22(1536-m)$ en ese rango. La consulta no es exhaustiva.

## Vigencia y registro

Consultas en web, arXiv y GitHub con variantes de `2611.27284 Zhou Q9 1533 1534`, `1533 erdos86 hypercube 1532` y `fully frustrated 9-dimensional cube squares`. No localizamos una construcción de 1533 ni una exclusión posterior. La búsqueda de citas de la v3 no es exhaustiva. Hay que repetirla antes de alegar novedad.

[Palomar](https://palomar-registry.org/about) comprueba el enunciado y la prueba en Lean y aplica una revisión automática de interés, correspondencia y procedencia. El responsable decide si registra. La prueba de Bil812 usa `native_decide` según su README. No la hemos compilado. Según la página [How to submit](https://palomar-registry.org/how-to-submit), leída el 18 de diciembre de 2026, Palomar solo admite `propext`, `Classical.choice` y `Quot.sound` y rechaza `Lean.ofReduceBool`, así que no sería admisible tal cual. Admite formalizaciones hechas por IA si se declara el método. [SqueezeBench](https://github.com/leansolving/SqueezeBench/blob/main/docs/CONTRIBUTING.md) exige además informe y revisión humana de la PR. Ninguna de estas vías establece prioridad.

## Óptimos y grafos impares de 1531

El 19 de diciembre de 2026 se buscaron «fully frustrated hypercube», «1531», «773», «second largest», «ground states», «signed adjacency matrix», «mod 3» y «small support» en combinaciones con «9» y «frustration index». El [teorema 1.4 y la sección 5 de Wang](https://arxiv.org/abs/2611.14906v1) cubren la cota para cuadrados impares y estudian los vectores enteros mínimos en el espacio propio negativo. El [lema módulo tres](proofs/rigidez-1531.md) trata soportes de hasta quince puntos en una clase de paridad y permite estudiar las normas totales 24 y 30. No se localizó la clasificación de 1531 en esa consulta. Esto no establece prioridad.

## Restricciones generales sobre los cuadrados pares

El 19 de diciembre de 2026 se volvió a buscar «hypercube», «nine-cube», «C4-free», «square-free», «even squares», «32», «448 vertices», «opposite facets», «1532», «1533» y «1534» en distintas combinaciones. Se encontró de nuevo la [construcción de Bil812](https://github.com/Bil812/erdos86-q9-c4). No se identificó un precedente exacto de las tres partes del teorema 1 del [manuscrito](paper/nine-cube.tex). La segunda adapta el reparto de [Zhou y colaboradores](https://arxiv.org/abs/2611.27284v3) en ocho dimensiones. La tercera usa explícitamente su cota general de 682. Los resultados de la búsqueda son insuficientes para atribuir prioridad.

## Cambios locales y umbrales de 22 y 17

Nueva consulta del 19 de diciembre de 2026 con «C4-free», «1533», «682», «9-cube», «1534», «odd-square», «extremal», «parity» y «hypercube». Se localizaron de nuevo [Zhou y colaboradores](https://arxiv.org/abs/2611.27284v3) y [Bil812](https://github.com/Bil812/erdos86-q9-c4). No se identificó en esas fuentes una clasificación hasta veinte cuadrados pares en ocho dimensiones ni la restricción de [cuadrados separados](proofs/siete-caras.md). La búsqueda no demuestra novedad.

## Grados y compensación

Consulta del 19 de diciembre de 2026 con «C4-free», «square-free», «9-cube», «1533», «1534», «degree», «imbalance» y «even squares». El recuento de estrellas en caras de dimensión tres usa el lema 2.3 de [Zhou y colaboradores](https://arxiv.org/abs/2611.27284v3). El [argumento local](proofs/grados-altos.md) combina los recuentos en dos puntos vecinos. La [cota sobre la compensación](proofs/compensacion.md) usa además el máximo en dimensión ocho. No se encontró una enunciación previa de estas dos restricciones en las fuentes consultadas. No se presupone prioridad.

## Direcciones con cuadrados transversales impares

El 19 de diciembre de 2026 se volvió a buscar «Q9», «1533», «1534», «C4-free», «binary projection», «directions», «support», «spin» y «symmetry». La cota de [Zhou y colaboradores](https://arxiv.org/abs/2611.27284v3) se usa al restringir los recuentos en cada dirección. La [proyección binaria](proofs/proyecciones.md) y la [identidad entre columnas](proofs/siete-direcciones.md) se aplican cuando todos los cuadrados que usan ciertas direcciones son impares. [Wang](https://arxiv.org/abs/2611.14906v1) trata la hipótesis de que lo sean todos los cuadrados. La búsqueda no identificó un precedente exacto de las dos cotas condicionales. No establece prioridad.

## Tercer nivel y número de cuadrados pares

Consulta del 19 de diciembre de 2026 con «1530», «1531», «1532», «fully frustrated», «9-cube», «1533», «C4-free» y «even squares». El teorema 1.4 de [Wang](https://arxiv.org/abs/2611.14906v1) trata el máximo en los grafos impares. No se localizó una clasificación previa del nivel 1530 ni el límite de cuarenta cuadrados pares para las mejoras. Esta consulta no basta para atribuir prioridad.

## 1532 con cuadrados pares

El 19 de diciembre de 2026 se buscaron «Q9», «1532», «320», «even squares», «C4-free», «non-odd» y «hypercube», y «Q8», «682» y «192» para la cara. La lista de [Bil812](https://github.com/Bil812/erdos86-q9-c4) conservada aquí tiene solo cuadrados impares. [Wang, teorema 1.4](https://arxiv.org/abs/2611.14906v1) trata esa familia. El [nuevo ejemplo del laboratorio](proofs/testigo-320.md) alcanza el mismo tamaño con 320 cuadrados pares. La búsqueda no permite afirmar que sea el primer ejemplo de 1532 fuera de la familia impar.

## Catálogo de 304 aristas en siete dimensiones

El 19 de diciembre de 2026 se consultó la [pregunta sobre las órbitas en la versión 5 de Minamoto](https://github.com/minamominamoto/c4free-hypercube/blob/main/c4free_hypercube_v5.tex#L3312-L3319). El [censo del autor](https://github.com/minamominamoto/c4free-hypercube/blob/main/q7_orbit_census.json) da 180 órbitas. Leímos las tres partes del catálogo completo y comprobamos sus huellas y el [histograma de cuadrados pares](rutas/side-quest-caras-304.md). No recalculamos la clasificación del autor. Las consultas «304-edge», «Q7», «orbits», «even squares», «Minamoto», «180» y «184» no permitieron establecer prioridad.
