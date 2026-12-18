# Por qué 34 marcas no bastan en 5 × 5

Continuación del [cuaderno de lápiz y papel](../review/2026-12-18-octogonos-a-mano.md#donde-lo-dejamos). La prueba permite cuadrados vacíos y cuadrados con cualquier número de marcas.

## Qué gira y qué se conserva

Un giro de 90° en sentido horario lleva N a E, E a S, S a O y O a N. La fila central C se convierte en la columna 3, leída de arriba abajo. Por ejemplo, la marca de C2 que apunta a la derecha pasa a B3 y apunta hacia abajo. Sigue mirando a C3.

```text
       1    2    3    4    5                  3
 C     N   NE    ∅   NO    N            A     E
                                        B    ES
                       giro horario ↻   C     ∅
                                        D    EN
                                        E     E
```

En la fila, C2.E y C4.O cubren C3.O y C3.E. En la columna girada, B3.S y D3.N cubren C3.N y C3.S. Cada arista sigue siendo una arista, incluso al cruzar el borde.

El dibujo de la derecha pertenece al **tablero girado**. La columna 3 del tablero original podría ser completamente distinta. Para estudiar una columna cualquiera podemos girar el papel hasta leerla como una fila, aplicar una regla válida para **toda** fila y deshacer el giro. Cada exceso en E u O del papel girado corresponde a un exceso en N o S del original.

## Solo hay dos coberturas de sobra

Supongamos que 34 marcas cubren los 100 vértices. Como cada marca cubre tres vecinos, sobran exactamente dos coberturas. Llamemos H al exceso total sobre vértices E y O del tablero, y V al exceso sobre N y S. Un vértice con tres vecinos marcados aporta dos excesos. Así, H + V = 2.

**Lema.** Si una fila tiene como máximo seis marcas, entonces H ≥ 2. Los excesos pueden estar en esa fila o en las vecinas.

Los diez vértices E y O de una fila solo se cubren desde la propia fila. Si hay v marcas verticales y h horizontales, reciben 2v + h coberturas. Con cuatro marcas o menos es imposible. Como los bordes se conectan, podemos elegir dónde empieza la numeración de columnas.

### Cinco marcas

Las cinco deben ser verticales, una por celda. La fila de arriba necesita cinco S y la de abajo cinco N para cubrir los N y S de la fila central. En cada columna, la vertical central solo cubre una de esas dos marcas exteriores. La otra necesita una compañera horizontal en su celda. Son al menos cinco marcas horizontales adicionales. Cada una aporta una cobertura sobre un vértice E u O que ya estaba cubierto por una vertical de su celda. Por tanto H ≥ 5.

### Seis marcas

Como v + h = 6 y 2v + h ≥ 10, solo quedan tres casos.

**Seis verticales.** Generan doce coberturas sobre diez vértices horizontales. Ya hay dos excesos.

**Cinco verticales y una horizontal.** Cada celda tiene una vertical, pues una celda sin vertical necesitaría dos horizontales exteriores. La fila ya aporta un exceso horizontal. Situemos la única horizontal en la columna 3. En las columnas 1, 2, 4 y 5 vuelven a ser obligatorias las S de arriba y las N de abajo.

Miremos la columna 1. Como en el caso de cinco marcas, una de sus dos marcas exteriores necesita una compañera horizontal. Apunte a la columna 5 o a la 2, llegará a una celda con una vertical obligatoria que ya cubría ese vértice. Es el segundo exceso.

**Cuatro verticales y dos horizontales.** Las diez coberturas horizontales deben alcanzar diez vértices distintos. Las cuatro verticales están en celdas distintas, pues dos en la misma duplicarían la cobertura de E y O. Si falta la vertical de la columna 3, las dos horizontales deben ser 2.E y 4.O. La celda 3 queda vacía.

En las columnas 1, 3 y 5 son obligatorias las S de arriba y las N de abajo. En la columna 2 hay una sola vertical central. Si es N, el N de abajo necesita una marca horizontal interior. Si es S, la necesita el S de arriba. Esa horizontal apunta a la columna 1 o 3, donde la vertical obligatoria ya cubría el vértice de llegada. Hay un exceso. La columna 4 fuerza otro por la misma razón, hacia la 3 o la 5. Incluso si ambas apuntan a la misma celda de la columna 3, una llega a O y otra a E. Esto demuestra el lema.

## Un solo giro para terminar

Con 34 marcas hay alguna fila con seis marcas o menos, pues cinco filas con siete sumarían al menos 35. El lema da H ≥ 2.

También hay alguna columna con seis marcas o menos, por el mismo recuento. Al girar el tablero, esa columna se convierte en una fila con seis marcas o menos. El lema aplicado al tablero girado da V ≥ 2 en el original.

Así H + V ≥ 4, en contradicción con H + V = 2. No hace falta que la fila y la columna tengan el mismo reparto de marcas.

La banda circular `NE E O SO S`, desplazada una posición a la izquierda en cada fila, [cubre el tablero](../review/2026-12-18-octogonos-a-mano.md#8-qué-aporta-esto-al-11--11) con 5 × 7 = 35 marcas. Por tanto **a(5) = 35**.
