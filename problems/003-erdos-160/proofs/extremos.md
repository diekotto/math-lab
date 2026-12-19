# Cómo comprobar los dos extremos

Llamamos fallo a una progresión de cuatro términos que usa uno o dos colores. Todos los índices de esta nota empiezan en 1.

## Fijar el interior

Sea $w$ cualquier coloración de las posiciones 2 a 78. Hay $\sum_{d=1}^{25}(77-3d)=950$ progresiones interiores. Llamemos $F$ al número que falla. Para cada salto de 1 a 25 hay una progresión que empieza en 1 y otra que acaba en 79. Cada una tiene tres puntos interiores.

Si esos tres puntos usan un solo color, cualquier elección del cuarto punto deja un fallo. Si usan dos, fallan exactamente esos dos colores. Si usan tres, ninguna elección falla. Este criterio aparece en el [trabajo de progression-replay](../literature.md#qué-aprendemos-de-la-construcción-de-78).

Sean $L(x)$ y $R(y)$ los números de fallos que deja cada extremo al aplicar esa regla. Solo hay una progresión con ambos extremos, pues $1+3d=79$ obliga a $d=26$. El mínimo número de fallos con el interior dado es

$$
F + \min_{0\le x,y<7}
\left(L(x)+R(y)+\mathbf{1}_{\lvert\{x,w(27),w(53),y\}\rvert<3}\right).
$$

Las cuatro partes son disjuntas y cubren las 1001 progresiones. Si $F$ ya alcanza el mejor resultado guardado, ese interior no puede mejorarlo. Esta observación permite saltar la evaluación de sus extremos. El buscador sigue cambiando el interior.

## Cuándo se estorban los extremos

Supongamos que $F=0$. Sean $A$ y $B$ los colores que dejan cero fallos por la izquierda y la derecha por separado. Ambos conjuntos tienen que ser no vacíos.

- Si $w(27)$ y $w(53)$ son distintos, basta y es necesario que $A\cup B$ contenga un color diferente de ambos. Se elige ese color en el extremo que lo permita y cualquier color admisible en el otro.
- Si $w(27)=w(53)=z$, ambos extremos deben evitar $z$ y diferir entre sí. Tras quitar $z$ de $A$ y $B$, deben quedar dos conjuntos no vacíos cuya unión tenga al menos dos elementos. Si las primeras elecciones coinciden, alguno de los dos conjuntos ofrece otra.

El [contraste directo](../experiments/extremos.mjs) compara las filas fallidas completas con el [verificador por extremos de cada progresión](../experiments/verificar.mjs). Esta reducción caracteriza qué interiores sirven. Queda por decidir si existe alguno.
