# Resto explícito del perfil en intervalos cortos

Se usa el perfil de [Cintioli](../literature.md#energía-de-las-reglas). La sección 3 del [manuscrito](../paper/sidon.tex) reproduce la construcción por renovación y las identidades de norma. Para [la prueba de los huecos](huecos.md) importa el resto desde una sola unidad de longitud.

Sea $J=\mathbf1_{[0,\infty)}$, $w(t)=2(1-t)\mathbf1_{[0,1]}(t)$ y $w_W(t)=w(t/W)/W$. Sea $L=0$ por debajo de $-1$, $L(u)=e^{1+u}-1$ en $[-1,0)$ y
$$
 L(u)=\int_{u-1}^u L(t)\,dt\quad(u\ge0).
$$
Usaremos $w*L=1$ en $[0,\infty)$, $\int(L-J)=\int(L^2-J)=2/3$ y el decaimiento exponencial de $L-1$ en la semirrecta positiva. Las integrales sin dominio se toman en toda la recta.

Para $s\ge0$ sea $T(x)=L(x/W)-J(x-s)$. Su cobertura $w_W*T$ es 1 en $[0,s]$, porque la convolución con el escalón vale cero allí. Separando la integral en $s$,
$$
 \|T\|_2^2=s+2W/3+W B(s/W),\qquad
 B(z)=-2\int_z^\infty (L(u)-1)\,du.
$$
Esta tabla conserva la cola después del escalón.

**Lema.** Para todo $z\ge1$ se cumple $|B(z)|\le 2^{1-\lfloor z\rfloor}/100$.

## 1. Contracción sin duplicar la constante

Integrando las ecuaciones de renovación y cobertura para $L-1$ desde $z\ge0$ hasta infinito obtenemos
$$
 B(z)=\int_0^1 B(z-1+t)\,dt,\qquad
 0=\int_0^1 t B(z-1+t)\,dt .
$$
Sea $a\ge0$, $b(t)=B(a-1+t)$ para $t\in[0,1]$. Para $0\le s\le1$,
$$
 B(a+s)=\int_0^1 e^s(1-\mathbf1_{t\le s}e^{-t}) b(t)\,dt.
$$
En efecto, la primera identidad da $B(a+s)=\int_s^1 b(t)dt+\int_0^s B(a+t)dt$, que se resuelve por factor integrante. El núcleo tiene integral uno y está por encima de $t$ porque para $t\le s$ es al menos $e^t-1$ y en el resto es al menos uno. La segunda identidad permite restarle $t$ sin cambiar la integral. El núcleo restante tiene masa $1/2$ y es no negativo. Por tanto
$$
 \sup_{[a,a+1]}|B|\le\tfrac12\sup_{[a-1,a]}|B|.
$$
Basta acotar $|B|$ en $[1,2]$.

## 2. Cálculo en dos intervalos

De $\int(L-J)=2/3$ y $\int_{-1}^0 L=e-2$ sale $B(0)=2(e-8/3)$. Para $0\le s\le1$ la ecuación de renovación da $L(s)=e^s(e-1-s)-1$, usando $L(0)=e-2$. Integramos $B'=2(L-1)$ y después resolvemos $B'(1+s)=B(1+s)-B(s)$. Con las condiciones al inicio de cada tramo resulta
$$
 \frac{B(s)}2=e^s(e-s)-2s-8/3,\qquad
 \frac{B(1+s)}2=e^s(e^2-e-es+s^2/2)-2s-14/3.
$$
Para verificar $|B(1+s)|<1/100$ por racionales, pongamos $Q(x,s)=x^2-x-xs+s^2/2$, $E_l(s)=\sum_{j=0}^l(-s)^j/j!$. Por la serie de $e$ hasta el término de índice 7 y su cola geométrica, $a=27182/10000<e<b=27183/10000$. Como $Q$ crece con $x$ en $[a,b]$ y $E_7(s)\le e^{-s}\le E_8(s)$, basta comprobar la positividad de
$$
 P_8=(2s+14/3+1/200)E_7(s)-Q(b,s),\qquad
 P_9=Q(a,s)-(2s+14/3-1/200)E_8(s).
$$
En la base de Bernstein $\binom{l}k s^k(1-s)^{l-k}$, los coeficientes del polinomio $P_l=\sum_i p_i s^i$ son $\sum_{i=0}^k p_i\binom{k}i/\binom{l}i$. Esto se deduce expandiendo $s^i(s+(1-s))^{l-i}$. Las partes enteras de esos coeficientes multiplicados por $10^5$, en orden de $k=0$ a $l$, son

```text
8     81  664  660  466  278  174  158  185  166
9    874  246   88  134  229  294  299  253  188  150
```

Todos son positivos. Las funciones de la base son no negativas y suman uno. Esto termina el lema.

El [control por fracciones](../experiments/perfil.py) se reproduce con `python3 experiments/perfil.py` desde la carpeta de la partida. No necesita aproximaciones de exponenciales.
