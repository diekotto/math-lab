# A5 · Ciclos de signos para el carácter módulo 3

[Obstrucciones por módulos](modulos.md#5-para-los-residuos-basta-estudiar-un-solo-cociente-de-mersenne) · [Código](../experiments/signos.py) · [Contraste](../experiments/test_signos.py)

Fijamos una tabla de [A2](digitos.md) de tamaño $k\ge4$ y sus enteros $g_{ij}$. Trabajamos con el carácter $\chi$ que vale $+1$ en 1 módulo 3 y $-1$ en 2 módulo 3. Una arista marcada de $i$ a $j$ debe cumplir
$$
\chi\left((s_j-s_i)/g_{ij}\right)=1.
$$
Los $s_i$ recogen los códigos locales por el teorema chino. Se pueden usar representantes de cualquier signo. En cada pareja la diferencia es múltiplo de $g_{ij}$ y su cociente no es múltiplo de 3. La condición elige una orientación porque al invertir los extremos cambia el signo.

Aquí **marcamos todas las parejas para las que $m\mid g_{ij}$**, para un solo entero $m\mid M_k$. Es un modelo para estudiar los [signos que no se pueden corregir con primos arbitrariamente grandes](modulos.md#5-para-los-residuos-basta-estudiar-un-solo-cociente-de-mersenne). Se aplica también cuando las marcas reales son un subconjunto de las elegidas y logramos satisfacerlas todas. El conjunto real de marcas es cerrado al tomar múltiplos entre los $g$ presentes, por la inclusión de los $G_g$ salvo finitas excepciones. Puede tener varios elementos mínimos y no sabemos si es vacío. No declaramos marcada ninguna arista de la criba real.

**Resultado.** Manteniendo fijos los $g_{ij}$, se puede decidir en tiempo polinómico si alguna elección de dígitos y algún orden de las etiquetas hacen positivos todos esos signos. Basta resolver ecuaciones de paridad con dos variables por ecuación. Hay una tabla saturada óptima de diez etiquetas para la que es imposible con $m=2$, aunque otra tabla con las mismas particiones en todos los periodos efectivos sí pasa el control.

## 1. Los únicos cambios de signo disponibles

En el árbol ternario, para cada pareja sea $q=3^{v_3(g_{ij})}$. Comparten un nodo hasta la clase $s_i\bmod q$ y se separan en el siguiente dígito. El signo viene dado por la diferencia de esos dos dígitos dividida módulo 3 por $g_{ij}/q$. Solo interviene el primer dígito en el que discrepan.

Con todos los $g_{ij}$ fijados se conocen las particiones en cada nivel y son posibles todas las permutaciones de hijos en cada nodo. Toda permutación de tres dígitos es de la forma $z\mapsto u z+v$ con $u=\pm1$ en $\mathbb F_3$, pues son seis permutaciones distintas. Si hay menos de tres hijos, se completa a una de esas permutaciones. Por tanto se dispone de un bit independiente $x_b$ por nodo de separación $b$. Al cambiarlo se invierten precisamente los signos de las parejas que se separan en él. Cambiar otras bases preservando los $g_{ij}$ no da signos adicionales.

## 2. Cada triángulo impone como máximo una ecuación

Las aristas marcadas forman una unión disjunta de grafos completos porque compartir clase módulo $m$ es una relación de equivalencia. Cada grafo completo orientado admite un orden compatible si y solo si no contiene un triángulo dirigido. En efecto, sin triángulos la relación «apunta a» es transitiva. Podemos mezclar los órdenes de distintas clases.

Recorremos un triángulo en sentido circular. En cada una de sus tres aristas escribimos $b_i$ para el nodo y $u_i$ para el bit que vale 0 si la flecha inicial sigue el recorrido y 1 si va en contra. Hay ciclo dirigido exactamente si los tres $u_i\oplus x_{b_i}$ son iguales.

- Si las tres etiquetas se separan a la vez, $b_1=b_2=b_3$. Cuando los tres $u_i$ son iguales es imposible evitar el ciclo. De lo contrario el triángulo no impone nada.
- Si se separan en dos hijos, dos de las aristas se separan en el mismo nodo y la restante en un descendiente. Reordenamos las aristas para que $b_1=b_2\ne b_3$. Si $u_1\ne u_2$ es imposible tener ciclo. Si $u_1=u_2$ la condición exacta es
$$
x_{b_1}\oplus x_{b_3}=1\oplus u_1\oplus u_3 .
$$

Esto agota los casos. Conectamos los nodos de cada ecuación mediante una arista etiquetada por la paridad exigida. Se elige cero en una raíz de cada componente y se propagan las paridades. Una contradicción impide cualquier solución porque cambiar la raíz invierte toda la componente. Con los bits obtenidos, dentro de cada clase se ordenan las etiquetas por el número de aristas entrantes. Tras preparar los datos de las parejas, el número de triángulos y ecuaciones es $O(k^3)$ y la propagación es lineal en el tamaño del sistema.

El mismo razonamiento sirve si todo ciclo de longitud mayor de tres del grafo de marcas tiene una cuerda. En tal caso un ciclo dirigido mínimo no puede tener más de tres vértices. Para marcas arbitrarias pueden importar ciclos más largos. El código solo usa el caso de un divisor.

## 3. Una ganadora que obliga a cambiar algo más que los dígitos ternarios

Tomamos los códigos de la lista
$$
a=(1,8,9,10,11,12,13,14,16,23)
$$
en las bases menores que 10 y usamos las etiquetas para las mayores. Los árboles están saturados.

- En 2 hay cinco impares y cinco pares. Módulo 4 se reparten en $3,3,2,2$ para los residuos $0,1,2,3$. En los dos grupos de tres se ocupan ambos hijos y los dos que aún coinciden se separan en el siguiente nivel. En los dos grupos de dos también se ocupan ambos hijos.
- En 3 los tamaños de las clases son $2,4,4$. En cada grupo de cuatro aparecen las tres clases hijas y la pareja restante se separa después. La pareja de la clase 0 también se separa.
- En 5 y 7 se ocupan todos los primeros dígitos y dentro de cada uno los siguientes son distintos.

Las seis clases módulo 6 tienen tamaños $2,2,2,1,2,1$ en algún orden. No hay diferencias 20 ni 21 y la mayor diferencia es 22. Así la lista es óptima por el [certificado hasta 20](decision.md#2-búsqueda-sin-tener-que-construir-el-entero-gigante-de-a2). Su tabla conserva esas particiones.

Para $m=2$ miremos las etiquetas de valores $1,9,23$. Sus diferencias en el orden $1$ a $9$, $9$ a $23$ y $1$ a $23$ son $8,14,22$. Los $g$ respectivos son $8,14,2$, pues $11$ queda fuera de $M_{10}$. Los cocientes $1,1,11$ dan el ciclo $1\to9\to23\to1$. Las tres etiquetas se separan en la raíz ternaria. Conservar los $g$ fuerza el ciclo.

Sin embargo, las diez consecutivas tienen las mismas particiones en los periodos efectivos tras reetiquetar. En 6 se emparejan los bloques de igual tamaño, en los demás solo hay clases individuales. Para ellas $g_{ij}$ es la diferencia positiva y todos los cocientes valen 1. No queda ciclo ni siquiera marcando todas las parejas. También la primera lista ya era un representante real. El factor 11 de la diferencia 22 es un ejemplo de corrección concreta que no estaba permitida en el ensayo con $g$ fijo.

## 4. Controles

Se contrastó la propagación con todas las elecciones de signos de los nodos relevantes para las listas crecientes que empiezan en 0, terminan a lo sumo en 12 y son inyectivas a la altura de A2 en las bases pequeñas. Se usan 4, 5 y 6 etiquetas y $m\in\{1,2,3,4,6\}$. Se admiten para el control enteros $m$ que no dividen a $M_k$, caso sin aristas. La segunda comprobación obtiene los signos de los dígitos, después elimina fuentes del grafo dirigido. Los 5470 casos coinciden.

En las siguientes filas se indican **solo los tamaños que fuerzan ciclo en los códigos elegidos**. Se usan los [dos testigos cortos](amplitud.md), las [listas de 27 a 37](../experiments/contraste37.py) y las [de 38 a 43](../experiments/contraste43.py).

| Marcas | Tamaños de 25 a 43 que fuerzan ciclo |
|---|---|
| $m=1$ | Todos salvo 30, 36, 42 y 43 |
| $m=2$ | 27, 28, 29, 31, 35, 37, 41 |
| $m=3$ | 27 |

Para esas listas y $m\ge4$ basta su orden natural. En efecto, en una diferencia de a lo sumo 88 todo factor primo menor que $k$ se conserva con su multiplicidad en $M_k$ para $k\ge25$. Si el cociente deja algún factor, es de al menos $k$. En una pareja marcada eso exigiría una diferencia de al menos $4k>88$.

El caso de diez explica por qué la tabla no se puede usar como certificado de una imposibilidad aritmética. Recodificar una ganadora conservando sus particiones efectivas puede cambiar el sistema. Las pruebas sobre $\theta$ y sobre la distribución de los primos válidos siguen pendientes.

~~~bash
cd experiments
python3 -B -m unittest -v test_signos
~~~
