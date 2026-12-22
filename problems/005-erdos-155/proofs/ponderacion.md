# Dar a cada generación el peso de su autocorrelación

Sea $c=2\sqrt2/3$. Para $C_n=\lim_{I\to\infty}M(I,n-1)/I$ se tiene
$$
             C_n\le n^2-2c n^{3/2}+(17/9)n-2c\sqrt n+O(1).        \tag{1}
$$
Mejoramos el error de la [construcción con núcleos](nucleos.md). La revisión de aquella construcción sugirió normalizar cada generación por separado y dejar más masa de las puntas en la partición. Aquí se deja toda. La altura de las densidades puede crecer sin control de una generación a otra. Para tratar las distancias próximas al diámetro acortamos ligeramente las listas que vienen de las celdas de borde.

## 1. Estados

Escribir $t=\sqrt n$ y
$$
      L=(t-c)^2+1-2c/t+D/n
$$
con $D>0$ fijo que se elegirá al final. Cada estado lleva una densidad $q$ de probabilidad soportada en $[0,l]$, con $0<l\le5/2$, $q\ge2/5$ en ese intervalo casi en todas partes y $q$ acotada para cada estado. Distinguir los estados ordinarios, de altura a lo sumo $3/2$, y los de borde. La clasificación la dicta el paso de construcción. En los estados de borde se sortea además un recorte $h$ uniforme en $[0,A/t]$, con $A$ fijo grande. En los ordinarios $h=0$. Inicialmente $q=\mathbf1_{[0,1]}$ y el estado es ordinario.

Poner $S=L-h-l$, $W=\sqrt{2S}$. Con las notaciones de [H49](nucleos.md#1-objetivo-y-familia-de-medidas), tomar $f=\sigma*q$ en $[0,L-h]$ y
$$
 M=\lambda^2 S=\frac{n^2}{(\sqrt S+c)^2}+O(e^{-c_0 W}),\qquad
                  f(x)=m q(x)+m q(x-S)+b(x),\qquad 2m^2=M .
$$
En $[l,S]$ se cumple $2/5\le b\le3/2$ y en el resto del intervalo $f\ge 2m/5\ge2/5$ para $n$ grande. Dividir **todo** $f$ en $n$ intervalos de masa uno y usar las restricciones $q_i$ como densidades de las marcas independientes. Cada intervalo tiene longitud $l_i\le5/2$. Al trasladar las celdas al origen se conserva el invariante de densidad. Las contenidas en $[l,S]$ dan estados ordinarios. Las demás son de borde, a lo sumo $2m+3l+2\le 2t$ para $n$ grande. En particular
$$
                       \sum_i l_i=L-h.                            \tag{2}
$$
Las densidades siguen acotadas en cualquier número finito de pasos porque la altura nueva es a lo sumo $3/2+m\|q\|_\infty$. Todos los parámetros se pueden elegir mediblemente. En concreto, las fronteras se obtienen por inversión de primitivas continuas estrictamente crecientes, que equivale a tomar ínfimos sobre racionales en cada paso interior.

## 2. Dos leyes por generación

Sea $\rho_0$ el estado inicial. Dada la ley $\rho_j$, incluido el sorteo del recorte cuando corresponda, poner
$$
       H_j=\left(\int M^{-1}d\rho_j\right)^{-1},\qquad
       d\nu_j=\frac{H_j}{M}\,d\rho_j.
$$
Para obtener $\rho_{j+1}$ elegir el padre con ley $\nu_j$, elegir uniformemente una de sus $n$ celdas y, si es de borde, sortear $h$ de nuevo independientemente. Es importante normalizar sobre toda la generación. La probabilidad de borde bajo $\rho_j$ es a lo sumo $2/t$ y $\mathbb E_{\rho_j}h\le A/n$. Como $M=n+O(1)$ uniformemente, $H_j/M=1+O(1/n)$. Por (2), para $j\ge1$,
$$
      \mathbb E_{\rho_j} l
          =\frac{L-\mathbb E_{\nu_{j-1}} h}{n}
          =1-2c/t+O(1/n).                                       \tag{3}
$$
Además $\mathbb E_{\rho_j}|l-1|=O(1/t)$ por la masa de los bordes y la integral de $|b-1|$ en el interior como en H49.

Para $\Delta=1-2c/t+D/n-h-l$ el desarrollo de Taylor da
$$
             M=n-(1+c/t)\Delta+O(1/n).
$$
Los errores son uniformes para $0\le D/n\le1/t$ y $A/t\le1$. Por (3), $\mathbb E_{\rho_j}\Delta=D/n+O_A(1/n)$ con constante independiente de $D$. La media armónica no supera la aritmética. Para $j\ge1$,
$$
                  H_j\le n-D/n+O_A(1/n).                         \tag{4}
$$

## 3. Distancias pequeñas y grandes

Escribir $Z_j(z)=\mathbb E_{\rho_j}R_q(z)$. Para $0<z\le L/4$ se tiene $R_f(z)\le M(1+R_q(z))+O(e^{-c_1 W})$ porque la parte continua de la autocorrelación de $\sigma$ se convoluciona con una función de masa uno. La densidad de distancias de la lista, promediada en $\nu_j$, es por tanto a lo sumo
$$
           H_j(1+Z_j(z))-n Z_{j+1}(z)+O(e^{-c_2 t}).
$$
Aquí usamos que no hay reinicios. Fijado $A$, tomar $D$ suficientemente grande en (4) para que $H_j\le n-1/n$. Promediar las leyes de listas de las generaciones $1$ a $n^3$. El término telescópico superior es a lo sumo $Z_1(z)/n^2$. En la primera partición $f\le3/2+m=O(t)$, de modo que $Z_1(z)=O(t)$. La media es menor que $n$ para todo $z$ en este rango.

Para $z\ge L/4$ la contribución de la parte continua de la autocorrelación, tras convolucionar con $R_q$, es a lo sumo $(3/4+o(1))n$ hasta $L-6$ y $O(t)$ después. Esto usa solo el soporte y la masa de $R_q$. El átomo de $\sigma*\widetilde\sigma$ en $S$ contribuye a $R_f$ únicamente para $z\ge L-h-2l\ge L-6$, y su aportación media en $\nu_j$ es
$$
                 \frac{H_j}2\,\mathbb E_{\rho_j}R_q(z-L+h+l).
$$
En los estados ordinarios $R_q\le3/2$. En los de borde la media condicional en el recorte es a lo sumo $t/A$ por $\int_{\mathbb R}R_q=1$. El paréntesis medio es a lo sumo $3/2+2/A$. Basta elegir $A=8$ antes de fijar $D$ para que la distancia grande cueste menos de $n$. Esto controla incluso las celdas de densidad muy alta.

La ley resultante de listas de $n$ marcas en $[0,L]$ cumple todos los presupuestos. Tras ordenar, trasladar y dividir por $L$, darle peso $1/(nL)$ en el [problema continuo](limite.md#5-forma-continua). Se obtiene $C_n\le nL$, que es (1).
