# Completar las cuatro puntas por sus dos lados

Usamos la notación de [las cuatro puntas](triangulos.md). $M(2,n-1)$ es el mínimo diámetro máximo de dos reglas enteras de $n$ marcas con todas las diferencias positivas internas distintas en conjunto. Para $n=12,16$ los certificados de partida dan cotas inferiores 162 y 311 respectivamente. Buscamos excluir diámetros concretos a partir de esos dos.

## 1. Margen y costes

Las longitudes son $D,D-d$, con $d\ge1$. Medimos desde cada punta las distancias $g_i,z_i$ a la segunda y la tercera marca. Reflejar una regla para que su hueco inicial sea menor que el final conserva todas las diferencias. Ordenar las reglas de mayor a menor longitud. Para un conjunto de posiciones $C$ de las diferencias, $k=|C|$, $k\le D$, y $h\in[k,k+1]$ se tiene la identidad
$$
 E_C=\sum_{x\in C}x-\binom{k+1}2
     =\sum_{x\in C}(x-h)_++\sum_{x\notin C}(h-x)_+
        +\sum_{x\text{ ausente}}(h-x)_+ .                        \tag{1}
$$
La segunda suma de la derecha recorre las demás diferencias realizadas y la tercera los enteros sin usar de 1 a $D$. En efecto, $\sum_{x=1}^D(h-x)_+=kh-\binom{k+1}2$. Las diferencias son distintas. Suprimir el último sumando y todos los términos de los pares aún sin determinar da un límite inferior para el coste de esa fila. Se pueden sumar varias filas porque se está acotando el total ponderado de sus excesos.

El [certificado](../experiments/triangulos.txt) asigna pesos $p,q,r$ y $w_C$ con
$$
        p(d-1)+q(4d+2\sum_i g_i-28)+r(2\sum_i z_i-78)
                          +\sum_C w_C E_C=fD-B.                  \tag{2}
$$
Para $n=12$ se usa $(p,q,r,f,B)=(14,6,1,76,12206)$ y para $n=16$, $(42,19,7,236,73202)$. El [verificador](../experiments/triangulos.py) comprueba por expansión los coeficientes de cada posición y la constante. La identidad distribuye un margen $fD-B$ entre las cuatro puntas y los costes de los pares. Después de fijar $d$, se pasan al segundo miembro las constantes de (2). Cada $g_i$ consume $2q g_i$ y cada $z_i$ consume $2r z_i$. Los pares consumen su cota inferior de (1) una sola vez cuando se conocen ambas posiciones. Saldo negativo excluye una rama.

## 2. Topes en el caso de seis fallos

Sean $N_1<\cdots<N_6$ seis fallos, $m_i=F(N_i)+2$, $m=m_6$ y $G(j)=J_j-1$. Si $N_1=1$ ya hay separación 275 por [el trato de los índices pequeños](triangulos.md#de-seis-a-diez-fallos). En otro caso $m_1\ge13$ y $m\ge23$. Tomar en una regla óptima de $m$ marcas las doce de cada extremo desde ese extremo. Comparten a lo sumo una marca, de modo que no se repiten diferencias internas. Los huecos iniciales son 1 y 2, por lo que las dos listas ya están orientadas como se exige. Se pueden intercambiar.

Escribirlas $a,b$ y poner $C=N_6-N_1+2$. Para $i+j\le11$,
$$
 a_i+b_j\le G(m)-G(m-i-j)\le C-u_{i+j},
 \qquad (u_0,\ldots,u_{11})=(0,0,124,122,73,71,37,35,14,12,2,0). \tag{3}
$$
En efecto, al suprimir $i$ y $j$ marcas se conserva una regla de $m-i-j$ marcas. Para $i+j=2s$ usar $m-2s\ge m_{6-s}$ y $G(m_{6-s})=N_{6-s}+2$. Para $2s+1$ usar $G(m_{6-s}-1)=N_{6-s}$. Restar las separaciones [122](cinco.md#ampliación-y-clasificación-de-la-igualdad), [71](cuatro.md), [35 y 12](separacion.md) para los primeros cinco, cuatro, tres o dos fallos. Para los dos primeros índices basta $a_i+b_j\le C$. En particular $D\le C$. Si se prueba un límite superior para $C$ se puede usar en su lugar en (3), incluso cuando $D$ sea menor.

## 3. Extensiones

En cada lista las posiciones libres forman un intervalo de índices $[l,r']$. Basta elegir una de las posiciones $l,r'$ de cualquiera de las dos y ensayar todos sus valores. El procedimiento busca la que tenga menos posibilidades. Si $l=r'$ solo se examina una vez. Entre un valor candidato y la marca ya fijada más próxima por cada lado se necesitan tantos huecos como índices se avancen. La suma de los correspondientes menores enteros positivos aún no usados da una cota para la distancia a ese lado.

Para cada posición candidata se comprueban las restricciones contra las marcas fijas, las diferencias repetidas y el presupuesto restante. Se calcula el coste mínimo admisible de cada una de las hasta cuatro posiciones. Se pueden sumar los mínimos porque cada uno solo usa sus propios términos de punta y pares con una marca ya fijada. Si la suma supera el margen, ninguna extensión sirve. Al fijar una opción se conserva margen para los mínimos de las demás, aunque después se recalculen. Elegir un orden según los datos no altera la cobertura. Toda solución tendría que pasar por una opción de la posición elegida.

Los dos programas difieren en las ramas, los costes y la comprobación de colisiones.

- [Primer recorrido](../experiments/extensiones.cpp). Usa $h=k$. Se recorren $d$ crecientes mientras quede margen para $\sum g_i\ge10$. Se reserva $2\sum z_i\ge78$ mientras se fijan los cuatro $g_i$, pues las doce diferencias en las cuatro ternas son distintas. Después se devuelve $78r$ al saldo y se pagan las terceras posiciones conforme se fijan. Las distancias se marcan una a una y se comprueba cada repetición al insertar. El empate de dos posiciones favorece a la primera y se ensayan valores en orden creciente.
- [Segundo recorrido](../experiments/contraste_extensiones.cpp). Usa $h=k+1/2$ y duplica todos los costes para mantenerlos enteros. Recorre las longitudes cortas desde $\binom n2$ en orden creciente, paga directamente cada punta y puede entrelazar sus elecciones desde el principio. Para obtener todas las posiciones compatibles de una vez desplaza una máscara de diferencias con ambos signos por cada marca presente. Dos diferencias nuevas de una misma posición coincidirían solo en el punto medio de dos marcas fijas, que se prohíbe por separado. Deben quedar suficientes posiciones compatibles antes y después de la elegida. En empate se prefiere la última posición y se ensayan los valores en orden decreciente.

En los dos recorridos se numeran los nodos tras cuatro inserciones, desde cero. Cada parte procesa una clase de residuos módulo el número de partes. Los índices corresponden al propio árbol de cada recorrido. Las cifras de nodos de los dos métodos no tienen por qué coincidir.

## 4. Controles

Se usan dos parejas válidas incorporadas en el [controlador](../experiments/extensiones.py). Sus diámetros mayores son 245 y 546. El controlador verifica desde cero todas sus diferencias y las condiciones de orientación. Para la primera prueba también (3) con $C=294$. La búsqueda debe conservar exactamente la rama del testigo al imponer sus valores después de las podas. En modo normal una solución imprime ambas listas y provoca una salida con error. El controlador verifica el recuento de clases y exige llegar al final con cero soluciones.

Los diámetros son menores que 600. En el recorrido con máscaras los índices son $640\pm d$ y las lecturas parciales de hasta 64 bits caben en 21 palabras, incluido el acceso a la siguiente al desplazar. Antes de completar la última marca, quedan sin usar al menos $n-1$ distancias de 1 a $D$ porque $D\ge n(n-1)$. Hay por tanto suficientes para calcular los límites por suma de huecos. El [registro del cálculo](../review/2026-12-22-extensiones.md) distingue los diámetros y recorridos completos de los que quedan pendientes. Falta la revisión adversarial de estas extensiones.
