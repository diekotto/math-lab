# Un mismo margen para todos los órdenes y más para dos huecos

En los [dos enunciados sobre arcos](ordenes.md) se pueden usar las constantes
$$
 \boxed{c_k=0{,}00025\quad(k\ne2),\qquad c_2=0{,}001.}
$$
La corrección se aplica tanto a la cota circular como al umbral de la recta. Solo hay que demostrar las mejoras para $k=1,2$. Esta parte usa una comprobación finita con racionales. La [versión analítica](ordenes.md) no depende de ella.

Por tanto, si un óptimo de $m$ marcas y diámetro $L$ da un salto de dos, su conjunto $D$ de diferencias positivas cumple
$$
 [L+1,L+2{,}501m-9/2]\cap\mathbb Z\subseteq D+D .
$$
En la recta al menos $\lfloor m/(4\cdot10^{14})\rfloor$ índices interiores deben dar una [colisión localizada](arcos.md#consecuencia-para-erdős-155) para **cada** desplazamiento entero $L+j$ con $1\le j\le2{,}501m-2$. Estas son condiciones necesarias. Sigue sin demostrarse la existencia o la imposibilidad de infinitos fallos.

## 1. Reducción a dos sumas con fase

Usamos los [huecos normalizados de un ciclo](ordenes.md#1-un-ciclo-y-la-pérdida-al-quitar-arcos) y su notación $X_r,Z,\mu_r,B,C,\delta$. Para el círculo basta $m\ge2000$ cuando $k=1$ y $m\ge500$ cuando $k=2$. Por debajo basta el mismo redondeo de media unidad, pues $c_k m<1/2$. En el círculo tomamos $C=\min(B,1)$, también para los tamaños nuevos. El argumento de densidad de las leyes es exacto para ellos. Usamos en la recta el truncamiento anterior con los umbrales de esta página y $C=1-10^{-6}/k$.

Escribimos
$$
 U_1=1{,}500260,\qquad U_2=2{,}501002,\qquad
 U=U_k,\quad b=1-C.
$$
Si falla la cota correspondiente, $X_k+Z\le U-kb$ casi seguramente. En el círculo esto usa la negación de la cota con $\min(P/m,m)$, o de la más débil con $m-1$ cuando $m<2000$. En la recta $k b=10^{-6}$ y el margen restante cubre $1/(2m)$. En ambos problemas
$$
 0\le kb\le0{,}004,\quad B\ge1-b,\qquad
 \sum_{r=1}^8\mu_r\le\mathbf1_{[0,13]}\,dx+\eta,\quad
 \eta\ge0,\quad\eta(\mathbb R)\le\delta=10^{-10}. \tag{1}
$$
En efecto, cada arco intacto tiene longitud positiva antes de normalizar. Los que tocan un hueco marcado en la recta entran en $\eta$, incluso si el desplazamiento $Z$ los lleva por debajo de cero. La suma de $r$ huecos se cubre por $\lceil r/k\rceil$ sumas de $k$ huecos, luego $X_r+Z\le\lceil r/k\rceil U<13$. Se usa que el máximo de $X_k$ más $1/(2m)$ es a lo sumo $U$. El soporte total está en $[-1,13]$.

Tomamos $v_j=(j+1)(9-j)$ para $0\le j\le8$,
$$
 w_r=10\sum_{j=0}^{8-r}v_jv_{j+r},\qquad
 \omega=11\pi/4,\qquad f_r(x)=w_r\cos(\omega(x-r)).
$$
Con $\mu_r$ para $1\le r\le8$ se cumple
$$
 \frac{w_0}2+\sum_{r=1}^8\int f_r(x)\,d\mu_r(x)\ge0. \tag{2}
$$
Antes de añadir $Z$ es cinco veces la media del cuadrado del módulo de $\sum_{j=0}^8 v_j\exp(\mathrm i\omega(X_j-j))$ con $X_0=0$. El desplazamiento multiplica la parte no constante por un factor entre cero y uno.

## 2. Un certificado de ocho filas

Escribimos $(a_r,b_r,c_r')$, $1\le r\le8$, para la tabla `UNO` o `DOS` de [fases.py](../experiments/fases.py) según $k$. El apóstrofo distingue el último coeficiente de las constantes del teorema. Todos los $c_r'$ son no negativos, nulos para $r\le k$. Ponemos
$$
 h=k-1/2,\quad d_r=\lfloor r/k\rfloor,\quad
 T=\sum_r d_r c_r',\quad E=\begin{cases}0&k=1,\\604623&k=2.\end{cases}
$$
La función a comparar en cada orden es
$$
\begin{aligned}
 P_r(x)={}&f_r(x)-a_r-b_r x-c_r'(d_r h-x)_+
 +\mathbf1_{r=k}T(h-x)_+\\
 &+3\mathbf1_{r=1}E(1/2-x)_+-\mathbf1_{r=3}E(3/2-x)_+ .
\end{aligned} \tag{3}
$$

**Signo de los términos añadidos.** Se tiene
$$
 \int(d_r h-x)_+\,d\mu_r(x)\le d_r\int(h-x)_+\,d\mu_k(x)
 \quad(r>k).
$$
Tomamos $d_r$ bloques disjuntos de $k$ huecos en el arco, repartimos $Z$ a partes iguales y usamos la subaditividad de la parte positiva. Cada inicio de bloque es uniforme y reemplazar $Z/d_r$ por $Z$ solo aumenta cada esperanza por convexidad. La misma desigualdad con bloques unitarios y orden tres sirve para los términos con $E$. En conjunto estos términos y los de $T,c_r'$ tienen contribución no negativa en la suma de las integrales de (3).

Sea $S=\sum r b_r$, que vale $-24339132$ o $-11088754$. Para $z\in[U-0{,}004,U]$ definimos en $[0,13]$
$$
 J_z(x)=\max\big(\{0\}\cup\{P_r(x):1\le r\le8,\ r>k\ \text{o}\ x\le z\}\big).
$$
Los primeros $k$ órdenes tienen soporte por debajo de $U-kb$ o en el límite. Por (1) y (3), la izquierda de (2) es a lo sumo
$$
 \frac{w_0}2+\sum a_r+S(1-b)+\int_0^{13}J_{U-kb}(x)\,dx+1/10. \tag{4}
$$
Aquí usamos $S<0$, $\int x\,d\mu_r=rB$ y $|P_r|<10^9$ en $[-1,13]$ para la masa de $\eta$. Basta sustituir los coeficientes con $|x|\le13$, $(h-x)_+\le5/2$, $(d_r h-x)_+\le7$.

Se puede tomar $b=0$ como cota superior en (4). Para verlo, si $x_0=U-0{,}004$ y $x_0\le x\le U$, tenemos
$$
 P_k(x)\ge-w_k-a_k-b_kx_0,\quad
 P_r(x)\le w_r-a_r-b_rx_0\quad(r>k)
$$
por los signos de las pendientes. En $P_k$ se anulan allí los términos añadidos. En $P_r$ con $r>k$ todos los que quedan tienen signo no positivo. La primera cota supera el máximo de cero y las segundas en más de $-S/k$ para cada tabla. Así, al retirar los primeros $k$ órdenes en las últimas $kb$ unidades hasta $U$ la integral baja en al menos $-Sb$, que compensa el cambio del término lineal.

## 3. Verificación racional de la integral

Partimos $[0,13]$ en intervalos de ancho $1/1000$, separando además en $U$. En cada intervalo se usan los órdenes admisibles en su interior incluso para evaluar en los dos extremos. Todas las partes lineales a trozos de (3) son afines en él, pues sus cambios están en la malla de medios enteros. Cada $P_r$ está por debajo de su interpolante lineal más
$$
 \frac{\max_{1\le r\le8} w_r\cdot9^2}{8\cdot10^6}<\frac13
$$
por el resto de interpolación de dos puntos, ya que $\omega<9$. El máximo de los interpolantes está por debajo del interpolante de los máximos. Así basta sumar las áreas de trapecios con las cotas de los extremos y añadir $13/3$.

Para un nodo $x$ reducimos $11(x-r)/4$ módulo 2 a un número de valor absoluto $t\le1$. Usamos
$$
 \cos(\pi t)\le \cos(3{,}14159t)
 \le \sum_{j=0}^8\frac{(-1)^j(3{,}14159t)^{2j}}{(2j)!}
$$
por monotonía y el signo del resto alterno. Se redondea esta cota **hacia arriba** a la millonésima. El programa trabaja con nodos y valores en millonésimas y acumula exactamente el doble de las áreas en billonésimas.

| $k$ | $w_0/2+\sum a_r+S$ | Cota de trapecios antes de añadir $13/3$ |
|---|---|---|
| 1 | $-19575864$ | $97877278227514133/5000000000$ |
| 2 | $-8377535$ | $1047186025551986321/125000000000$ |

En los dos casos el resultado de (4) es menor que $-40$, contradicción. La prueba de los restantes órdenes sigue siendo la de [los bloques y las fases de igual peso](ordenes.md).

## Reproducción y alcance

Ejecutar `python3 -B experiments/fases.py` desde la carpeta 005, con Python 3.15.3 y biblioteca estándar, sin desactivar las aserciones. Se comprueban los signos de las tablas, la comparación de pendientes, la cota de interpolación y los dos resultados racionales. Los coeficientes se buscaron con programación lineal aproximando las leyes por masas en intervalos. La elección de los pesos favorece los términos centrales. Para la prueba solo importan las tablas incluidas en el programa y sus desigualdades, sin dependencia de la búsqueda ni de sus redondeos.
