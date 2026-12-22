# El programa lineal de Shearer

## El problema que se relaja

Sean $I\ge1$ y $n\ge2$ enteros. Una familia de $I$ reglas de Golomb enteras de $n$ marcas, con todas sus diferencias positivas **internas** distintas en conjunto, es un sistema de triángulos de diferencias de parámetros $(I,n-1)$. Escribimos $M(I,n-1)$ para el menor posible de los diámetros máximos. La [tabla para dos reglas](triangulos.md) usa $I=2$.

En el programa de [Shearer, ecuaciones (2) y (4)](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1r31/pdf/#page=2) se minimiza $D$ admitiendo marcas reales. Para toda selección de $k$ pares internos, si $d$ recorre sus diferencias positivas, se exige
$$
          \sum d\ge k(k+1)/2,\qquad
          \sum(D-d)\ge k(k-1)/2.                              \tag{1}
$$
Por $k=1$ cada hueco es al menos 1 y los diámetros son a lo sumo $D$. Las sumas se toman por pares, aunque coincidan sus diferencias. Definimos $L_I(n)$ como el óptimo de (1) **dividido por $I$**. Se tiene $M(I,n-1)\ge I L_I(n)$. El programa olvida que las diferencias mismas deben ser distintas.

**Teorema.** Uniformemente en $I$, incluyendo el límite para infinitas reglas,
$$
          L_I(n)=n^2-\frac{4\sqrt2}3 n^{3/2}
                         +\frac{59}{36}n+O(n^{3/4}).                 \tag{2}
$$
La [cota inferior](programa-inferior.md) y la [construcción](programa-superior.md) usan el perfil de renovación de Akwei y la medida finita de Chen en la formulación de Cintioli. El [resto cuantitativo](resto.md) usa un ensayo exponencial en las dos puntas y una perturbación simultánea del perfil. Las desigualdades discretas a media unidad y las modificaciones en los extremos distinguen el tercer término.

En particular ninguna combinación de filas de (1) podrá llegar asintóticamente al coeficiente $16/9$ de [la cota para las reglas enteras](traslaciones.md), ni siquiera para una sola regla. La separación de los términos lineales es $5/36$. La construcción para (2) no garantiza reglas de Sidon.

La cota inferior solo necesita las filas de sumas inferiores y el tope de diámetro. Al suprimir las filas de complementos y conservar ese tope se obtiene por tanto la misma expansión. Para $I=1$ este es el programa (She99-A) de [Meyer y Jaumard, §2.3, (13)](https://citeseerx.ist.psu.edu/document?doi=5882a0edfae0306f2c817b6f4bd9a173d38b6ab0&repid=rep1&type=pdf#page=9). Su teorema 1 identifica su valor con el de otras tres relajaciones, que heredan (2). Aquí no se afirma igualdad exacta del óptimo con y sin los complementos.

## Una familia de certificados exactos

Para $1\le r<n$ pongamos
$$
             Q=r(r+1)/2,\qquad m=nr-Q.
$$
En una regla la suma de todas las diferencias de rango $s$ es la suma de las últimas $s$ marcas menos la de las primeras $s$. Coincide así con la de rango $n-s$ por cancelación. Usar en (1) los $Im$ pares de rango $1,\ldots,r$ en la primera desigualdad y los $IQ$ pares de rango $n-r,\ldots,n-1$ en la segunda. Aunque las listas de rangos se solapen, se trata de dos desigualdades válidas por separado. Sus sumas se cancelan y queda
$$
       L_I(n)\ge \frac{m^2+Q^2}{2Q}+\frac{m-Q}{2IQ}.           \tag{3}
$$
Es una consecuencia directa de las filas de Shearer. Al pasar al límite en $I$, para cada $r$ supera en $Q/2$ el coeficiente $m^2/(2Q)$ de las diferencias cortas de [Ma y Yi, sección 4](https://arxiv.org/pdf/2608.13739#page=5). Basta elegir su mejor $r$ para obtener una comparación estricta de coeficientes para todo $n$. La comparación es con su argumento de distancias cortas. Hay que distinguir la mejora del coeficiente de la que sobrevive al imponer la cota trivial de cobertura. Para $n\ge7$, el lado derecho límite de (3) con $r=3$ menos $\binom n2$ vale $(n-4)(n-6)/4>0$. Para $n=6$ se usa en cambio $L_\infty(6)\ge91/6$ de [Shearer, observación 2](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1r31/pdf/#page=3). Por tanto el programa mejora estrictamente la proporción de las distancias cortas desde seis marcas. La cota de Fourier de Ma y Yi para seis marcas supera la de la observación 2. Para tres a cinco marcas el programa límite y la cota de distancias cortas, tras imponer el recuento trivial, no obligan a perder una fracción positiva.

Si $P_n(U)$ es el máximo número de diferencias cubiertas por estas familias con $D\le U$, y $\lambda_n(U)=1-P_n(U)/U$, el coeficiente que da la relajación para la fracción no cubierta es
$$
 \liminf_{U\to\infty}\lambda_n(U)\ \ge\ 1-\frac{\binom n2}{L_\infty(n)}
 =\frac12-\frac{2\sqrt2}{3\sqrt n}-\frac{11}{24n}+O(n^{-5/4}).
$$
Si el número de reglas queda acotado y $U$ crece, la fracción no cubierta tiende a uno. Para el otro caso basta tomar subsucesiones con $I\to\infty$. El desarrollo es para $n\to\infty$ después de tomar el límite inferior en $U$. Para las familias enteras se puede usar directamente $16/9$ en vez de $59/36$ en el denominador desarrollado, lo que da $-7/(18n)$ como última corrección.

## Reducción a una lista

Se puede promediar sobre las permutaciones de las reglas, pues todas las restricciones son lineales y el conjunto factible es invariante. Dividimos las marcas y el límite de diámetro por $In$. Queda una lista de $n$ marcas $X\subset[0,S]$, con $S=D/(In)$. Si $\delta$ denota las diferencias de la lista, la condición sobre cualesquiera $k$ de ellas se convierte en
$$
  \sum\delta\ge\frac{k(k+\epsilon)}{2n},\qquad
  \sum(S-\delta)\ge\frac{k(k-\epsilon)}{2n},\qquad \epsilon=1/I. \tag{4}
$$
En efecto, para cada fila se eligen todas las copias de cada par. Recíprocamente, en listas iguales el mínimo de una suma de $l$ términos es la suma de los $l$ menores. Entre dos múltiplos sucesivos de $I$ dicha suma interpola linealmente los valores en los extremos. Por convexidad de los lados derechos de (1) se obtienen todas las desigualdades. Se vuelve a la escala original multiplicando por $In$.

Denotamos por $L_\infty(n)$ el mínimo de $nS$ para $\epsilon=0$. Los mínimos existen por compacidad una vez fijado cualquier límite factible para $S$. Coincide con $\lim_{I\to\infty} L_I(n)$ para $n$ fijo. En efecto, desde $\epsilon=0$ se puede aumentar cada hueco en $\epsilon/(2n)$ y $S$ en $(n-1)\epsilon/(2n)$. En sentido inverso basta aumentar $S$ en $\epsilon/(2n)$.

Sea $K_h(u)=(h-|u|)_+$. Para una medida positiva finita $\sigma$ ponemos
$$
 C_h^\sigma(x)=\sigma((x,x+h]),\qquad
 E_h(\sigma)=\int(C_h^\sigma)^2=\iint K_h(x-y)\,d\sigma(x)d\sigma(y).
$$
Una lista se identifica con su medida de conteo. La primera desigualdad de (4) implica
$$
 E_h(X)=nh+2\sum_{x<y}(h-y+x)_+\le nh+nh^2                       \tag{5}
$$
para $h\ge0$, eligiendo las diferencias menores que $h$ y maximizando $2kh-k^2/n$. Para verificar la primera desigualdad incluso con $\epsilon=1$ basta probar
$$
              E_h(X)\le nh+n(h-1/(2n))_+^2\qquad(h\ge0).          \tag{6}
$$
En efecto, para cualquier grupo de $k\ge1$ pares se acota $2kh-2\sum\delta$ por $E_h(X)-nh$ y se toma $h=(k+1/2)/n$. Para la segunda, si todas las diferencias son a lo sumo $S$, basta
$$
           2\sum_{x<y}(h-S+y-x)_+\le nh^2\qquad(h\ge0)            \tag{7}
$$
tomando $h=k/n$. La cota inferior de (2) solo requiere (5). La construcción satisface (6) y (7) simultáneamente.

## La medida de referencia

Se usa [Cintioli, versión 3, lemas 3.1, 4.1 y 5.1](https://arxiv.org/pdf/2612.00687v3#page=8). Sea $U$ la uniforme de masa uno sobre $[0,1]$ y
$$
 Z=\frac12\sum_{j\ge0} U^{*j}
     =\mathbf1_{[0,\infty)}\,dx+\eta,\qquad
 \eta=\tfrac12\delta_0+b(x)\mathbf1_{x>0}\,dx .
$$
La potencia cero es la masa de Dirac. Se cumple $|b(x)|=O(e^{-c x})$ para algún $c>0$. La masa de $\eta$ es $1/3$. La densidad $f=1+b$ de la parte continua de $Z$ vale $e^x/2$ en $(0,1)$, y para $x>1$ es el promedio de $f$ sobre $[x-1,x]$. Por tanto $1/2\le f\le e/2$ y tiene variación total acotada en la semirrecta. En efecto después de 1 se tiene $f'(x)=f(x)-f(x-1)$ casi por doquier, con cola exponencial, y solo hay un posible salto en 1.

Con $K(x)=(4/3-2|x|+2|x|^3/3)\mathbf1_{|x|\le1}$ se tiene $K*Z=1$ sobre $[0,\infty)$. Para $T$ grande escribimos $Z_T$ para Lebesgue en $[0,T]$ más $\eta$ restringida a ese intervalo y su reflejo respecto de $T/2$. Es una medida positiva porque al menos uno de los dos argumentos de $b$ es $\ge T/2$. Su masa es $T+2/3+O(e^{-cT})$. Para todo $0\le x\le T$ se cumple
$$
                (K*Z_T)(x)=1+O(e^{-c'T}).                         \tag{8}
$$
Basta mirar la mitad más próxima y usar el soporte de $K$. En las fórmulas siguientes se puede disminuir la constante positiva del exponente.

**Autocorrelación.** Denotemos por una tilde la reflexión en 0, por $A(x)$ la masa $Z([0,x])$ para $x\ge0$ y cero para $x<0$. En $|v|\le T/3$,
$$
 Z_T*\widetilde Z_T=\tfrac12\delta_0+
          \big(T-A(|v|-1)+O(e^{-c'T})\big)\,dv.                    \tag{9}
$$
En efecto sean $D_0(v)=\eta([0,v])$ para $v>0$ y $\eta*\widetilde\eta=\tfrac14\delta_0+\ell_0(v)\,dv$. Para $0<v\le T/3$ las dos copias de Lebesgue dan $T-v$. Los términos lineales en $\eta$ dan $4/3-2D_0(v)$ y los cuadráticos $2\ell_0(v)$, salvo las colas exponenciales. Los productos de términos de extremos opuestos exigen que al menos uno de los factores esté en su cola. Para concluir se aplica [la identidad (5.3) de Cintioli](https://arxiv.org/pdf/2612.00687v3#page=12),
$$
 v+2D_0(v)-2\ell_0(v)=4/3+A(v-1)
$$
casi por doquier. La planitud en $0<v<1$ y la desigualdad posterior ya aparecen en [Akwei, §7.3, lema 7.4](https://github.com/johnakwei/Science/blob/15609b5ab23a9b5abb4e37684ce5071c7fadb6e5/The_limit_of_vector-valued_smoothing_for_Sidon_sets.pdf). La misma identidad completa está en [Chen, v3, lema 8.3](https://zenodo.org/records/23273526), con su $R=2A$. La prueba usada en su fórmula (8.13) define exactamente $Z_T$. La [adenda de Cintioli](https://arxiv.org/pdf/2612.00687v3#page=30) atribuye a Akwei el perfil, salvo reflexión y traslación.

**Escala.** Para $S\sim n$, $W=\sqrt{2S}$, $T=S/W$ y $\lambda\sim1$ sea
$$
 \sigma=\lambda W\,(\times W)_* Z_T,\qquad M=\lambda^2 S .
$$
La notación indica que una masa en $x$ pasa a $Wx$. Las dos masas puntuales son $\lambda W/2$ cada una. Si se fija la masa total $m_\sigma$, entonces
$$
 M=\frac{m_\sigma^2}{(\sqrt S+2\sqrt2/3)^2}+O(e^{-cW}).
$$
Partiendo de (9), para $0\le h\le S/3$ se obtiene
$$
 E_h(\sigma)=M(h^2+h)
     -2\lambda^2 W^3\int_0^{(h/W-1)_+}(h/W-1-x)A(x)\,dx
     +O(e^{-cW}).                                                \tag{10}
$$
En particular el término restado se anula para $h\le W$. Los errores exponenciales absorben factores polinómicos. El cambio de escala de (8) da $(W^{-1}K(\cdot/W))*\sigma=\lambda+O(e^{-cW})$ en $[0,S]$.
