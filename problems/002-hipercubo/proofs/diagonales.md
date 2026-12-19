# Dos direcciones frente a siete

**Teorema.** Partamos las nueve direcciones en dos verticales y siete horizontales. Supongamos que en un grafo sin cuadrados completos todos los cuadrados pares tienen dos lados contiguos elegidos y usan una dirección de cada grupo. Entonces hay a lo sumo **1533** aristas.

Puede haber cuadrados pares en las catorce parejas de direcciones mixtas, con cualquier distribución. La conclusión excluye 1534 en esta familia. Para un candidato de 1533 queda una restricción distinta sobre sus diagonales, al final. Usamos la cota externa de [682 en dimensión ocho](../literature.md#pregunta-y-cotas). La prueba no depende de una enumeración informática.

## 1. Dónde pueden estar los grados distintos de seis

Escribimos $(x,z)\in Q_7\times Q_2$ y llamamos columna al cuadrado de los cuatro puntos con el mismo $x$. Sean $d$ el grado total, $d_v$ el vertical, $y=6-d$ y $p_i$ el número de aristas elegidas en dirección $i$.

Supongamos que hay 1534 aristas. La suma de $y$ vale dos en cada paridad. Se tiene $p_i\ge170$ y $\sum_i(p_i-170)=4$. Todas las direcciones horizontales tienen la misma paridad en su recuento, pues los 128 cuadrados de cada pareja horizontal son impares y sus números de lados suman $p_i+p_j$. Los dos recuentos verticales también tienen la misma paridad. Así los siete horizontales son pares y al menos cinco valen 170. En esas cinco direcciones o más, las dos caras opuestas tienen 682 aristas y cada una tiene suma de $y$ igual a dos.

Según los [perfiles de grados](grados-altos.md#4-dos-perfiles-si-solo-hay-cuadrados-impares-y-de-dos-lados-contiguos), un grado cuatro exigiría cuatro direcciones de 171. Quedan por tanto **ocho entradas $+1$ y cuatro entradas $-1$** en $y$. Las llamaremos marcas.

### Una ecuación por diagonal

Para cada una de las dos diagonales $z,\bar z$ de $Q_2$, formamos el conjunto de columnas donde $y(x,z)+y(x,\bar z)$ es impar. Su indicador $u$ satisface

$$(I+K_7)u=0\pmod2,$$

donde $K_7$ es la matriz de adyacencia ordinaria. En una fila horizontal de grado interno $d_h$ se tiene $(I+K_7)d_h=\mathbf1$ módulo dos. Al sumar los 21 cuadrados por un punto, cada arista por él se cuenta seis veces y los lados lejanos dan la expresión indicada módulo dos. Además, $d_v(x,z)+d_v(x,\bar z)$ es impar por ser el tamaño de la columna. Sumando las dos ecuaciones horizontales, el término constante desaparece bajo $I+K_7$.

Añadir a cada posición de $Q_7$ un bit de paridad identifica esta ecuación con el núcleo binario de $K_8$ en una paridad. Por el [lema de proyecciones](proyecciones.md#2-un-cálculo-binario), con hasta doce puntos solo caben el vacío, una bola cerrada de radio uno en $Q_7$ o la diferencia simétrica de dos bolas con centros a distancia uno o dos. La bola tiene ocho puntos, uno de una paridad y siete de la otra. Una sola bola contradice que haya un número par de marcas por paridad global, pues cada pareja diagonal tiene la misma paridad y no hay espacio para dos bolas.

Una diferencia de dos bolas de peso doce consume todas las marcas. Trasladamos uno de sus centros al origen. Sea $r$ el peso en las coordenadas en que coinciden los centros. Si son $k$ coordenadas,

$$\sum_{x,z} r(x)y(x,z)\ \ge\ 2k-4.$$

En efecto, la suma sobre cada cara lejana vale al menos $172-p_i$ y el exceso total sobre 170 es cuatro. Si los centros distan uno, $k=6$ y todos los puntos tienen $r=1$, luego la suma es cuatro. Si distan dos, $k=5$ y solo los dos centros tienen $r=0$, con $r=1$ en el resto. Los centros son las dos únicas marcas de su paridad global, por lo que llevan $+1$ y la suma es dos. Ambas posibilidades contradicen la desigualdad.

Las doce marcas forman, pues, **seis parejas diagonales**. En una columna caben dos parejas.

## 2. Qué exige una columna marcada

Sea $M$ la matriz de adyacencia con signos positivos en las aristas elegidas y negativos en las ausentes. Por la [identidad de compensación](compensacion.md#1-los-grados-determinan-la-suma), $-(3I+M)y$ cuenta con signo los cuadrados pares. Cada cuadrado par toca dos columnas, en dos vértices contiguos por columna y con signos opuestos. Por tanto su contribución a la suma de cada columna es cero.

Para una pareja diagonal definimos tres enteros, sumando en sus dos posiciones,

$$ w=\tfrac12\sum y,\qquad \lambda=\tfrac12\sum(1+2d_v)y,\qquad
r=\tfrac12\sum\big(y^2+(2d_v-2)y\big)=1+\lambda-3w.$$

En cualquier diagonal de un cuadrado impar los grados verticales son $0,1$ o $1,2$. De ahí la tabla completa.

| $w$ | $-1$ | $0$ | $1$ |
|---:|---:|---:|---:|
| $\lambda$ si $r=0$ | $-4$ | $-1$ | $2$ |
| $\lambda$ si $r=2$ | $-2$ | $1$ | $4$ |

Sea $n_x$ el número de parejas en $x$. La cancelación en la columna, separando las aristas horizontales de las verticales, da

$$2\sum_{\text{parejas en }x}\lambda
=-\sum_{x'\sim x}\sum_z M_{(x,z),(x',z)}\,y(x',z),\qquad
\left|\sum_{\text{parejas en }x}\lambda\right|\le\sum_{x'\sim x} n_{x'}.\tag{1}$$

Los grupos de columnas marcadas serán las componentes por vecindad en $Q_7$. Para un grupo separado de los demás por distancia al menos tres se cumple además

$$\sum_{\text{parejas del grupo}}(-1)^{|x|}r=0.\tag{2}$$

Para verlo sumamos la primera igualdad de (1) sobre el grupo y sus vecinos, con el signo $(-1)^{|x|}$. Ninguna marca ajena interviene. El cambio de signo al cruzar una arista horizontal convierte el miembro derecho en la suma ponderada de $y$ por las sumas de signos horizontales de sus vértices. Estas sumas valen $3-2y-(2d_v-2)$. Al restar los dos miembros resulta (2).

## 3. Dos grupos de tres parejas

La suma de los seis pesos $w$ es dos. En cada horizontal con 170 aristas, cada lado suma uno. Por (1) un grupo no puede tener una sola pareja. Un grupo de dos parejas tiene suma de pesos cero. Si son vecinas en columnas distintas ambas tienen $|\lambda|\le1$. Si coinciden en una columna, las dos aportaciones a $\lambda$ se cancelan y la tabla da el mismo resultado.

Un grupo conexo con $k$ parejas varía en a lo sumo $k-1$ coordenadas, contando las direcciones de un árbol que conecta sus columnas. Con más de un grupo hay a lo sumo cuatro direcciones de variación interna. Entre las cinco o más horizontales de 170 hay, pues, una que separa grupos enteros con peso total uno a cada lado. Se necesitan al menos tres parejas por lado. Quedan exactamente dos grupos de tres parejas, cada uno de peso uno.

Tampoco puede haber un solo grupo. Tendría que variar en cinco direcciones, con seis columnas distintas y cinco aristas de árbol de direcciones distintas. No puede haber otras adyacencias, porque cada camino de dos o más aristas cambia al menos dos bits. Al separar una hoja del árbol por la dirección de su arista, su peso debe ser uno. Esto contradice (1) en esa hoja.

En un grupo de tres parejas de peso uno solo hay **una columna de peso uno**, con peso cero en las demás.

- Si las tres columnas son distintas, forman un camino. Sus hojas tienen peso cero por (1). El centro tiene $w=1$, luego $\lambda=2$ y $r=0$.
- Si hay dos columnas, la que tiene una sola pareja admite $|\lambda|\le2$. No puede tener peso negativo, pues las otras dos parejas tendrían pesos $1,1$ y su columna exigiría al menos cuatro en el miembro derecho de (1). Si la pareja sola tiene peso uno, tiene $r=0$. Si tiene peso cero, las otras dos tienen pesos $1,0$ y la única forma de que sus $\lambda$ sumen a lo sumo uno en valor absoluto es $2-1=1$. Ambas tienen $r=0$.

Las dos columnas de peso uno difieren en todas las direcciones horizontales de 170, al menos cinco. Cada grupo está a distancia como máximo uno de su columna de peso uno, así que los grupos están a distancia al menos tres. Se aplica (2) a cada uno. En los dos casos de la lista, los valores de $r$ se anulan en una de las clases de paridad horizontal. Como los demás son no negativos, **todos se anulan**.

## 4. Contradicción por los dos recuentos verticales

Las seis parejas darían

$$0=\sum r=6+\sum d_v y-\sum y=2+\sum d_v y.$$

Para cada dirección $i$, sea $\sigma_i$ el signo de su arista por cada vértice. Como los cuadrados son impares o de dos lados contiguos, en cada pareja de direcciones $i,j$ se anula la suma de $\sigma_i\sigma_j$ sobre cada cuadrado. De $\sum_i\sigma_i=3-2y$ se sigue

$$\sum_x \sigma_i(x)(3-2y_x)=512,\qquad
\sum_{x:\,\sigma_i(x)=1}y_x=3p_i-510\ge0.$$

Sumando en las dos verticales se obtiene $\sum d_v y\ge0$, contradicción.

## 5. Qué cambia con 1533

Bajo las mismas hipótesis sobre los cuadrados, cada paridad tiene suma tres y $\sum y^2=18$. Las dos ecuaciones binarias por diagonal siguen siendo válidas, marcando ahora cualquier $y$ impar. El número de marcas en cada paridad global es impar. Por el peso mínimo ocho y la divisibilidad por cuatro del núcleo, al menos una diagonal da un conjunto no vacío. Si las dos lo diesen, ambas tendrían que tener peso ocho, aportando entre ambas un número par en cada paridad. Por tanto exactamente una proyección es no vacía, con peso ocho o dieciséis. El peso doce daría dos bolas en diferencia simétrica y, de nuevo, paridad par en cada clase. Veamos por qué tampoco sirve dieciséis.

Sea $P$ una paridad de $Q_7$ y $l_P$ el número de columnas de esa paridad con un solo lado vertical elegido. En una fila horizontal de coordenada $z$ la suma de signos por vértice vale $5-2d_v-2y$. La matriz con signos tiene cuadrado $7I$, de modo que la suma de los cuadrados de esas cantidades en $P$ vale $7\cdot64$. Para

$q_{P,z}=\sum_{x\in P}\frac{(5-2d_v)y-y^2}{2},$

donde los valores se toman en $(x,z)$, al expandir resulta

$q_{P,z}=2\sum_{x\in P}\big(3[d_v=0]+[d_v=1]\big)-96.$

Sumando en una diagonal,

$q_{P,z}+q_{P,\bar z}=3l_P-32\equiv1\pmod3.\tag{3}$

En particular, en cada diagonal y en cada paridad horizontal debe haber algún $y$ no nulo. En la diagonal de proyección vacía, esa exigencia cuesta al menos dos unidades de norma por paridad, cuatro en total. Con dieciséis marcas en la otra se excedería el total de dieciocho.

Por tanto, con 1533, **una diagonal se proyecta en una bola de ocho puntos y la otra se proyecta en el vacío**. La identidad y el coste por diagonal solo necesitan que las filas y columnas sean impares. Queda por resolver el caso de la bola.

[Revisión y contrastes](../review/2026-12-19-diagonales.md)
