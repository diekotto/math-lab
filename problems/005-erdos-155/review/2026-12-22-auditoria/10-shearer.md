# Bloque programa de Shearer y límite de Kløve

Auditoría del 22 de diciembre de 2026. `P = problems/005-erdos-155`. Todos los comandos se ejecutan desde `P`. Los scripts propios están en `P/experiments/auditoria/10-shearer/`, usan solo la biblioteca estándar y no modifican nada. Los programas del repositorio se ejecutaron en copias bajo `$TMPDIR/aud10`.

| Script propio | Qué contrasta | Comando | Tiempo |
|---|---|---|---|
| `minimo_malla.cpp` + `malla_independiente.py` | certificados de `malla.md` con otro enumerador y aritmética exacta | `python3 -B experiments/auditoria/10-shearer/malla_independiente.py` | 3,5 s |
| `frecuencias_contraste.py` | constantes de `frecuencias.md` y `comparacion.md` (Decimal, 60 cifras, y Fraction) | `python3 -B experiments/auditoria/10-shearer/frecuencias_contraste.py` | 9 s |
| `programa_shearer.py` | valor numérico de $L_\infty(n)$ y $L_1(n)$ (cotas primal y dual en coma flotante) | `python3 -B experiments/auditoria/10-shearer/programa_shearer.py 40 3 1` · `... 70 50 10` · `... 80 80` | 8 s · 55 s · unos 2 min |

Fuentes cotejadas en primaria: Shearer, EJC 6 (1999) R31, ecuaciones (1)–(4) y observación 2. Ma y Yi, arXiv:2608.13739v1: teoremas 1.1 y 3.1, §5 y §6. Kahn en la forma del lema 2.3 de Liu y Shangguan, arXiv:2401.00733v2. Gould y Kelly, arXiv:2511.11375v1, teoremas 1.6 y 1.7. Chee y Colbourn, arXiv:0712.2553, en un OCR deficiente. **No pude leer Kløve 1988**: academia.edu devuelve 403 y no encontré otra copia ni cita secundaria de su pregunta.

## shearer.md
- **Enunciado.** $L_I(n)$ es el óptimo del programa de Shearer, ecuaciones (2) y (4), dividido por $I$. Se afirma que $L_I(n)=n^2-\frac{4\sqrt2}{3}n^{3/2}+\frac{59}{36}n+O(n^{3/4})$ uniformemente en $I\le\infty$. También se afirma la familia de certificados (3), la comparación con Ma y Yi y el desarrollo de $1-\binom n2/L_\infty(n)$.
- **Veredicto: CORRECTO CON RESERVAS** para las partes elementales. El teorema (2) depende de los tres archivos siguientes; véase su veredicto.
  - Correcto. El programa (1) coincide con (2) y (4) de Shearer. Lo he cotejado en la fuente: la fila (4) equivale a $\sum(m-X)\ge n(n-1)/2$. La reducción a una lista es correcta: promediado por convexidad, interpolación entre múltiplos de $I$ con lado derecho convexo y paso a $\epsilon=0$. También lo son las reducciones (5)→(1), (6) y (7). Comprobé el álgebra de (6) con $h=(k+1/2)/n$ y de (7) con $h=k/n$.
  - Correcta la cota (3). Comprobé la igualdad de las sumas de rangos complementarios, la cuenta $m=nr-Q$, el resultado $(m^2+Q^2)/(2Q)+(m-Q)/(2IQ)$ y la identidad $(n-4)(n-6)/4$ para $r=3$.
  - Correcto el desarrollo de la fracción descubierta: $c^2-59/36=23/12$ da $-11/(24n)$, y con $16/9$ da $-7/(18n)$. También son correctos los datos de la medida de referencia: la masa de $\eta$ es $1/3$, la densidad es $e^x/2$ en $(0,1)$, $\int K=1$ y $M=m_\sigma^2/(\sqrt S+2\sqrt2/3)^2$.
  - Sin verificar. No he leído la atribución a Meyer y Jaumard (She99-A y su teorema 1), ni la identidad (5.3) de Cintioli, ni el lema 8.3 de Chen. Las tomo como citas sin comprobar.
- **Cómputo.** `python3 -B comparacion.py`, copia en `$TMPDIR`, 0,02 s. Los valores $3,6,10,91/6,179/8,307/10,649/16,415/8$ coinciden con la tabla de `comparacion.md`. `programa_shearer.py` los reproduce de forma independiente, con cotas primal y dual iguales hasta $10^{-6}$.
- **Discrepancias.** El README dice «vale … uniformemente», sin indicar que la prueba no tiene más revisión que la interna de agentes. El diario la registra como «Nivel 1 · H44», pero el nivel 1 exige que otra persona pueda comprobarla. No hay verificación humana ni formal.

## programa-inferior.md
- **Enunciado.** Si $X$ son $n$ marcas reales distintas en $[0,S]$ con $E_h(X)\le n(h^2+h)$ para todo $h\ge0$, entonces $S\ge n-\frac43\sqrt{2n}+\frac{59}{36}-o(1)$.
- **Veredicto: CORRECTO CON RESERVAS.** La estructura es coherente y no he encontrado ningún paso falso. No he hecho una verificación línea a línea de los límites.
  - Lo que he comprobado:
    - el promedio $4t\,dt$ reproduce $K$, y el término cruzado se anula porque $K_W*\sigma$ es constante y $\Delta$ tiene masa nula;
    - (3) da $S\ge(\sqrt n-2\sqrt2/3)^2-o(1)$, y por tanto $n-M=B-8/9+o(1)$;
    - el centro aporta $1/4$ por el recuento entero frente a $i+1/2$;
    - cada punta aporta $\int(1-H_e)^2$, con dos bandas de peso $1/4$ cada una y $\sum\omega\to2$;
    - $\sum_e\int g_e(1-H_e)=1$ y Cauchy dan $\ge1/2$, la cota $\sum\int g_e^2\le2$ sale de (1) restringido a las zonas extremas, y la suma de los aportes es $8/9+1/4+1/2=59/36$;
    - las regiones de inicio son disjuntas.
  - Las reservas son tres. Primero, los pasos de compacidad y de intercambio de límites de §3 y §5 están solo esbozados. Segundo, la omisión de $P(y+h_i)$ depende de $V_h\ge\int_0^{(1-\delta/2)W}P^2$, que es correcta pero se toca con muy poco margen. Tercero, la cuadratura $O(1)$ y la regla «error $o(n)$» dependen de que la masa de $|\Delta|$ fuera del centro sea $o(n)$. Esto último está justificado.
- **Cómputo, solo evidencia.** En la tabla, $c(n)=(L_\infty(n)-n^2+\frac{4\sqrt2}3n^{3/2})/n$. Cada valor es óptimo hasta $10^{-6}$, porque el punto factible y la cota dual coinciden.

  | $n$ | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
  |---|---|---|---|---|---|---|---|---|
  | $c(n)$ | 1,1503 | 1,1548 | 1,1822 | 1,1911 | 1,2035 | 1,2172 | 1,2271 | 1,2344 |

  En $n=80$ el déficit frente a $59/36$ es $0{,}40\approx1{,}21\,n^{-1/4}$, y el cociente déficit$/n^{-1/4}$ crece despacio de 0,87 a 1,21. Un ajuste $a+bn^{-p}$ con $40\le n\le80$ extrapola $a=1{,}47$ si $p=1/4$, $a=1{,}34$ si $p=1/2$ y $a=1{,}72$ si $p=1/8$. Los datos son **compatibles** con $59/36$, pero **no lo confirman**. Con resto puro $n^{-1/4}$ la extrapolación queda por debajo de $59/36$. Es un aviso, no una refutación. La ejecución con $n=100$ no terminó en más de 20 minutos y la detuve.
- **Discrepancias.** Ninguna de contenido.
- **Corrección mínima.** Declarar en el README que la prueba es analítica y solo tiene revisión interna, y citar esta tabla como control numérico no concluyente.

## programa-superior.md
- **Enunciado.** Para $u\in(1/2,3/5)$ fijo existen $n$ marcas reales que cumplen (6) y (7) de la reducción con diámetro $\widehat S=(\sqrt n-2\sqrt2/3)^2-\frac14+2u+o(1)$. Al hacer $u\downarrow1/2$, el término lineal es $59/36$ para todo $I$.
- **Veredicto: CORRECTO CON RESERVAS / NO VERIFICADO en detalle.**
  - El balance es coherente. Los átomos repartidos en exponencial de media $u$ ganan $u(1-e^{-h/u})$ en energía, y las correcciones $\nu$ cuestan $4a=1/4$. El redondeo por cuantiles cuesta $\{\lambda h\}(1-\{\lambda h\})\le1/4$, que es la misma cuarta parte que usa la cota inferior. El margen $-c_u n$ absorbe $h\le RW$ en (6). La aritmética $8/9-1/4+1=59/36$ es correcta.
  - El testigo cumple (6), con $\epsilon=1$, que es la restricción de distancias más fuerte, y (7), con $\epsilon=0$, la más fuerte de complementos. Por eso vale para todo $I$; esta lógica es correcta.
  - No he reconstruido numéricamente la construcción, cuya renovación y cuantiles requieren bastante código. Las estimaciones (2) a (5) de energía de las correcciones, cuantiles y cotas de $1/f_n$ las he leído y son verosímiles, pero no las he comprobado.
- **Cómputo.** No hay programa. Los valores numéricos de $L_\infty$ y $L_1$ están por debajo de la expansión principal, lo que es compatible con esta cota superior aunque no la pone a prueba.
- **Corrección mínima.** Ninguna de contenido. Falta verificación humana.

## resto.md
- **Enunciado.** El mismo desarrollo con error $O(n^{3/4})$ y constante absoluta, uniformemente en $I$ y con o sin complementos.
- **Veredicto: NO VERIFICADO** en sus estimaciones.
  - Hay pasos comprobados. $h_*\in[W/2,3W/4]$ con $V_{h_*}=O(W^2)$ sale de (3). El recuento $O(W)$ por intervalo da $O(W^{3/2})$ de masa en las zonas extremas. La linealización $Z^2\ge2e^{-2y}Z-e^{-4y}$ da $3/4-\int e^{-2y}d\mu_e$ por punta, y con la cota de la transformada queda $3/2-1$. La escala $n\cdot W^{-1/2}=n^{3/4}$ es correcta.
  - No he verificado (3) con su suma de exponenciales trasladadas, las constantes del punto 2 de la cota superior ni la elección ordenada de $R$, luego $C$ y después $n$.
- **Cómputo.** Véase la tabla de `programa-inferior.md`. Con $C\approx1{,}2$ los datos caben en el error $O(n^{3/4})$, pero el déficit relativo a $n^{-1/4}$ no se ha estabilizado hasta $n=80$.
- **Discrepancias.** La hoja de ruta marca «Resto de orden tres cuartos» como hito `[x]`, que equivale a comprobado. No lo está fuera de la revisión interna.

## limite.md
- **Enunciado.** Para $n\ge3$ fijo existe $\alpha_n>0$ con $B_n(U)/U\to\alpha_n$, y $M(I,n-1)/I\to1/\alpha_n$. Además $V_K/(K+1)\le\alpha_n\le V_K/K$, con $V_K$ un programa lineal racional, y $\alpha_n=\sup_I I/M(I,n-1)$, es decir, $B_n(U)\le\alpha_nU$ para todo $U$.
- **Veredicto: CORRECTO**, condicionado al teorema de Kahn, que es un resultado publicado, y, solo en el caso $3\le n\le5$ de (2), al teorema 1.1 de Ma y Yi, que es un preprint.
  - §2, redondeo común. Correcto. La ley de la diferencia redondeada es $p_j(Kd/U)$, las cargas son $Ub_j/K+O(1)$ y las marcas caen en $\{0,\dots,K\}$.
  - §3. Correcto. La ley triangular da carga $\le\sum_jp_j=1$, gracias a la media capacidad en 0 y a que en $K$ basta capacidad 1. La cota de peso conjunto de dos vértices es $O_n(1/m)$, con el argumento del bosque y $\sum x_a\le2$.
  - **Kahn con sus hipótesis.** Lo cotejé con el lema 2.3 de Liu y Shangguan: hipergrafo $l$-acotado, $f:E\to[0,1]$ con carga $\le1$ por vértice y $\alpha(f)=\max_{x\ne y}\sum_{e\ni x,y}f(e)<\sigma(l,\epsilon)$. Aquí $l=s$ es fijo, los pesos son $\le1$ porque la carga es $\le1$, y $\alpha=O_n(1/m)\to0$. Todas las hipótesis se cumplen.
  - (5), el caso con una distancia omitida. Correcto. Comprobé $s/2<\ell<s$ y $sx>1$; la lista añadida respeta las capacidades con fila $K=U$ de capacidad 1. El caso perfecto con el núcleo de Dirichlet en $\theta=3\pi/(2U+1)$ también es correcto: da $2U/(n-1)-1-1/\sin(3\pi/(4U+2))<0$ para $n\ge6$, porque $4/(3\pi)>2/5$. El teorema 1.1 de Ma y Yi dice $P_t(U)=U-o(U)$ si y solo si $3\le t\le5$, y de ahí sale $\alpha_n=1/s$ para $n\le5$. Lo leí en la fuente.
  - §5, forma continua. Solo esbozada, sin comprobar en detalle, y no se usa en otras afirmaciones del bloque.
- **Pregunta de Kløve: NO VERIFICADA.** El repositorio se apoya en un OCR de academia.edu de Kløve 1988, p. 357, que `literature.md` reconoce defectuoso. No he podido acceder a él. Las otras fuentes no dicen lo mismo:
  - Ma y Yi no formulan esa pregunta. La suya está en §6 y es comparar con el programa límite de Shearer o usar varias frecuencias.
  - Chee y Colbourn, IEEE IT 43 (1997), atribuyen al teorema 6 de Kløve que «para $k$ fijo, $\lim m(n,k)/(nk^2)$ existe y vale uno». Para $J=2$ ese valor sería $3/4$, de modo que la atribución es incoherente, como ya anota `literature.md`.

  Si la pregunta de Kløve es la existencia de $\lim_{I\to\infty}M(I,J)/I$ con $J=n-1$ fijo, el límite de `limite.md` es exactamente ese, porque coinciden la notación, el *scope* y las reglas con todas las diferencias internas distintas. Pero esto no se ha cotejado con el original.
- **Discrepancias.** El README afirma «El límite que preguntó Kløve existe» como hecho. La existencia está demostrada; la atribución de la pregunta no está verificada.
- **Corrección mínima.** Escribir «El límite $\lim_I M(I,n-1)/I$ existe; según una lectura OCR de Kløve (1988, p. 357), pendiente de cotejo, es la pregunta que dejó abierta», y dejar como tarea conseguir una copia legible del artículo.

## limite-error.md
- **Enunciado.** $B_n(U)=\alpha_nU+O_{n,\epsilon}(U^{1-2/(n+3)+\epsilon})$, y lo análogo para $M(I,n-1)$.
- **Veredicto: CORRECTO CON RESERVAS.** Depende del teorema 1.6 de Gould y Kelly, que es un preprint v1 de 2025 sin revisión que me conste.
  - He cotejado el enunciado exacto en la fuente. Pide un hipergrafo bipartito $(k+1)$-acotado, $\deg(y)\le D$, $C_j\le D_j$ no creciente para $2\le j\le k+1$, la condición $1\le B\le\min(\sqrt{D/D_2},\min_{4\le j\le k+1}(D/D_j)^{1/(j-1)})$ (el índice $j=3$ queda fuera, como usa la prueba) y $\deg(x)\ge(1+B^{-1+\gamma}\log^AD)D$, con la jerarquía $1/D\ll1/A\ll\gamma\ll1/k$.
  - Las hipótesis se cumplen:
    - el rango es $s+1$;
    - para los conjuntos de vértices de $Y$ del mismo color, $C_j\le C_nDm^{1-r_j}$ por (1); los conjuntos mixtos tienen codegree $\le1$;
    - $D_{s+1}=1$;
    - $D_j$ es monótono porque $r_j$ es no decreciente;
    - $(r-1)/(j-1)\ge2/(r+2)\ge2/(n+1)$, porque $j\le r(r+1)/2$ y $r_j\le n-1$;
    - para $j=2$, $2/(n+1)\le1/2$.
  - Las pérdidas $U/K$, $U\cdot B^{-1+\gamma}$ y el redondeo $U^{-2}$ dan el exponente.
  - El paso «$m\,V_K\ge mK\alpha_n$» usa $\alpha_n\le V_K/K$, que es correcto.
- **Cómputo.** No aplica.
- **Discrepancias.** Ninguna.

## malla.md
- **Enunciado.**
  - Para todo $U$: $\lambda_6(U)\ge1565533/69999979\,(>0{,}022364)$ y $\lambda_7(U)\ge1577801/24999995\,(>0{,}063112)$, incluso con la corrección positiva $c/U$ para $U\ge s$.
  - En el límite: $\lim\lambda_6\le3478316242/118333333357\,(<0{,}029395)$ y $\lim\lambda_7\le7095609197/101428571459\,(<0{,}069957)$.
- **Veredicto: CORRECTO**, verificado de forma independiente.
  - La cota inferior para todo $U$ tiene una prueba directa que no necesita Kahn y que he verificado. Con el redondeo común, el coste esperado de un par a distancia $d$ es $q(d/U)$, y como las distancias son distintas y $q\ge0$ resulta $mB_n(U)\le\sum_{d\le U}q(d/U)$. La identidad trapezoidal con el término $70\Delta_jr_j(1-r_j)/(2U)$ también es correcta.
  - La cota superior del límite usa la construcción de Kahn. Su condición estricta $\alpha_n>P/(71L)$ es correcta: las holguras $L-C_j$ son $(1,2,4,2,1)$ y $(6,3,3,5,3,3)$, y bastan para añadir $1/6$ en unidades brutas.
- **Cómputo.**
  - `python3 -B malla.py`, copia en `$TMPDIR`, 1,6 s. Coincide en las 5 cifras de cada fila de la tabla y en las cuatro fracciones.
  - El contraste independiente, `malla_independiente.py`, usa un enumerador de odómetro distinto que recalcula los 15 o 21 pares en 64 bits. Da $17259390$ y $218618940$ listas, mínimos $9999997$ y $9999998$ con testigos $(0,0,19,44,55,66)$ y $(0,0,12,40,41,61,67)$, $P$ y $L$ idénticos, y las cuatro fracciones exactas iguales.
  - La fórmula cerrada coincide con la suma exacta $\sum q(d/U)$, y $\lambda_n(U)\ge$ cota $+c/U$ para todo $U\in[s,400)\cup\{997,1000,4096,9999\}$. Las correcciones $6734800/(9999997U)$ y $32117925/(39999992U)$ y los valores $(E,D)$ coinciden.
- **Discrepancias.** Ninguna. La afirmación del README «más del 2,2364 % o del 6,3112 %» es exacta y vale para todo $U$. Las comparaciones con Ma y Yi ($c_6^F=0{,}021542$, $11/179=0{,}061453$), con Shearer y con $d_n$ se cumplen.

## frecuencias.md
- **Enunciado.** En el modelo agregado, que solo usa (1) para todo $\theta$, $D\subseteq[1,U]$ y la divisibilidad, el mínimo de la fracción omitida tiende a $d_n$, la raíz de $\min_vF_n(v,d)=0$, con $0{,}0215525621<d_6<0{,}0215525622$ y $0{,}0609082735<d_7<0{,}0609082736$. Una sola frecuencia lo alcanza. El documento afirma además (3), que $m_U=Td_n+\beta+O(1/U)$, y que para diámetros grandes hay un óptimo con un bloque de huecos.
- **Veredicto: CORRECTO** para §§1–3 y **CORRECTO CON RESERVAS** para §§4–5.
  - §2 es correcta. El intervalo centrado en $\pi/v$ contiene los menores cosenos porque $-\cos(dv/2)<\cos(4{,}5)$.
  - La cota de $G''$ en $[3{,}45;5{,}9]$ se cumple: $-\sin x\ge0{,}303$ frente a $d(2a_++a_+^2x)\le0{,}281$, con poco margen pero válido.
  - En §4 comprobé la suma geométrica de la cota inferior. El resto de §4 y §5 solo lo he leído.
- **Cómputo.** `frecuencias_contraste.py`:
  - $d_6=0{,}021552562109\ldots$ y $d_7=0{,}060908273502\ldots$, ambos dentro de sus intervalos;
  - la tabla de $10^{12}F$ da $-32{,}5/326{,}4$ y $-7{,}46/362{,}8$, dentro de los rangos indicados;
  - $|F_v(a,d^+)|<4\cdot10^{-9}$;
  - $\min_vF$ es negativo con $d^-$ y positivo con $d^+$;
  - $G(x)/x>0$ en una malla de paso $1/200$ en $(0,70]$, con mínimo $\sim10^{-7}$ junto al cero doble $v_n$;
  - $d_n>c_n^F$, aunque solo por $1{,}05\cdot10^{-5}$ en $n=6$ y $2{,}3\cdot10^{-4}$ en $n=7$.
- **Discrepancias.** El README dice «Para tamaños grandes hay un óptimo … con un solo bloque». La §5 lo prueba para **diámetros** $U$ grandes, con $n\in\{6,7\}$ fijo. «Tamaños» es ambiguo y sugiere número de marcas.
- **Corrección mínima.** Cambiar «tamaños grandes» por «diámetros grandes».

## comparacion.md
- **Enunciado.** Valores exactos de $L_\infty(n)$ para $3\le n\le10$. Fourier gana a Shearer en $n=6$, y Shearer gana desde $n=7$, para todo $n$.
- **Veredicto: CORRECTO.**
  - El script es un certificado exacto completo. El primal se comprueba con sumas de los $k$ menores y los $k$ mayores. El dual usa coeficientes iguales por hueco, de donde $BL\ge A$.
  - Las diferencias $81/179000$, $637/736800$, $1537/227150$ y $3411/265600$ son exactas.
  - Comprobé la identidad $(139t^2+902t+615)/200$ y la reducción algebraica a $\Lambda(2-\gamma)\ge n(n-2)$.
  - $14/33<\gamma_0=0{,}4344672564<87/200$.
- **Cómputo.** `comparacion.py` coincide. Los valores de `programa_shearer.py` son independientes y coinciden.
- **Discrepancias.** Ninguna.

## Revisiones previas
Las leí después de formar mi juicio. En malla, límite y frecuencias, las objeciones registradas, como el recorte $W^{3/2}$ y la lista con dos valores para $\sup I/M$, sí están incorporadas al texto actual. Las cifras del segundo revisor de malla coinciden con las mías; él informa de 18 minimizadores en $n=7$, y mi testigo es otro de ellos. Pero todas son revisiones internas entre agentes: ninguna equivale a verificación humana. `review/2026-12-22-limite.md` dice «El revisor confirmó la pregunta de Kløve», sin indicar la fuente legible que usó.

## Resumen

| Archivo | Veredicto | Una línea |
|---|---|---|
| shearer.md | CORRECTO CON RESERVAS | Reducción, certificados (3) y desarrollo de $\lambda$ correctos; el teorema depende de inferior, superior y resto. |
| programa-inferior.md | CORRECTO CON RESERVAS | Balance $8/9+1/4+1/2$ coherente; límites esbozados; la numérica hasta $n=80$ ni confirma ni refuta $59/36$. |
| programa-superior.md | CORRECTO CON RESERVAS | Balance coherente y válido para todo $I$; estimaciones de energía no comprobadas en detalle. |
| resto.md | NO VERIFICADO | Esquema verosímil; constantes y uniformidad sin comprobar. |
| limite.md | CORRECTO | Kahn con sus hipótesis; (2) depende de Ma–Yi 1.1 para $n\le5$; atribución a Kløve no verificada. |
| limite-error.md | CORRECTO CON RESERVAS | Hipótesis de Gould–Kelly 1.6 comprobadas; depende de un preprint. |
| malla.md | CORRECTO | Certificados reproducidos con enumerador y aritmética exacta independientes; cota para todo $U$ sin Kahn. |
| frecuencias.md | CORRECTO (§§1–3) / CON RESERVAS (§§4–5) | Constantes $d_6,d_7$ reproducidas a 60 cifras. |
| comparacion.md | CORRECTO | Certificado exacto primal y dual; contrastado con otro resolutor. |

## Afirmaciones que habría que rebajar o precisar
1. README: «el programa de Shearer dividido por $I$ vale $n^2-(4\sqrt2/3)n^{3/2}+(59/36)n+O(n^{3/4})$ uniformemente». Añadir que es una prueba analítica con revisión solo interna y sin verificar. Los valores numéricos hasta $n=80$ ($c(80)=1{,}234$) son compatibles con ella pero no la confirman. El resto $O(n^{3/4})$ está todavía menos comprobado.
2. README: «fijan una distancia de al menos $(5/36-o(1))n$ hasta la cota para las reglas enteras». Depende además de la cota $16/9$ de `traslaciones.md`, que está fuera de este bloque, y hereda las reservas del punto 1.
3. README: «El límite que preguntó Kløve existe». La existencia del límite está bien demostrada. La atribución de la pregunta descansa en un OCR no cotejado. Escribir «el límite $\lim_I M(I,n-1)/I$, que según una lectura OCR de Kløve (1988, p. 357) quedó abierto».
4. README: «Para tamaños grandes hay un óptimo de ese modelo con un solo bloque de huecos». Debe decir «diámetros grandes»; la prueba de §5 es la parte menos revisada.
5. `research/active.md`: «El programa de Shearer tiene término lineal $59/36$ … Esto cuantifica lo que se pierde respecto de la cota $16/9$». Misma rebaja que en los puntos 1 y 2.
6. `research/active.md`: «se obtiene la existencia y aproximación del límite preguntado por Kløve». Misma precisión que en el punto 3.
7. Diario («Nivel 1 · H44», «Nivel 1 · H46 y H47») y `roadmap.md` (hitos `[x]` de «Tres términos», «Resto de orden tres cuartos» y «límite de Kløve»). El nivel 1 exige que otra persona lo compruebe. Quedan acreditados a nivel 1 por cómputo reproducible los certificados de `malla.md` y `comparacion.md`, las constantes de `frecuencias.md` y la prueba de `limite.md`. El desarrollo con $59/36$ y el resto $O(n^{3/4})$ deberían marcarse como pendientes de verificación humana.
