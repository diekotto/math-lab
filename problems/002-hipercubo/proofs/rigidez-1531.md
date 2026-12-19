# Los grafos impares con 1531 aristas

**Teorema.** En $Q_9$ todo grafo con 1531 aristas y uno o tres lados elegidos en cada cuadrado se obtiene de un **único** óptimo impar de 1532 invirtiendo las nueve aristas incidentes en uno de sus catorce vértices de grado cinco. En particular, sobre el cubo etiquetado hay exactamente catorce veces tantos grafos impares de 1531 como de 1532.

El mismo lema recupera la [cota de Wang](../literature.md#familia-de-cuadrados-impares) y la [rigidez de la igualdad](rigidez-1532.md). El paso adicional para 1531 es detectar un vértice de grado cuatro. En la ruta A esto controla también variantes que parten una arista por debajo del récord.

## 1. Un lema módulo tres

Sea $M$ la matriz simétrica con signos sobre las aristas del cubo, cero fuera de ellas y producto negativo en cada cuadrado. Entonces $M^2=9I$. Consideremos un vector no nulo $v$ módulo tres, soportado en una clase de paridad, con $Mv=0$ módulo tres. Si su soporte tiene a lo sumo quince puntos, ocurre una de las dos cosas siguientes.

- Es un múltiplo de una columna de $M$. El soporte tiene nueve puntos.
- Es la suma de dos columnas con coeficientes $\pm1$ y centros a distancia dos. El soporte tiene quince puntos.

**Demostración.** En cada dirección separamos las dos caras opuestas. No puede quedar una vacía, porque la ecuación en ella obligaría a anular la otra. Elegimos el menor de los dieciocho tamaños del soporte en una cara, $1\le b\le7$. Denotamos por $A$ los $b$ puntos de esa cara y levantamos sus valores a un vector $u$ con entradas no nulas $\pm1$ y ceros fuera de $A$. Sea $H$ la matriz de signos dentro de la cara. Las ecuaciones en esa cara determinan los valores de la otra, que son los de $Hu$ salvo signos y reducción módulo tres.

Más precisamente, si $w$ está soportado en las copias de $A$ en la otra cara y se escogen sus signos para que $Mw$ coincida con $u$ en la primera, entonces $v=Mw$ módulo tres. En efecto, $M^2w=0$ módulo tres y la restricción a la primera cara determina la segunda.

Para $b=1$ se obtiene la primera posibilidad. Para $b=2$ los dos puntos han de distar dos, pues si no sus columnas tienen soportes disjuntos y suman dieciocho puntos. A distancia dos las columnas comparten dos posiciones. En una se cancelan y en otra se suman, por el producto negativo del cuadrado. Esto da quince puntos.

## 2. Por qué no hay otros soportes pequeños

Sea $P$ el número de parejas de $A$ a distancia dos. En cada sitio de la primera cara con $t$ vecinos en $A$, llamemos $p$ al número de contribuciones positivas a $Hu$. La pérdida de soporte al sumar allí, respecto de contar las $t$ contribuciones por separado, es $t-[2p-t\not\equiv0\pmod3]$. Escribimos

$$D(t,p)=\binom t2+p(t-p)-t+[2p-t\not\equiv0\pmod3].$$

Cada pareja a distancia dos se cuenta en dos sitios y tiene contribuciones opuestas en exactamente uno. Así, con $s=|\operatorname{supp}v|$,

$$s=9b-3P+\sum D(t,p).$$

Los mínimos de $D$ para $0\le p\le t$, con $t$ de cero a siete, son $0,0,0,0,3,6,9,15$. Por tanto $b=3,4$ da $s\ge18$. Para $b=5,6,7$ el presupuesto $\binom b2-P+\sum D/3$ es, respectivamente, como máximo $0,2,5$.

Sea $r$ el mayor valor de $t$. Si $r\le3$, en el grafo de las parejas a distancia dos cada arista está en a lo sumo dos triángulos. En efecto, tres puntos a distancia dos entre sí tienen un vecino común en el cubo, y para una pareja solo hay dos sitios donde puede estar. Por cada arista $xy$ hay al menos $d_x+d_y-b$ vecinos comunes en el grafo de las parejas. De ahí

$$2P\ge\sum_x d_x^2-bP\ge4P^2/b-bP.$$

Esto implica $4P\le b(b+2)$, incompatible con $P\ge10,13,16$ respectivamente.

Supongamos $r\ge4$ y traslademos a cero un sitio con $r$ vecinos en $A$. Cada uno de los otros $b-r$ puntos se une a lo sumo a tres de esos vecinos en el grafo de parejas, pues para unirse a alguno ha de tener peso tres. Hay al menos $(b-r)(r-3)$ parejas ausentes. Sumando el mínimo de $D(r,p)/3$ se supera el presupuesto, salvo en dos casos.

**Siete puntos y $r=4$.** Hay cuatro vectores unidad y tres puntos adicionales. Al menos dos de los tres se unen a tres de los cuatro, pues solo pueden faltar cuatro parejas al reservar una unidad por el origen. Los que se unen a tres son ternas de las cuatro coordenadas. Dos de esas ternas tienen una pareja común. El vector de esa pareja tiene cuatro vecinos en $A$, los dos vectores unidad y las dos ternas. Si son dos ternas y el tercero se une a menos de tres, faltan al menos cuatro parejas y ya hay dos sitios con $t=4$. Si son tres ternas hay tres parejas comunes distintas, así que, contando el origen, hay cuatro sitios con $t=4$ y faltan al menos tres parejas. Ambos casos exceden cinco.

**Siete puntos y $r=7$.** Solo cabe la igualdad. Las siete contribuciones al origen tienen el mismo signo, pues en otro caso $D(7,p)>15$. En cada pareja de las siete direcciones se cancelan por el signo del cuadrado. El soporte en la segunda cara queda en la copia del origen y las copias de los siete vectores de peso dos que llevan la octava dirección. En cualquiera de las primeras siete direcciones hay entonces una cara con solo dos puntos del soporte total. Contradice la elección mínima de $b=7$. Esto termina el lema.

## 3. Cota e igualdad por el mismo argumento

Tomamos $M$ con signo positivo en las aristas elegidas y negativo en las ausentes. Para $y=6\mathbf1-d=(3I-M)\mathbf1/2$ tenemos $My=-3y$. Para $m$ aristas ponemos $\Delta=1536-m$. En cada clase de paridad la suma de $y$ vale $\Delta$. Las normas cuadradas de las dos restricciones son iguales, pues $M$ intercambia las clases, multiplica las normas por tres y $My=-3y$. Suman $6\Delta$ por el recuento de cuadrados. Por tanto cada restricción tiene norma cuadrada $3\Delta$ y satisface la ecuación del lema módulo tres.

En un óptimo impar se tiene $y\le1$, pues invertir las nueve aristas de un vértice de grado a lo sumo cuatro mejoraría el resultado. Si $\Delta=0$, entonces $M\mathbf1=3\mathbf1$. Con $M_i$ la parte de $M$ en la dirección $i$ se cumple $M_iM+MM_i=2I$, porque los términos de dos direcciones distintas se cancelan. Evaluando en $\mathbf1$ quedaría $3\mathbf1^\mathsf T M_i\mathbf1=512$, imposible.

Para $1\le\Delta\le4$ se tiene $\sum y(y-1)=2\Delta\le8$ en cada clase. No cabe $-3$ ni un valor inferior, así que los soportes módulo tres son los ordinarios. No pueden ser vacíos. Con $\Delta=1,2$ no llegan a nueve puntos. Con $\Delta=3$ una restricción entera es una columna de $M$ con signo global, pues todos sus pesos son unitarios. La otra tiene un único peso tres porque se obtiene multiplicando por $-M/3$. La suma obliga a que sea positivo, imposible. Esto prueba la cota. Se alcanza por [Bil812](../experiments/bil812/edges_q9_1532.txt).

Para $\Delta=4$ cada restricción está soportada en los nueve vecinos de un vértice, con un peso dos y ocho unitarios. En una restricción $u$ llamemos $a$ al índice del peso dos, que es negativo. Necesariamente $u=\epsilon M e_b-3e_a$ para algún vecino $b$ de $a$, con $\epsilon M_{ab}=1$. La otra restricción es $M e_a-3\epsilon e_b$. De nuevo el peso dos tiene que ser negativo, luego $\epsilon=M_{ab}=1$. Los ocho pesos unitarios de cada lado son siete positivos y uno negativo, por la suma cuatro. Así los dos centros tienen grado ocho y en cada uno se eligen las aristas a los siete vecinos exteriores de grado cinco y se omite la del vecino de grado siete. Dos hojas de grado cinco solo pueden ser adyacentes si completan un cuadrado con los centros y en ese caso se omite la arista entre ellas.

## 4. Recuperar el óptimo desde 1531

Con $\Delta=5$ la norma cuadrada vale quince y la suma cinco en cada clase.

Supongamos que todos los grados son al menos cinco. En cada clase, $y\le1$ y $\sum y(y-1)=10$. Así no cabe $-3$ y hay a lo sumo un $-2$. El soporte módulo tres tiene tamaño doce si hay un $-2$ y quince si no lo hay. Cada restricción satisface el lema. Solo queda quince, con pesos unitarios en ambas clases.

Escribamos $u$ para la restricción entera de $y$ a una clase, extendida por cero. Por el lema, $u=Mw$ módulo tres con $w$ de dos entradas $\pm1$ a distancia dos. Como entero, $Mw$ tiene una única entrada de magnitud dos, digamos $2\epsilon$ en $f$. Las demás son $0,\pm1$. Por tanto

$$u=Mw-3\epsilon e_f,\qquad -Mu/3=-3w+\epsilon M e_f.$$

El vector de la derecha es la restricción a la otra clase. Tiene magnitud dos en las dos posiciones de $w$, porque ambas contribuyen con el mismo signo a $f$. Contradicción.

Hay por tanto un vértice de grado a lo sumo cuatro. Invertir sus nueve aristas conserva la paridad de cada cuadrado y gana $9-2d$ aristas. La cota impar de 1532 obliga a que el grado sea cuatro y el nuevo grafo sea óptimo. Inversamente, invertir un vértice de grado cinco de un óptimo deja 1531 aristas. El único grado cuatro es el que se ha invertido, porque dos vértices de grado cinco del óptimo nunca están unidos por una arista elegida. Así se recuperan el óptimo y el vértice de forma única.

[Comprobaciones](../paper/levels.py) · [Revisión y alcance](../review/2026-12-19-1531.md).
