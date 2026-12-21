# Dieciocho términos con cuatro colores

21 de diciembre de 2026 · [Datos del cálculo](../review/2026-12-21-escalas18.md) · [Antecedentes](../literature.md#dieciocho-términos-en-progresión).

Sea $w$ una coloración de $[n]$ con siete colores disponibles en la que cada progresión aritmética de cuatro términos tiene tres o más colores. Exigimos además que alguna progresión de **18 términos** de paso $d$ en ese intervalo utilice a lo sumo cuatro colores.

**Resultado asistido por ordenador.** Para cada uno de los cuatro pasos, el intervalo admite tal coloración precisamente en las longitudes de la tabla. Se cuentan clases hasta lectura inversa y permutación de las etiquetas.

| Paso | Longitudes | Clases en el extremo superior | Comienzo de un ejemplo en ese extremo |
|---:|---:|---:|---:|
| 1 | 18 a 70 | 195 | 50 |
| 2 | 35 a 68 | 12 | 26 |
| 3 | 52 a 72 | 18 | 10 |
| 4 | 69 a 72 | 47 | 1 |

Los [272 ejemplos](../experiments/escalas18.txt) se agrupan por paso. En el mismo orden, la primera lista de cada grupo es la siguiente.

~~~text
0012310304154426165205253036614311466201203022533455141665464151641002
00120234151452204146306433260625510553432611431325060541316642026064
001213450342353662165541105320540306642661552124324510306164125206033215
001203453564261231400644532430552621316350115045066322140216343025012245
~~~

**Consecuencias.** En 72 hay exactamente 65 clases con una progresión de 18 como la descrita. En cada una aparece una sola progresión de esos cuatro pasos y su paso es tres o cuatro. Desde 73 hasta 85, cada progresión de 18 términos en una coloración válida con siete colores tiene al menos cinco colores. El paso cinco empieza a caber en 86. En 79 se cubren las $62+45+28+11=146$ progresiones. Esto no impide por sí solo colorear 79 con siete colores.

## Demostración

Si la progresión empieza en $a$, ocupa un intervalo de tamaño $1+17d$. Para pasar de $n$ a cualquier tamaño $b$ entre $1+17d$ y $n$ se restringe la lista al subintervalo de longitud $b$ con inicio $1+\min(a-1,n-b)$. Contiene la progresión y mantiene las distancias. Para cada paso basta mostrar la existencia en el extremo superior y la imposibilidad una posición más allá.

Las 1135 palabras de longitud 18 que pasan las filas internas se obtienen introduciendo los cuatro nombres por orden de aparición. En una ubicación concreta excluimos las que dejan tres marcas iguales en una fila con una posición libre. Las demás se colocan en todos los comienzos permitidos y se eliminan las repeticiones por reflexión. Las dos [enumeraciones](../experiments/escalas18.py) intentan entonces las siete etiquetas en las posiciones libres, con propagación de las [desigualdades necesarias](plantillas.md#comprobación-por-dominios). Los pasos uno a tres se comprobaron en los dos tamaños de la frontera.

En el paso cuatro, toda lista válida con la progresión pedida contiene una de longitud 69 con las marcas en $1,5,\ldots,69$. Se enumeran todas las listas de ese tamaño para las 571 plantillas. Desde ahí se añade una cifra libre por la izquierda o por la derecha y se comprueban todas las filas que tocan la cifra. La inversión intercambia las dos operaciones. El renombrado respeta las siete alternativas. Al eliminar duplicados quedan 5328, 2109, 481, 47 y 0 clases para las longitudes de 69 a 73. Esto prueba el último máximo. La unicidad de la progresión señalada en cada ejemplo de la tabla se comprueba por inspección exhaustiva de la lista, sin presuponerla al enumerar.

[Lean](../lean/Erdos160/Escalas18.lean) comprueba cuatro ejemplos, la restricción a un subintervalo y el paso desde las cuatro exclusiones a las longitudes de la tabla. La hipótesis `Cortes` reúne las cuatro exclusiones y queda fuera de Lean, al igual que los recuentos de clases.
