# Dos direcciones frente a siete

**Teorema.** Partamos las nueve direcciones en dos verticales y siete horizontales. Supongamos que en un grafo sin cuadrados completos todos los cuadrados pares tienen dos lados contiguos elegidos y usan una dirección de cada grupo. Entonces hay a lo sumo **1532** aristas.

Puede haber cuadrados pares en las catorce parejas de direcciones mixtas, con cualquier distribución. El caso de 1534 se descarta a mano y el de 1533 mediante una verificación finita. Usamos la cota externa de [682 en dimensión ocho](../literature.md#pregunta-y-cotas).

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

$q_{P,z}=\sum_{x\in P}\big(3[d_v=0]+[d_v=1]\big)-48.$

Sumando en una diagonal,

$q_{P,z}+q_{P,\bar z}=3l_P-32\equiv1\pmod3.\tag{3}$

En particular, en cada diagonal y en cada paridad horizontal debe haber algún $y$ no nulo. En la diagonal de proyección vacía, esa exigencia cuesta al menos dos unidades de norma por paridad, cuatro en total. Con dieciséis marcas en la otra se excedería el total de dieciocho.

Por tanto, con 1533, **una diagonal se proyecta en una bola de ocho puntos y la otra se proyecta en el vacío**. La identidad y el coste por diagonal solo necesitan que las filas y columnas sean impares.

## 6. La bola de ocho puntos

Llamemos $A$ a la diagonal con bola y $B$ a la otra. Trasladamos el centro al origen. Para una parte cualquiera de una columna escribimos

$h=\sum y,\qquad v=\sum y^2,\qquad R=\sum \big(y^2+(2d_v-2)y\big).$

Los subíndices $x$ indican la columna completa. Llamamos $F_{xi}=\sum_z \sigma_i(x,z)y(x,z)$ a la suma con signos en una dirección horizontal $i$. Si $x^i$ es el vecino por ese bit, entonces

$|F_{xi}|\le v_x,\quad \sum_i F_{xi}=3h_x-v_x-R_x,\quad
\sum_i F_{x^i i}=-(3h_x-v_x+R_x).\tag{4}$

La primera cota usa $|y|\le y^2$. La segunda suma los signos horizontales $5-2d_v-2y$. La tercera es la cancelación en la columna de (1), ahora sin dividir por dos. Al sumar (4) con signos alternos por paridad horizontal resulta $\sum_x(-1)^{|x|}R_x=0$.

### Balances por paridad

Usamos $a_P,b_P$ para $h$ en las diagonales $A,B$ de la paridad horizontal $P$ y $r_P,s_P$ para sus valores de $R$. Las paridades completas dan $a_0+b_1=a_1+b_0=3$. Por (3),

$3a_P-r_P=3b_P-s_P=6l_P-64.$

Así $r_0-r_1=s_0-s_1$. La identidad alterna de (4) da $r_0=r_1$ y $s_0=s_1$.

En cada columna, la aportación a $s_P$ es un múltiplo de cuatro no negativo. En efecto, los dos valores de $y$ de $B$ tienen la misma paridad y solo uno lleva coeficiente lineal no nulo, igual a $2$ o $-2$. Si ambos son impares, un cuadrado de al menos uno compensa el posible $-1$ del otro término. Si ambos son pares, cada término es no negativo. Además, $b_P$ es par, luego $s_P\equiv4\pmod6$. Como $R\le3v$ y en $B$ quedan a lo sumo diez unidades de norma, $s_0+s_1\le30$. Por tanto

$s_0=s_1=4.\tag{5}$

### Una condición por dirección horizontal

Los siete recuentos horizontales $p_i$ son impares. Tienen la misma paridad y la suma de los dos verticales es par. En la mitad $x_i=1$ ponemos $Y_i=\sum h_x$ y $V_i=\sum v_x$. Las dos mitades tienen a lo sumo 682 aristas internas, de donde $|Y_i-3|\le p_i-169$. Como cada uno de los nueve recuentos vale al menos 169,

$\sum_{i\text{ horizontal}}|Y_i-3|\le1533-9\cdot169=12.\tag{6}$

Al sumar las dos igualdades de (4) en esa mitad y restar la segunda de la primera, las direcciones internas se cancelan. La diferencia entre las sumas de $F_{xi}$ en las dos mitades es $6Y_i-2V_i$. Su suma es $6p_i-1024$, por la identidad $\sum \sigma_i(3-2y)=512$ de la sección 4. Así

$\sum_{x_i=1}F_{xi}=3p_i-512+3Y_i-V_i\equiv 1+3Y_i-V_i\pmod6.\tag{7}$

La norma $v_x$ es impar en los ocho puntos de la bola y par en el resto. Su suma es 18. Quedan cinco incrementos de dos unidades, con repeticiones permitidas. **Cada uno de los siete bits tiene que valer uno en algún incremento.** Si faltara un bit, su mitad lejana solo contendría una entrada $y=\pm1$ en el vecino del origen. En (7) la izquierda valdría $\pm1$ y la derecha sería tres módulo seis.

### Verificación finita

Se enumeran las cinco posiciones de los incrementos, los perfiles de sus columnas y los de la bola. Las demás columnas tienen $h=v=R=0$. El procedimiento solo usa enteros y condiciones necesarias.

1. Escribir las cinco posiciones en una matriz de cinco filas y siete columnas binarias. Cada columna es una máscara de 1 a 31. Se pueden ordenar simultáneamente las máscaras y las posiciones como enteros crecientes, con empates. Basta tomar la mayor cadena binaria por filas entre todas las permutaciones de filas y columnas, leyendo primero las filas y columnas de mayor índice. Una inversión en cualquier orden permitiría aumentarla. Las permutaciones de filas renombran los incrementos y las de columnas permutan las coordenadas del cubo conservando la bola.
2. En cada posición con $v_x>0$ probar los cuatro enteros $y$ entre $-3$ y $3$ con esa suma de cuadrados, con norma par en $B$. El rango basta porque $v_x\le11$. En cada diagonal colocar primero la entrada de menor grado vertical, de modo que ambos pares de grados sean $(j,j+1)$ para el mismo $j=0,1$. Guardar las sumas de $h,R$ de cada diagonal. Exigir (5), las dos sumas globales de tres, $r_0=r_1$ y $3a_P-r_P=3b_P-s_P$.
3. Para cada destino $t$ poner $m_t=\sum_{x\sim t}v_x$ y $D_t=-(3h_t-v_t+R_t)$. Exigir $|D_t|\le m_t$. Para $t=x^i$, (4) acota $F_{xi}$ en la intersección

   $[-v_x,v_x]\ \cap\ [D_t-(m_t-v_x),D_t+(m_t-v_x)].$

   Sumar los extremos por columna y comprobar que el intervalo contiene $3h_x-v_x-R_x$. Se puede anticipar esta prueba antes de elegir los perfiles vecinos usando solo $[-v_x,v_x]$ cuando $v_t>0$ y el intervalo completo cuando $v_t=0$, pues entonces $D_t=0$.
4. Sumar los extremos también por mitad lejana en su dirección de corte y exigir que admitan el residuo (7). Comprobar (6).

[El programa en C++](../paper/ball.cpp) recorre 1 019 224 matrices ordenadas, deja 9522 tras las cotas anticipadas y comprueba 77 745 perfiles con los balances. **Ninguno sobrevive.** [El segundo programa](../paper/ball.py) usa otro orden de posiciones y calcula directamente los sumandos de (3). También devuelve cero. Los recuentos intermedios incluyen repeticiones y no cuentan grafos.

Quedan excluidos 1533 y 1534 en esta familia. La cota de 1532 se alcanza con cualquier óptimo impar. La hipótesis permite un número arbitrario de cuadrados pares de lados contiguos entre los dos grupos de direcciones. No cubre las demás distribuciones de cuadrados pares.

[Revisión y contrastes](../review/2026-12-19-diagonales.md)
