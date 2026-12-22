# Barrido de las reglas de 29 marcas

**Pregunta.** ¿Existe una regla de Sidon de 29 marcas en los enteros $0,\ldots,587$? Al restar la primera marca se puede exigir $0$ y un diámetro exacto $L$. Por [la identidad de las filas](ausencia.md), $1242L\ge726167$ y $L\ge585$. Basta por tanto cubrir tres longitudes.

Para el paso tres en $N=585$ basta la búsqueda más pequeña de diámetro 587 con huecos 1 y 2, por [los umbrales](separacion.md). El objetivo adicional sobre las 29 marcas exige los demás huecos y longitudes. Aquí no se supone la optimalidad de las 28 marcas.

## Las restricciones

La notación de las dos puntas $a,b$, las sumas $p_i=a_i+b_i$ y la matriz $C$ son las de [la reducción común](sumas.md#reducción-común). Los parámetros de [barrido.cpp](../experiments/barrido.cpp) son diámetro $L$, ausencia $d$, primer y último hueco (dos ceros para todos), número de lote desde cero y número de lotes. La opción $d=L+1$ no exige ausencia alguna. En los controles $d=105,115$ se supone ausente alguna distancia $\le d$.

1. Reflejar para que $1\le a_1<b_1$. Tras descontar $\sum w_s(s+1-d)_+$, el margen $1242L-726167$ debe cubrir
   $$
   383(p_1-3)+82(2p_2-21)+74(p_2+p_3-36).
   $$
   Cada término es no negativo. Se recorren todos los huecos pedidos en esos límites, luego $p_2\ge11$, $p_3\ge36-p_2$ y sus repartos crecientes entre las dos puntas. Se insertan las ocho marcas y se exige la propiedad de Sidon. El programa comprueba que en la identidad de las otras siete filas queda exactamente el margen disponible.
2. En cada fila se cuentan los consumos de [la prueba por diferencias](sumas.md#comprobación-por-diferencias) entre marcas de un mismo extremo cada vez que se fija un índice a partir de 4. Se omiten los cruces, las parejas ya presentes en el perfil inicial y las que usan las nueve marcas centrales. Todos esos costes son no negativos. Para el tamaño $s$ el umbral es $h=s+\mathbf1_{s\ge d}$. Un par nuevo de distancia $D$ cuesta $(D-h)_+$ si pertenece a la fila y $(h-D)_+$ si no. La suma de los costes de una fila está acotada por su exceso sobre el mínimo corregido. En efecto, entre las distancias permitidas de 1 a $h$ faltan en la fila tantas como entradas de la fila superan $h$. Si se usa la ausencia, se retira de la lista permitida la distancia ausente real y se puede sustituir su valor por $d$ al debilitar la cota. Para $s<d$ basta ignorar la ausencia.
3. El orden de inserción es $7,9,8,6,4,5$. Sea $u$ el vector de los siete mínimos corregidos más los consumos, menos los términos conocidos de las siete sumas. Cada extensión debe satisfacer $\sum C_i p_i\ge u$, sumando sobre índices pendientes. Para 7, 9 y 8 se emplean respectivamente 2, 6 y 9 combinaciones no negativas que eliminan todas las columnas posteriores. El programa comprueba el signo, la anulación y la simetría de las filas al arrancar. Se acota $p_i$ con esas combinaciones y se aplican de nuevo tras contabilizar los consumos de la pareja. Se usa $p_i\le L-1$ por el orden estricto de las dos marcas. En cada lado la suma ponderada del nuevo consumo es convexa en la posición entre sus vecinas fijadas. Cada distancia entre índices ordenados es afín en esa variable. Una búsqueda binaria localiza un mínimo, desde el que se recorre el intervalo permitido por el margen.
4. Si las dos marcas de índices $i<j$ consecutivos **entre las ya fijadas** delimitan $j-i>1$ huecos, estos son distintos y ninguno es una distancia ya fijada. Para hasta diez huecos se usa la suma de las menores diferencias libres. Lo mismo vale en conjunto para varios de esos intervalos. Además cada intervalo debe contener al menos $j-i-1$ posiciones individualmente admisibles. En las tres últimas parejas se mantienen las cotas por huecos calculadas con catorce marcas. Ignorar las ocupaciones posteriores solo debilita esas cotas.

## Eliminar las tres últimas sumas

Con catorce marcas se escribe $x=p_4$, $y=p_5$, $z=p_6$, $t=x+y$. El sistema pendiente es
$$
(4x-t-z,\ 2t-z,\ t+2z,\ z,\ z,\ -x-t,\ -2t-z)\ge (u_0,\ldots,u_6).
$$
Eliminando primero $x$, luego $t$ se obtiene
$$
\max\{u_3,u_4,(2u_2+u_6)/3,(u_0+4u_5+5u_2)/9\}
\le z\le\min\{(-u_1-u_6)/2,(-2u_0-8u_5-5u_1)/7\}.
$$
Una vez elegidas las dos marcas de índice 6, se resta su contribución y se añaden sus costes, con resultado $q$. Se exige $q_3,q_4\le0$. Si $A=\max(\lceil q_1/2\rceil,q_2)$ se necesita $A\le t\le-q_6/2$ y $(q_0+A)/4\le x\le-q_5-A$. Tras insertar el índice 4 y actualizar $q$ se exige $q_3,q_4\le0$ y
$$
\max(q_1/2,q_2)\le y\le\min(-q_0,-q_5,-q_6/2).
$$
Al final todas las coordenadas del término derecho actualizado deben ser no positivas. Las divisiones enteras usadas para cotas inferiores con numerador negativo pueden dar cero, lo que no excluye valores positivos. Las superiores negativas se redondean hacia cero, lo que también es seguro.

## Las posiciones compatibles

El estado de una lista $P$ mantiene las sumas con repetición $P+P$, las diferencias con ambos signos y una máscara de posiciones que admiten una marca más. Al insertar $p$, para todo posible $y$ se eliminan $p+y\in P+P$, $y-p\in P-P$ y $2y=p+t$ para $t\in P$, con $P$ ya ampliada. También se elimina $p$. Esto cubre cada igualdad de sumas nueva que involucre a $p,y$ y ninguna posición admisible queda eliminada. Para las seis últimas marcas de los dos extremos se aplican al principio solo las dos primeras comprobaciones entre nuevas marcas con las tablas de las catorce anteriores. Al completar las veinte marcas se reinsertan las seis desde ese estado con todas las comprobaciones. Se prueban las extensiones crecientes de nueve marcas entre las dos décimas. Detectar una regla imprime el testigo y termina el programa con error.

Las tablas de bits usan palabras sin signo de 64 bits, con desplazamientos entre 0 y 63. Las sumas están entre 0 y 1174 y las diferencias desplazadas por 592 entre 5 y 1179. Para las consultas por bloques el último inicio no supera $592+9\cdot64=1168$ en la actualización o 1179 en el filtro por parejas. Se reserva espacio hasta 1407 y hasta 767 en las máscaras de posiciones individuales.

El coste de las tres últimas parejas se almacena en vectores de enteros con signo de 16 bits. Para $585\le L\le587$ y los controles indicados, $|m_s-d_s L|<600$ en [la tabla de coeficientes](sumas.md#reducción-común). La contribución en valor absoluto de los índices 1 a 3 es a lo sumo $7\cdot10+5\cdot28+3\cdot64=402$. Las sumas de valores absolutos en las columnas 4 a 9 son a lo sumo 8 por fila. Como $p_i<L$, incluso durante una asignación parcial esto añade a lo sumo $8\cdot587$. El coste anterior está acotado por $2887/2$. Se añaden a lo sumo $2(7+8+9)=48$ términos por fila de a lo sumo $587-57=530$. En total,
$$
600+402+8\cdot587+1444+48\cdot530=32582<32768.
$$
Los productos lineales y redondeos se calculan con enteros de 32 bits. Las cuentas de ramas se guardan en enteros de 64 bits. La suma de control de las veinte posiciones opera módulo $2^{64}$ y no se usa para podar.

## Cobertura y reanudación

[El repartidor](../experiments/lotes.py) compila una vez en una carpeta temporal con Apple Clang 21.0.0. Cada proceso numera desde cero, en el mismo orden y antes del siguiente nivel, las ramas admisibles tras colocar el índice 7. El lote $i$ de $b$ procesa exactamente las de número congruente con $i$ módulo $b$. Una ejecución dura menos de 25 minutos y no abre nuevos lotes si le quedan menos de dos. Guarda únicamente lotes terminados con éxito. Antes de reanudar, valida la huella del código, los parámetros, la ausencia de repeticiones y los tamaños de las clases. En el recorrido terminado se comprueban además la igualdad de los totales previos a la división y que la suma de los tamaños sea el total.

Cada fila tiene 16 campos. Tras los seis parámetros vienen el número de perfiles, las ramas del índice 7, las del lote, las cuentas al entrar en las asignaciones de 6, 4 y 5, las que cumplen las siete cotas finales, las que además son Sidon, las que permiten nueve posiciones individuales y la suma de control. Esta última interpreta $a_0,b_0,\ldots,a_9,b_9$ como cifras en base 601 y suma los valores para los extremos de veinte marcas válidos.

Desde 005 con Python 3.15.3 y Apple Clang 21.0.0. Se repite cada comando hasta cubrir todos los lotes. Para recalcular sin reutilizar filas se puede copiar el código a un directorio vacío.

~~~bash
python3 -B experiments/lotes.py barrido 585 0 0 4 2
python3 -B experiments/lotes.py barrido 586 0 0 16 1
python3 -B experiments/lotes.py barrido 587 1 2 512 5
~~~

El [control de diámetro 585](../experiments/resultados/barrido-585-0-0-4.txt) repartido de esta manera reproduce las 110 ramas, las dos configuraciones de veinte marcas, una con nueve posiciones individuales posibles y ninguna extensión. Los controles de ausencias 105 y 115 en 587, con todos los huecos, reproducen 7 y 65745 configuraciones respectivamente. Los controles no son una conclusión sobre 587 sin ausencias.
