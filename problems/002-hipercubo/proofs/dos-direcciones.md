# Conservar dos direcciones de un testigo determina el máximo

**Teorema.** Tomemos cualquiera de los seis grafos $H$ de la tabla. Sea $G\subseteq Q_9$ sin cuadrados completos. Si $G$ contiene todas las aristas de $H$ en dos direcciones distintas, entonces $|G|\le1532$. En la igualdad $G=H$, salvo que las dos direcciones sean las de 168 y 174 aristas. En ese caso cabe también el compañero indicado y no hay más opciones.

Solo se obliga a conservar las aristas elegidas en las dos direcciones. Se permite añadir aristas en las nueve. La conclusión vale también tras cualquier simetría del cubo aplicada al testigo y las direcciones. Por tanto **para llegar a 1533 hay que retirar aristas en al menos ocho direcciones** de cada uno de estos ejemplos.

| Grafo, identificado por sus ciclos de seis | Compañero | Parejas sin alternativa | Máximo de rondas en esas parejas |
|---|---:|---:|---:|
| [7736, Bil812](../experiments/bil812/edges_q9_1532.txt) | 7737 | 35 | 96 |
| [7733, corte de dieciséis](../experiments/testigo_dieciseis.txt) | 7742 | 35 | 81 |
| 7737, inversión en el de 7736 | 7736 | 35 | 99 |
| 7742, inversión en el de 7733 | 7733 | 35 | 117 |
| [7708, segunda lista de Bil812](../experiments/bil812/q9b_spin_6.txt) | — | 36 | 83 |
| [7726, búsqueda directa](../experiments/testigos_directos.py) | — | 36 | 70 |

Los seis recuentos de ciclos son distintos, luego los grafos no son isomorfos ni siquiera como grafos abstractos. Estos números solo sirven como etiquetas dentro de la tabla. Falta saber si la conclusión se extiende a otros óptimos.

## 1. Inversión para cualquier óptimo impar con una dirección de 174

Por la [rigidez de los grados](rigidez-1532.md), los dos vértices de grado ocho se unen en la dirección con 168 aristas. En ambos falta la dirección con 174 aristas. Las dos hojas correspondientes tienen grado siete. Estos cuatro vértices forman un cuadrado $C$ con un único lado elegido, pues el lado opuesto al de los centros tiene que faltar por paridad.

Agrupamos los vértices en copias de $C$ indexadas por los otros siete bits. El nivel es la distancia a $C$. Las 28 aristas de nivel cero a nivel uno están elegidas, ya que cada vértice de $C$ tiene sus siete salidas elegidas. En cada copia del primer nivel se eligen por tanto los tres lados complementarios a los de $C$, por paridad en los cuadrados transversales.

Cada vértice del primer nivel tiene exactamente tres aristas elegidas hacia el segundo. En efecto, encima de los centros tiene grado cinco, una arista hacia el centro y una en su copia. Encima de las hojas tiene grado seis, una hacia la hoja y dos en la copia. Desde cada vértice del segundo nivel llega exactamente una arista elegida al primero por paridad en el cuadrado correspondiente con vértice en $C$.

Invertir todas las aristas entre los niveles uno y dos conserva todos los grados y cambia 84 aristas elegidas por 84 ausentes. Es el corte del conjunto de los niveles cero y uno, así que también conserva la paridad de cada cuadrado. Es una involución sin puntos fijos sobre los grafos etiquetados con este perfil.

En los dos primeros ejemplos, $C$ tiene vértices 396, 397, 412, 413. Las dos direcciones son los bits 0 y 4. La inversión se reproduce a partir de ese cuadrado con la función `switch` del [verificador](../paper/pairs.py).

## 2. Un certificado de unicidad

Llamemos fijas a las aristas que exigimos conservar. Podemos exigir también que una arista concreta ausente en $H$ siga ausente. Para cada arista $e$ ausente en $H$ que se permite añadir, se eligen $k$ cuadrados donde $e$ era la única ausencia. Se admite repetición. La carga de una arista de $H$ es el número de veces que se usa en esas listas.

**Criterio.** Si toda arista de $H$ que se permite retirar tiene carga estrictamente menor que $k$, entonces $H$ es el único grafo admisible con al menos 1532 aristas.

En efecto, sean $A=G\setminus H$ y $R=H\setminus G$. Para cada $e\in A$ cada una de sus $k$ entradas ha de contener alguna arista de $R$, pues de otro modo se cerraría ese cuadrado. Se obtiene

$$k|A|\le\sum_{b\in R}\operatorname{carga}(b)\le(k-1)|R|.$$

Si $|G|\ge|H|$, entonces $|A|\ge |R|$ y ambas diferencias son vacías. El argumento utiliza solo cuadrados con tres lados elegidos en $H$.

## 3. Las comprobaciones finitas

El [programa](../paper/pairs.py) elige una entrada por lista en cada ronda. Cada arista obligatoria tiene precio cero. Las demás tienen precio dos elevado a su carga. Se elige un cuadrado que minimiza la suma de los tres precios. Doblar los precios de los tres lados registra exactamente la nueva carga. En la primera ronda $k$ en que todos los precios son estrictamente menores que $2^k$ se cumple el criterio. La elección minimizadora solo ayuda a encontrar certificados. No se presupone que funcione en general.

Para la pareja excepcional se divide el problema según esté elegida o ausente la arista $(12,268)$. En la primera rama se usa como referencia el grafo inicial y se obliga a conservarla. En la segunda se usa su compañero, en el que falta, y se prohíbe añadirla. Los grafos de cada pareja coinciden en los bits 0 y 4. Así las dos ramas cubren todo grafo que conserve esas direcciones. El criterio se cumple a las 89 y 139 rondas para 7736 y 7737, y a las 105 y 173 para 7733 y 7742.

Desde la carpeta del problema basta ejecutar `python3 -B paper/pairs.py`. Las 212 comprobaciones ordinarias y las cuatro ramas excepcionales usan enteros. También se comprueban las seis listas, sus 4608 cuadrados, las aristas por dirección y los ciclos de seis. [Revisión independiente de los recuentos](../review/2026-12-19-dos-direcciones.md).
