# Cinco octavos de coincidencias con una construcción clásica

**Teorema.** Sean $D\subset[0,v)$ los $n$ representantes ordinarios de una copia afín invertible de un conjunto de Singer, Bose–Chowla o Ruzsa, y $A\subset[0,v)$ una regla de Sidon entera de tamaño asintótico $n$ con algún punto exterior a $D$. Entonces
$$
 |A\cap D|\le(5/8+o(1))n \qquad(n\to\infty).
$$
Como en la [cota de dos tercios](interseccion.md), se entiende a lo largo de toda sucesión. También se permiten intervalos de diámetro $v+o(v)$ y coincidencias modulares si hay un punto de $A$ de residuo exterior a $D$. Basta la [reducción a una ventana](interseccion.md#4-traslaciones-libres).

**Aplicación a Erdős 155.** Escribimos $G(n)=J_n-1$ para el mínimo diámetro con $n$ marcas. Si hay una sucesión de fallos de paso tres de índices finales $n+1$ y existe un modelo clásico de $n$ marcas, la regla óptima del tamaño anterior obtenida recortando el extremo de hueco 2 coincide con cada modelo de ese tamaño a lo sumo en esa proporción asintótica. Valen cualesquiera traslaciones y multiplicadores invertibles. En efecto la regla grande tiene diámetro $G(n)+2<v$ para $n$ grande, cortando el modelo circular en su mayor hueco. Por cardinalidad tiene un punto exterior y al recortar no aumentan las coincidencias. Se mantiene la hipótesis de que las reglas que se comparan tienen tamaños asintóticamente iguales. No se afirma que exista un modelo de cada tamaño. El caso finito de [28 marcas módulo 757](mitad.md) se comprueba por otro método.

## 1. Qué hay que descontar de la cuenta anterior

Ponemos $X=A\setminus D$ para las altas, $Y=D\setminus A$ para las bajas, $y=\mathbf1_Y$ y $n=q+O(1)$ como en [las parametrizaciones](cadenas-campos.md). Pasamos a una subsucesión en la que $|Y|/n\to\alpha$ y la medida $n^{-1}\sum_{a\in Y}\delta_{a/v}$ converge débilmente a $\mu$. Por la [primera sección de la prueba de intersección](interseccion.md#1-las-altas-y-las-bajas-se-reparten-por-todo-el-intervalo), las altas tienen la misma medida límite, de soporte pleno y dominada por Lebesgue. Por H12 sabemos $\alpha\ge1/3$. Basta tratar $\alpha<3/8$. Definimos
$$
 \beta=1-2\alpha>0,\qquad
 F_I(a)=(y(a)-\beta)\mathbf1_{a/v\in I}\quad(a\in D)
$$
para cada intervalo fijo $I\subset[0,1]$. Escribimos $\langle u\rangle=n^{-1}\sum_{a\in D}u(a)$, también para funciones de una marca llamada $c$.

Tomamos cualquier grupo $X_0$ de altas de tamaño comparable con $q$. Para cada $x$ consideramos las ternas modulares **ordenadas**
$$
 a+b\equiv x+c\pmod v,\qquad b=\tau_x(a),\quad c=\phi_x(a),\qquad a,b,c\in D.
$$
Usamos la [descripción de las fibras](haces-campos.md#1-el-plano-de-las-parejas-sin-ordenar). Los términos omitidos para un $x$ no excepcional son $O(1)$. Hay $O(1)$ altas excepcionales con a lo sumo $n$ ternas cada una. Se pueden ignorar en las medias de funciones acotadas.

Cuando la igualdad es entera, al menos una marca de la terna es baja, por la propiedad de Sidon de $A$ y $x\notin D$. Usaremos la desigualdad más precisa
$$
 1+y(a)y(b)\le y(a)+y(b)+y(c). \tag{1}
$$
La mejora sobre H12 vendrá de probar, para $I,J$ fijos,
$$
 \mathbb E_{x\in X_0}\left\langle F_I(a)F_J(\tau_x(a))\right\rangle\ge-o(1). \tag{2}
$$
Los conjuntos de bajas pueden depender de todas las altas. En particular no se supone independencia entre dos sumandos que pertenezcan a $Y$.

## 2. Qué distribución se necesita para los resultados

Sea $\Gamma$ cualquiera de las [coordenadas regulares de un haz](haces-campos.md#2-haces-con-muchas-altas), escribiendo $u$ para la coordenada. Identificamos las funciones sobre $\Gamma$ con funciones sobre las marcas salvo $O(1)$ puntos. Se pueden poner ceros en los puntos omitidos al restringir de un conjunto a otro. La normalización $\langle\cdot\rangle$ y la media sobre $\Gamma$ difieren en $O(1/q)$ para funciones acotadas. En $\Gamma$ usamos la transformada de Fourier con media normalizada, de manera que
$$
 g(z)=\sum_{\chi}\widehat g(\chi)\chi(z),\qquad
 \sum_\chi|\widehat g(\chi)|^2=\mathbb E_{\Gamma}|g|^2.
$$

**Lema de positividad.** Para cualquier sucesión de funciones reales $|g|\le1$ sobre tales grupos con
$$
 \sum_\chi|\widehat g(\chi)|\le q^{1/20},\qquad
 \mathbb E_\Gamma g_-=o(1),\qquad g_-=\max(-g,0),
$$
y para cada intervalo fijo $I$,
$$
 \left\langle F_I(a)\,g(u(a))\right\rangle\ge-o(1). \tag{3}
$$

Primero damos los dos promedios que intervienen. Denotaremos simplemente por $g(c)$ el valor en $u(c)$. Para cada intervalo fijo $J$ y cada grupo $X_0$ como antes,
$$
\begin{aligned}
 \mathbb E_{x\in X_0}\left\langle y(a)\,\mathbf1_{c/v\in J}\,g(c)\right\rangle
   &=\alpha\langle\mathbf1_{c/v\in J}\,g(c)\rangle+o(1),\\
 \mathbb E_{x\in X_0}\left\langle h(\phi_x(a))\right\rangle
   &=\langle h(c)\rangle+o(1)\qquad(|h|\le1).
\end{aligned} \tag{4}
$$
Dentro del primer promedio de la izquierda, $c=\phi_x(a)$. La segunda línea resulta directamente del [promedio de los indicadores de representación](interseccion.md#2-dos-promedios-en-un-grupo-de-altas), pues cada resultado tiene $2R_x(c)$ preimágenes salvo a lo sumo dos correcciones. Para pesos acotados se usa el mismo Cauchy de aquella prueba.

En la primera línea se puede sustituir el indicador de $J$ por un polinomio trigonométrico fijo en $c/v$ con error medio tan pequeño como se desee. En efecto $D$ se equidistribuye, $|g|\le1$ y cada resultado aparece a lo sumo dos veces. Basta aproximar fuera de vecindades arbitrariamente pequeñas de los extremos del intervalo, incluidos 0 y 1 si procede.

Expandimos $g$ en caracteres. Para los no triviales aplicamos las [estimaciones (2) y (3) sobre las fibras](haces-campos.md#3-un-carácter-en-el-parámetro-del-resultado), con pérdida total $O_j(q^{1/20-1/4})$ en cada frecuencia fija $j$. Para el carácter trivial de $\Gamma$ y frecuencia cero se usa $|Y|/n\to\alpha$. Si $j\ne0$, en la izquierda escribimos
$$
 e_j(c)=e_j(a)e_j(\tau_x(a))e_{-j}(x),\qquad e_j(z)=\exp(2\pi i jz/v).
$$
El promedio sobre $x$ de $e_{-j}(x)e_j(\tau_x(a))$ tiende a cero en media cuadrática sobre $a$. Al desarrollar el cuadrado, la [distribución en el cubo](interseccion-campos.md#1-los-dos-compañeros-de-un-mismo-sumando) da $o(1)$ para todas salvo $o(|X_0|^2)$ parejas, incluso con las fases constantes que dependen de las altas. Basta Cauchy contra $y(a)e_j(a)$. En la derecha se usa la equidistribución de $D$. Las excepciones en la identificación de $\Gamma$ con $D$ cuestan a lo sumo $O(q^{1/20}/n)$ tras la expansión. Esto prueba (4).

**Demostración de (3).** Partimos $I$ en $m$ intervalos $J$ de longitud $\ell=|I|/m$. Basta el caso $|I|>0$. Para cada $J$ con centro $s$ tomamos todas las altas que satisfacen $|x/v-(1-s)|<\ell/2$. Con $m$ fijo forman un grupo $X_0$ de tamaño comparable con $q$ por el soporte pleno. Para $c/v\in J$ tenemos $|(x+c)/v-1|\le\ell$. Si la igualdad modular no es entera, los dos sumandos están ambos en $[0,\ell]$ o ambos en $[1-\ell,1]$ a escala $v$. Por la distribución de parejas hay a lo sumo $(2\ell^2+o(1))n$ ternas así en promedio.

En las demás usamos $y(a)+y(b)+y(c)\ge1$ y multiplicamos por $g(c)$. La parte negativa de $g$ solo cuesta $4\mathbb E_\Gamma g_-+o(1)$ al promediar, por la multiplicidad a lo sumo dos y porque el exceso en la desigualdad es a lo sumo dos. Como los sumandos son intercambiables, (4) da
$$
 \left\langle \mathbf1_{c/v\in J}\, g(c)\,(y(c)+2\alpha-1)\right\rangle
 \ge -2\ell^2-o(1).
$$
Sumamos sobre los $m$ intervalos, tomamos el límite inferior en $q$ y después hacemos crecer $m$. El coste es a lo sumo $2|I|^2/m$ antes de este último límite. Se obtiene (3), también para $g=1$, luego $\mu(I)\ge\beta|I|$.

## 3. Las dos bajas como sumandos

Probaremos (2) por contradicción. Si falla en una subsucesión, hay $\epsilon>0$ y al menos $\epsilon q$ altas distintas para las cuales
$$
 \langle F_I(a)F_J(\tau_x(a))\rangle<-2\epsilon.
$$
En efecto, la media es negativa separada de cero y los términos están acotados por uno. Se pueden descartar los $O(1)$ valores excepcionales ajustando $\epsilon$. Las medias de $F_I,F_J$ son no negativas salvo $o(1)$ por (3) con $g=1$. Siempre existe una coordenada regular, por ejemplo a partir de dos factores racionales distintos tomados de $D$. Por tanto la correlación sigue siendo menor que $-\epsilon$ tras centrar y pasar a $\Omega$, completando las funciones por cero en los puntos que falten.

El [lema de las involuciones](haces.md) da al menos $q^{1-1/100}$ de esas altas en un solo haz, ya que las involuciones son distintas. Llamemos $X_1$ a este conjunto. Por la [descripción de los haces grandes](haces-campos.md#2-haces-con-muchas-altas), hay una coordenada regular $u$ en un grupo abeliano $\Gamma$ en la que $\tau_x$ actúa por $z\mapsto k_x-z$ y los $k_x$ son distintos.

Pasemos las funciones iniciales sin centrar a esta coordenada, completándolas por cero si hace falta. Para toda función real $g$ sobre $\Gamma$ sea
$$
 (Tg)(z)=\mathbb E_{x\in X_1} g(k_x-z).
$$
Este operador preserva la no negatividad, es autoadjunto para la media uniforme y no aumenta la norma del supremo. Además, por Cauchy y Parseval, si $|g|\le1$,
$$
 \sum_\chi |\widehat{Tg}(\chi)|
 \le\Big(\sum_\chi|\widehat g(\chi)|^2\Big)^{1/2}
 \Big(\sum_\chi\big|\mathbb E_{x\in X_1}\chi(k_x)\big|^2\Big)^{1/2}
 \le\sqrt{|\Gamma|/|X_1|}\le q^{1/20}
$$
para $q$ grande. En el segundo factor se ha usado la ortogonalidad de caracteres en los puntos distintos $k_x$.

Sea $B=TF_J$ y $g_0=\mathbf1_{B<0}$. Como $Tg_0\ge0$, aplicando (3) en $J$ obtenemos
$$
 -\mathbb E_\Gamma B_-=\mathbb E_\Gamma g_0 B
 =\mathbb E_\Gamma F_J\,Tg_0\ge-o(1).
$$
Por tanto el propio $B$ satisface todas las hipótesis de (3). Aplicándolo en $I$ obtenemos
$$
 \mathbb E_\Gamma F_I\,T F_J\ge-o(1).
$$
Al volver a $D$ la diferencia es $O(1/q)$, pues cada involución solo lleva $O(1)$ puntos al conjunto omitido. Esto contradice la selección de $X_1$ y prueba (2). El lema de positividad se ha usado siempre con grupos de altas de tamaño comparable con $q$ en su demostración. El grupo posiblemente menor $X_1$ solo se usa para formar $T$.

## 4. La franja central

Por la [distribución en el cubo](interseccion.md#2-dos-promedios-en-un-grupo-de-altas), para cada rectángulo fijo $I\times J$ y cada $X_0$ de tamaño comparable con $q$,
$$
 \mathbb E_{x\in X_0}\left\langle
 y(a)\mathbf1_{a/v\in I}\mathbf1_{\tau_x(a)/v\in J}
 \right\rangle = \mu(I)|J|+o(1).
$$
Basta restar $|J|$ al último indicador y usar el mismo segundo momento que en aquella prueba. Intercambiando los sumandos se obtiene $|I|\mu(J)+o(1)$ para el peso $y(\tau_x(a))$. Sin peso el límite es $|I||J|$. Al desarrollar (2), para la cuenta con el producto de los dos pesos se obtiene la minoración
$$
 \beta\big(\mu(I)|J|+|I|\mu(J)\big)-\beta^2|I||J|-o(1).
$$
La parte principal define una medida no negativa de densidad acotada, pues $\beta\,du\le d\mu\le du$. Por aproximación interior con rectángulos disjuntos se obtiene la misma minoración por esa medida para la franja abierta
$$
 \big\{(u,w)\in[0,1]^2:|u+w-1|<h/2\big\},
 \qquad 0<h<1.
$$
La franja tiene área $h-h^2/4$. La longitud $w_h(u)$ de su sección satisface $0\le w_h\le h$ y $\int_0^1(h-w_h(u))\,du=h^2/4$. Así $\int w_h\,d\mu\ge h\alpha-h^2/4$. La cuenta normalizada de parejas de bajas en la franja es por tanto al menos
$$
 h(2\beta\alpha-\beta^2)-(2\beta-\beta^2)h^2/4-o(1). \tag{5}
$$
La pérdida cuadrática es $O(h^2)$ con constante absoluta. Se toma primero el límite en $q$ para $h$ fijo.

Repetimos ahora la [cuenta con sumas cercanas al periodo](interseccion.md#3-colisiones-con-suma-próxima-al-periodo). Para un entero $b\ge3$ tomamos $t_i=(i+1/2)/b$, $0\le i<b$, los intervalos abiertos $I_i$ de anchura $1/b$ centrados en $1-t_i$, y
$$
 X_i=\{x\in X:|x/v-t_i|<1/b^2\},\qquad h=1/b-2/b^2.
$$
Cada $X_i$ tiene tamaño comparable con $q$ para $b$ fijo. Las ternas de la franja para $x\in X_i$ son enteras y tienen $c/v\in I_i$. Aplicamos (1), tomando medias sobre cada $X_i$ y dividiendo por $n$ la cuenta de ternas. El uno de la izquierda da $h-h^2/4+o(1)$ y el segundo término está acotado por debajo por (5). A la derecha las bajas como sumandos aportan a lo sumo $2h\alpha+o(1)$ y las bajas como resultados a lo sumo $\mu(I_i)+o(1)$ por (4). Sumando los $b$ grupos y tomando el límite se obtiene
$$
 b\big(h-h^2/4+h(2\beta\alpha-\beta^2)-O(h^2)\big)\le(2bh+1)\alpha.
$$
Al hacer crecer $b$ resulta $1+2\beta\alpha-\beta^2\le3\alpha$. Sustituyendo $\beta=1-2\alpha$, esto da $3\alpha\le8\alpha^2$, contradictorio con $1/3\le\alpha<3/8$. Esto demuestra el teorema.

La cota se refiere a las tres familias indicadas. No se dispone de una clasificación de los óptimos enteros que obligue a que alguno de esos modelos se parezca tanto al recorte de un hipotético fallo.
