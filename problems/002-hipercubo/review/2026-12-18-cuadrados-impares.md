# Revisión independiente de la cota para cuadrados impares · 18 de diciembre de 2026

[Prueba](../proofs/cuadrados-impares.md) · [Contraste](../experiments/contraste_cuadrados_impares.py) · [Diario](../journal.md#18-de-diciembre-de-2026--límite-de-los-cuadrados-impares).

Revisión hecha en otra sesión, sin reutilizar los scripts ni los cálculos de quien escribió la prueba. Cada paso se rederivó a mano antes de ejecutar nada.

## ¿Es correcta la demostración?

No se encontró ningún error ni paso sin justificar. La cota superior de 1532 en la familia de cuadrados impares queda **comprobada por revisión interna**, pendiente de revisión por especialistas.

- **Sección 1.** $H^2=nI$ se sigue de que cada cuadrado tiene producto $-1$. Con $n=8$, $\sum_v(d_v-4)^2=512$ y $\sum_v(d_v-5)(d_v-6)=4096-6e$. Luego $e\le682$ y, como $7e$ es suma de 1792 impares, $e$ es par. El recuento $8m\le18\cdot682$ y el de parejas $9\cdot1362<8\cdot1533$ son correctos. Esta sección no usa el teorema de Zhou y colaboradores.
- **Sección 2.** $H\mathbf 1=3\mathbf 1-2y$, $Hy=-3y$ y $\|y\|^2=6(1536-m)$ son correctas. Con ambas caras de 682, $\sum u_i=1536-m$. De $Dv=-(3I+M)u$ sale $u^\mathsf T(3I+M)u=s$.
- **Sección 3.** Las aristas con contribución negativa no cierran cuadrados y $u^\mathsf T(3I+M)u\ge3a-2W$. Los patrones de pesos con $\sum w_i^2\le9$ son solo unos, un 2 con hasta cinco unos, dos 2 con a lo sumo un uno y un 3. La enumeración es completa y las cuentas coinciden.
- **Sección 4.** La condición $p_x+p_y=1+a_{xy}+b_{xy}$ tiene exactamente dos soluciones complementarias. El criterio con $X\subseteq R$ es la deficiencia de Hall en el grafo común.

### Observaciones que no afectan a la validez

1. La identidad $u^\mathsf T(3I+M)u=1536-m$ vale para **cualquier** cara de cualquier corte. Las dos caras de 682 solo se usan para obtener $\sum u_i=s\ge2$ y descartar $a=1$, donde la forma vale 3 y no contradiría $m=1533$. La sección 1 también es la que descarta 1535 y 1536. Conviene decirlo en el texto.
2. La tabla $F$ es válida pero holgada en $r=7,8,9$. El máximo exacto para grafos bipartitos sin cuadrados es $7,9,10$. Con los valores exactos el mínimo de la cota sigue siendo 4, alcanzado solo en $a=2$.
3. La sección 1 reproduce la cota diofántica que Marinari, Parisi y Ritort atribuyen a Derrida, Pomeau, Toulouse y Vannimenus (1979). Hay que citarla como [antecedente](#es-nuevo). No hemos leído ese artículo.
4. En los dos testigos el corte 0 tiene $\sum u_i=4$ y $a=12=3s$ en ambas caras. En los demás cortes las caras son de 682 y 680, o 682 y 676, con $a=2$ y $a=22$.

## ¿Qué se comprobó por cálculo?

```bash
python3 experiments/contraste_cuadrados_impares.py
```

Python 3.15.3, biblioteca estándar, menos de un segundo.

- **Testigos.** Bil812 y el testigo de dieciséis tienen 1532 aristas y 784 cuadrados con un lado y 3824 con tres. En ambos $H^2=9I$, $Hy=-3y$, $\|y\|^2=24$ y la forma cuadrática vale 4 en las 18 caras.
- **Cotas.** Se calculó el máximo exacto de $W$ para cada patrón de pesos sobre grafos bipartitos en los que dos vértices comparten a lo sumo un vecino, sin usar la tabla ni la división en casos de la prueba. Todo subgrafo del cubo sin cuadrados es de ese tipo. El mínimo de $3a-2W$ para $2\le a\le9$ es 4.
- **Certificados.** Las 62 filas de `corte_*.txt` y `resultados_ruta_a/{17,18,19}/certificados.txt` conservan 682 aristas en la mitad alta. En todas, los puentes son la máscara original XOR la de $T$, coinciden con el color **mayor** y el número de pares comunes disjuntos completa 256. Mezclar colores no gana ningún puente en ninguna de ellas. Los 4608 cuadrados de cada grafo completo tienen uno o tres lados. Recuentos: 30 filas hasta dieciséis con máximo 168, y 5, 12 y 15 filas con máximos 159, 158 y 157.
- **Controles negativos.** El contraste rechaza una arista interior sustituida, un valor $F(7)=6$ y un puente original movido.

- **Intento de refutación.** Un [recocido](../experiments/recocido_cuadrados_impares.py) parte de signos aleatorios sobre la signatura (4) de Marinari, Parisi y Ritort, sin usar la lista de Bil812. Con `python3 experiments/recocido_cuadrados_impares.py 8 400000`, semillas 0 a 7 y 330 s, los mejores valores fueron 1525, 1526, 1527, 1530 y 1532. Una semilla alcanza 1532 y ninguna lo supera. Es evidencia heurística, no cobertura.

No se ha contrastado la cobertura del barrido en 17, 18 y 19. Solo los certificados que produjo.

## ¿Qué dice exactamente el antecedente de 1994?

Leído el [PDF de arXiv](https://arxiv.org/pdf/cond-mat/9410089), páginas 3, 4 y 12.

- El modelo es el mismo. Un solo cubo con $2^D$ espines y acoplos $\pm1$ con producto $-1$ en cada plaqueta.
- La cota (5) es $E_0\ge-\tfrac12$. Con su normalización equivale a 1536 aristas en $D=9$.
- En $D=9$ no alcanzan la cota. Mediante enfriamiento y recocido de Monte Carlo llegan a $-0{,}494792$. En la escala donde el salto mínimo de energía es 1, la cota es $-384$ y su valor $-380$. Como $-0{,}494792=-760/1536$, su configuración satisface $(2304+760)/2=1532$ aristas.
- La nota 2 dice: «We are 4 elementary units far from the improved bound value, but very probably the spin configuration is completely different from the correct ground state».
- En $D=8$ afirman haber exhibido el estado fundamental que alcanza la cota mejorada de la referencia [10]. En la misma escala dan $-361$, que corresponde a 682 aristas.

Por tanto la frase del diario es exacta. Dos matices. El valor de 1532 es numérico y los autores **no** lo proponen como óptimo, más bien esperan lo contrario. Y tanto el 682 de $Q_8$ en esta familia como su cota son antecedentes de 1979 y 1994.

La cota superior dice que $-380$ sí es el estado fundamental exacto en $D=9$, es decir $E_0=-95/192$, y que la cota $-\tfrac12$ no se alcanza.

## ¿Es nuevo?

**No.** Lujia Wang, [The frustration index of fully frustrated hypercubes](https://arxiv.org/abs/2611.14906), arXiv:2611.14906v1, 11 de noviembre de 2026. Leídas las páginas 1 a 3 y 11 a 14 del PDF.

- Teorema 1.4: «The frustration index of the fully frustrated 9-cube is $F_9=772$». A continuación: «the largest edge set of $Q_9$ meeting every square in an odd number of edges has $9\cdot2^8-772=1532$ edges». Es nuestra proposición. La cota inferior la toma de Bil812 y atribuye el valor a Marinari, Parisi y Ritort.
- La sección 5 usa el mismo esqueleto que nuestras secciones 2 y 3. Residuo entero $q$ con $A_9q=-3q$ y $\|q\|^2=6\delta$ (5.1), división en dos mitades, forma $a=rk+u^\mathsf TCu$ (5.2) y aristas negativas del soporte sin ciclos de cuatro. Nuestro $y$ es su $q$ salvo signos por vértice.
- Diferencias. Wang acota con la norma de operador (lema 5.1) y una cota de Kővári–Sós–Turán (lema 5.2), prueba $\|q\|^2\ge2r^2$ para todo $n=r^2$ con $r\ge3$ y excluye $\delta=3$ con un argumento de paridad sobre el caso de igualdad. Nosotros excluimos ese caso ($a=1$) con las dos caras de 682 y usamos una tabla finita. Nuestra variante solo vale para $n=9$ y depende de la cota de $Q_8$.
- La cota de la sección 1 es la (1.1) de Wang, que la atribuye a Derrida y colaboradores (1979), pp. 620–621. Según la búsqueda, Minamoto, arXiv:2603.29127v5, prueba los óptimos con cuadrados impares en dimensiones seis a ocho y planteaba como problema abierto si se alcanzan 1536 en $Q_9$. No hemos leído ninguno de los dos.
- Proposición 5.4 de Wang: la cota espectral se alcanza si y solo si $n$ es potencia de cuatro. Sigue abierto $F_{25}$.

El preprint tiene cinco semanas, un autor, sin revisión por pares, y declara uso de OpenAI Codex. Zhou y colaboradores lo citan en su v3 como [19]. Nuestra búsqueda inicial en `literature.md` no lo localizó.

**Límites de la búsqueda.** Consultas en web y arXiv sobre «fully frustrated hypercube», «frustration index» con 772 y 1532, Erdős 86 y vectores propios $\pm1$ de la matriz de Huang. Sin acceso al texto completo de Laplante, Naserasr, Sunny y Wang (2026), Parisi y Potters (1995) ni Derrida y colaboradores (1979). No se consultaron MathSciNet, zbMATH ni listas de citas.

### Qué queda como posible aportación

- Una **comprobación independiente** del teorema 1.4 de un preprint reciente sin revisar. La coincidencia de dos tratamientos distintos del caso $\delta=3$ refuerza ambos.
- Una **formalización en Lean** de $F_9=772$. Encaja con la ruta E y sería una validación, no un teorema nuevo.
- El segundo testigo no isomorfo de 1532. Falta comprobar si Wang o Minamoto describen los óptimos.

Ninguna justifica por sí sola un artículo. La pregunta de la partida, 1533 sin restricción de paridad, sigue abierta.

## Afirmaciones del resumen de la sesión anterior

| Afirmación | Veredicto |
|---|---|
| Los dos ejemplos de 1532 tienen uno o tres lados en cada cuadrado | Comprobado |
| El máximo con cuadrados impares en $Q_9$ es exactamente 1532 | Cota superior revisada sin objeciones. Cota inferior por la lista de Bil812 |
| Candidato a publicación si el resultado es desconocido | No lo es. Teorema 1.4 de Wang, 11 de noviembre de 2026 |
| Los 62 certificados mantienen la paridad en su elección de puentes | Comprobado. Además usan siempre el color mayor |
| Tabla de 30, 5, 12 y 15 configuraciones con 168, 159, 158 y 157 puentes | Comprobado sobre los archivos. Cobertura de 17 a 19 sin contrastar |
| Crecimiento de aproximadamente ×3 por vértice | Los tiempos 20,5, 60,0 y 182,7 s dan ×2,93 y ×3,05. Son tres puntos |
| Un cambio de corte conserva la paridad de la mitad | Correcto. En esta familia toda mitad tiene un número par de aristas, así que 681 exige cuadrados con cero o dos lados |
| Toda solución de 1533 tiene un corte 682 + 682 + 169 o 682 + 681 + 170 | Correcto **si** vale el máximo general de 682 en $Q_8$ de Zhou y colaboradores, que no hemos reproducido |
