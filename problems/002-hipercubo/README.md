# 002 · Romper todos los cuadrados · 54/100

**¿Podemos conservar 1533 de las 2304 aristas del hipercubo de dimensión 9 sin dejar un solo cuadrado completo?**

Partida G · 18 de diciembre de 2026 · [Hoja de ruta y seis objetivos científicos](roadmap.md) · [Diario](journal.md) · [Fuentes](literature.md)

## Tablero

Los 512 vértices de $Q_9$ son las cadenas de nueve bits. Dos se unen si difieren en un bit. Un cuadrado se obtiene al dejar libres dos bits y fijar los otros siete. Hay 4608. Todo ciclo simple de longitud cuatro tiene esta forma, pues cada bit debe cambiar un número par de veces y no podemos desandar un paso.

Buscamos un subconjunto de al menos 1533 aristas que contenga como máximo tres de los cuatro lados de **cada** cuadrado. Se permiten cuadrados con cero, uno o dos lados. No exigimos simetrías.

## Qué sabemos y cómo se gana

La [tabla 1 de Zhou y colaboradores](https://arxiv.org/html/2611.27284v3) deja el máximo entre 1532 y 1534. [Bil812](https://github.com/Bil812/erdos86-q9-c4) proporciona las 1532 aristas. La cota superior depende de que en dimensión ocho quepan como máximo 682. Jugamos el caso finito de [Erdős 86](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/86.lean). La conjetura asintótica queda fuera.

- **Sí.** Dar al menos 1533 aristas distintas, comprobar los extremos y revisar los 4608 cuadrados de forma independiente. Con 1533 aún podría caber una más.
- **No.** Probar que 1533 son imposibles. Basta excluir ese tamaño porque quitar aristas nunca crea cuadrados. Esto fijaría el máximo en 1532. Si interviene un cálculo, hay que justificar la cobertura y conservar un certificado verificable o una reproducción independiente.

**[Manuscrito para revisión](paper/README.md).** Cualquier mejora necesita al menos [40 cuadrados pares](proofs/cuarenta.md) repartidos entre [seis o más direcciones](proofs/cinco.md) y al menos [448 vértices de grado seis](proofs/grados.md). En cada dirección mínima [una cara de 682 tiene al menos 22 cuadrados pares o una de 681 tiene al menos 17](proofs/veinte.md). Además [ninguna familia de cuadrados suficientemente separados](proofs/siete-caras.md) puede tocarlos todos. Quedan excluidas las [parejas de caras opuestas impares](proofs/dos-mitades-impares.md) y la [simetría de un giro de tres coordenadas](proofs/giro-tres-coordenadas.md). También se caracterizan los dos primeros niveles de la [familia impar](proofs/rigidez-1531.md).

## Ruta A · Construir 1533

La [definición en Lean](lean/Hipercubo/Solucion.lean) es `RutaA := ∃ E, EsSolucion 1533 E`. [Lean demuestra que equivale a encontrar una lista ordenada de exactamente 1533 aristas que pase el verificador](review/2026-12-19-solucion.md#de-cualquier-solución-al-certificado-exacto). La existencia sigue abierta.

El [mejor grafo de la ruta](proofs/testigo-320.md) suma **682 + 682 + 168 = 1532** en el corte 2. El [intercambio de puentes](experiments/puentes_169.py) alcanza **681 + 681 + 169 = 1531** en otro grafo. Cada suma corresponde a una pareja concreta. Para ganar hay que lograr [682 + 682 + 169 o 682 + 681 + 170](rutas/construir-1533.md#plan-de-construcción) en la misma construcción, o entregar directamente al menos 1533 aristas válidas.

## Primera jugada

Partir el [ejemplo de 1532](experiments/bil812/edges_q9_1532.txt) por cada uno de los nueve bits. ¿Se gana una arista cambiando solo las conexiones entre las dos mitades? [La reducción](proofs/mitades.md) permite calcular el máximo exacto para cada pareja fija. El nivel 54 refleja la dificultad de encontrar dos mitades compatibles o de excluirlas todas.

Desde esta carpeta, con Python 3.15.3 y solo la biblioteca estándar, ejecutar

```bash
python3 experiments/mitades.py
python3 experiments/contraste.py
```

El [argumento de las dos caras impares](proofs/dos-mitades-impares.md) cubre el antiguo barrido por tamaño de corte. La búsqueda actual permite cuadrados con cero o dos lados.

**Ensayos iniciales.** [Los nueve cortes](journal.md) ya tienen todos los puentes que admiten. En el corte 0, ni los desplazamientos ni los [28 intercambios de direcciones](journal.md#18-de-diciembre-de-2026--los-28-intercambios) mejoran las 1532 aristas. Al [cambiar de mitad alta](journal.md#18-de-diciembre-de-2026--otras-ocho-mitades), el mejor caso llega a 1505.

Al [variar el corte entre las mitades originales](proofs/mitades.md#el-corte-entre-las-dos-mitades) en uno a quince vértices, solo veintiséis conjuntos conservan 682 aristas en la mitad alta. Hay [uno de ocho](journal.md#18-de-diciembre-de-2026--ocho-vértices), [dos de diez](journal.md#18-de-diciembre-de-2026--diez-vértices), [tres de once](journal.md#18-de-diciembre-de-2026--once-vértices), [tres de doce](journal.md#18-de-diciembre-de-2026--doce-vértices), [seis de trece](journal.md#18-de-diciembre-de-2026--trece-vértices), [siete de catorce](journal.md#18-de-diciembre-de-2026--catorce-vértices) y [cuatro de quince](journal.md#18-de-diciembre-de-2026--quince-vértices). Ninguno supera los 160 puentes.

**Segundo testigo de 1532.** De los [cuatro cambios de dieciséis](journal.md#18-de-diciembre-de-2026--dieciséis-vértices) que conservan 682, uno alcanza 168 puentes. Su [lista de aristas](experiments/testigo_dieciseis.txt) define un grafo no isomorfo al de Bil812. El [recuento de ciclos de seis](proofs/mitades.md#un-segundo-testigo-de-1532) da 7733 frente a 7736. El comprobador de Lean acepta ambas listas. Sigue faltando una arista para 1533 y queda por estudiar la novedad de la pareja.

🧩 **Automatizable con Lean** · [Palomar](https://palomar-registry.org/about) puede registrar una prueba formal tras comprobarla y superar su revisión automática. Adaptar 1532 a [SqueezeBench](https://github.com/leansolving/SqueezeBench/tree/main/SqueezeBench/Problems/HypercubeC4) sería otra partida.
