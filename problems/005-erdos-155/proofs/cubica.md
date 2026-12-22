# Qué cuesta fijar una distancia impar en la extensión cúbica

[H26](../hypotheses.md#h26--una-tercera-distancia-impar-en-bosechowla) intenta prescribir las marcas $0,1,Q^2,L-Q-1,L-2,L$ en una regla de Bose–Chowla en característica dos. En la extensión cúbica **la maniobra cuesta una fracción positiva del periodo**. La mejor razón asintótica de diámetro a tamaño al cuadrado que esta elección podría permitir es al menos $15/14$.

## 1. Construcción

Sean $Q=2^k$, $q=Q^3$, $v=q^2-1$, $w=Q^2-1$, $h=v/w$. Tomamos en $\mathbb F_{q^2}$ la recta afín $S$ de los $x$ con $x^q+x=1$. Elegimos $y,z\in S$, con $y\in\mathbb F_{Q^2}$ y $\beta=z/y$ generador de $\mathbb F_{q^2}^\times$. La regla de [Bose–Chowla](cadenas-campos.md) es
$$
 D=\{0\le i<v:y\beta^i\in S\}.
$$
Contiene $0,1,Q^2$, pues $y^{Q^2}=y$ y $S$ es estable por el cuadrado. Escribamos $y=\beta^{L-2}$ con $0\le L-2<v$. Como $y$ no es 1, este exponente es un múltiplo no nulo de $h$. Así $Q^2<L-Q-1<L-2<L<v$. En los índices $L-2,L$ aparecen $y^2,z^2$.

Para imponer $L-Q-1$ pedimos $U z^{1-Q}\in S$ con $U=y^{Q+1}=y^2+y\in\mathbb F_Q^\times$. En efecto $y^Q=y+1$. Como $z^q=z+1$, al multiplicar la condición de traza por $z^Q(z^Q+1)$ obtenemos
$$
 z^{2Q}+(1+U)z^Q+Uz=0. \tag{1}
$$

## 2. La norma del paso

Sea $r=z+y\in\mathbb F_q$. También $y$ cumple (1), por lo que $r$ la cumple. Sumando las tres conjugadas de la ecuación se obtiene que $\epsilon=r+r^Q+r^{Q^2}$ cumple $\epsilon^2=\epsilon$. Pongamos $t=r+\epsilon$ y $u=y+\epsilon$. Así $z=t+u$, $t$ cumple (1) y tiene traza cero sobre $\mathbb F_Q$. Es de grado tres sobre ese cuerpo, ya que $z$ no puede pertenecer a $\mathbb F_{Q^2}$.

Al elevar (1) para $t$ a la potencia $Q^2$ y usar $t^{Q^2}=t+t^Q$ obtenemos
$$
 t^2+t=Ut^Q.
$$
Sustituyendo $t^Q$ en (1) y dividiendo por $t$ resulta que su polinomio mínimo es
$$
 X^3+C X+U C,\qquad C=1+U+U^2.
$$
Las tres conjugadas siguen siendo todas las raíces al extender escalares a $\mathbb F_{Q^2}$, pues las potencias de $Q^2$ las recorren. La norma $N$ desde $\mathbb F_{q^2}$ a $\mathbb F_{Q^2}$ satisface
$$
 N(z)=u^3+C u+U C=U^2(u+1)^2,\qquad
 N(\beta)=N(z)/y^3=y^b,\qquad
 b=\begin{cases}
 4Q-1&\epsilon=0,\\
 2Q+1&\epsilon=1.
 \end{cases}
$$
Se usó $u^2+u=U$. La norma de un generador es un generador, así que $y$ tiene orden $w$ y $\gcd(b,w)=1$. En particular $k$ es impar, pues para $k$ par se tendría $Q\equiv1\bmod3$ y ambos candidatos a $b$ serían divisibles por 3.

## 3. Solo tres posiciones asintóticas

Sea $s=v-L+2$, múltiplo de $h$ con $0<s<v$. Como $\beta^h=N(\beta)=y^b$ y $y=\beta^{-s}$,
$$
 b(s/h)\equiv-1\pmod w.
$$
Para $\epsilon=0$ tomamos $(B,J)=(4Q+1,15)$ y para $\epsilon=1$ tomamos $(B,J)=(2Q-1,3)$. En ambos casos $b B=(J+1)w+J$, luego
$$
 J(s/h)=c w-B,\qquad bc\equiv1\pmod J .
$$
En efecto la primera igualdad para cierto entero $c$ sale al multiplicar la congruencia anterior por $B$, y al sustituir $b(s/h)+1=aw$ se obtiene la igualdad entera $bc=Ja+J+1$. Para $Q\ge8$, $0<B<w$, de modo que $c$ es el representante de $b^{-1}$ entre 1 y $J-1$, usando que $b$ es primo con $J$ por la propia congruencia. Por tanto
$$
 \frac{L-2}{v}=1-\frac cJ+\frac{B}{Jw},
 \qquad
 \begin{array}{c|c|c}
 \text{caso} & c & 1-c/J\\ \hline
 \epsilon=0,\ k\equiv1\bmod4 & 13 & 2/15\\
 \epsilon=0,\ k\equiv3\bmod4 & 1 & 14/15\\
 \epsilon=1 & 2 & 1/3 .
 \end{array}
$$
Solo se dan condiciones necesarias. No se afirma que cada fila se realice para infinitos $k$. Por [equidistribución en el periodo](residuos.md#2-una-estimación-finita-de-distribución), para $m=|D\cap[0,L]|$ se tiene $m/q=L/v+o(1)$. En efecto se aplica (4) en ambas puntas de $[0,v]$ con ancho $q^{3/2}$. La integración solo requiere que $D$ esté contenido en ese intervalo, aunque $v$ no sea marca. El error relativo tiende a cero porque $v\sim q^2$. Así $L/m^2\ge15/14-o(1)$. Esto impide lograr la densidad asintótica de [la ventana](ventana.md) con esta elección de parámetros.

## 4. Control finito

[El programa](../experiments/cubica.py) verifica el orden completo del generador de cada cuerpo binario, construye $S$ por traza y compara (1) con la condición directa en todas las parejas $(y,z)$ con $z\notin\mathbb F_{Q^2}$. Para $Q=2,4,8$ hay respectivamente 0, 0 y 36 parejas que la cumplen. Las 36 del último caso dan paso primitivo. Se comprueba la fórmula exacta del exponente y la presencia de las seis marcas.

En $\mathbb F_{2^{18}}$ usamos $Z^{18}=Z^5+Z^2+Z+1$, $y=Z^{95703}$ y $z=Z^{23840}$. Salen $m=492$ y $L=253823$. El [control de cortes](periodica.md#5-cinco-grupos-de-cortes) excluye los 506173 desplazamientos de bloques que ahorrarían tres unidades. En cambio, al borrar las tres últimas marcas y añadir $-224,-130$ obtenemos 491 marcas de diámetro $253561+224=253785$ en la extensión periódica. Por tanto bloquear todos los cortes tampoco basta para excluir una modificación con solo tres bajas.

Desde la carpeta 005 con Python 3.15.3 y sin optimización

    python3 -B experiments/cubica.py
