# Control de la exclusión de cuatro direcciones

**Hipótesis revisada.** La [prueba](../proofs/direcciones.md) impone un límite a la unión de direcciones que aparecen en los cuadrados pares. Podría haber muchos cuadrados en esas mismas direcciones. El recuento incluye tanto los vacíos como las dos formas de elegir dos lados.

1. De los seis cuadrados de cada cubo de tres dimensiones, los que contienen el bit de traslación son impares si ese bit queda fuera de las cuatro direcciones. Los otros dos tienen por tanto la misma paridad. Se copia el patrón de paridades, sin afirmar que se copien las aristas.
2. En un bloque los cuatro cuadrados pares provienen de una partición en dos pares. El cubo de tres dimensiones que se obtiene fijando un bit contiene cero o dos de ellos. Esto fuerza que los dos que no cambian ese bit lo fijen al mismo valor. No se presupone que tengan centro común.
3. En (1) los seis cuadrados del antípoda son impares, pues los cuatro pares pasan por el origen. Los lados lejanos de estos seis cuadrados del antípoda agotan exactamente las aristas entre los niveles dos y tres. El recuento en el origen funciona igual en los niveles uno y dos.
4. En (4) las bolas son cerradas. Para excluir seis centros con cobertura impar, las coberturas en ambas paridades se cuentan con multiplicidad. El segundo punto de una intersección de dos bolas de centros de igual paridad cae en la misma paridad que el primero.
5. En la última suma se usan los ocho puntos de peso impar del primer factor, además de los cuatro de peso dos mixtos. El origen no pertenece a ninguno de los dos conjuntos. El término $2+Z$ está por tanto disponible íntegramente.

**Contraste.** Desde el problema, `python3 -B experiments/contraste_direcciones.py` examina los cortes de un representante del patrón. Las diferencias de cualquier otra elección de aristas con esas mismas paridades suman cero módulo dos en cada cuadrado. Son cortes, pues se puede integrar el indicador desde el origen por cualquier camino intercambiando pasos y cancelando pasos dobles. El programa obtiene 20 608 bloques admisibles, con máximos 22 y 26 para los dos miembros izquierdos de (1).

En $Q_5$ se trasladó un centro al origen y se tomaron todas las combinaciones hasta siete centros. Los mínimos de $|B'|$ para tamaños uno a siete son 26, 20, 14, 8, 10, 8 y 6. Ambas comprobaciones usan menos de un segundo local. La demostración escrita es independiente de las salidas.

**Límite.** Con cinco direcciones, cada cuadrado par solo se repite 16 veces. Dos cuadrados de una misma pareja cabrían en el máximo de 46. La clasificación en una partición de cuatro bits ya no se aplica.
