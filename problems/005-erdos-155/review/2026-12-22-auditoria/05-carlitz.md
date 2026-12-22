# Bloque familia de grado creciente (Carlitz) y seis marcas

Auditoría del 22 de diciembre de 2026 sobre `de30c06`. No he modificado ningún archivo previo del repositorio. Los programas existentes se ejecutaron desde copias en `$TMPDIR/aud05` con `python3 -B experiments/<x>.py` (Python 3.15, un hilo). Mis tres contrastes están en `problems/005-erdos-155/experiments/auditoria/05-carlitz/` y se ejecutan desde esa carpeta:

    python3 -B constantes_grande.py        # 0,4 s
    python3 -B seis_marcas_contraste.py    # 6,6 s
    python3 -B rotaciones_contraste.py     # 0,04 s

Primero he revisado las pruebas paso a paso y después he leído las revisiones de `review/`.

## carlitz.md
- **Enunciado.** $P\in\mathbb F_2[T]$ es irreducible de grado $b\ge3$, con $P'(1)=1$ y con $T$ y $T+1$ primitivos módulo $P$. Para $M=P(T+1)^2$, la curva $X$ de $K(\lambda,\theta)$ es geométricamente irreducible, tiene grupo de Galois cíclico de orden $d=2\ell$ generado por $T$ y el infinito se descompone en $d$ puntos racionales. Además $\gcd(D,(X^d-1)/(X^2-1))=1$ para la transformada de valoraciones $D$, y se cumplen los productos (5).
- **Veredicto: CORRECTO.** He comprobado cada paso. (1) es la congruencia estándar de Carlitz. Los dos polinomios son de Eisenstein. Se cumple $P\equiv T \bmod (T+1)^2$. Los grados $(n-i)2^i$ se comprueban para $C_{T^2}$. Hensel da $\nu(C_a\zeta)=n-2-\deg a$. El orden en 1 cuadra así: el lado derecho de (3) tiene orden $-1+d+2=d+1$ y el carácter principal aporta 2. Por eso cada uno de los $d-1$ caracteres no principales tiene un cero simple, porque $L_\chi(1)=0$. También se cumplen $U=1/(T+1)$, $\theta=y/U$, $\tau:y\mapsto y+1$, $f(UZ)=UC_T(Z)$ y $P(f)(y)=P(1)y+P'(1)$. Los productos (5) salen bien.
- **Cómputo.** No cita ningún programa.
- **Discrepancias.** Ninguna.

## paso.md
- **Enunciado.** Fijados $b$ y $P$, hay una progresión infinita $k\equiv b+1 \pmod{2b}$ tal que para $k$ grande existe un punto $x$ con $F_Qx=\tau x$, $\beta(x)$ de orden $v=Q^d-1$ y sin ceros de $W_{\alpha,j}$ para $|j|\le Q^{1/3}$.
- **Veredicto: CORRECTO CON RESERVAS.** La sección 1 es correcta. Las condiciones $u_p\mid k$ y $k\equiv b+1 \pmod{2b}$ son compatibles. El orden de $Q$ divide a una potencia de $b$ y a $d$, que son coprimos, así que $Q\equiv1$. En los lugares con $y=0$ se obtiene $\nu(B)\equiv2^b-Q$, y $2^bQ\equiv2 \pmod{2^{2b}-1}$. He verificado a mano que $B(\tau^{-1}F_Qx)=B\,\beta_{d-1}^v$ y que $\Phi^d=F_Q^d$. De ahí sale $A^d=1$, así que $A$ es un automorfismo aunque esté escrito con $Z^{Q^{d-1}}$. El recuento es la cota de Weil para la torsión de la cubierta por $A$. **Reserva:** el descenso «por matriz de conjugados» es un esbozo de un hecho estándar: para un automorfismo $A$ de orden finito definido sobre $\mathbb F_Q$, los puntos fijos de $A\circ F_Q$ cumplen la cota de Weil. Convendría citarlo. El caso $W_{2,1}=r$ es correcto.
- **Cómputo.** No hay ningún programa específico.
- **Discrepancias.** Ninguna.
- **Corrección mínima.** Citar el resultado de torsiones de curvas, o la fórmula de Lefschetz para $A F_Q$, en vez del esbozo con coordenadas.

## grado.md
- **Enunciado.** Existe una sucesión, con $Q=2^k\to\infty$ y $\ell$ impar $\to\infty$, de copias de Bose–Chowla de periodo $v=q^2-1$, donde $q=Q^\ell$, con las marcas $0,1,Q^2,L-Q-1,L-2,L$ y sin otras marcas a distancia $\le Q^{1/3}$ de $0$ y de $L-2$. Además $m\sim q$ y $L\sim m^2$. De los cortes «borrar una marca interior y trasladar el prefijo a $P>L$», solo pueden dar una regla de Sidon de diámetro $\le L-3$ los $\le Q^2+Q=m^{o(1)}$ pares de los dos extremos. Entre ellos hay como mucho $\sqrt2Q+\sqrt{2Q}+2$ válidos.
- **Veredicto: CORRECTO CON RESERVAS.** He comprobado lo siguiente.
  - La existencia de $\rho$: $\sum1/r=o(1)$ y la traza da $P'(1)=1$.
  - $z,z^{Q^2}\in S$ y la equivalencia de $f(z^Q)=z$ con la marca $L-Q-1$. Me sale $\operatorname{Tr}(Uz/z^Q)=\operatorname{Tr}(z)^Q+\operatorname{Tr}(1)+\operatorname{Tr}(U)=1$.
  - La norma, en la forma $N(\beta)=(y+1)^{\ell+1}/y=y^{A_0Q-1}$.
  - Las tres congruencias y la fórmula exacta (2) para $s/v$.
  - Los rangos de $j$ en los dos cortes extremos.
  - La cota de los válidos por la cuenta de diferencias.

  **Reservas.**
  - Para los cortes con dos o más marcas por lado, la prueba remite a [cortes.md] y [cadenas.md], que quedan fuera de este bloque. La versión cuantitativa de grande.md §2 (Wan, módulo de grado ≤5) sí es uniforme y basta.
  - Para la frase «la misma cuenta de ternas impide…» hay que tomar la versión de una sola marca trasladada. Funciona: $x=L+j$ y las ternas en $[0{,}78;0{,}98]$ quedan en el bloque conservado.
  - Todo depende de paso.md.
- **Cómputo.** No cita ningún programa propio. El ejemplo de $b=3$ está en grande.md.
- **Discrepancias.** El README dice «Revisión independiente», pero `review/2026-12-22-grado.md` dice «Dos revisores internos». Debería decir «revisión interna».

## grande.md
- **Enunciado.** Para $Q=2^{10}$, $q=2^{70}$ y los datos $y,r,\beta,L$ dados, la regla $A=D\cap[0,L]$ tiene $m>10^{21}$ marcas y $L<1{,}018m^2$. Ningún corte del tipo indicado (con $P>L$) da una regla de diámetro $\le L-3$. Si $B$ es Sidon, tiene $m-1$ marcas, diámetro $\le L-3$ y contiene un residuo ajeno a $D$ (en cualquier posición), entonces $|A\setminus B|>3q/25$. El ejemplo **no** es óptimo.
- **Veredicto: CORRECTO CON RESERVAS.**
- **Cómo se verifica algo de este tamaño.** Solo se calcula una parte finita pequeña:
  1. El cuerpo $\mathbb F_{2^{140}}$ y la primitividad de $\beta$. Se factoriza por completo $v=2^{140}-1$ en 16 primos con división de prueba, y se comprueba que $\beta^v=1$ y $\beta^{v/p}\ne1$. El orden $v$ prueba a la vez que el anillo es un cuerpo.
  2. $y^Q=y+1$, $r\in\mathbb F_q$, $f(r^Q)=r$, $P(f)(r)=0$ y $\beta^{L-2}=y$ con la fórmula exacta de $s$.
  3. Las dos ventanas de (1), unas $3Q^2\approx3{,}1\cdot10^6$ posiciones en torno a 0 y a $L-2$.

  **No se cuenta $m$ ni se recorren los ~$10^{21}$ cortes interiores.** $m$ se acota analíticamente por Fourier: $|\hat D|^2<2q$ y la suma geométrica dan el error $2\sqrt q(1+\ln v)$. Los cortes interiores y la cota del 12 % se apoyan en la estimación (2) de pares, que usa Wan, teorema 2.1(i), con módulo de grado ≤5, y la involución fraccionaria de Bose–Chowla de [cadenas-campos.md], que está fuera del bloque.
  - He reconstruido los casos de la involución: afín no trivial con polinomios mínimos distintos, diagonal ($t'=t$) y con polo cuando $q-1\nmid w$. También he descartado el caso degenerado de determinante nulo, que obligaría a $D+c=D$.
  - Recuerdo el enunciado de Wan como $|\sum_{\deg g=1}\chi(g)|\le(m-1)\sqrt q$ para $\chi$ no trivial módulo $f$ de grado $m$. **No he reconsultado la fuente.**
  - El resto lo he comprobado a mano: cuatro ternas por marca, área $\ge(h-\rho)^2/2$, el caso $\rho\ge\lambda/2$, los cortes centrales con ternas en $(0{,}79;0{,}97)$ y $(0{,}03;0{,}21)$, y la ventana $[-Q^2,L+2Q^2-3]$, que deja fuera justo $L-2+2Q^2$.
- **¿Se confunde «ejemplo» con «óptimo»?** No. La §5 prueba con un primo de Proth $p=1032973\cdot2^{50}+1$ que hay una regla de Ruzsa más corta con $m$ marcas. El README, el diario y la hoja de ruta lo dicen expresamente.
- **Primer paso problemático.** No he encontrado ninguno falso.
  - **Matiz 1.** «Con desplazamiento libre» compara $B$ con la $A$ fija. Para $B$ alejado de $[0,L]$ la cota es trivial. El caso de una ventana desplazada formada solo por marcas periódicas queda excluido, y está declarado como abierto.
  - **Matiz 2.** Hablar de «teorema asistido por ordenador» es correcto, pero el peso está en las estimaciones analíticas con constantes explícitas, no en el cómputo.
- **Cómputo.**

  | Programa | Tiempo | Resultado |
  |---|---|---|
  | `grado.py` | 3,2 s | `([0,1,1048576],[0,2,2097152]) ([0],[0,1023])`, coincide con (1); asserts OK |
  | `contraste_grado.py` | 1,6 s | otra recurrencia (polinomio mínimo de $\beta$ y series binarias); ventanas `[0,1,1048576] [-1023,0,2,2097152]`; $m/q\in(0{,}98425100;0{,}98425102)$, $L/m^2<1{,}016001$, bajas/$q\ge0{,}1200319$; coincide con la revisión (margen $319\cdot10^{-7}$) |
  | `constantes_grande.py` (nuevo) | 0,4 s | rehace con racionales $\varepsilon<10^{-8}$, $0{,}984<L/v<0{,}985$, $m>1{,}16\cdot10^{21}$, $L<1{,}018m^2$, error de (2) $=1{,}1642\cdot10^{-6}<2\cdot10^{-6}$, $3q/25>12\,\%$ de $m$, el primo de Proth, $m<p-1$ y $p(p-1)<L-3$ |

  `constantes_grande.py` calcula también de forma exacta la pérdida de área de las mil franjas en 30 configuraciones: máximo $0{,}0005000\,h^2\le0{,}002\,h^2$. La revisión da $0{,}00050025h^2$.
- **Discrepancias.**
  - La hoja de ruta dice «todos los cortes bloqueados en un ejemplo de más de $10^{21}$ marcas». Es correcto, pero conviene añadir «ventanas por cómputo, resto analítico (Wan)».
  - El diario (H29) da la cota «$2^{56}$ posiciones», ya superada por $3q/25$. Es más débil, no falsa.
- **Corrección mínima.**
  - En el enunciado, indicar que el número de marcas y el bloqueo de los cortes interiores se obtienen por estimaciones con constantes explícitas y no por recorrido.
  - Decir que la cota del 12 % es respecto de $A$.

## rotaciones.md
- **Enunciado.** Para $b\ge7$, en la familia de grado creciente se puede elegir el punto de modo que ningún par admisible $(\alpha,j)$, salvo las excepciones (1), esté en alguna de estas familias:
  1. $|dj-aQ^2-cQ|\le dH$, con $|a|,|c|,d\le k$ y $H=\sqrt Q/k^4$.
  2. $j=aQ^2+cQ+e$, con $|a|\le1$ y $|c|,|e|\le Q^{1/3}/k$.
  3. Suma con signos de $\le\sqrt{k/\log k}$ potencias de 2 con exponentes $\le2k$.

  Como consecuencia, en los dos cortes extremos $u>H-2$ y $u>H$.
- **Veredicto: CORRECTO CON RESERVAS.** He verificado lo siguiente.
  - La §1: la independencia de las formas $l(T^{-i}a)$ y $\nu(z_i)$ como longitud de la racha.
  - La §2: el mínimo se alcanza dos veces, y $c_2=0$, $i$ par, $c_i=A+c_{i+1}$ y la dicotomía con $h=1,2$, usando ≤5 bits consecutivos, que exige $b>5$.
  - La §3: el par admisible implica (3) con $w^q=1+w$ y $y^q=y+1$. Las excepciones de (4) dan exactamente $j=0,\alpha,\alpha Q^2,\alpha(1-Q)/2$. El resultante es de grado $\le d$ en $M$ y en $M'$.
  - La §4: los costes $O_b(Q/k^3)$ y el giro del círculo, que incluye el 0, de modo que también $A=2^t\alpha\le2Q\,2^{-k/(w_0+1)}$, con total $Q2^{-(1/2+o(1))\sqrt{k\log k}}$.

  **Reserva:** el resultado solo excluye familias concretas de desplazamientos. Lo dice el propio texto.
- **Cómputo.**
  - `rotaciones.py` (1,3 s) da `3 1 3 / 3 2 4 / 3 4 4`, como afirma la prueba. Los casos con cinco coeficientes son exploratorios. Da también 302 sustituciones, lo que coincide.
  - `rotaciones_contraste.py` (nuevo, 0,04 s) amplía el rango a $c\in[-6,6]^3$ y $A=1..6$, con seis bits. Los supervivientes coinciden exactamente con (4).
- **Discrepancias.** El README dice «Revisión independiente», pero es una revisión interna.

## parametros.md
- **Enunciado.** Se puede elegir $\log k\asymp b^2/(\log b)^2$ manteniendo las restricciones de rotaciones. Entonces $L/m^2-1\sim2^{-2b}=\exp(-\Theta(\sqrt{\log\log m}\,\log\log\log m))$ y hay $\le Q^2+Q\le m^{\exp(-c\sqrt{\log\log m}\log\log\log m)}$ candidatos.
- **Veredicto: CORRECTO CON RESERVAS.** He comprobado lo siguiente.
  - $|\nu(\beta_i)|\le b+1$, la norma entera y (3) por Smith.
  - Que (6) es necesario, a partir de $r=h/\gcd(h,k)$.
  - La probabilidad $\prod 1/(H_u\varphi(u^{\nu_u r}))$ y la cota (7).
  - La suma ponderada $8b^{-3/8}/\log b$, con $\sum e_w/H_w\le(\log b)/16$, y el lema local asimétrico. Incluir el propio $S$ en el producto solo lo debilita.
  - $\log B\ll b^2/\log^2b$ y la cota inferior forzada con $B^*$.
  - $g_X=(b-1)(\ell-1)$ y el error $5bd\sqrt Q$.
  - Bonferroni con $R$ impar, la cola $(e/20)^{R+1}$ y $\log^2(dk)=o(k)$.
  - La traducción final: $\log\log m\asymp b^2/\log^2 b$.

  **Reservas.**
  - El «$b$ grande» del lema local exige $b^{3/8}\ln b\ge32$, es decir $b\gtrsim150$. Es irrelevante asintóticamente, pero no está dicho.
  - Contexto que falta: un exceso $L/m^2-1=(\log\log m)^{-\omega(1)}$ queda muy lejos del óptimo. Las reglas de Singer con el primo siguiente dan $L/m^2-1=O(m^{-0{,}475})$. Esta familia es asintóticamente óptima en razón, pero no es casi óptima en el término de error. El texto lo reconoce («no se prueba … óptimas exactas»).
- **Cómputo.** `parametros.py` (0,01 s) da las raíces `[167, 359]` módulo 461 y la norma `8729077140419592552039004546494512207`, que coincide con la revisión. Solo ilustra que $n_{p,r}$ puede valer 2. La prueba no lo usa ni lo cita, solo la revisión.
- **Discrepancias.** El README dice «menor que cualquier potencia fija de $1/\log\log m$», lo cual es correcto. Convendría añadir que sigue muy por encima del exceso de las construcciones clásicas.

## seis-marcas.md
- **Enunciado.** Sea una copia afín invertible de Singer o de Bose–Chowla de orden $q=p^f$ que contiene $0<1<a<L-d<L-2<L<v$. Entonces $(a-2)(2d-5)\ge6f$ en Singer y $\ge2f$ en Bose–Chowla, con mejoras según la paridad. En Ruzsa: $p\binom a2^2\le(2d)^{a-2}(a-1)^d$. Hay igualdad para $q=32$, $a=8$, $d=5$.
- **Veredicto: CORRECTO** para (1), (2), las mejoras de paridad y el ejemplo de igualdad.
  - He comprobado el determinante de Moore, el orden de $X$ y de $Y=X^{q+1}$, la coprimalidad de $F$ y $G$ y el grado $\le mn$ del determinante.
  - También las órbitas de tamaño $3f$ (en Singer, $-1\notin\langle p\rangle$ porque $p^{3f/2}+1<v$) y la norma de Ruzsa: $|z|>1$, $2^e\le2^b$ y $W/e$ no puede ser mónico.
  - **Sin verificar aquí:** la §4, que aplica la cota a [ventana.md], fuera del bloque. La fórmula de $d$ es algebraicamente equivalente a la de la revisión, $18r-7/2+(21r-6)/(T-1)$.
- **Cómputo.**
  - `seis_marcas.py` (0,2 s): Singer da 2169 casos, la suma de 27, 108, 840, 42, 657, 3, 324, 18, 60 y 90. Bose da 1090 y Ruzsa 74. Hay 15 igualdades en $q=32$, entre ellas `452 255 8 5 606`. Todo coincide.
  - `seis_marcas_contraste.py` (nuevo, 6,6 s) usa una construcción independiente: traza cero en $\mathbb F_{q^3}$, la recta $g+\mathbb F_q$ y Ruzsa por el teorema chino. Recorre **todas** las elecciones de $a$ y $L-d$, no solo la mínima. Reproduce 2169 y 1090 copias con seis marcas, con igualdad solo en $q=32$ (15 casos) y ninguna violación. En Ruzsa comprueba (2) en 2214 copias afines de un generador por primo con $7\le p\le43$, más que los 74 del programa original.
- **Discrepancias.** El README omite «copia afín invertible» y la condición $L<v$. Es un detalle menor.

## Resumen

| Archivo | Veredicto | Una línea |
|---|---|---|
| carlitz.md | CORRECTO | Curva, lugares, ceros simples de $L_\chi$ y productos (5) verificados paso a paso |
| paso.md | CORRECTO CON RESERVAS | Correcto; el descenso de la cubierta está esbozado y conviene citar el resultado estándar sobre torsiones |
| grado.md | CORRECTO CON RESERVAS | Construcción, norma, fórmula de $s$ y cortes extremos correctos; depende de paso.md y de la equidistribución de cadenas-campos |
| grande.md | CORRECTO CON RESERVAS | Ventanas verificadas por dos métodos; $m>10^{21}$ y los cortes interiores son analíticos (Fourier + Wan) con constantes recomprobadas; no óptimo, como se declara |
| rotaciones.md | CORRECTO CON RESERVAS | Criterio (4) y costes correctos; (4) confirmado por fuerza bruta ampliada; solo excluye familias concretas |
| parametros.md | CORRECTO CON RESERVAS | Lema local, criba y géneros correctos; el umbral implícito es $b\gtrsim150$; el exceso sigue lejos del óptimo clásico |
| seis-marcas.md | CORRECTO | (1), (2) e igualdad en $q=32$ reproducidos por una construcción independiente; la §4 (ventana) no se ha comprobado aquí |

## Frases de `P/README.md` que conviene precisar

En `research/active.md` no hay afirmaciones de este bloque.

1. «[Revisión independiente](../../review/2026-12-22-grado.md)», en «Dos ternas de tamaño subpolinómico», y «[Revisión independiente](../../review/2026-12-22-rotaciones.md)»: las dos son revisiones internas con subagentes. Proponer «Revisión interna».
2. «En [un ejemplo de más de $10^{21}$ marcas] fallan todos.»: añadir «las dos ventanas extremas se comprueban por cómputo; el número de marcas y los cortes interiores, por estimaciones con constantes explícitas (Wan)».
3. «Una regla con una marca menos y tres unidades menos de diámetro que use algún residuo ajeno pierde más del 12 % de las marcas incluso con desplazamiento libre.»: precisar «más del 12 % de las marcas de esa regla $A$». Recordar que queda abierta la ventana desplazada formada solo por marcas periódicas.
4. «…hacer que $L/m^2-1$ sea menor que cualquier potencia fija de $1/\log\log m$…»: es correcto, pero conviene añadir que estas reglas siguen muy por encima del óptimo ($O(m^{-0{,}475})$ con Singer) y que solo son asintóticamente óptimas en razón.

No hay que retirar nada. No he encontrado errores matemáticos en el bloque. **Queda pendiente** reconsultar el enunciado exacto de Wan, teorema 2.1(i), y revisar [cadenas-campos.md], [cortes.md] y [ventana.md], de los que dependen grado.md, grande.md y la §4 de seis-marcas.md.
