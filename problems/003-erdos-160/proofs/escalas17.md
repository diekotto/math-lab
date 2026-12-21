# Diecisiete términos con cuatro colores

21 de diciembre de 2026 · [Datos del cálculo](../review/2026-12-21-escalas17.md) · [Antecedentes](../literature.md#diecisiete-términos-en-progresión).

Consideramos una coloración de $[n]$ con siete colores disponibles en la que cada progresión aritmética de cuatro términos tiene tres o más colores. Exigimos además que alguna progresión de **17 términos** de paso $d$ en ese intervalo utilice a lo sumo cuatro colores.

**Resultado asistido por ordenador.** Los intervalos que admiten esta restricción para los pasos uno, dos y tres son exactamente los de la tabla. Las clases se cuentan salvo inversión de la lista y cambio de nombres.

| Paso | Longitudes | Clases en el extremo superior | Comienzo de un ejemplo en ese extremo |
|---:|---:|---:|---:|
| 1 | 17 a 73 | 2 | 43 |
| 2 | 33 a 70 | 2 | 38 |
| 3 | 49 a 72 | 28 | 10 |

Los [32 representantes](../experiments/escalas17.txt) están en ese orden. Un ejemplo por paso es

~~~text
0120013454033626515361146552123044306506462235311251132355204460630643041
0102134003425236615014502523613414336146052245461601320266356151020542
001213450342353662165541105320540306642661552124324510306164125206033215
~~~

Con el paso cuatro, la longitud mínima para que quepan las marcas es 65. Se verificó la imposibilidad en 79, lo que excluye todos los tamaños mayores para este paso. Las [47 clases de 72 con 18 marcas de paso cuatro](escalas18.md) dan el otro extremo de la estimación. Por tanto, el máximo para este paso está entre 72 y 78, ambos incluidos.

**Consecuencia.** En 79 y 80, cada progresión de 17 términos de una coloración válida con siete colores necesitaría al menos cinco. En 79 hay $63+47+31+15=156$ de esas progresiones. Una solución que use cinco o más en todas ellas podría seguir existiendo.

## Prueba

La progresión ocupa $1+16d$ sitios de extremo a extremo. Si empieza en $a$ dentro de una lista de longitud $n$, está contenida en un subintervalo de cualquier longitud $b$ entre $1+16d$ y $n$. Basta empezar ese subintervalo en $1+\min(a-1,n-b)$. Recortar la lista mantiene la validez y la restricción. Esto da todos los tamaños inferiores a cada ejemplo hasta el mínimo posible.

Para los tres primeros pasos se enumeran todas las palabras internas de 17 cifras sobre cuatro colores y todas las posiciones de las marcas que permiten las ternas monocromas. Se ensayan los siete colores en los lugares libres por [dos programas](../review/2026-12-21-escalas17.md). La lista exhaustiva en cada extremo superior es la del archivo enlazado. En el paso tres, 18 clases admiten dos progresiones consecutivas de 17 marcas dentro de una de 18. Las otras diez admiten una sola.

Al intentar añadir una cifra a cualquiera de los dos extremos de cada representante, siempre falla alguna fila. Si existiera una lista más larga, el recorte anterior daría una de ese catálogo que se podría ampliar al menos por un lado. Para el paso cuatro se usa directamente el resultado negativo de la enumeración en 79. A partir del paso cinco hacen falta al menos 81 lugares, lo que prueba la consecuencia.

[Lean](../lean/Erdos160/Escalas17.lean) comprueba los tres ejemplos. Los teoremas de los límites y de la consecuencia suponen las cuatro exclusiones finitas. No se formaliza en ellos el recuento de clases.
