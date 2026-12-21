# Auditoría de A1–A4 antes de una entrega parcial

21 de diciembre de 2026 · [A4](2026-12-21-a4.md) · [Prueba de 25](../proofs/optimo.md) · [Prueba de 26](../proofs/optimo26.md) · [Contraste independiente](../experiments/auditoria_a4.py)

**Veredicto.** No se ha encontrado ningún error. Se han releído línea a línea las pruebas de 25 y 26 y se ha reproducido todo el paquete. Un contraste escrito desde cero, sin importar módulos del laboratorio, coincide con todas las cifras. Sigue en nivel 1, con la reducción combinatoria comprobada solo a mano.

## Reproducción

`verifica-a4.sh`, que incluye A3, pasa completo con Python 3.15.3 y Lean 4.37.1. Corre 33 pruebas, compila 19 módulos y supera `leanchecker` y `con-ron --verified` con 3555 y 2955 declaraciones. Solo aparecen `propext`, `Classical.choice` y `Quot.sound`, sin `sorry`. En el sandbox de Claude Code falló el `mktemp` sin plantilla de ambos guiones. Se repitió con una copia que escribe la exportación en un directorio permitido, sin otros cambios.

## Contraste independiente

`python3 -B experiments/auditoria_a4.py 240 2026` tardó 8 min en un núcleo.

| Comprobación | Método propio | Resultado |
|---|---|---|
| Histogramas de A, R, B e I | Recorrido de los 11 025 residuos de $n$ | Coinciden con las tablas |
| Colisiones desde 11 | Factorización completa de $2^d-1$ con Miller–Rabin determinista y rho de Pollard | Ninguna, con $d\le64$ para A y $d\le59$ para B |
| Cocientes $u_{17},\dots,u_{26}$ | Misma recurrencia con primos hasta $10^5$ | Menores que los del certificado, también por debajo de 1/140 y 1/149 |
| $1-\mu(A)/\mu(R)$ | Inclusión y exclusión con 90 cifras y primos hasta $10^6$ | 0,5861443, frente a 0,5861383 |
| $1-\mu(B)/\mu(I)$ | Ídem | 0,5277423, frente a 0,5277413 |
| Optimalidad local | Todos los movimientos de una etiqueta en $\mathbb Z/20\times\mathbb Z/21$ | A y B son mínimos locales |
| Rivales | 37 y 30 recocidos con pulido completo, 240 s por tamaño | Se igualó el óptimo sin mejorarlo |

Las diferencias en la sexta cifra se deben a omitir los primos mayores que $10^6$. Ese error relativo, del orden de $2\cdot10^{-4}$ en $\mu$, es coherente con los valores absolutos. La búsqueda heurística no demuestra nada, pero podría haber refutado el teorema y no lo ha hecho.

## Lectura de las pruebas

- **Reducción a la criba.** La partición de bloques, la relajación desde 11 y la cota de cola $N/Y+\sqrt N$ son correctas. La relajación solo favorece al rival.
- **Recurrencia de cocientes.** Se han comprobado la fórmula de $F_{m-1}$, la cota de la unión y la monotonía. En Lean, `cota26` usa $q/(p^2q+i(10^9-q))$, la misma expresión, con cola $1/4000$. El margen en $m=18$ es estrecho: 0,0067008 frente a $1/149=0,0067114$.
- **25, secciones 3–5.** Se han rehecho los casos de seis, cinco, dos y tres cincos, el recuento $18(p+q)-pq$ y los coeficientes del polinomio de momentos.
- **26, secciones 2–5.** Se han rehecho las barreras $L(B)<6F_{17}+224F_{18}<8F_{17}<F_{16}$, el recuento $19(p+q)-S-4D$, las cotas $h_9\le6$, la exclusión de columna compartida, la de cincos en ambas filas y la de tres cincos en una fila, así como las igualdades forzadas de la sección 5. `certifica26.py` enumera exactamente la familia que deja la sección 5.
- **Empate.** La necesidad usa [digitos.md §6](../proofs/digitos.md#6-cuándo-se-alcanza-el-supremo), que también vale para separaciones en 5 y 7. Correcto.

## Objeciones para un lector externo

1. **El punto débil es la reducción a mano.** El dictamen de [7fa8wy](https://erdosproblemaday.com/submission/7fa8wy) sobre 25 dice que la optimalidad global «rests on a long case analysis we only read». Para 26 ocurrirá lo mismo. Lean comprueba los números y las desigualdades finales, pero no que todo rival caiga en la familia. Para una entrega de 26 conviene una enumeración exhaustiva por ordenador del modelo abstracto, independiente de la prueba escrita, o formalizar el paso de las secciones 3–5.
2. **Redacción.** En 26, la elección del refinamiento se fija en la sección 1 y se usa en la sección 5 con «capacidades agotadas». Conviene repetir allí que las condiciones de las secciones 2–4 se aplican al modelo ya refinado, como hace la prueba de 25.
3. **Novedad.** El registro completo de Towell sigue sin leerse.
4. **Estado de envíos.** `research/active.md` dice que no se ha enviado nada de la 004. La web muestra el envío 7fa8wy, del 21 de diciembre, con el resultado de 25, la versión 2361c94 y el dictamen PARTIAL. Su declaración de herramientas atribuye el trabajo a «OpenAI Codex (GPT-6)». Hay que confirmarlo con el jugador y corregir el registro.

## Respuesta posterior · 21 de diciembre

Se comprobó la página pública de 25 y se corrigió el registro. La [sección 5](../proofs/optimo26.md#5-qué-fuerza-la-igualdad-en-seis) vuelve a explicitar el refinamiento. El [verificador conjunto](../experiments/global_check.py), posterior a esta auditoría, empieza antes de la clasificación manual. La [nota](../paper/fixed-exponents.md) justifica su cobertura. El contraste truncado de la tabla es aproximado, con diferencias absolutas de unas seis y una millonésimas en las reducciones respectivas. Las cotas certificadas proceden de A3 y A4. Sigue pendiente el texto completo de Towell.
