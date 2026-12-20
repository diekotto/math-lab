# Cambiar o desplazar las 79 cifras

Partimos de las 32 856 listas del [archivo con hasta tres errores](tramos.md#partir-de-listas-con-errores), las 113 finalistas y las ocho listas A a H. Tras identificar cambios de nombres e inversión quedan 32 867 particiones. La pregunta es qué se alcanza sin sobrepasar un coste fijado. El conjunto de inicio admite muchos componentes conexos.

## Qué se permite

En todos los recorridos se puede sustituir una cifra por otra o quitar una cifra por un extremo y añadir una cualquiera por el opuesto. En dos recorridos se admite además permutar dos posiciones o asignar dos cifras arbitrarias a dos posiciones. En estos recorridos el coste es el número de progresiones que tienen menos de tres colores. La última variante vuelve a los cambios simples y desplazamientos y cobra las [condiciones elementales distintas](../hypotheses.md#separar-los-fallos-de-cada-progresión).

Cada operación es reversible y se transporta por inversión o cambio de nombres. Por eso se puede trabajar con la mínima de las dos lecturas renombradas por orden de aparición. Si los extremos de una arista están a distancias $i,j$ del conjunto inicial, cada uno permite llegar al otro en un paso. Luego $|i-j|\le1$. Para generar la capa siguiente basta distinguir las claves de la anterior, la actual y la siguiente. Se guardan las 79 cifras completas en cuatro enteros. Una colisión en la tabla no identifica claves diferentes.

## Cuándo se puede saltar

Si una de las dos sustituciones da por separado una lista de coste admisible, ya se llega al resultado en dos pasos. Basta añadir el salto cuando **ambas** sustituciones superan el límite $k$. Esta condición es la misma al recorrer la arista al revés.

Sea $e$ el coste inicial, $z=k-e$ y sean $u,v$ los excesos positivos de los dos resultados intermedios sobre $k$. Si los cambios afectaran a filas disjuntas, el exceso final sería $z+u+v$. Para cada fila común sean $a,b,c,d$ sus indicadores de fallo al principio, tras el primer cambio solo, tras el segundo solo y al final. Hay que sumar la corrección $a+d-b-c$ por cada fila común. Cada corrección es al menos $-2$.

- Si las posiciones no comparten ninguna fila, el salto es imposible.
- Si comparten una sola, se requiere $z=0$, $u=v=1$ y corrección $-2$. La fila debe pasar al principio y al final, y fallar con cada cambio por separado. Sus dos cifras intactas tienen que ser iguales. Si fueran distintas, las dos cifras originales estarían entre ellas por los dos fallos intermedios, contra la validez inicial. Con las intactas iguales, las otras dos son distintas y evitan el color repetido en ambos extremos. Para fallar por separado tienen que intercambiarse.
- En las demás parejas se calculan las correcciones solo si el número de filas comunes multiplicado por dos alcanza $z+u+v$.

La poda conserva las componentes conexas. Las distancias por pasos podrían cambiar.

## Contar una terna una sola vez

Para el coste elemental una progresión aporta cero, uno o siete fallos. Siete solo si es monocroma. Al sumar hay que restar una unidad por cada terna monocroma que se haya contado en dos filas. Son las tres posiciones interiores de las 741 progresiones de cinco términos. Para cada terna, si dos cifras coinciden se resta una unidad en la entrada del coste de la tercera que las haría coincidir a las tres.

En un desplazamiento a la izquierda, con índices de 0 a 78, desaparece la cifra 0 y se añade la 79. Al retirar las contribuciones de las filas que empiezan en 0 hay que devolver una unidad por cada terna monocroma $(d,2d,3d)$ con $1\le d\le19$. Al sumar las filas que acaban en 79 se descuenta una por cada terna monocroma $(79-3d,79-2d,79-d)$ en el mismo rango. Ninguna de esas ternas usa la cifra añadida. La otra dirección se consigue invirtiendo la lista.

La [tabla de costes](../experiments/costes.h) guarda siete contadores de ocho bits por posición. Una posición interviene en 65 filas como máximo. Una fila solo puede pasar a cobrar siete al cambiar una cifra si las otras tres ya coinciden. En tal caso ya fallaba. Con coste elemental a lo sumo cuatro fallan como mucho ocho filas por la doble aparición de alguna terna. Por eso cada contador está acotado por $65+6\cdot8=113$. Al calcular las opciones de la nueva cifra hay a lo sumo 26 filas y $26\cdot7=182$. Las restas de duplicados siempre tienen las dos contribuciones previas.

## Resultados

| Operaciones | Tope | Coste 1 | Coste 2 | Coste 3 | Coste 4 | Total |
|---|---:|---:|---:|---:|---:|---:|
| Una y desplazar | 3 | 48 | 6040 | 316 632 | | 322 720 |
| También permutar | 3 | 48 | 6185 | 330 761 | | 336 994 |
| También dos cambios | 3 | 48 | 6185 | 336 059 | | 342 292 |
| Una y desplazar | 4 | 48 | 6193 | 341 392 | 8 632 771 | 8 980 404 |
| También permutar | 4 | 48 | 6196 | 344 317 | 9 271 193 | 9 621 754 |

Las [48 clases de un fallo](variantes.md) son las mismas en estos recorridos. No se encontró una solución. Los recuentos se refieren a los orígenes y movimientos indicados. La validez de los certificados de cobertura se comprueba desde las listas guardadas sin depender de la exhaustividad de este procedimiento.

| Coste por condición distinta | Tope | Coste 1 | Coste 2 | Coste 3 | Coste 4 | Total |
|---|---:|---:|---:|---:|---:|---:|
| Una y desplazar | 3 | 70 | 9738 | 486 038 | | 495 846 |
| Una y desplazar | 4 | 70 | 10 132 | 570 715 | 16 221 518 | 16 802 435 |

En estos dos recorridos se retiraron del conjunto inicial las 1616 clases con alguna fila monocroma. Las 31 251 restantes cuestan a lo sumo tres, porque sin una fila de ese tipo cada progresión fallida solo aporta un error y algunas los comparten.

Entre las 580 917 clases del último recorrido de coste a lo sumo tres, el recuento por progresiones da 48, 6060, 326 028, 206 030, 40 576 y 2175 clases de uno a seis fallos respectivamente. En particular las 70 de una infracción elemental constan de las 48 de una progresión y otras 22 donde falla una misma terna en dos progresiones. Una infracción única tiene que ser una terna o dos parejas disjuntas. Dos progresiones distintas no pueden contener las mismas dos parejas pues tienen cuatro puntos en total.

[Programas y parámetros](../experiments/README.md#cambios-y-desplazamientos) · [Controles](../review/2026-12-20-capas.md)
