# Dos huecos consecutivos y cortes de una regla

Escribimos $m$ para el número de marcas y $\alpha=2{,}5001$. Una **regla circular** en $\mathbb Z/P$ tiene todas las diferencias orientadas de puntos distintos diferentes módulo $P$. Fijamos el orden creciente de sus representantes. Un arco de orden $r$ va de una marca a la $r$-ésima siguiente en sentido creciente, con vuelta al comienzo si hace falta.

**Teorema.**

1. En toda regla circular con $m\ge3$, el mayor arco de orden dos tiene longitud
   $$H>\alpha m-5/2.$$
2. En toda regla de Golomb entera $a_0<\ldots<a_{m-1}$ hay al menos $\lfloor m/10^{12}\rfloor$ índices interiores $i$ con
   $$a_{i+1}-a_{i-1}>\alpha m.$$

La segunda cota es sobre el número total de índices, sin afirmar que aparezca uno en cada bloque. No se supone optimalidad ni una cota para el diámetro. La constante $10^{12}$ sacrifica mucho para evitar un paso al límite.

**Comparación elemental.** En el círculo $P\ge m(m-1)+1$ y los $m$ arcos de orden dos son enteros distintos de suma $2P$. Luego $H\ge 2P/m+(m-1)/2\ge 5m/2-5/2+2/m$. El punto es superar el coeficiente $5/2$ en vez de redondear ese argumento. En la recta, una cota en una fracción positiva de los índices requiere además evitar que pocos huecos enormes concentren la longitud.

## Consecuencia para Erdős 155

Sea $A=\{a_0=0,\ldots,a_{m-1}=L\}$ óptima con $G(m)-G(m-1)=2$, donde $G$ es el diámetro óptimo. Es el caso de un [fallo para tres](separacion.md#umbrales). Sea $D$ el conjunto de sus diferencias positivas.

- **Módulos prohibidos.** Todos los enteros $P=L+h$ con $1\le h\le\alpha m-9/2$ pertenecen a $D+D$. En efecto, como $P>L$, las únicas colisiones entre diferencias orientadas módulo $P$ serían entre una positiva y una negativa. Son exactamente las descomposiciones de $P$ en dos diferencias positivas, admitiendo sumandos iguales. Sin ellas, $A$ sería una regla circular. Borrando la marca central del arco de orden dos más largo y cortando ahí, quedarían $m-1$ marcas de Sidon en diámetro $P-H<L-2$. Contradice la optimalidad del recorte.
- **Posición de las colisiones.** Para cada uno de los índices del punto 2 y cada entero $1\le h\le\alpha m-2$ tiene que haber $x\le y<z\le w$ en $A\setminus\{a_i\}$ tales que
  $$
  z+w-x-y=L+h,\qquad x<a_i<y\quad\text{o}\quad z<a_i<w.
  $$
  En efecto, quitamos $a_i$ y sumamos $P=L+h$ a las marcas anteriores. El diámetro resultante es $P-(a_{i+1}-a_{i-1})<L-2$. Deben coincidir dos sumas. Antes del cambio diferían en un múltiplo no nulo de $P$ de valor absoluto a lo sumo $2L<2P$. Ordenamos las dos parejas con la suma menor primero. Como la diferencia excede $L$, necesariamente $y<z$. La pareja menor ha recibido una copia más de $P$ que la mayor. Esto equivale a que el corte caiga estrictamente dentro de una de las dos parejas. También vale la implicación inversa, esas cuatro marcas impiden ese corte.

La primera condición puede estar ya forzada por $P<m(m-1)+1$, pues ningún conjunto de $m$ marcas es circular módulo un $P\le m(m-1)$. En todos los óptimos conocidos, $m\le28$, y en la frontera hipotética $m=29$, $L=587$, todo el intervalo cumple $P\le m(m-1)$, de modo que el corolario no aporta nada en esos tamaños ([auditoría](../review/2026-12-22-auditoria/04-arcos.md)). Solo tendría contenido si $L>m^2-3{,}5m$ aproximadamente. La segunda especifica dónde deben caer los pares. Ninguna de las dos descarta un fallo por sí sola. En particular no se ha probado que exista un módulo libre en el intervalo indicado.

## Lema de distribución

Usamos $c=10^{-4}$, $\varepsilon=11\cdot10^{-5}$ y $\eta=10^{-8}$. Supongamos que existen siete distribuciones de probabilidad $\mu_1,\ldots,\mu_7$ de soporte acotado y dos números $B,U$ con estas propiedades. Escribimos $\nu=\mu_1+\mu_2$, $b=U-5/2$ y $t_+=\max(t,0)$.

1. La suma de las siete distribuciones tiene densidad a lo sumo 1. El soporte de $\nu$ está por debajo de $U$ o en $U$. Se tiene $-3\varepsilon\le b\le\varepsilon$.
2. La media de $\mu_r$ difiere de $rB$ en a lo sumo $\eta$. Los dos déficits
   $$
   D=2U-2-\int x\,d\nu,\qquad D_2=U-\tfrac12-\int x\,d\mu_2
   $$
   cumplen $D\le2\varepsilon$, $D_2\le\varepsilon$.
3. Para $3\le r\le7$,
   $$\int(U-1-x)_+\,d\mu_r\le\int(U-1-x)_+\,d\mu_2.$$

Entonces se tiene la desigualdad estricta
$$
\mathcal P=8+2\sum_{r=1}^7(8-r)(-1)^r\int\cos(3\pi x)\,d\mu_r<-\eta. \tag{1}
$$

### Prueba del lema

Para una medida $\lambda$ de masa $s$ y densidad a lo sumo 1, usemos el cuantil $Q(t)$, $0<t<s$. Es la posición en la que se acumula masa $t$. Integrar una función en $Q(t)$ con respecto a $dt$ equivale a integrarla contra $\lambda$, como se ve primero en indicadores de semirrectas y después por aproximación. Si el soporte acaba a más tardar en $U$, entonces $Q(t)\le U-s+t$ porque falta masa $s-t$. Por tanto
$$
\int_0^s |Q(t)-(U-s+t)|\,dt=sU-s^2/2-\int x\,d\lambda.
$$
Así $D,D_2$ son no negativos y miden el error de comparar $\nu,\mu_2$ con la densidad 1 en $[U-2,U]$ y $[U-1,U]$. Para funciones de constante de Lipschitz 1, el error de integrar contra $\mu_1$ en lugar de la densidad 1 en $[U-2,U-1]$ es a lo sumo $D+D_2\le3\varepsilon$.

La masa disponible para los órdenes superiores dentro de $[U-3/2,U]$ es a lo sumo $2D$. En efecto, con $d\lambda_0=dx-d\nu$ en $[U-2,U]$,
$$
D=\int_{U-2}^U(x-U+2)\,d\lambda_0+\int(U-2-x)_+\,d\nu.
$$
El primer factor pesa al menos $1/2$ en el intervalo afirmado. Análogamente, $\int(U-1-x)_+\,d\mu_2\le D_2$. Por la hipótesis 3 cada orden superior tiene a lo sumo $2\varepsilon$ de masa por debajo de $U-3/2$.

Para $1\le k\le5$, pongamos $\sigma_k=\mu_3+\cdots+\mu_{k+2}$ y $\beta_k=\sigma_k((-\infty,U))$. Las dos estimaciones dan
$$
\beta_k\le (2k+4)\varepsilon\le14\varepsilon,\qquad
\int(U-x)_+\,d\sigma_k\le \tfrac32\beta_k+k\varepsilon.
$$
Fijamos $V=U-14\varepsilon$. El cuantil $Q_k$ de $\sigma_k$ cumple $Q_k(t)\ge U+t-\beta_k\ge V+t$ para $t>\beta_k$, pues la densidad es a lo sumo 1. Para $t\le\beta_k$ se cumple $V+t\le U$. Así, el error de comparar con $[V,V+k]$ satisface
$$
\begin{aligned}
W_k&=\int_0^k |Q_k(t)-V-t|\,dt\\
&\le \int x\,d\sigma_k-kV-k^2/2+3\beta_k+2k\varepsilon\\
&\le (25k+12)\varepsilon. \tag{2}
\end{aligned}
$$
Para la última línea, $D\ge0$ implica $3(B-1)\le2b+2\eta$. La diferencia de momentos en la segunda línea es a lo sumo
$$
\frac{k(k+5)}2(B-1)-kb+14k\varepsilon+k\eta
\le \left(\frac{k(k+2)}3+14k\right)\varepsilon+
\left(\frac{k(k+5)}3+k\right)\eta.
$$
Con $k\le5$ y la cota de $\beta_k$ sale (2).

En resumen, para el orden $r$ comparamos $\mu_r$ con densidad 1 en un intervalo de longitud 1 centrado en $r+\tau$. El desplazamiento es $b$ para $r=1,2$ y $b-14\varepsilon$ para los demás. El error para funciones de constante de Lipschitz 1 está acotado por $C_r\varepsilon$, donde
$$
(C_1,\ldots,C_7)=(3,1,37,99,149,199,249).
$$
Para $r\ge3$ se restan dos sumas parciales consecutivas en (2), con $W_0=0$.

La integral de $(-1)^r\cos(3\pi x)$ sobre cada intervalo de referencia es
$$
-\frac{2}{3\pi}\cos(3\pi\tau)<-0{,}21
$$
por $|\tau|\le17\varepsilon$, $\pi<22/7$ y $\cos u\ge1-u^2/2$. La constante de Lipschitz es $3\pi$. Como $\sum(8-r)C_r=1702$, concluimos
$$
\mathcal P\le8-56\cdot0{,}21+6\pi\varepsilon\cdot1702
< -0{,}22<-\eta.
$$

## La desigualdad de signo opuesto

Para números no negativos $g_i$ en un ciclo de $m$ posiciones sea $X_{i,r}=\sum_{j=0}^{r-1}g_{i+j}$, leyendo índices cíclicamente. Tomemos $i$ uniforme y sea $\mu_r$ la ley de $X_{i,r}$ con un desplazamiento uniforme independiente en $[-1/(2m),1/(2m)]$. Para las leyes sin desplazar, $\mathcal P$ es
$$
\frac1m\sum_i\left|\sum_{j=0}^7(-1)^j\exp(3\pi\mathrm i X_{i,j})\right|^2\ge0,\qquad X_{i,0}=0.
$$
Basta desarrollar el cuadrado y agrupar por diferencia de índices. El desplazamiento multiplica cada integral de coseno por $\sin(3\pi/(2m))/(3\pi/(2m))\in[0,1]$ para $m\ge3$. El término constante 8 no cambia. Por tanto $\mathcal P\ge0$ también para las leyes desplazadas.

## Aplicación circular

Si $3\le m\le7$, la cuenta elemental basta. Para $m\ge8$, tomamos los huecos cíclicos divididos por $m$ como $g_i$. La media es $B=P/m^2\ge1-1/m+1/m^2$. Los arcos de órdenes 1 a 7 tienen longitudes enteras sin repetición antes de normalizar. El desplazamiento los sustituye por intervalos de ancho $1/m$ y densidad 1, disjuntos salvo bordes. Para un mismo inicio los arcos más largos dominan al segundo, lo que da la hipótesis 3 del lema.

Si $H\le(5/2+c)m-5/2$, las dos primeras leyes acaban a más tardar en $U=5/2+c-2/m$. Sus medias son $B,2B$. Resulta
$$
0\le D\le2c-1/m-3/m^2,\qquad D_2\le c-2/m^2.
$$
En particular $m>5000$, de modo que $-3\varepsilon\le b<\varepsilon$. Todas las hipótesis del lema se cumplen, contradiciendo la desigualdad de signo opuesto.

## Aplicación en la recta

Supongamos que solo hay $t$ índices como en el punto 2 y que $t+1\le m/10^{12}$. En particular $m\ge10^{12}$. Ponemos los $m-1$ huecos consecutivos divididos por $m$ en un ciclo, con un hueco artificial cero para cerrarlo. Marcamos ese hueco y los dos de cada índice excepcional. Sustituimos los huecos marcados por cero. Su proporción es $\rho\le2\cdot10^{-12}$. Los huecos modificados $g_i$ son no negativos y toda suma de dos consecutivos es a lo sumo $\alpha$. Esto incluye los extremos porque cada hueco original participa en alguna pareja.

**La media modificada sigue siendo grande.** Llamamos bueno a un arco que no usa huecos marcados. Para $K=10^6$, hay al menos $mK(1-(K+1)\rho/2)$ arcos buenos de órdenes 1 a $K$, por la cota de la unión. Proceden de diferencias enteras positivas distintas. Si hay $R$ de ellos, la suma de las longitudes normalizadas de todos los arcos, buenos o no, satisface
$$
mB\,K(K+1)/2\ge R(R+1)/(2m),\qquad B=\frac1m\sum_i g_i.
$$
Luego $B\ge\frac K{K+1}(1-(K+1)\rho/2)^2\ge1-3\cdot10^{-6}$.

**Restaurar densidad a lo sumo 1.** Usamos las siete leyes desplazadas del argumento de signo. Quitamos los arcos no buenos, de masa a lo sumo $r\rho$ en la ley de orden $r$. Los intervalos que quedan son disjuntos salvo bordes. Fijamos $U=5/2+c+1/(2m)$. Para los dos primeros órdenes reponemos la masa quitada en porciones disjuntas de $[-1,0]$, por debajo de todos los intervalos buenos. El lema solo exige que las dos primeras leyes estén acotadas por arriba. Para los órdenes 3 a 7 usamos porciones disjuntas de $[20,21]$, que está por encima de todos los arcos buenos. En ambos casos reponemos con densidad 1. La hipótesis 3 se mantiene porque todo inicio bueno de orden $r\ge3$ lo es de orden 2, el desplazamiento puede acoplarse y la masa añadida en $[20,21]$ no contribuye.

Las siete medidas resultantes cumplen la primera hipótesis, pues $0<b=c+1/(2m)<\varepsilon$. Mover la masa altera cada media en a lo sumo $22r\rho<\eta$. Por la cota de $B$ obtenemos $D\le2\varepsilon$ y $D_2\le\varepsilon$. La variación de $\mathcal P$ es a lo sumo $4\rho\sum_{r=1}^7 r(8-r)<\eta$ porque los cosenos están entre $-1$ y $1$. El lema daría $\mathcal P<-\eta$ y el cuadrado da $\mathcal P\ge-\eta$, contradicción. Como $t+1>m/10^{12}$, el entero $t$ es al menos la parte entera indicada.

## Controles

Ejecutar `python3 experiments/arcos.py` desde la carpeta 005. El [control](../experiments/arcos.py) usa fracciones para las holguras numéricas y sustituye $\pi$ por su cota superior. En 1322 reglas de diámetros 3 a 18 se probaron 5656 círculos válidos y 49304 cambios de corte. El ensayo comprueba la equivalencia de las colisiones con el criterio de las parejas y su ubicación en cada corte. La prueba general es analítica y no depende del tanteo.
