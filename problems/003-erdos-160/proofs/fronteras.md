# El mínimo al borrar un punto de un intervalo

Sea $h(S)$ el menor número de colores que permite dar al menos tres colores a cada progresión aritmética de cuatro términos distintos contenida en $S$. Adoptamos $h(\varnothing)=0$. Se quita un punto sin cambiar ninguna distancia.

**Resultado asistido por ordenador.** La tabla siguiente determina $h([n]\setminus\{t\})$ para $1\le t\le n\le79$. Además decide si bastan $k$ colores para cada $0\le k\le6$ **en toda longitud**, incluso más allá de 79. Las cotas superiores se comprueban en Lean sin premisas externas. Para la equivalencia hay [48 exclusiones verificadas por dos programas](../review/2026-12-20-fronteras.md).

## Cómo leer la tabla

Contamos los puntos a cada lado del hueco y ponemos primero el lado mayor. Así obtenemos $x=\max(t-1,n-t)$ e $y=\min(t-1,n-t)$. Leemos las filas por orden. Sirve la primera que contenga una pareja $(u,v)$ con **$x\le u$ e $y\le v$ a la vez**. Si ninguna sirve y $n\le79$, el mínimo es siete.

| Colores disponibles | Parejas máximas |
|---:|:---|
| 0 | (0, 0) |
| 1 | (3, 2) |
| 2 | (3, 2) |
| 3 | (6, 6) · (9, 4) · (10, 1) · (12, 0) |
| 4 | (12, 12) · (15, 10) · (16, 9) · (17, 7) · (18, 6) · (19, 4) · (20, 2) · (21, 1) · (22, 0) |
| 5 | (20, 19) · (22, 18) · (23, 17) · (24, 16) · (25, 13) · (26, 12) · (27, 11) · (28, 9) · (29, 8) · (30, 7) · (31, 5) · (32, 3) · (33, 2) · (34, 1) · (35, 0) |
| 6 | (30, 29) · (32, 27) · (33, 26) · (35, 24) · (37, 22) · (38, 20) · (39, 19) · (40, 18) · (41, 15) · (42, 14) · (44, 13) · (45, 9) · (47, 8) · (48, 7) · (49, 5) · (50, 4) · (51, 3) · (53, 1) |

Por ejemplo, al borrar el punto 30 de 60 obtenemos $(30,29)$ y bastan seis. Al borrar el 29 obtenemos $(31,28)$ y hacen falta siete. El par $(30,29)$ es demasiado corto por el lado largo, y el par $(32,27)$ por el lado corto. La igualdad entre las filas de uno y dos colores se debe a que ambos fallan en cuanto queda una sola progresión.

| Mínimo | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Parejas $(n,t)$ | 1 | 14 | 0 | 72 | 220 | 443 | 916 | 1494 |

## Por qué funciona

Invertir y trasladar preservan las progresiones. Una lista para $(u,v)$ con $u$ posiciones a la izquierda del hueco y $v$ a la derecha da una para $(x,y)$ al cortar los $u-x$ puntos de la izquierda y los $v-y$ de la derecha. Si el lado mayor estaba a la derecha, invertimos. Los [testigos de la tabla](../lean/Erdos160/Fronteras.lean) se leen en decimal con ceros iniciales hasta longitud $u+1+v$, ignorando la cifra $u+1$. Para siete colores se utiliza el [testigo de longitud 79 que omite exactamente $t$](omisiones.md) y se retira el sufijo posterior a $n$.

Queda demostrar que si una fila no sirve, no existe ninguna lista con esa paleta. Recorremos sus parejas en orden de primera coordenada creciente. Empezamos con $a=0$. En cada pareja $(u,v)$ sabemos que $a\le x$. Si $x>u$, pasamos a la siguiente con $a=u+1$. Si $x\le u$ e $y>v$, necesariamente $u>v$ y tenemos

$$x\ge\max(a,v+1),\qquad y\ge v+1.$$

Basta excluir $(\max(a,v+1),v+1)$ en ese paso. Si se termina la fila sin detenerse, basta excluir $(a,0)$. Esto produce una lista finita de parejas rechazadas que cubre cualquier fallo, sin acotar de antemano la longitud del intervalo.

- Con cero colores se excluye $(1,0)$. Con uno o dos se excluyen $(4,0)$ y $(3,3)$ por las filas $(1,2,3,4)$ y $(1,3,5,7)$.
- Con tres, cuatro y cinco colores quedan respectivamente 4, 9 y 16 parejas. Los [dos programas](../experiments/fronteras.py) enumeran directamente cada pareja situando el hueco en $x+1$ de una lista de longitud $x+1+y$. Todos los resultados son vacíos.
- Con seis quedan 19 parejas. Las ocho primeras tienen longitud al menos 59 y quedan excluidas por la [clasificación de los huecos en 59 y sus ampliaciones](ausencias.md). Para las once restantes se usan cinco recortes.

## Los cinco recortes de seis colores

Una solución con $x\ge u$ e $y\ge v$ contiene un recorte con $(u,v)$. Enumeramos todo ese recorte y probamos añadir cifras a ambos lados hasta que no quede ninguna ampliación. En todos los casos conservamos el punto vacío. Cada ampliación válida conserva todas las filas anteriores, de modo que así se cubre el cuadrante $x\ge u,\ y\ge v$. La última columna contiene sus máximos.

| Longitud y punto | $(u,v)$ | Cantidades por longitud desde el recorte | Parejas máximas alcanzadas |
|---|---|---|---|
| 54, 42 | (41,12) | 4721, 1182, 280, 49, 6 | (41,15), (42,14), (44,13) |
| 54, 46 | (45,8) | 622, 124, 21 | (45,9), (47,8) |
| 54, 48 | (47,6) | 149, 42, 23 | (47,8), (48,7) |
| 51, 50 | (49,1) | 31 419, 8539, 3391, 333, 19 | (49,5), (50,4), (51,3), (53,1) |
| 54, 54 | (53,0) | 198, 4 | (53,1) |

Por ejemplo, $(52,2)$ contiene el recorte $(49,1)$. Ampliando el recorte llegamos a $(51,3)$ y a $(53,1)$, pero a ninguna pareja que alcance a la vez 52 por un lado y dos por el otro. El [control de las fronteras](../experiments/fronteras.py) comprueba para cada una de las once exclusiones que hay al menos un cuadrante que la decide.

Los datos anteriores determinan el mínimo tras una omisión individual. Para el intervalo completo de 79 la alternativa entre siete y ocho continúa abierta.
