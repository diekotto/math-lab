# Revisión de las tres direcciones inactivas

**Alcance.** La [prueba](../proofs/siete-direcciones.md) impone $V\le18$ con 1533 aristas, equivalente a $Z\le O$. El caso de más cuadrados vacíos sigue abierto. Las aristas de las seis direcciones horizontales pueden producir cuadrados pares.

**Traslación y simetrías.** Un cambio vertical invierte dos paridades de proyección y un cambio horizontal las tres. Cuando las tres partes impares ya están fijadas, trasladar una columna par al origen y complementar simultáneamente los tres bits verticales preserva la normalización. La máscara mínima en las columnas impares tiene un extremo común. No se complementa por separado cada columna.

**Extremo siete.** En ese caso las seis marcas de las columnas vecinas tienen paridad global par y no se conocen sus signos. Sería incorrecto exigir que las correcciones y el peso del origen sumasen tres por sí solos. Se omite la ecuación de suma en ese caso. Sigue sin haber cancelación posible. En el extremo cero aquellas seis marcas son de paridad impar y sí se usa la suma par.

**Cambios de magnitud.** Un valor de magnitud tres cuesta ocho unidades más que su marca. Puede representarse con una corrección de dos. Un peso par no nulo cuesta al menos cuatro. Acumular hasta dos correcciones con signos verticales libres es una relajación, aun en una misma posición. Las once parejas no son once grafos.

**Comprobación de la identidad.** En un ensayo aparte se formaron 30 matrices de signos en el cubo completo con la semilla 17017 de `random.Random`. Se asignaron signos independientes a las aristas de $Q_6$, se construyó $R\otimes T+I\otimes H$ y se conjugaron los 512 vértices con signos independientes. Se calcularon los grados de las matrices completas. La matriz

$$
(3I+H)Y_0S_0^{\mathsf T}+TY_1S_1^{\mathsf T}D^{\mathsf T}
$$

resultó simétrica en los 30 casos. También se verificaron las dos sumas por corte en las 90 direcciones verticales, reemplazando tres por $1536-m$. La identidad no requiere que esos grafos de control eviten cuadrados completos.

**Dos cálculos de la tabla.** El 19 de diciembre de 2026 se ejecutó `python3 -B paper/wedge.py` desde la carpeta del problema. El programa usa solo enteros y la biblioteca estándar. Se contrastó además con un cálculo matricial temporal en Python 3.13 y NumPy. Se recorrieron los 256 signos verticales sin normalizar. Para cada vector de pesos $y$ se formó $C=\operatorname{diag}(y)ss^{\mathsf T}$ y se tomó la parte antisimétrica sin dividir por dos de $DTC$ o de $TCD^{\mathsf T}$ según la paridad. Se compararon las entradas superiores como tuplas, sin empaquetarlas en un entero. Coincidieron las once parejas del extremo cero y la ausencia de otras posibilidades. El segundo cálculo no es una dependencia de la prueba.

**Último caso.** No hace falta suponer que los tres vecinos del origen tienen una ausencia vertical cada uno. Se cuenta una ausencia en cada uno de los tres cuadrados por el origen. Cada una toca a un vecino negativo y se carga a su dirección. Por el presupuesto de signos no puede repetirse dirección. Esto fuerza que los cinco vecinos horizontales positivos no tengan ninguna salida vertical.
