# Revisión interna del cambio de dieciséis vértices · 18 de diciembre de 2026

[Prueba](../proofs/mitades.md#cambios-de-dieciséis-vértices) · [Reproducción](../journal.md#18-de-diciembre-de-2026--dieciséis-vértices) · [Lista de 1532](../experiments/testigo_dieciseis.txt).

## ¿El segundo testigo es una permutación de Bil812?

No. El [control](../experiments/controles_corte_dieciseis.py) cuenta ciclos simples de seis por parejas de caminos y por recorrido directo con inicio mínimo y orientación única. Ambos métodos dan 7736 en Bil812 y 7733 en la segunda lista. Los dos grafos tienen el mismo número de cuadrados con uno y tres lados, 784 y 3824 respectivamente. Este último dato por sí solo no los distingue.

La lista procede de las [aristas de Bil812](../experiments/bil812/edges_q9_1532.txt) bajo su [licencia MIT](../experiments/bil812/LICENSE). Invertir el corte en nueve bits reproduce las 1532 aristas del cuarto certificado. El SHA-256 del archivo resultante es `130958f5fcc3d2d7ed6071598d7d8fc75a0d014a4af3ef64e302172e0fd8c088`. Se comprobaron los 4608 cuadrados, las 130816 parejas de vértices y la optimalidad de los puentes para cada una de las nueve direcciones con las mitades fijas.

## ¿Puede faltar un quinto cambio?

- **Extensiones.** El verificador comprueba las cuatro filas de quince, recalcula las 964 extensiones por grados exteriores y obtiene exactamente dos que conservan 682.
- **Conexión.** Por primera vez pueden caber dos componentes que por tamaño no pierdan aristas. Harían falta dos conjuntos disjuntos de ocho que mantuvieran 682 en la misma mitad. Solo existe uno. No se descartan grafos conexos con aristas de separación.
- **Cobertura.** Un recorrido en anchura invierte aristas y decide cada vecino una sola vez. Otro busca por grados pendientes sobre máscaras y deduplica al final. Comparando los conjuntos de posiciones en una copia temporal coinciden los 377, incluidos los 375 que pierden aristas. Ambos usan la misma lista, la condición local y la clasificación hasta quince. Como control adicional, de las 31 formas de 6 + 10 ninguna pasa la prueba de cuerdas. En 7 + 9 pasan 39 de 1146. El barrido de 8 + 8 no depende de enumerar formas.
- **Regresión.** Repetimos los contrastes de catorce y quince tras cambiar la representación de los conjuntos. Se recuperaron los mismos recuentos y certificados. Para dieciséis, la regeneración de los certificados y del testigo coincidió byte a byte. El verificador rechazó una fila omitida y una duplicada reutilizando los candidatos del contraste. Los cuatro certificados pasaron el flujo y rechazaron las 16 alteraciones individuales.

## ¿Qué cubre Lean?

En una copia limpia con la nueva lista, Lean 4.37.1 compiló los siete teoremas del comprobador. `#print axioms` no atribuye axiomas a `longitud`. Los otros seis solo usan `propext` y `Classical.choice`. Quedan fuera del núcleo la equivalencia del predicado con el enunciado en grafos, la enumeración, el recuento de ciclos y el no isomorfismo. No se ha evaluado la prioridad bibliográfica de esta construcción. El objetivo de 1533 sigue abierto.
