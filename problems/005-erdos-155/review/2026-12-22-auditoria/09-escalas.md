# Bloque tramos con el mismo final y escalas

Auditoría del 22-12-2026 sobre `main` en `de30c06`. Las pruebas se han releído línea a línea desde el enunciado. Los cálculos los he rehecho a mano y con los scripts de `problems/005-erdos-155/experiments/auditoria/09-escalas/`, que usan solo la biblioteca estándar. No ejecuté Lean porque lo compila el coordinador. Sí he leído los enunciados finales y su cadena de hipótesis.

Scripts nuevos. Se ejecutan desde `problems/005-erdos-155/experiments/auditoria/09-escalas/`.
- `python3 constantes.py` (0,3 s). Recalcula $c_*$, la serie de partes fraccionarias, $3{,}081451$, $2/\sqrt e-1$, $9/4-\sqrt2$, las identidades de `bloques.md`, el ejemplo de 127 y el de 25 y 100. También calcula el límite $4\gamma_E-3$ de $Y^2/Z-2\log t$.
- `python3 raiz_finita.py` (12 s). Integra numéricamente la sección 3 de `raiz.md` para $t=10^4$ y $10^6$ y comprueba (3) en una malla.
- `python3 modelo.py` (35 s). Construye listas con presupuesto $P(D)\le D$: las de `cuadratica.md` con $t=32,128,256$ y otras voraces con $t=32,96$. Sobre ellas prueba `rangos.md` (1) con selecciones aleatorias de filas, `escalas.md` (1) con pesos aleatorios, `escalas.md` (8) y la cota de `raiz.md`. Es un intento de refutación.

## escalas.md
- Enunciado. Sean fallos $1\le N_1<\dots<N_t$, no necesariamente consecutivos, $M=N_t+3$, $m=F(M)$ y $h_j=N_t-N_{t-j+1}+2$. Para $1\le T\le\min(t,\lfloor(m+1)/4\rfloor)$ y $q$ decreciente no negativo se cumple (1), $8(\sum q_j-\sqrt{T/2}\,q_1)_+^2\le\sum(h_j-h_{j-1})q_j^2$. Siempre vale $T=\lceil t/2\rceil$. Los corolarios uniformes cuando $t\to\infty$ son:
  - (2): $\max_{\sqrt t\le j\le t}h_j/j^2\ge2\log t+2-4\log2-o(1)$;
  - (3): $\max h_j/(j^2\log j)\ge4\log2-o(1)$;
  - (4): $\sum_{j\le t} j/h_j\le\log\log t/(4\log2)+O(1)$.
- Veredicto: **CORRECTO**.
- He comprobado los siguientes pasos.
  - $m\ge F(N_1)+2t\ge2t+1$, de donde $\lceil t/2\rceil\le\lfloor(m+1)/4\rfloor$. Hay a lo sumo una marca común entre las dos puntas si $4T\le m+1$.
  - Diagonal $4T/W$. Pares $\le2W^{-2}\sum_d(W-d)_+\le1$.
  - Abel con $G$, $\|G\|^2=Wq_1^2+B$. El óptimo en $W$ da exactamente $(\sqrt B+2\sqrt Tq_1)^2$.
  - Criterio (6): la condición de pendientes y el Abel final. En (7), $j_1\ge2R$ basta para las pendientes. En (3), $1/\phi'(j_1)\le1/(2j_1\log j_1)$.
  - Cadena de §3: $\sum1/(2j-1)\ge\frac12\log\frac{2T+1}{2k+1}$ y la integral de $1/\phi'$. Los límites $2\log T+2-2\log2$ y $4\log2$ son correctos.
  - §4: la identidad $\sum(h_i-h_{i-1})q_i^2=\sum_j(z_j^2-z_{j-1}^2)/h_j$, la cota $2P^2\le P$ y la iteración $L\mapsto L/2+\log L$ con $\log L\le L/4$ para $L\ge16$. Se suman $\tfrac14$ por paso más $O(1)$.
- Depende de `separacion.md#umbrales`: los incrementos de dos fallos son disjuntos. Lean lo cubre con `dos_fallos`.
- Cómputo: `modelo.py`. No hay ninguna violación de (1) ni de (8) en 1500 pesos aleatorios. El cociente máximo izquierda/derecha fue 0,68 y (8) llegó a 0,285 frente al tope 1/2.
- Discrepancias: ninguna. El README, en «Varios tramos», dice «amplitud ≥ $(4\log2-o(1))j^2\log j$». Es correcto, porque la prueba advierte que vale también con $h_j-2$.

## rangos.md
- Enunciado. Para filas $(d,j)$ con $1\le j\le T$ ($T$ admisible), $1\le d<2j$ y los $d$ distintos, sea $P=2\sum(2j-d)$. Entonces $P(P+1)\le4\sum d\,h_j$. El §2 rededuce (1) de `escalas.md` con un umbral uniforme y Jensen. El ejemplo dice que si $t\ge199$, entonces $85h_{25}+6h_{100}\ge1018586$.
- Veredicto: **CORRECTO** (con una reserva de redacción).
- He comprobado el telescopado (vale también con solapamiento), la distinción de las $P$ diferencias y la cota triangular. En §2 he rehecho las sumas $(x^2+x+\theta(1-\theta))/2\le u_j^2/2$ y la probabilidad $\alpha_{j,d}-\alpha_{j+1,d}$. También he comprobado que $\mathbb EY$ y $\mathbb EZ$ salen por Abel, que $P\ge2Y_+$ tras quitar $d\ge2j$, y la sustitución $s=\sqrt{2T}/q_1$, que da exactamente (1).
- Cómputo:
  - Con `constantes.py` sale $P=2018$, $\lceil P(P+1)/4\rceil=1018586$ y $85\cdot5625+6\cdot90000=1018125$. Coincide.
  - Con `modelo.py`, 1500 selecciones aleatorias de filas dan cero violaciones.
- Lean (`Rangos.lean` y `Erdos155.lean`). Es fiel al texto.
  - `Validas T filas` exige $d$ distintos, $0<d<2j$ y $j\le T$.
  - `Rangos.cotas` solo usa `Perfil` (dos reglas de Sidon con origen 0 y diferencias cruzadas distintas), $a(2j-1)\le h_j$, $b(2j-1)\le h_j$ y `triangular`.
  - `escalas` asume solo `fallos` ($N\,j$ es `Fallo` para $1\le j\le T$), `orden` (estrictamente decreciente, con $N\,1$ el último) y `largo : 4T ≤ F(N 1+3)+1`.
  - Deriva las cotas de las puntas de `extremos` (óptimo y `Limite`) y de `incremento`, que da $F(N\,j)+2j\le F(N\,1+3)$ mediante `dos_fallos`.
  - `escalasMitad` descarga `largo` con $T=(t+1)/2$ sin hipótesis sobre el primer fallo.
  - `tramos25y100` coincide con el ejemplo.
  - `Fallo n := 1 ≤ n ∧ F n + 2 ≤ F (n+3)` y `F` y `J` se definen mediante `Regla`/`Cabe` en $[0,N)$. Coinciden con las definiciones del README.
  - No hay `sorry`, `admit`, `native_decide` ni `axiom` en las fuentes (grep).
- Primer paso problemático, solo de redacción. En §3 se lee «`escalas` aplica la desigualdad bajo $4T\le F(N_1+3)+1$». Con la notación del texto, $N_1$ es el primer fallo. Lo que se asume es $4T\le F(N_t+3)+1=m+1$. La frase lo advierte («indexación invertida»), pero mezcla las dos notaciones.
- Corrección mínima: escribir «bajo $4T\le m+1$, con $m=F(N_t+3)$ (en Lean `F (N 1+3)`)».

## dos-escalas.md
- Enunciado. Sean $8\le C<16$ y $\rho>\max(C/(16-C),(C+4)/8)$. Si $a\to\infty$, $\rho a\le b\le t$, $h_a\le Ca^2$ y $h_b\le Cb^2$, entonces $b\ge[2(1-\sqrt{C/8-1})^2-o(1)]a^2$. Como consecuencia, los $j$ con $h_j\le9j^2$ se cubren con $\log\log t/\log2+O(1)$ intervalos $[u,2u)$.
- Veredicto: **CORRECTO**.
- Comprobaciones:
  - Caso $4b\le m+1$: tres subcasos ($a\le R$, falla la pendiente, se cumple la pendiente). La equivalencia $\rho>C/(16-C)\iff(\rho-1)/(\rho+1)>C/8-1$ es correcta.
  - Caso $4b>m+1$: he rederivado (6) de `tramos.md` por Cauchy y (5) por conteo de pares.
  - La elección $w=\lceil Aj^2\rceil$ da $mH/J=o(j)$ y $w(1-m^2/J)=o(j^2)$ solo con $F(M)\sim\sqrt M$.
  - Para $u>0$ queda $Cu^2\ge1-(1-2u)^2\Rightarrow u\ge4/(C+4)$, y $a/m\le1/(2\rho)<4/(C+4)$.
  - §3: la duplicación de $\log(u/2)$ y la uniformidad del umbral por contradicción.
- Cómputo: $2(1-\sqrt{1/8})^2=9/4-\sqrt2=0{,}835786$ y $\max(9/7,13/8)=1{,}625<2$, en `constantes.py`. Coincide.
- Discrepancias:
  - El README dice «separación al menos cuadrática entre sus tamaños». Es correcto, aunque vago: es el tamaño mayor el que es al menos una constante por el cuadrado del menor, y siempre con el mismo último fallo.
  - El diario (l. 217) dice que «usa H21». Hoy usa solo $F\sim\sqrt M$ y la varianza (6) de `tramos.md`, como registra la revisión.

## momentos.md
- Enunciado. Uniformemente en $M>H\ge3$, $\sum_{h\le H}d_M(h)^2/h^2\le\frac2{\log2}\log\log H+O(1)$, con $d_M(h)=F(M)-F(M-h)$. Consecuencias:
  - $\sum t_M(h)^2/h^2\le\log\log H/(2\log2)+O(1)$;
  - para una sucesión de Sidon infinita, la media cuadrática de $A(x)/\sqrt{x/\log x}$ en $dx/(x\log x)$ es $\le4/\log2$.
- Veredicto: **CORRECTO**.
- Comprobaciones:
  - (2) con presupuesto $\gamma u$: $\sum\|f_i\|^2\le n/W+\gamma$, Hardy y (3).
  - Iteración $L'=L/2+2\log L\in[L/2,4L/5]$ para $L\ge24$.
  - Las dos puntas reflejadas con $K\le M/2$ tienen marcas disjuntas, luego $\gamma=1$ y $p=2$. Además $d_M(h)\le A_i(h)$.
  - El cambio $h(h+1)\to h^2$ y la cola $h>K$ (con $H\le2K$) cuestan $O(1)$.
  - Para fallos, $2t_M(h)\le d_M(h)$.
- Cómputo: no hay programa.
- Reserva menor: en §3 se lee «en particular la cota del límite inferior de O'Bryant». La atribución no la he verificado (cita de `literature.md`), pero la deducción matemática propia es correcta. El README coincide: dice «$O(\log\log H)$ uniformemente en el punto final».

## frecuencia.md
- Enunciado. Si el complemento $D$ de $E\subset[3,X]$ cumple (2), con peso $\le\theta+o(1)$ en cada ventana $(\sqrt V,V]$, entonces $E$ tiene proporción $\ge1-\theta/\log2$ con peso $1/(n\log n)$ y $\ge2e^{-\theta}-1$ con peso $1/n$. Hay cuatro filas, entre ellas $h_j>Cj^2\log j$ con $\theta=C/4$, que exige $0<C<4\log2$.
- Veredicto: **CORRECTO**.
- Comprobaciones:
  - §1: la reordenación de pesos (cola $(Y,V]$ con $\log Y=e^{-\theta'}\log V$) y la suma geométrica de los $\log V$.
  - §2: (8) da $\sum_{\sqrt V\log V<j\le\lfloor V/2\rfloor}j/h_j\le\frac14+O(1/\log V)$. En $D$ se tiene $1/(j\log j)\le Cj/h_j$. Los tramos omitidos cuestan $O(\log\log V/\log V)$.
  - Filas 2 a 4: Hardy (3) de `momentos.md` con $W=\sqrt V\log V$, $U=\sqrt V(\log V)^2$, que da $\theta=1/(2B^2),2/B^2,4\gamma/B^2$.
- Cómputo: $2/\sqrt e-1=0{,}213061$, en `constantes.py`. Coincide con «21,3 %».
- Reserva: la comparación con el «corolario 2 de iis:2611.00077» (texto de un agente en una plataforma sin revisión humana) no la he verificado. La desigualdad $4g/B^2<2\sqrt{g\log2}/B\iff B>2\sqrt{g/\log2}$ es correcta respecto a la $\theta$ citada.
- Discrepancias: ninguna con el README.

## bandas.md
- Enunciado. En el modelo de dos listas ($a_1=1$, $b_1=2$, presupuesto conjunto $P(r)\le r$, recortes mixtos $C_s$) o de una lista ($P(r)\le\gamma r$), hay listas en bandas $\log k\in[\kappa2^r,2^r]$ para las que las proporciones de `frecuencia.md` no se pueden mejorar. Con $p=2$ y $u\downarrow\log2$ también son óptimos en el modelo $4\log2$ y $1/(4\log2)$.
- Veredicto: **CORRECTO CON RESERVAS**. El alcance es solo el modelo relajado, y el texto lo dice.
- Comprobaciones:
  - El presupuesto: $i<\sqrt D$ da $o(D)$ por superaditividad de $x^2\log x$. Entre $\sqrt D$ e $i\le D$ hay $\le(D+1)/(2ui\log i)$ opciones, con peso de las bandas $\le\lambda+o(1)$.
  - En el interior de banda, (3) $h_j\sim4uj^2\log j$ y (4) $d\sim K$, $t\sim K/2$.
  - La tabla de §4, fila por fila, incluido que el intervalo de $u$ no esté vacío.
  - Las proporciones límite $2(1-\kappa)$ y $\log((1-\varepsilon)/(\kappa+\varepsilon))/\log2$.
- Cómputo: `python3 -B bandas.py` (copia en `$TMPDIR`, 0,2 s) da 6392, 6618 y 8258. Coincide con lo afirmado.
- Reserva sobre el programa. `bandas.py` solo comprueba $P(D)\le D$ hasta $D=10^4$ (no faltan pares hasta ahí, pues $f'(3000)>10^4$) y los recortes para $s<300$. No certifica que esas listas concretas, que empiezan en $k=20$, cumplan el presupuesto para todo $D$. La prueba lo obtiene asintóticamente eliminando un tramo inicial no explícito. Es un control, no una verificación de la construcción. La revisión lo describe correctamente.
- Discrepancias: ninguna. El README y `active.md` hablan de óptimo «si se usa solo la cuenta acumulada». Sería más exacto decir «las constantes de las proporciones son óptimas en el modelo».

## raiz.md
- Enunciado. Para fallos $N_1<\dots<N_t$ y $r=\lceil\sqrt t\rceil$ se tiene $\max_{r\le j\le t}h_j/j^2\ge2\log t+c_*-o(1)$, con
  $$c_*=\tfrac72+2\log2-4v-e^{-4v}+4(\gamma_E-\tfrac54+\log2),\qquad v=\operatorname{arsinh}(1/\sqrt2).$$
  Vale también con $h_j-2$.
- Veredicto: **CORRECTO CON RESERVAS**. Depende de otro bloque.
- Comprobaciones:
  - $A_i(x)\ge r\sqrt x-2$ en $[4,U]$ con $j=\lfloor r\sqrt x/2\rfloor\ge r$.
  - (2): diagonal $32t$ y pares $\le64ar^2=16Cr^2$.
  - (3): las tres desigualdades de empalme y la concavidad desde 12.
  - $\Phi$ es lineal entre cuadrados y $S=2\lfloor y\rfloor+1$ es subgradiente. Al trasladar, el peso $S(x)-S(x+8)$ es $\ge0$ y nulo en $[0,4)$, con $\psi\ge-2$ fuera.
  - Integrales $10,24,10$ y el cambio $x=8\cosh^2y$ con $D^2=8e^{-2y}$.
  - El límite fraccionario $32\int_2^\infty\{y\}(1-\{y\})y^{-3}dy$ y el cierre $(I_1+I_2-16t/r^2)/8$.
- Dependencia. La reducción a $4t\le m+1$ usa la cota (2) de `tramos.md`, $F(M)-F(M-h)\le(1/\sqrt2+o(1))M^{1/4}$ para $h=o(M^{59/80})$, que se apoya en Baker–Harman–Pintz. Si esa cota fallara, el resultado quedaría con $T=\lceil t/2\rceil$ y otra constante. La revisión previa ya indicaba que bastan (4) y (6) de `tramos.md`. Las audito solo en lo que usa `dos-escalas`: (5) y (6) son correctas; la cota inferior de (4) es de otro bloque.
- Cómputo:
  - `constantes.py`: $c_*=2{,}262033179$; la serie desde $n=2$ da $0{,}020362845$, igual a $\gamma_E-5/4+\log2$; cada trozo cerrado coincide con Simpson a $10^{-12}$.
  - `raiz_finita.py`: la expresión de §3 menos $2\log t$ vale $2{,}26199$ ($t=10^4$) y $2{,}26203$ ($t=10^6$). Coincide.
  - `modelo.py`: en las listas de presupuesto el máximo queda siempre por encima, 4,17 a 5,30 sobre $2\log t$.
- Discrepancias: ninguna. El diario («aporta aproximadamente 0,08145») coincide con $4(\gamma_E-5/4+\log2)=0{,}08145$.

## cuadratica.md
- Enunciado. En el modelo de dos listas con presupuesto conjunto, que pueden repetir distancias, existen para cada $t$ listas con $\max_{\sqrt t\le j\le t}h_j/j^2\le2\log t+4\log2+4\gamma_E-2+o(1)$, con constante 3,081451. El coeficiente 2 es, por tanto, óptimo en la relajación.
- Veredicto: **CORRECTO**.
- Comprobaciones:
  - $Q_\infty(Y)=Y(\frac14\log Y+\frac12\gamma_E-\frac14)+O(\sqrt Y)$.
  - Pérdida por truncar $\ge(Y/(2d)-n)_+-1$, válida para $z=Y/(2n)\le\sqrt Y$.
  - $R(z)\le0$ (creciente hasta 1 y derivada $(z-2\lfloor z\rfloor)/(4z^2)\le0$).
  - Tres rangos de $Y$, con $Yn^{-1/5}\gg\sqrt Y$ si $Y\ge\sqrt n$.
  - $h_j=C_{2j-1}\le u(2j-1)^2$.
- Cómputo:
  - `python3 -B cuadratica.py` (copia en `$TMPDIR`, 0,1 s) da las longitudes 536, 11662, 229294 y 1000126 y los recuentos 240, 4032, 65280 y 261632, iguales a $n(n-1)$. Coincide con la revisión. El programa cuenta todos los pares, así que certifica el presupuesto para todo $D$ en esos cuatro $n$.
  - `constantes.py`: $4\log2+4\gamma_E-2=3{,}081451$ y la diferencia con $c_*$ es $0{,}8194<0{,}82$.
- Discrepancias: ninguna.

## bloques.md
- Enunciado. Para cualquier selección de $t$ fallos:
  - (1) Si $u\ge1$ y $2\cdot4^u\le t+1$, con $T=4^u$, entonces $(4u-1)^2T^2<6\sum_{i<u}4^ih_{T/2^i}$.
  - (2) Existe $i<u$ con $(4u-1)^2j_i^2<6u\,h_{j_i}$.
  - (3) Si $1\le D\le T$, $D^2\le S$, $2T\le t+1$ y $j_d=\min(T,\lfloor S/d\rfloor)$, existe $d\le D$ con $Y^2j_d^2<Zh_{j_d}$.
  - Ejemplo: si $t\ge127$, hay $j\in\{12,14,16,18,21,25,32,42,64\}$ con $h_j>9j^2$.
- Veredicto: **CORRECTO**.
- Comprobaciones:
  - $2Y=4uT-4^u+2^u$ y $2K\le3\sum4^ih$; (2) por contradicción.
  - Umbral $8u/3-4/3\sim(4/(3\log2))\log t$.
  - Validez de las filas de la hipérbola ($d\le j_d$).
  - Expansión asintótica $Y^2/Z=2\log t+4\gamma_E-3+o(1)$, rehecha a mano.
- Cómputo (`constantes.py`):
  - La identidad de $2Y$ se cumple para $u\le8$.
  - Tamaños $\{12,\dots,64\}$, $Y^2=314721$, $Z=34967$ y $Y^2-9Z=18$. Coincide.
  - $Y^2/Z-2\log t=-0{,}69114$ para $t=10^6$ y $10^8$, igual a $4\gamma_E-3$. Todos los tamaños son $\ge\lceil\sqrt t\rceil$.
- Lean (`Bloques.lean` y `Erdos155.lean`), qué prueba exactamente:
  - En `Bloques.lean`, `sumaBloques` y `existeRango` toman la desigualdad por filas como hipótesis (`cota`/`c`) para una $h:\mathbb N\to\mathbb N$ arbitraria. Son lemas combinatorios puros sobre las listas de filas.
  - La hipótesis se descarga en `Erdos155.lean`. `sumaGeometrica` y `separacionHiperbola` la obtienen de `escalasMitad` (es decir, de `Rangos.cotas` + `extremos` + `incremento`/`dos_fallos`) para filas válidas con $T=(t+1)/2$. La condición $4^u\le(t+1)/2$ o $T\le(t+1)/2$ sale de `ht`.
  - Por tanto, los teoremas finales `sumaGeometrica`, `separacionGeometrica`, `separacionHiperbola` y `tramos127` solo asumen que `N 1 > N 2 > … > N t` son todos `Fallo`, más la condición de tamaño ($1\le u$ y $2\cdot4^u\le t+1$; $1\le D\le T$, $D^2\le S$ y $2T\le t+1$; o $127\le t$).
  - Las conclusiones usan $h_j=$ `N 1 + 2 - N j`, que con la indexación invertida es exactamente $N_t-N_{t-j+1}+2$. `gasto` es $\sum_{i<u}4^ih(T/2^i)$, `cantidad` es $Y$ y `coste (·^2)` es $Z$.
  - Coinciden con (1), (2), (3) y el ejemplo de 127, incluido el sentido estricto $9j^2<h_j$.
  - Las interpretaciones asintóticas no están en Lean, y el texto lo dice.
- Discrepancias: el README dice «dos desigualdades enteras que dan el factor logarítmico». Es correcto si se añade que el factor sale de una lectura asintótica a mano, con coeficiente $4/(3\log2)\approx1{,}92$ en (2) y 2 en (3).

## Revisiones previas
- `2026-12-22-escalas.md`. Las objeciones están resueltas en el texto actual: el borde $4T=m+2$ queda excluido por $T\le\lfloor(m+1)/4\rfloor$, se usan umbral uniforme y Jensen, y la separación ya no usa primos. No he contrastado sus constantes numéricas de la iteración de `momentos.md` ($\sum1/L\le5/24$, etc.), que no se usan en el texto.
- `2026-12-22-bandas.md`. La objeción sobre $d(h)$ está resuelta con $H_{2j-2}=h_j-2$.
- `2026-12-22-raiz.md` y `2026-12-22-bloques.md`. No registran objeciones abiertas. Sus cifras coinciden con las mías.
- Todas son revisiones internas por subagente. El README las llama «revisión independiente».

## Resumen

| Archivo | Veredicto | Una línea |
|---|---|---|
| escalas.md | CORRECTO | (1)–(4) verificados paso a paso; sin violaciones en listas de presupuesto |
| rangos.md | CORRECTO | Desigualdad por filas y paso a pesos reales correctos; Lean fiel; §3 mezcla notaciones |
| dos-escalas.md | CORRECTO | Ambos casos correctos; la varianza (6) de tramos rederivada |
| momentos.md | CORRECTO | Hardy e iteración correctos; atribución a O'Bryant sin verificar |
| frecuencia.md | CORRECTO | Reordenación de pesos y cuatro filas correctas; comparación con iis:2611.00077 sin verificar |
| bandas.md | CORRECTO CON RESERVAS | Óptimo solo en el modelo; `bandas.py` es control finito ($D\le10^4$) |
| raiz.md | CORRECTO CON RESERVAS | $c_*=2{,}2620332$ confirmado; depende de la cota (2) de `tramos.md` (otro bloque) |
| cuadratica.md | CORRECTO | Construcción y $3{,}081451$ correctos; programa certifica $n\le512$ |
| bloques.md | CORRECTO | Cifras de 127 exactas; Lean prueba lo que el texto enmarca, sin hipótesis ocultas |

## Afirmaciones de README.md o research/active.md que habría que matizar
Ninguna es falsa. Propongo precisar las siguientes.
- README, «Separación logarítmica formalizada»: «Lean prueba dos desigualdades enteras que dan el factor logarítmico para cualquier lista de fallos». Añadir que el factor logarítmico sale de una lectura asintótica hecha a mano.
- README, «Varios tramos con el mismo final»: «Dos agrupaciones densas de tamaños muy distintos deben tener una separación al menos cuadrática entre sus tamaños». Mejor: «el mayor tamaño es al menos $c\,a^2$ si $h\le Cj^2$ en ambos y comparten el último fallo».
- README, «Cota cuadrática»: «se obtiene $h_j/j^2\ge2\log t+2{,}262033\ldots-o(1)$». Conviene indicar que depende de la cota de incrementos de `tramos.md` (Baker–Harman–Pintz) para descartar el solapamiento.
- `research/active.md`: «La frecuencia de los tramos dispersos es óptima si se usa solo la cuenta acumulada de diferencias». Mejor: «las constantes de las proporciones son óptimas en el modelo de cuenta acumulada».
- README, en todo el bloque: «Revisión independiente». Son revisiones internas por subagente. AGENTS.md pide no presentarlas como revisión por pares.
- Fuera del README: en `rangos.md` §3, escribir $4T\le m+1$ con $m=F(N_t+3)$ en lugar de «$4T\le F(N_1+3)+1$».
