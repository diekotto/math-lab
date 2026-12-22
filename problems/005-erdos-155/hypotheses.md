# Hipótesis · 005

## H1 · Tres fallos

El último fallo fuerza dos extremos con huecos 1 y 2. El segundo limita el diámetro de un prefijo de cada extremo y el primero limita el grupo entero. Predicción para $N_i\ge64$: al exigir los tres fallos, el modelo local excluirá una separación total de 35. Un par compatible con todas esas desigualdades refutaría la mejora por esta vía. Antes de inferir nada hay que cubrir también los índices de fallo no consecutivos.

## H2 · Acortar una regla

En una regla con extremos $0,1,L-2,L$, ¿podemos borrar una marca y mover otra para conseguir diámetro a lo sumo $L-3$? Un éxito uniforme para reglas óptimas grandes resolvería $k=3$. Primero probar la versión más fuerte sin optimalidad. Para refutar una operación concreta basta una regla en que falle. Para refutar todas las sustituciones de una marca hay que agotar posiciones y elecciones de las marcas conservadas. Si falla la versión fuerte, estudiar la optimalidad del recorte de diámetro $L-2$ y la existencia de configuraciones densas que obstruyan el cambio.

## H3 · Rigidez en reglas densas

¿Puede una regla de $m$ marcas y longitud $(1+o(1))m^2$, con extremos 1 y 2, impedir incluso cambiar $o(m)$ marcas para conseguir $m-1$ en diámetro tres unidades menor? Probar primero dentro del intervalo original. Un posible mecanismo son las representaciones $x=a+b-c$ en reglas cíclicas de Singer. Hay que controlar la pérdida al pasar de congruencias a igualdades enteras, imponer los extremos y distinguir la reinserción de puntos exteriores del cambio interior. Una construcción así limitaría los argumentos locales basados solo en densidad. No refutaría $k=3$ sin probar optimalidad exacta.

## H4 · Cortes circulares

Si hay fallo de diámetro $L$, al borrar una marca interior y desplazar todas las marcas anteriores en $P>L$ se consigue diámetro $P$ menos la distancia entre las dos vecinas. Si se gana al menos tres unidades, tiene que haber una colisión. Predecimos que muchos de esos recortes son largos en cualquier regla de Sidon y que, incluso sobre un círculo, se puede batir la constante elemental $5/2$ en el máximo de dos huecos seguidos. Un ejemplo que alcance esa constante asintóticamente refutaría la mejora. La dificultad es controlar la irregularidad de los huecos sin postular equidistribución a la escala de la separación media.

## H5 · Colisiones en cortes de reglas de Singer

¿La densidad asintótica y los huecos 1 y 2 fuerzan la existencia de un corte que funcione? Probar si en una regla de Singer podemos obstruir a la vez todos los cortes que dejan al menos dos marcas por cada lado. Una posible vía es contar las representaciones enteras $a+b-c=x$ restringidas a un subintervalo. Una permutación proyectiva podría dar dependencia excepcional entre $a$ y $b$. Hay que clasificarla y tratarla aparte. Quedarían fuera los cortes de una sola marca y los cambios de ventana de periodo exacto.

## H6 · Permitir traslaciones

Un desplazamiento pequeño de la ventana podría evitar la cota interior de H3. Para intentar impedirlo, escoger el multiplicador de Singer de forma que las marcas cercanas a los extremos estén prescritas. La predicción es que existan reglas asintóticamente óptimas en razón en las que quepan tan pocos puntos nuevos en la extensión periódica que cualquier ventana desplazada como mucho $\lfloor\sqrt q/\log_2 q\rfloor$ obligue a perder una fracción positiva de las marcas. Refutaría este argumento hallar $m-1$ puntos de la extensión periódica en el dominio propuesto y diámetro $L-3$. Para desplazamientos libres hay que comparar, en ambos sentidos, los puntos que se ganan y los que se pierden.

## H7 · Pérdida de energía y término lineal

Para $p$ reglas de $n$ marcas cuyas diferencias positivas tienen multiplicidad conjunta a lo sumo $\gamma$, con $p,\gamma$ fijos, poner $D$ igual a la media de los diámetros. La predicción es
$$
\liminf_{n\to\infty}
\frac{(\gamma/p) D-n^2+(4\sqrt2/3)n^{3/2}}{n}\ge16/9.
$$
Para $p=\gamma=1$, Cintioli obtiene $8/9$ mediante una ventana triangular. Estudiaremos el resto de la desigualdad de Cauchy en dos zonas disjuntas. En los extremos la densidad de marcas necesaria para aproximar la tabla queda limitada por las diferencias cortas. En el centro las mismas diferencias dejan menos posibilidades para los pares. Un resto de norma cuadrática inferior a $8/9$ en una sucesión crítica refutaría la mejora por esta vía. Comprobar la normalización, las pérdidas al cortar el centro y la saturación del recuento en el límite. Con $p=2$, $\gamma=1$ la cota se aplicaría a los dos extremos del último fallo.

## H8 · Resto cuantitativo

Objetivo, obtener $-O(n^{5/6})$ en lugar de $-o(n)$ en la corrección lineal de H7. Al promediar traslaciones con pesos positivos aparece una pérdida por las distancias entre traslaciones. Probar una combinación con signos cuyo efecto sobre las marcas lejanas sea no positivo en el déficit de cobertura. Refutaría el argumento una parte negativa sin controlar en la autocorrelación, o una corrección de masa que altere la energía en más de $O(n^{-1/6})$ en la escala de la separación media. Contrastar el caso de reglas individuales, familias con diámetros desiguales y diferencias no enteras.

## H9 · Un umbral efectivo

¿Se puede sustituir el sumando $4/9$ de Umaru por $2/9$ para todo $N\ge10^7$? Probar una media positiva de traslaciones en vez de la combinación con signos, con una sola escala fijada antes de observar las marcas. Para los fallos interesa la versión conjunta de $p$ reglas enteras sin diferencias compartidas. Intentaremos el mismo término en función de $N/p$ cuando todas las reglas caben en $N$ posiciones. Invalidaría esta vía un exceso del coste diagonal o de la cola del perfil que agote el margen al principio del rango. Comprobar las cuentas numéricas con racionales y localizar las condiciones que dependen de la integralidad.

## H10 · Huecos obligatorios al reducir módulo un periodo

Si una regla de $n$ marcas y diámetro $D$ admite una marca adicional $x>D$, cada distancia $x-a$ falta en la lista original. Para un periodo $P>x$ puede recuperarse como residuo solamente si $a+P-x$ es una diferencia positiva. Las representaciones $a+b+P-x=c$ forman un emparejamiento parcial, con posibles puntos fijos. La predicción es que en las reglas de diámetro asintótico $n^2$ quedan al menos $(2/5-o(1))n$ residuos no nulos sin cubrir al contar ambos signos. Un solapamiento lineal de los residuos y sus opuestos, o el uso repetido de una misma etiqueta $c$ más de dos veces, invalidaría ese argumento. En la frontera de 585 queremos una desigualdad finita sin suponer que la regla proviene de una construcción modular.

## H11 · Cadenas de colisiones para una marca ajena

Para una copia afín de Singer, Bose–Chowla o Ruzsa con $n$ marcas y periodo $v$, y un entero $x$ ajeno módulo $v$, queremos reforzar el mínimo de $(1/8-o(1))n$ bajas de Davis en $[0,v)$. El objetivo es $n/(2e)-o(n)$ en ese intervalo, con un factor $(1-\theta)^2$ si $x$ está a distancia $\theta v$ del mismo, $0\le\theta\le1$. Una colisión entera $a+b=c+x$ y la siguiente que usa $c$ como sumando pueden resolverse con una sola baja. La hipótesis es que podemos seleccionar muchas colisiones disjuntas por paridad de la longitud restante de la cadena. Hay que contrastar la distribución conjunta de cadenas de longitud fija, las ramificaciones, los ciclos, las diagonales y el mínimo de la expresión integral al variar $x$. Una dependencia algebraica persistente de las coordenadas o un valor inferior en el interior invalidaría esta vía.

## H12 · Separación respecto de las construcciones clásicas

Sean $D\subset[0,v)$ los $n$ representantes ordinarios de una copia afín invertible de una de las tres familias de H11 y $A\subset[0,v)$ otra regla entera de tamaño $(1+o(1))n$ con algún punto fuera de $D$. Predecimos $|A\cap D|\le(2/3+o(1))n$, uniformemente en todas las elecciones. En un fallo con $m=n+1$, el recorte óptimo de $n$ marcas no podría coincidir en más de esa fracción con ningún modelo clásico de $n$ marcas, ni siquiera tras cambiar la orientación o el origen.

La idea es promediar colisiones $a+b=c+x$ de $D$ para muchas altas $x\in A\setminus D$ con $a+b$ cerca de $v$. Hay que probar que las altas ocupan todos los intervalos macroscópicos, que la pareja de un sumando se distribuye al variar $x$, y que una fracción asintótica de la mitad de los puntos pueden figurar como $c$ modular incluso al restringir a las bajas. Bastaría una correlación persistente de los discriminantes o de las parejas para invalidar esta vía. Comprobar las tres familias por separado, con atención especial a la característica dos y a los parámetros exteriores excepcionales.

## H13 · Intersecciones efectivas para 585

Si hay fallo en 585, orientamos la regla de 29 marcas de diámetro 587 con extremos $0,1,585,587$. El recorte de 28 elimina 587. Sea $D$ la regla publicada de 28 y $v=757$. ¿Cuál es la cota superior que podemos verificar para $|(A\setminus\{587\})\cap(uD+t\bmod v)|$ con $u$ unidad y $t$ arbitrario? Como primer objetivo buscamos a lo sumo 18 para todos los parámetros, sin usar la estimación asintótica de H12. Fijaremos las cuatro marcas obligatorias y buscaremos entre las marcas del modelo las selecciones compatibles. Una selección grande con los cuatro extremos refutaría la suficiencia del filtro. Entonces se requerirían condiciones adicionales para extender hasta las 29 marcas. Probar primero sobre un multiplicador y contrastar con cómputo directo en periodos pequeños.

## H14 · El orden de las parejas de posiciones en la frontera

¿Toda regla de 29 marcas de diámetro a lo sumo 587 contiene las distancias 1 a 115? Se intentará elevar [105](proofs/sumas.md) intercalando los índices con menos opciones entre los de mayor margen. Los pesos iniciales permiten ya otros huecos de los extremos además de 1 y 2, por lo que habrá que enumerarlos todos. Se compararán las configuraciones de veinte marcas para los controles de 585 y de 105 antes de ampliar el cálculo. Refutaría el resultado una regla de 29 sin alguna de las distancias. Una configuración de veinte marcas que no se extiende solo refutaría la suficiencia de los filtros preliminares.

## H15 · Repeticiones en la cuenta de bajas

Con las tres familias y cuantificadores de [H12](#h12--separación-respecto-de-las-construcciones-clásicas), ¿se puede sustituir $2/3$ por $5/8$? Si $\alpha$ es la pérdida límite, cerca de la suma $v$ las dos bajas simultáneas como sumandos exigen repetir parte de la cuenta que daba $3\alpha\ge1$. Con $\beta=1-2\alpha$, el objetivo es acreditar una fracción mínima $2\beta\alpha-\beta^2$ en las franjas finas, que daría $8\alpha^2\ge3\alpha$.

Se probarán separadamente las familias de involuciones distribuidas en el grupo proyectivo y las que pertenecen a un haz de rectas con punto común. En las segundas interesa la distribución de las bajas frente a caracteres del grupo asociado al haz. Una concentración en un subgrupo de subcuerpo, un punto común fuera del grupo de las marcas o una cancelación sistemática de los caracteres al volver a los sumandos invalidarían ese paso. Hay que comprobar las excepciones incluidas las de característica dos, el orden de los límites y la transferencia desde igualdades modulares a enteras.

## H16 · Volver a usar la coincidencia doble

Para los mismos conjuntos $D,A$ de H12, intentar la cota $(\sqrt5-1)/2+o(1)$ de coincidencias. Si en [la positividad de cinco octavos](proofs/cinco-octavos.md#2-qué-distribución-se-necesita-para-los-resultados) se puede elevar un valor $\lambda$ al valor $1-2\alpha+2\lambda\alpha-\lambda^2$, se puede iterar a partir de cero. El límite no puede exceder $\alpha$, y en ese caso $\alpha\ge(3-\sqrt5)/2$.

Para ello se necesita anular la correlación conjunta de dos pesos arbitrarios en los sumandos y un carácter no trivial en el resultado. Una palabra de seis involuciones da una sola transformación proyectiva, pero la fase de la palabra puede recordar muchas más elecciones si se conservan sus lugares no triviales. Refutaría este argumento una desaparición sistemática al coincidir un factor, en especial para un polo aditivo. Separar las altas con un punto común en las fibras de las demás, comprobar los efectos de la ramificación, contar las palabras compatibles con transformación y fase y controlar la pérdida al sumar caracteres.

## H17 · Filtrar asignaciones parciales en diámetro 586

Para la [frontera en 585](proofs/intervalos.md#la-frontera-de-585), ¿cabe una regla de 29 marcas en diámetro 586? Una regla de 586 no daría un salto de 2 desde longitud 585, y una exclusión de 586 solo dejaría 587 tras la cota ya conocida. Se estudiará primero si vale la pena el cálculo. Al fijar índices exteriores, toda suma no negativa de diferencias con carga neta cero en los índices libres está fijada. Al restar las diferencias ya usadas se puede acotar la suma por reordenación. Medir en una muestra pequeña cuánto mejora sobre las siete filas y comprobar todo corte propuesto con enteros. Si las relajaciones admiten casi todas las asignaciones o el coste supera el ahorro, no se extenderá ese recorrido por fuerza bruta.

## H18 · El siguiente entero tras la cota dual

¿Hay fallo en $N=675$ o en $N=879$? Para evitarlo basta elevar a 678 y 882 los mínimos de 31 y 35 marcas. Los [pesos de las ventanas](proofs/intervalos.md) dejan 297 y 1363 unidades de margen para 677 y 881 respectivamente. En la segunda longitud los huecos exteriores y las cuatro primeras marcas por lado parecen forzados. Agrupar por sumas opuestas, exigir los cocientes enteros y limitar las elecciones posteriores mediante las diferencias ya usadas. Si no queda ninguna asignación posible de un subconjunto de índices con esas cotas, verificar por otra enumeración. Una asignación compatible exigiría completar las marcas omitidas. Control con el caso de 29 y diámetro 585. Solo ensayos pequeños en un núcleo local.

## H19 · Otras ventanas sin fallos

¿Se puede superar la barrera de 500 valores $N\ge586$ certificados en Lean? Para aumentar el tamaño del problema lineal de [las ventanas](proofs/intervalos.md), reflejar los huecos antes de buscar los pesos. La restricción simétrica solo se empleará para descubrirlos. Los cálculos finales deben valer para reglas arbitrarias. Volver a obtener los seis certificados existentes y contrastar las construcciones con las publicadas. Invalidaría la ampliación que las cargas de los cortes de una regla asimétrica no quedaran cubiertas por el denominador, o que los intervalos contados por separado se solaparan.

## H20 · Las primeras catorce distancias de los extremos

¿Bastan las filas 2, 6 y 14 para elevar de 2420 a 2421 el diámetro de 56 marcas? Con margen 171230, el exceso de la fila 6 es impar, cuesta 100960 por unidad y deja menos de lo que cuesta una unidad de la fila 14. Toda regla al límite debería tener los seis primeros valores de ambos triángulos salvo el 6 y con el 7 añadido, y las catorce distancias de la fila siguiente deberían caber entre 1 y 14. Basta refutar esta posibilidad sobre las cuatro primeras marcas de cada extremo. Para 44 el margen permite una unidad extra en la fila de 14. Comprobar si se fuerzan las primeras cinco marcas y si se pueden descartar las continuaciones en el modelo de H18. Controlar por otra vía la aritmética de las filas y la indexación en los dos sentidos.

## H21 · Cuántos fallos caben en un tramo intermedio

Al aplicar [la cota por recortes](proofs/incrementos.md) a $F(N+h)-F(N)$ solo se usaron las marcas de las dos puntas de una regla óptima de $N+h$. ¿Puede usarse lo que necesita el centro para obtener
$$
 F(N+h)-F(N)\le (1/\sqrt 2+o(1))N^{1/4}\qquad(h=o(N^{59/80}))?
$$
Cada extremo tiene al menos el incremento de marcas. Para $w>h$ hay dos intervalos de posiciones de una ventana de $w$ enteros que contienen uno de los extremos completos. Comparar su contribución a la varianza con la cota determinada por todas las diferencias cortas. Si la media de la ventana llega a ser del orden del incremento, esta vía pierde información. Comprobar la disjunción de las posiciones, la diagonal, el efecto de la cota inferior conocida de $F$ y el umbral que permite escoger $w$. Contrastar con la desigualdad finita en tamaños pequeños y buscar formulaciones anteriores.

## H22 · Cortar una regla en partes desiguales

Sea $A$ una regla de $n$ marcas y diámetro $D$. ¿Es cierto que después de restar cualquier hueco $g$ queda $D-g\ge n(\sqrt n-\sqrt{17}/3)^2$ para $n$ grande? Bado y Cintioli dan coeficiente $2\sqrt2$ para $n^{3/2}$. La diferencia entre este y $2\sqrt{17}/3$ depende de poder usar el perfil de energía en el bloque mayor. En el otro bloque, incluso si tiene una sola marca, intentar una tabla lineal que cubra sin exigir demasiado diámetro.

Comprobar el signo de la cobertura en el tramo inicial, el resto del perfil y la pérdida debida al carácter discreto de las distancias. Una obstrucción sería que el error del perfil en el bloque mayor anulase la ganancia en el término lineal. Intentar además una cota para varias separaciones simultáneas. Aplicar a las dos puntas de un conjunto óptimo al estudiar bloques de fallos. Controlar el signo y los casos pequeños sin ampliar el presupuesto de cálculo.

## H23 · Tramos que terminan en un mismo fallo

Sean $N_1<\cdots<N_t$ fallos de paso tres y $h_j=N_t-N_{t-j+1}+2$. Cada punta del último óptimo tiene al menos $2j$ marcas a distancia a lo sumo $h_j$. ¿Se fuerza $h_j\ge (2-o(1))j^2\log t$ para algún $j$ entre $\sqrt t$ y $t$? Las cotas anteriores para un solo tramo dan orden $j^2$. Probar a la vez todos los recortes, usando en cada lado las marcas más cercanas y un recuento deslizante. Si los recuentos en los cortes sucesivos se pueden concentrar en el primero sin coste adicional, habrá que restringir el rango de escalas. Estudiar el perfil $j^2\log j$ para comparar con la densidad de sucesiones de Sidon infinitas. Contrastar las constantes y las hipótesis de las dos formulaciones, incluida la presencia de dos listas y dos incrementos por fallo.

## H24 · Promediar los cuadrados de los incrementos de F

Sea $1\le h<M$ y $d_M(h)=F(M)-F(M-h)$. ¿Se tiene uniformemente en $M>H$ la cota
$$
 \sum_{h\le H}\frac{d_M(h)^2}{h^2}\le\frac{2}{\log2}\log\log H+O(1)?
$$
La estimación puntual por dos puntas solo da orden $\log H$. Aplicar la desigualdad de Hardy a los recuentos de una ventana deslizante de las dos puntas truncadas en $H$ y sumar por tramos. Comprobar la pérdida en el extremo inferior de cada tramo, el solapamiento si $H\ge M/2$ y la diferencia entre medir desde cero y desde uno. Contrastar la consecuencia para una regla infinita con el primer momento ya conocido.

## H25 · Las tres primeras y las tres últimas

¿Puede una copia afín invertible de un modelo de Singer, Bose–Chowla o Ruzsa contener $0,1,a,L-d,L-2,L$ con $a,d$ acotados, para órdenes arbitrariamente grandes? Empezar por característica fija en los dos primeros modelos. Si los dos cocientes obtenidos de las ternas coinciden en un par de conjugados, su órbita entera debe caber entre las intersecciones de dos curvas de grado acotado. Una componente común refutaría esta vía. En Ruzsa buscar dos polinomios enteros con raíz común módulo el primo. Comprobar si tendrían también raíz común compleja. Contrastar las identidades y las cotas por enumeración local de modelos pequeños. Aplicar a la [ventana](proofs/ventana.md) y determinar qué sigue faltando para decidir el corte.

## H26 · Una tercera distancia impar en Bose–Chowla

Tomar $Q$ potencia de dos, $q=Q^\ell$ con $\ell\ge3$ impar y la recta $S$ de traza uno sobre $\mathbb F_q$. Elegir $y,z\in S$, el primero en $\mathbb F_{Q^2}$, y normalizar las marcas mediante $y(z/y)^j\in S$. Si $z/y$ es primitivo están las marcas $0,1,Q^2$. ¿Se puede forzar también $L-Q-1$ cuando la pareja de diferencia 2 termina en $L$? La condición es $y^{Q+1} z^{1-Q}\in S$. Sea $U=y^{Q+1}\in\mathbb F_Q$. Al multiplicar por los dos denominadores, la condición equivale a
$$
 z^{2Q}+(1+U)z^Q+Uz=0.
$$
Esta ecuación es lineal sobre el cuerpo primo. Intentar que tenga soluciones distintas de $0,1,y,y+1$ que permitan un paso primitivo. Para bloquear los dos cortes basta además que el arco desde $L$ a 0 sea pequeño respecto al periodo pero mayor que los dos huecos consecutivos interiores, y esté libre de marcas en las dos zonas necesarias. Si la condición implica que el paso se queda en un subgrupo propio, abandonar esta elección. Contrastar el núcleo lineal con una búsqueda directa en cuerpos pequeños.

## H27 · Saltos de 2 en una familia periódica fija

Para una regla cíclica $D$ de periodo $v$, definamos $G_D(m)$ como el diámetro mínimo entre los subconjuntos de $D+v\mathbb Z$ de tamaño $m$ y diámetro menor que $v$. ¿Puede ocurrir $G_D(m)-G_D(m-1)=2$ con $m$ grande, $G_D(m)$ cercano a $m^2$ y sin que se pueda salir del modelo haciendo pocos cambios? El primer ejemplo en Ruzsa con $p=199$ sugiere que el mejor intervalo de $m-1$ puntos se obtiene recortando el mejor de $m$.

Comprobar todas las posiciones de arranque del periodo, y el límite de recolocación de marcas por ternas de colisión disjuntas, también fuera de la ventana original. Incrementar localmente el tamaño de los primos solo en una prueba corta con un núcleo. Para refutar una cota de pérdidas bastaría un conjunto de $m-1$ marcas, que ahorre tres unidades y conserve más posiciones de las permitidas. Hay que separar el óptimo dentro del modelo del verdadero óptimo entero.

## H28 · Aumentar el grado en Bose–Chowla

Tomar $b\ge3$ impar, $\ell=2^b-1$, $Q=2^k$ con $k\equiv b+1\bmod 2b$ y $q=Q^\ell$. En [la extensión cúbica](proofs/cubica.md) la relación $z^{2Q}+(1+U)z^Q+Uz=0$ equivale a que la aplicación $f(X)=(X^2+(1+U)X)/U$ baje de $z^Q$ a $z$. Al cambiar $X=U Y$ aparece la aplicación de Carlitz $Y^2+TY$ con $T=1+1/U$. Sustituir la relación de grado dos de la extensión cúbica por un polinomio primitivo binario $P$ de grado $b$ con $P'(1)=1$.

¿Hay para $k$ arbitrariamente grande en esa progresión un $y$ de traza uno sobre $\mathbb F_Q$ y un punto de torsión no nulo $\lambda$ de $P$ que permitan tomar $z=y+U\lambda$, paso $z/y$ primitivo, y $s/v$ tendiendo a $1/(2^{2b}-1)$? De ser así se podrán imponer las seis marcas con $s/v$ tendiendo a cero por diagonalización. Comprobar la acción de Frobenius, la norma y posibles potencias perfectas en la función del paso. Aun si se resuelve esto, los accidentes entre las marcas prescritas y los primeros puntos de la prolongación periódica podrían permitir los cortes extremos.

## H29 · Todos los cortes en un ejemplo de más de $10^{21}$ marcas

Con el testigo de [H28](proofs/grado.md) en $q=2^{70}$, ¿se bloquean todos los cortes que ahorran tres unidades? La comprobación de los dos intervalos extremos solo excluye posiciones de la extensión periódica. Para las demás hay que convertir el error asintótico en una garantía explícita. Usar un polinomio trigonométrico concentrado en dos intervalos fijos y las cotas de Wan a frecuencias bajas. Un carácter que quede trivial a esas frecuencias o un coste de aproximación superior al término principal invalidaría la estimación. Comprobar la traducción de las ternas a enteros y qué desplazamientos libres cubre.

## H30 · Arcos de todos los órdenes

Para una regla circular con $m$ marcas, ¿hay para cada $1\le k<m$ un arco de orden $k$ de longitud superior a $k(m-1)+0{,}50025m-O(1)$? En una regla entera arbitraria intentar una fracción explícita en función de $k$ por encima de $(k+0{,}50025)m$. Interesa en particular $k=2$, el orden que interviene cuando se borra una marca, y si la cota para ese caso puede mejorarse.

Si el arco máximo es corto, las leyes de longitudes para órdenes cercanos a $k$ ocupan casi uniformemente intervalos de longitud 1 al dividir por $m$. Medir la desviación respecto de una progresión aritmética dentro de dos bloques de marcas. La media de las distancias cruzadas entre desviaciones domina la media interna y esta tiene un mínimo por la unicidad de diferencias. Cuidar el caso de bloques solapados, la aplicación de la cota a órdenes que crecen con $m$ y la pérdida al truncar huecos excepcionales. Para órdenes pequeños probar directamente una suma de fases como en [H4](proofs/arcos.md). Contrastar la suavización y todas las holguras con aritmética racional.

## H31 · Diámetro 587 sin suponer distancias ausentes

¿Hay una regla de 29 marcas de diámetro exactamente 587 que empiece por 0 y 1 y termine en 585 y 587? Cualquier fallo en 585 daría una. La exclusión cerraría ese valor de $N$. Un testigo exigiría comprobar las cotas inferiores y el valor anterior de $F$ antes de inferir un fallo. El control de diámetro 585 ha de dar las dos configuraciones de veinte marcas de [las sumas](proofs/sumas.md) y ninguna solución. Hacer una muestra local tras fijar los dos índices 7, medir cuánto cuesta y qué paso domina. Probar si ayuda acotar los costes pendientes por la altura de los intervalos de las dos puntas y por las posiciones realmente disponibles, y verificar las podas propuestas por otra vía. La muestra por sí sola no acredita ninguna exclusión.

## H32 · Frecuencia de tramos dispersos y límites de la cuenta por filas

Para $0<C<4\log 2$, ¿qué parte de los índices $j\le t$ cumple $h_j>Cj^2\log j$ en [H23](proofs/escalas.md)? La cuenta con peso $1/j$ debería dar al menos $2e^{-C/4}-1$ en el límite. Comparar con el primer momento del antecedente sobre una sola regla infinita. En los tramos que terminan en la misma posición, intentar la cota análoga para el número de fallos con el segundo momento de [H24](proofs/momentos.md).

¿Se pueden mejorar estas proporciones usando solo dos listas con a lo sumo $r$ diferencias internas de longitud hasta $r$ en total? En esa relajación se puede repetir una distancia y se conservan todas las filas de [la desigualdad entera](proofs/rangos.md). Probar dos copias de una sucesión de crecimiento $u n^2\log n$ restringida a bandas periódicas en $\log\log n$. Verificar la condición para todo $r$, los bordes de las bandas y los extremos 1 y 2. Un recuento en un solo tamaño no basta. Una saturación refutaría que las filas por sí mismas puedan mejorar las constantes principales.

## H33 · Posiciones acumuladas con una cota cuadrática

¿Hay siempre un $j$ entre $\lceil\sqrt t\rceil$ y $t$ con $h_j/j^2\ge 2\log t+2{,}26-o(1)$? En [H23](proofs/escalas.md) se exigía una cota para cada $h_j$ por separado y se aplicaba Cauchy. Si todos los $h_j\le Cj^2$, la función que cuenta marcas en cada punta está por encima de una raíz cuadrada a partir de un umbral. Minimizar la energía de las ventanas de longitud $2C\lceil\sqrt t\rceil^2$ por progresiones de esa longitud. Verificar los dos saltos iniciales, la parte final donde hay pocas marcas por ventana y los recortes solapados. Si la función propuesta no tiene incrementos decrecientes a lo largo de cada progresión o se pierde un término de borde de orden constante, habrá que modificarla.

## H34 · Separación logarítmica formalizada

Para cada entero $u\ge1$ sea $T=4^u$. Si hay al menos $2T-1$ fallos, ¿existe entre los tamaños $j=T,T/2,\ldots,2\sqrt T$ uno con $6u h_j>(4u-1)^2j^2$? Para cada $i$ de 0 a $u-1$ usar todos los rangos $2^i\le d<2^{i+1}$ con $j=T/2^i$ en [la prueba en Lean](proofs/rangos.md). Comprobar la disjunción de los rangos, las sumas exactas de cada bloque y que la conclusión incluye el término cuadrático y los cuantificadores sobre los fallos reales. Un contraejemplo que respete las filas enteras refutaría la vía.

## H35 · Ventanas separadas por potencias de dos

En la [familia de grado creciente](proofs/grado.md) con $Q=2^k$, ¿puede excluirse simultáneamente un corte de la penúltima marca para un exceso de hasta $Q^{1/2-o(1)}$ y un corte de la segunda si el exponente impar $j$ medido desde $L-2$ tiene pocos bits no nulos, aunque llegue hasta $Q^2$? Para cualquier rotación $0\le t<k$ de los bits, escribir $2^t j=j_0+Qj_1+Q^2j_2$. La potencia $Q$ sobre las coordenadas del punto elegido es un automorfismo de la curva. El coste en grados debería depender de $2^t+j_0+j_1+j_2$ en vez de $j$. Para descartar identidades, aprovechar que se pueden prescribir los residuos de tres conjugadas de la torsión en un lugar del infinito. Si hubiera una identidad para un exponente impar, habría que clasificar esa órbita antes de contar ceros. Comprobar la rotación con los ejemplos finitos y no inferir ausencia para exponentes binarios arbitrarios.

Se amplía el contraste a ventanas cercanas a $(aQ^2+cQ)/d$ con denominador entero $d>0$. Si el exponente es admisible, los dos sumandos que deben sumar 1 tienen potencias $d$-ésimas dadas por tres conjugadas. Eliminar una raíz $d$-ésima con un resultante debería mantener el argumento de valoraciones y solo multiplicar por $d$ el coste de los polos. Se debe comprobar expresamente el caso de $d$ par y distinguir las identidades forzadas de los ceros aislados.

## H36 · Cuánto periodo se pierde al crecer el grado

En [H28](proofs/grado.md) se toma $k$ suficientemente grande para cada $b$, sin relación explícita. ¿Es posible mantener [H35](proofs/rotaciones.md) y elegir $\log k=O(b^2/\log b)$? Esto haría que el exceso relativo de diámetro fuera menor que cualquier potencia fija de $1/\log\log m$. Probar la elección simultánea de $k$ dando a cada primo de $2^b-1$ un exponente y una parte unidad independientes, y estimar las elecciones prohibidas por las normas de la transformada de las valoraciones. Verificar los divisores pares, las fibras sobre cada lugar ramificado, el coste dependiente de $b$ en las cubiertas y la inclusión y exclusión truncada. Una familia de primos de orden dos que obligue a una clase incompatible de $k$, o una pérdida comparable al término principal en el recuento de pasos, invalidaría este método.

## H37 · Dos traslaciones del mismo modelo clásico

Sea $A\subset[0,v)$ una regla de Sidon entera y $D$ una copia afín invertible de Singer, Bose–Chowla o Ruzsa con $n\sim q$ marcas en el periodo $v$. Si $|A\cap D|\ge(1/2+\epsilon)n$ para algún $\epsilon>0$ fijo, ¿se tiene $\max_{h\ne0}|A\cap(D+h)|=O_\epsilon(q^{2/3})$ con traslaciones módulo $v$? No exigimos que $A$ sea óptima. El caso límite de H16 requeriría entonces que sus altas estuvieran repartidas entre muchas traslaciones.

Para $x=h+t$ con $t\in D$, la ecuación $x+c=a+b$ se escribe $t+c=(a-h)+b$. Con $a$ fijo, $t$ y $c$ se emparejan por una involución proyectiva. Comprobar si la curva de matrices admite un recuento uniforme de palabras de tres pasos, de forma que la media mezcle incluso los subconjuntos de tamaño algo mayor que $q^{2/3}$. Fallaría esta vía si el producto de tres involuciones estuviera contenido en una superficie. Buscar los casos especiales de característica dos y los puntos del infinito. Para el paso de congruencias a enteros, usar dos intervalos con un extremo en el límite de las posiciones de $x$ y el otro en una de las dos puntas del soporte de las marcas conservadas.

## H38 · Un sumando y el resultado en una copia reflejada

Si $A$ conserva $(1/2+\epsilon)n$ marcas de $D$, ¿se cumple $|A\cap(h-D)|=o_\epsilon(n)$ uniformemente en $h$? Tras quitar las intersecciones con $D$, la cuenta que falta es la de $a+b+t=h+c$ con tres pesos arbitrarios en $a,t,c$. Para $x=h-t$ y $a$ dados, el resultado $c=\phi_{h-t}(a)$ es una función racional de dos variables. Usar Cauchy dos veces y estudiar la aplicación que envía dos valores de cada variable a los cuatro resultados. Si es dominante y genéricamente finita, los pesos sobre tres resultados fijados dejan una cuenta de puntos en una cubierta de la recta del cuarto. Comprobar si, para dos parámetros $t$ distintos, las dos cubiertas obtenidas por sustitución de $\phi_{h-t}$ tienen extensiones independientes. Un valor de ramificación cuyas preimágenes fueran todas fijas podría invalidar la vía. Verificar los casos del infinito, las cubiertas inseparables y los parámetros de característica dos. Si el mecanismo funciona, comprobar también curvas de grado acotado en el plano del grupo.

## H39 · Cinco fallos

¿Se cumple $N_5-N_1\ge120$ para cinco fallos de paso tres? El teorema y la unicidad que [Shearer](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1r31/pdf/#page=4) comunica para dos reglas de diez marcas parecen suficientes. Verificar los extremos de su tabla y los índices pequeños. Medir aparte si se puede independizar la prueba o mejorar el 120 exigiendo las cotas simultáneas de todos los recortes $C_j$. Una pareja de diez marcas por lado con todas las diferencias disjuntas, extremos 1 y 2 y los recortes compatibles solo refutaría la mejora por esta vía. Mantener el presupuesto de ensayos locales pequeños.

## H40 · Mínimo simultáneo en las dos puntas de diez marcas

Si se imponen los nueve topes de recorte usados en [H39](proofs/cinco.md) con $D$ en vez de 122, ¿qué primer $D$ admite una pareja de listas? Recorrer una sola vez todos los diámetros hasta 125 con los topes de 125 y evaluar la cota mínima de cada pareja por separado. Los topes son crecientes en $D$. Si aparecen parejas, contrastar las diferencias y comprobar qué separaciones anteriores admiten. Si no aparece ninguna, se deduce una separación de 124 entre el primer fallo y el quinto. Un testigo no resolvería la optimalidad global. Tras el contraste de 122 se estiman de 8 a 15 minutos de CPU. Se reserva un solo núcleo local para esta prueba, con un tope de 25 minutos por ejecución.

## H41 · Cuánto obliga a retroceder un grupo de cinco fallos

Si $N_5-N_1=122$, ¿qué ocurre con el mayor fallo que siga siendo anterior a $N_1$? Tomar la única pareja de [H40](proofs/cinco.md#ampliación-y-clasificación-de-la-igualdad) y prolongar las dos puntas en una y dos marcas, tras demostrar que siguen disjuntas en pares. El tanteo por listas crecientes apunta a $C_{10}\ge227$ y $C_{11}\ge258$. Una pareja admisible de diámetro máximo menor refutaría la vía si cumple también los topes de recorte. Comprobar por listas de distancias, dar la cuenta pequeña a mano y convertir las dos cotas en restricciones sobre los umbrales precedentes.

## H42 · Seis fallos por sumas de distancias

Para seis fallos y $D=N_6-N_1+2$ las dos listas finales de doce marcas, cuando se pueden tomar, tienen todos sus recortes acotados en función de $D$. La [tabla de Shearer](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1r31/pdf/#page=5) da $D\ge161$ para dos listas de doce marcas. ¿Se puede superar esa cifra mediante sumas de diferencias y controles de las cuatro puntas? Reproducir su relajación, imponer los topes simultáneos, comprobar por separado las integridades de los valores en las cuatro puntas y reconstruir con enteros los pesos que resulten útiles. Si los recortes no obligan a aumentar la cota, intentar mejorar la del problema sin esas hipótesis. Una solución de la relajación solo limitaría el método. Estudiar por separado los índices para los que las listas se superpondrían en dos marcas o más.

## H43 · Extender las cuatro puntas

¿Puede alguna de las cuaternas de [H42](proofs/triangulos.md) extenderse a dos reglas de doce marcas de diámetro máximo 162, o de dieciséis marcas de diámetro máximo 311? Después de fijar las tres primeras marcas por cada punta, cargar a cada distancia conocida que quede en el lado incorrecto del tamaño de una fila la parte correspondiente de su exceso. Con las marcas restantes, elegir primero el índice con menos posibilidades. Si se agota el margen antes de completar ambos centros queda una mejora para el problema de las dos reglas. Incorporar por separado las cotas sobre todos los recortes para seis fallos y volver a probar con un margen mayor. Una pareja válida solo refutaría esta exclusión, salvo prueba de optimalidad de la regla completa.

## H44 · El programa lineal límite de Shearer

Ma y Yi preguntan por una comparación analítica de su cota de distancias cortas con el programa lineal de Shearer para cualquier número de marcas por regla. ¿Se puede dar una familia de certificados duales exactos que la mejore siempre y determine también el término de orden $n^{3/2}$ para el programa límite? La suma de las diferencias de rango $s$ se puede escribir como la de rango $n-s$, lo que aprovecha a la vez las cotas superiores e inferiores. Para el segundo objetivo probar si la ventana de energía se deduce de la convexidad de su autocorrelación y tratar de construir una regla fraccionaria admisible. Una violación de las cotas superiores en los dos extremos descartaría la construcción.

## H45 · Cuánto cuesta el resto en el programa de Shearer

En [H44](proofs/shearer.md) la cota inferior pierde el control cuantitativo al pasar al límite en las dos puntas. Probar $O(n^{3/4})$ en ambas direcciones. Para evitar la compacidad, ensayar contra la exponencial de la igualdad y suavizar las masas a escala $W^{-1/2}$. En la construcción usar esa misma escala para $\delta$ y para $u-1/2$, con constantes distintas. Un coste no acotado al resolver el redondeo o un error cuadrático de orden $n$ en la nueva medida refutaría esta vía.

## H46 · Varias frecuencias de Fourier

[Ma y Yi, §6](https://arxiv.org/pdf/2608.13739#page=8) preguntan por seis y siete marcas. Las distancias ausentes son distintas, de modo que no pueden acumular toda su masa en el mínimo del coseno. Maximizar su contribución con densidad a lo sumo uno. Si se alcanza el límite con un único intervalo de distancias ausentes, comprobar la positividad de las transformadas para todas las frecuencias. Una frecuencia negativa para el intervalo extremal justificaría combinar dos o más restricciones. Distinguir las restricciones de la medida agregada de las que emplean información de cada regla.

## H47 · Conservar las diferencias de cada regla

Para $n$ fijo y $U\to\infty$ preguntó Kløve en 1988 si $M(I,n-1)/I$ tiene límite cuando $I\to\infty$. Comprobar si redondear todas las marcas con el mismo desplazamiento a una malla de $K+1$ puntos y dispersarlas después con desplazamientos independientes permite aproximarlo por ambos lados con cociente $1+1/K$. El redondeo debe permitir empates y cargar la mitad en la distancia cero y en la distancia máxima. Los desplazamientos independientes deben conservar las cotas de capacidad incluso al plegar las distancias negativas y hacer despreciable la carga conjunta de dos distancias fijas. Si falla esta última condición no se puede invocar el teorema de Kahn. Buscar luego certificados exactos para las dos primeras longitudes con pérdida de densidad y relacionarlos con H46.

## H48 · Una ley de reglas para la conjetura de Akwei

La conjetura 7.7 de Akwei, demostrada por él mismo en la versión del 16 de noviembre (teorema 7.7 y apéndice E), da el segundo término con resto acotado para su relajación semidefinida de Sidon. ¿Se alcanza ya con los momentos de una ley genuina de conjuntos que cumpla cada presupuesto de pares en esperanza? Una construcción de listas reales con número fijo de marcas y densidad de distancias a lo sumo uno serviría también para calcular el segundo término de $1/\alpha_n$ en [H47](proofs/limite.md). Ensayar la convolución de **todo** el perfil de Akwei con una uniforme, estratificar su parte de densidad baja en grupos de masa uno y desplazar aleatoriamente la partición en la variable de masa. Si en distancias próximas al ancho de la uniforme el déficit de pares cae antes que el exceso de los átomos, falla la construcción. Comprobar también las distancias próximas al diámetro, las colisiones al discretizar y las restricciones adicionales sobre sumas.

## H49 · Compensación exacta entre leyes sucesivas

Para $C_n=\lim_{I\to\infty}M(I,n-1)/I$, [H48](proofs/ley.md) da el segundo término con resto $O(n)$. ¿Puede alcanzarse un coeficiente lineal de $17/9$ como cota superior, frente a la inferior $16/9$? El exceso de densidad de pares a distancias cortas es una autocorrelación. La elección independiente de una marca por densidad de probabilidad quita exactamente la autocorrelación de esa densidad. Usar cada densidad de la primera generación como núcleo de convolución en la siguiente, y promediar para que se cancelen los excesos. Tratar por separado las celdas que cortan los extremos del soporte de cada átomo. Si esos núcleos no mantienen el soporte, la densidad o el diámetro medio bajo control, no bastará el telescopado.

## H50 · Usar las cotas de cardinalidad para matrices

En el programa de pares de Akwei, la positividad de $\Gamma-pp^\top$ permite comparar la norma de las sumas ponderadas por $p$ con las sumas de productos escalares ponderadas por $\Gamma$. Comprobar si basta para reproducir los restos que tienden a cero y el sumando $1/5$ en la dirección superior, incluso sin las restricciones de sumas. Los puntos delicados son la contribución diagonal del recuento en los bordes, el centrado de los cuadrados y el uso de una masa real en lugar de una cardinalidad entera.

## H51 · Reponer marcas que se pierden por coincidencias

El redondeo de H48 puede costar media marca. Para cada posición, reponer por separado la masa perdida mediante un indicador de Bernoulli independiente. ¿Podemos compensar el debilitamiento de las correlaciones negativas de H49 reduciendo ligeramente la anchura del perfil? Objetivo $\sqrt N+cN^{1/4}-1/18-O(N^{-1/4})$ hasta con las restricciones de sumas. Para estas últimas, mezclar diámetros muy próximos y comprobar el máximo en la suma de las dos puntas. Una pérdida de orden uno en el centro que no se pueda absorber con el pequeño cambio de diámetro invalidaría esta vía.

## H52 · Cambiar el peso de los núcleos

En la revisión de H49 surgió una forma de conservar la cancelación al promediar con mayor precisión. Dar a los estados de cada generación peso inversamente proporcional a $M$, normalizado en la generación completa. La suma de longitudes es explícita. Comprobar si permite restar $(\sqrt2/3)\sqrt n$ del diámetro normalizado $C_n$ con resto acotado, incluyendo el efecto de los reinicios.
