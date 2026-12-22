# El límite de usar todas las frecuencias a la vez

**Pregunta.** [Ma y Yi, §§3 y 6](https://arxiv.org/pdf/2608.13739#page=8) preguntan por seis y siete marcas. Estudiamos exactamente qué se obtiene de la positividad de la suma de cuadrados, permitiendo cualquier número de frecuencias. Se conserva el dato de que las distancias son distintas. Se olvida qué pares vienen de la misma regla.

Sea $n\in\{6,7\}$ y $s=\binom n2$. En diámetro máximo $U$ escribamos $D\subseteq\{1,\ldots,U\}$ para las distancias cubiertas y $d=1-|D|/U$. Para una familia de reglas como en [el problema del límite](limite.md), $|D|$ es múltiplo de $s$ y para todo $\theta$ real
$$
          \frac{|D|}{n-1}+\sum_{j\in D}\cos(j\theta)\ge0.        \tag{1}
$$
Se obtiene sumando sobre las reglas la mitad de $|\sum_a e^{ia\theta}|^2$. El conjunto $\varnothing$ cumple estas restricciones.

**Teorema.** Entre todos los conjuntos de distancias que cumplen (1) y la divisibilidad, el mínimo de $d$ converge a $d_n$ dado por
$$
 \min_{4.49\le v\le4.50} F_n(v,d_n)=0,\qquad
 F_n(v,d)=\sin v+\frac{1-d}{n-1}v+2\sin(dv/2).
$$
La raíz se toma en $0\le d\le0.061$. En particular,
$$
 0.0215525621<d_6<0.0215525622,\qquad
 0.0609082735<d_7<0.0609082736.
$$
Para ambos tamaños se mejora la estimación de una frecuencia de Ma y Yi. Una única frecuencia afinada, con la restricción de capacidad de las distancias omitidas, basta para el límite. Tomar todas las demás no permite ganar más en este modelo. Las [restricciones de cada regla completa](limite.md#1-un-programa-que-conserva-la-forma-de-cada-regla) son más fuertes.

## 1. La raíz y la frecuencia

En el rectángulo indicado $\partial_d F_n=v(\cos(dv/2)-1/(n-1))>0$ con margen uniforme. También $\partial_v^2 F_n=-\sin v-(d^2/2)\sin(dv/2)>0$. Para comprobar las cotas decimales usar la tabla, con $d^-,d^+$ los extremos de cada intervalo indicado arriba.

| $n$ | $a$ | $10^{12}F_n(a,d^-)$ | $10^{12}F_n(a,d^+)$ |
|---|---|---|---|
| 6 | 4.49342671 | $(-34,-31)$ | $(325,328)$ |
| 7 | 4.49379829 | $(-9,-6)$ | $(361,364)$ |

En ambos casos $|\partial_v F_n(a,d^+)|<4\cdot10^{-9}$. Para todo $d^-\le d\le d^+$ se tiene $\partial_v F_n(4.49,d)<-0.003$ y $\partial_v F_n(4.50,d)>0.006$. Para reproducir las cuentas basta sustituir seno y coseno por sus polinomios de Taylor de grado 37 en cero. Cada error es a lo sumo $5^{38}/38!<10^{-18}$. En las derivadas de los extremos se puede usar la monotonía en $d$ de $d\cos(dv/2)-d/(n-1)$. Así el mínimo con $d^-$ es negativo y con $d^+$ es positivo por la recta tangente en $a$. La frecuencia minimizadora $v_n$ para $d_n$ es interior, con $F_n=\partial_v F_n=0$.

La mejora respecto de su constante $c_n^F$ también se ve sin comparar redondeos. La raíz $x_0$ de [su fórmula](comparacion.md) está en $(4.49,4.50)$ por los signos opuestos de $\sin x-x\cos x$ en los extremos. Se cumple
$$
      F_n(x_0,c_n^F)=2\sin(x_0 c_n^F/2)-x_0 c_n^F<0.
$$
Para $n=6,7$ se tiene $0<c_n^F<0.061$, por la misma fórmula o por las series indicadas arriba.

## 2. Cota de una frecuencia

Pasar a una subsucesión con $d\to d_*$ y medida de distancias cubiertas $U^{-1}\sum_{j\in D}\delta_{j/U}$ débilmente convergente a $f(t)\,dt$. Se tiene $0\le f\le1$ por comparación con todas las posiciones de la malla y $\int_0^1(1-f)=d_*$. Basta estudiar $d_*\le0.061$. Para cualquier $v\in[4.49,4.50]$, el intervalo de longitud $d_*$ centrado en $\pi/v$ está dentro de $[0,1]$ y contiene los menores valores de $\cos(vt)$. De ahí
$$
               \int_0^1(1-f(t))\cos(vt)\,dt
                    \ge -\frac2v\sin(vd_*/2).
$$
Aplicar (1) con $\theta=v/U$ y pasar al límite da $F_n(v,d_*)\ge0$. En particular $d_*\ge d_n$ tomando $v=v_n$.

## 3. Una sola zona ausente pasa todas las pruebas continuas

Poner $v=v_n$, $d=d_n$, $c=\pi/v$, $a_\pm=c\pm d/2$, $b=(1-d)/(n-1)$. Probar que $f=\mathbf1_{[0,1]\setminus[a_-,a_+]}$ satisface
$$
     b+\int_0^1 f(t)\cos(xt)\,dt\ge0\qquad (x\in\mathbb R).       \tag{2}
$$
Basta $x>0$. Al multiplicar por $x$, el lado izquierdo es
$$
        G(x)=bx+\sin x-\sin(a_+x)+\sin(a_-x).
$$
Como $\cos(cv)=-1$ y $\sin(cv)=0$, resulta $G(v)=G'(v)=0$ por la sección 1. En $3.45\le x\le5.9$,
$$
 G''(x)\ge-\sin x-d(2a_++a_+^2 x)>0,
$$
por la derivada de $a^2\sin(ax)$ respecto de $a$. En efecto $a_+<0.731$, $d<0.061$, y $-\sin x>0.30$ en el tramo. Así $G\ge0$ allí.

En el resto basta $G(x)/x\ge b-d+\sin x/x$ con $b-d\ge0.0955$. En $[\pi,3.45]$ usar $(x-\pi)/x\le(3.45-\pi)/3.45$. En $[5.9,2\pi]$ usar $(2\pi-5.9)/5.9$. En $[3\pi,10.5]$ vale $|\sin x|\le \sin(10.5-3\pi)<0.89$, de modo que $|\sin x|/x<0.89/(3\pi)<0.0955$. Para $x\ge10.5$ sirve $1/x$. En las demás zonas el seno es no negativo. Estas cotas usan solo $3.14159<\pi<3.14160$ y las series alternadas en argumentos menores que $1.1$.

## 4. Una estimación finita antes del redondeo

Sea $m_U$ el mínimo número de distancias omitidas en el modelo (1) con $U-m_U$ múltiplo de $s$. Pongamos
$$
 T=U+\tfrac12,\qquad A=\cos(d_nv_n/2)-\frac1{n-1},\qquad
 \beta=\frac{n}{2(n-1)A},\qquad R_U=T d_n+\beta .
$$
Sea $[z]_U$ el menor entero mayor o igual que $z$ y congruente con $U$ módulo $s$. Hay una constante $C_n>0$ tal que, para todo $U$ grande,
$$
                    [R_U+1/(20T)]_U\le m_U\le [R_U+C_n/T]_U .            \tag{3}
$$
La estimación decide el entero exacto salvo si $R_U$ está a distancia $O_n(1/U)$ por debajo de un entero de esa clase. En particular $m_U/U=d_n+O_n(1/U)$. Se puede lograr la cota superior con un solo bloque de distancias omitidas. Este uso de dos bloques cubiertos en la discretización fue propuesto en la revisión independiente.

**Cota inferior.** Escribamos $m$ para el número de huecos y $e=m/T$. Basta tratar $e\le0.061$ y $U$ grande. En la frecuencia $\theta=v_n/T$ el coseno es menor en los $m$ enteros más próximos a $\pi/\theta$, que son consecutivos y están dentro del intervalo. Por suma geométrica, su suma de cosenos es al menos $-\sin(m\theta/2)/\sin(\theta/2)$. Al multiplicar (1) por $2\sin(\theta/2)$ y sumar el bloque completo se obtiene
$$
 0\le \sin v_n+2\sin(ev_n/2)
          +\left(\frac{2(U-m)}{n-1}-1\right)\sin(v_n/(2T))
 \le F_n(v_n,e)-\frac{nv_n}{2(n-1)T}.
$$
El coeficiente del seno final es positivo en este rango. La concavidad en $e$ y la tangente en $d_n$ dan $F_n(v_n,e)\le v_n A(e-d_n)$. Además el coeficiente $2(U-m)/(n-1)-1$ supera $0.30T$ para $U$ grande y $y=v_n/(2T)>2/T$. Sustituir $\sin y$ por $y$ cuesta más de $0.30\cdot8/(7T^2)$ por $y-\sin y\ge y^3/7$ en $[0,1]$. Como $v_nA<4.5$, se obtiene $m>R_U+1/(20T)$.

**Cota superior.** Elegir $m=[R_U+C_n/T]_U$ y omitir $m$ enteros consecutivos con punto medio $z$ lo más cerca posible de $T\pi/v_n$. Para $U$ grande el bloque es interior y $|z-cT|\le1/2$, donde $c=\pi/v_n$. Por simetría basta comprobar $0<\theta\le\pi$. Para $x=T\theta\in[3.45,5.9]$ el lado izquierdo de (1) multiplicado por $2\sin(\theta/2)$ es exactamente
$$
 \sin x-2\cos(zx/T)\sin(ex/2)
         +\left(\frac{2(U-m)}{n-1}-1\right)\sin(x/(2T)).
$$
Sea $G_e(x)=\sin x-2\cos(cx)\sin(ex/2)+(1-e)x/(n-1)$, de modo que $G_{d_n}=G$. En la expresión exacta hay un error $O(T^{-2})$ al desarrollar el último seno hasta el término lineal. Como $\sin(cv_n)=0$, sustituir $z/T$ por $c$ cuesta $O(|x-v_n|/T+T^{-2})$. Por Taylor en $e$ y porque $\partial_e G_e(v_n)|_{e=d_n}=v_n A$, el resultado es
$$
 G(x)+v_nA(e-d_n)-\frac{nv_n}{2(n-1)T}
                      +O_n(|x-v_n|/T+T^{-2}).
$$
La constante del error puede fijarse independientemente de $C_n$ una vez que $T>C_n$, pues $0\le e-d_n\le(\beta+s+1)/T$. La convexidad estricta con margen de la sección 3 da $G(x)\ge c_0(x-v_n)^2$ para algún $c_0>0$. Al completar el cuadrado solo se pierde $O_n(T^{-2})$. Los términos constantes restantes suman al menos $v_n A C_n/T^2$, suficiente si $C_n$ se fija grande.

En el resto de $0\le x\le64$ el lado izquierdo de (1) dividido por $T$ converge uniformemente a $G(x)/x$, con el valor continuo en cero. Esto se sigue de las sumas de Riemann en los dos bloques y sus extremos convergentes. La sección 3 da un margen positivo uniforme en $[0,3.45]\cup[5.9,64]$. Para $x\ge64$ la suma de los dos bloques de cosenos dividida por $T$ tiene módulo a lo sumo $2/(T\sin(\theta/2))\le2\pi/x<0.1$, inferior al término de masa $(U-m)/(T(n-1))$ para $U$ grande. Se verifica así (1) para todas las frecuencias, incluso las que varían con $U$.

El testigo no requiere suponer que sus distancias se puedan agrupar en reglas. Precisamente la [prueba con malla](malla.md) muestra que eso es imposible para $U$ suficientemente grande.

## 5. Forma de un óptimo exacto

Para todo $U$ suficientemente grande existe un óptimo de (1) cuyos huecos son consecutivos. La prueba siguiente, propuesta en la revisión, cubre también la posible ambigüedad de (3).

Sea $m=m_U$, $e=m/T\to d_n$. Para un bloque con punto medio $CT$ escribir
$$
 H(x,C)=\sin x-2\cos(Cx)\sin(ex/2)
          +\left(\frac{2(U-m)}{n-1}-1\right)\sin(x/(2T)).
$$
Considerar primero $C$ real. La función $H(x,\pi/x)$ converge con sus dos primeras derivadas a $F_n(x,d_n)$ cerca de $v_n$. Tiene un único punto crítico $x_0$ en un entorno fijo pequeño de $v_n$ y $x_0\to v_n$, por los signos de la derivada a ambos lados y la convexidad estricta. Poner $C_0=\pi/x_0$. Como $H_C(x_0,C_0)=0$, también $H_x(x_0,C_0)=0$.

Elegir el bloque de $m$ enteros cuyo centro $CT$ diste a lo sumo $1/2$ de $C_0T$. En un entorno de $(v_n,c)$, para todo $U$ suficientemente grande,
$$
                     H_{xx}>0.65,\qquad |H_{xC}|<1.2 .
$$
En efecto, en el punto límite la primera cantidad tiende a $G''(v_n)$, al menos $-\sin v_n-d_n(2a_++a_+^2 v_n)>0.70$, y la segunda a $2\pi\sin(d_nv_n/2)<0.87$. La convergencia de las derivadas es uniforme allí. El mínimo local $x_C$ de $H(\cdot,C)$ en ese entorno cumple
$$
          |x_C-x_0|\le(1.2/0.65)|C-C_0|\le2|C-C_0|.
$$
Esto se deduce aplicando dos veces el teorema del valor medio a $H_x$. Fuera de ese entorno todos los valores pertinentes son positivos. Para $x$ acotado se usa la convergencia tras normalizar a $G(x)/x$, con su único cero en $v_n$, y para $x\ge64$ el argumento de dos bloques. Si $H(x_C,C)\ge0$, ya tenemos un testigo óptimo.

En caso contrario, sea $y=\pi T/x_C$. Como $|(\pi/x)'|<0.2$ cerca de $v_n$, se tiene $|y-CT|\le0.7$. En esa frecuencia el coseno en $j$ aumenta estrictamente con $|j-y|$ para $1\le j\le U$, pues $0<jx_C/T<2\pi$. Pongamos $L,\ldots,R$ para el bloque y $h=(m-1)/2$. Si $|y-CT|\le1/2$ dicho bloque usa los $m$ menores cosenos, incompatible con la existencia de otro conjunto de $m$ huecos que pase la prueba. Si $1/2<\delta=y-CT<1$, las distancias al centro de $L+1,\ldots,R$ son como máximo
$$
           \max(h-1+\delta,h-\delta)<h+1-\delta<h+\delta .
$$
Los dos últimos números son las distancias de $R+1$ y $L$. Todos los demás enteros exteriores distan más de $h+\delta$. El único conjunto de $m$ huecos que mejora la suma es el vecino $L+1,\ldots,R+1$. Tiene que ser el testigo admisible por la definición de $m_U$. Si $\delta< -1/2$ se intercambian izquierda y derecha. Los bloques y ambos vecinos caben entre 1 y $U$ por $C\to c$ y $m/T\to d_n$. Esto prueba la afirmación.
