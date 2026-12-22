# Bloque rigidez, cortes y reglas periódicas

Auditoría del 22-12-2026 sobre `de30c06`. Las copias de los programas se ejecutaron en `$TMPDIR/aud03/experiments` (`cp -R experiments $TMPDIR/aud03/`) con Python 3.15.3, Apple clang 21.0.0, un hilo y sin tocar el repositorio. Los scripts propios están en `problems/005-erdos-155/experiments/auditoria/03-rigidez/`. Solo usan la biblioteca estándar y funcionan desde cualquier directorio:

    python3 -B experiments/auditoria/03-rigidez/constantes_cadenas.py   # 1,4 s
    python3 -B experiments/auditoria/03-rigidez/algebra_familias.py     # 0,1 s
    python3 -B experiments/auditoria/03-rigidez/ejemplo121.py           # 0,2 s

- `constantes_cadenas.py` comprueba con `Fraction` los pasos exactos de cadenas §3: discriminante $-4/147$, mínimo $1/42$ en $t=1/2$ y $e>8/3$. Comprueba en una malla la cota de Taylor y la desigualdad final. Evalúa numéricamente la serie interior y, con aritmética exacta, la exterior.
- `algebra_familias.py` contrasta por fuerza bruta las fórmulas de $\tau,\phi$ de Bose–Chowla ($p\le13$) y Ruzsa ($p\le13$), la identidad de la norma y la tabla de `cubica.md`, y las congruencias de Singer de rigidez, cortes y ventana.
- `ejemplo121.py` repite el ejemplo de 121 marcas por otro camino: cuenta las ternas mediante diferencias, comprueba la duplicación $x\mapsto2x-s$ y las marcas $x_j$, y verifica $r_1,l_1,d,e$.

## proofs/rigidez.md
- **Enunciado.** Hay reglas $A\subset[0,L]$ con $m\to\infty$ marcas, extremos $0,1,L-2,L$ y $L\sim m^2$, que cumplen lo siguiente. Si $B\subset[0,L]$ es de Sidon, $|B|=m-1$ y $\operatorname{diam}B\le L-3$, entonces $|A\setminus B|\ge(1/8-o(1))m$. Lemas auxiliares:
  - §1: $G(x)\ge n(1/5-4\delta/5-o(1))$ para todo conjunto perfecto de diferencias cíclicas.
  - §3: si $|A\setminus B|=o(m)$, $B$ queda a partir de cierto término en $D+v\mathbb Z$.
  - §4: ejemplo de 121 marcas.
- **Veredicto: CORRECTO.**
  - Cuadrática de §1: $p^2/4\le tp-p^2$ da $p\le4t/5$ y, del mismo modo, $r\le4(1-t)/5$.
  - Congruencias e imágenes $0,1,v-s,v-s+2$ comprobadas para $r=2..6$.
  - La unidad existe porque $\varphi(v)/v\ge2^{-\omega}$ y $4^{\omega}=v^{o(1)}$.
  - El paso a la cota $1/8$ usa $G\ge n/2$, que se deduce de la distribución de parejas de cortes §1, y la cuenta de cuatro incidencias por marca.
  - En §4 las 12 bajas sin desplazamiento son una cota inferior, y así se enuncian. Las 5 bajas con desplazamiento libre son exactas: la cota inferior está probada y hay un testigo.
- **Antecedentes.** Davis enuncia $1/8$ para «$a\in[0,M-1]\setminus D$», copias afines de Singer, Bose–Chowla y Ruzsa, uniforme. Lo comprobé en la web y la cita respeta esa hipótesis. El teorema 3.4 de Hexagon 2612.01079v1 enuncia $(1/20-o(1))k$ para $b\in[0,v-1]\setminus D_0$ y $(1/16-b/(4v))$ en $v+b$. Lo comprobé en el PDF y la atribución es correcta.
- **Cómputo.** `python3 -B singer.py` tarda 0,16 s y da `-238 15163 (45, 111) 516 15375 14859 458`, todo coincidente. `ejemplo121.py` reproduce de forma independiente el mínimo $(45,111)$ y el máximo de 119 marcas periódicas con radio 457. Con radio 458 aparece el testigo de 120 marcas, 5 bajas y diámetro 14859, cuyas 7260 sumas son distintas.
- **Discrepancias.** Ninguna con README ni active.md. Journal l. 23 conserva «$1/32$». Es histórico y quedó superado en la l. 67.
- **Corrección mínima.** Ninguna.

## proofs/cortes.md
- **Enunciado.** Sea $D$ una copia afín de Singer y $q$ suficientemente grande. Se quitan como mucho $n/128$ marcas, se reparte el resto en dos bloques $U<V$ con al menos dos marcas cada uno y se toma $P\in[0{,}99v,1{,}01v]$, $P\ne v$, $P>\operatorname{diam}$. Entonces $(U+P)\cup V$ no es de Sidon. Aplicación de §3: en la familia $q=RT^\ell$ con $\ell\ge2$, para términos grandes, todos los cortes $2\le i\le m-3$ que ahorran tres unidades fallan. Los cortes $i=1$ y $i=m-2$ son válidos si y solo si $r_1\le a_2-3$ y $l_1\le L-a_{m-3}-3$, respectivamente.
- **Veredicto: CORRECTO CON RESERVAS.**
  - Comprobé las cuentas de §2: $n/25>n/32$; $(a+b-x)/v\in[0{,}54,0{,}97]$ y $[0{,}03,0{,}46]$; las tres marcas quedan del mismo lado.
  - En la forma bilineal, el radical está en $W\cap\xi K=0$. Los conjugados no diagonales son imposibles porque la acción tendría orden 3 y sería a la vez una involución.
  - $\ell\ge2$ es necesario: con $\ell=1$, $\log v/\sqrt q$ no es $o(s/v)$.
  - Reserva: no pude leer el texto de Wan, porque ResearchGate no es accesible. La forma «(ii), $4\sqrt q$» queda sin verificar en la fuente. Lo que se usa, $|\sum_t\psi(Z+t)|=O(\sqrt q)$ para un carácter de Dirichlet no trivial módulo un polinomio de grado 6, es la cota clásica de Weil, de modo que la validez no depende de esa constante.
- **Cómputo.** `python3 -B cortes.py` tarda 0,23 s y da 19346 cortes contrastados con sumas, $(5,9)$ entre 51 para ocho marcas y 0 salidas entre 29474 para 121 marcas. Todo coincide. Además $29474=2L-3m+3$ y `ejemplo121.py` confirma $r_1=64>30$ y $l_1=98>72$.
- **Discrepancias.** Ninguna.
- **Corrección mínima.** En literature.md, cambiar «Wan, teorema 2.1(ii) … $4\sqrt q$» por una forma que no dependa de la constante: «basta la cota de Weil $O(\sqrt q)$», o citar una fuente que se pueda comprobar.

## proofs/ventana.md
- **Enunciado.** Para la familia de Singer con $q=RT^{2T}$, $H\sim\sqrt m/\log_2m$ y $T\sim\log_2m/(2\log_2\log_2m)$, a partir de cierto término:
  1. Si $B\subset[-H,L+H]$, entonces $|A\setminus B|\ge(1/8-o(1))m$.
  2. Si $|A\setminus B|\le T$, entonces $\min B<-H$.
  3. De los cortes con $P>L$ solo puede servir el de la penúltima marca, y exige $P>L+H$.

  Criterio de paridad: el último corte es posible si y solo si $e\le2d-4$.
- **Veredicto: CORRECTO**, como resultado asintótico.
  - Cuenta de raíces: con $X^d+Y^d+(X+Y)^d$ y su versión negativa de grado $2d$; $X,Y$ son independientes porque $u/w\notin K$.
  - $2T+(T-1)h$ es potencia de 2 exactamente cuando $h=2(x_j-1)$. Lo comprobé para $r=2$ y $h\le10^6$.
  - $TH^2=o(q/\log q)$ porque $T/\log_2q\sim1/(6r)$.
  - La contradicción con $u+2$ bajas se sostiene en sus dos casos.
  - $e=2l_1+2$ por la duplicación. En el ejemplo, $d=75$, $e=198$ y $l_1=98$.
  - El punto 1 aplica la cota de Davis a $x\in[-H,-1]$, fuera de su hipótesis $x\in[0,v)$. Se justifica «por franjas» o, más limpiamente, con cadenas (1) para $\theta=o(1)$, o con rigidez §1. No es un hueco.
- **Reserva.** El párrafo «Mejora posterior» ($(3-\sqrt5)/2$, «incluso con desplazamiento libre») depende de `interseccion.md` e `iteracion.md`, que no audité en este bloque. Queda como dependencia no verificada aquí.
- **Cómputo.** El radio 457/458 sale de `singer.py` y `ejemplo121.py` y coincide.
- **Discrepancias.** Journal l. 139 dice «sube a $1/3-o(1)$» y README l. 25 dice $(3-\sqrt5)/2$. La primera es una cifra histórica más débil, no una contradicción.

## proofs/cadenas.md
- **Enunciado.** Sean $D$ una copia afín de Singer, Bose–Chowla o Ruzsa y $x\bmod v\notin D$, con $\theta=\operatorname{dist}(x/v,[0,1])$. Para todo Sidon $B\ni x$, uniformemente, $|D\setminus B|\ge n((1-\theta)_+^2/(2e)-o(1))$.
- **Veredicto: CORRECTO**, condicionado a la alternativa de distribución (3) de cadenas-campos.
  - §1: cada marca es sumando de una sola colisión y resultado de otra. Dos colisiones solo se cortan si una sucede a la otra, y la sucesora nunca es la misma colisión porque $x\notin D$. Por tanto la selección de longitudes restantes impares menores que $2r$ es disjunta.
  - (4): $C_j/n=\tfrac12P_j+o_j(1)$ porque cada colisión no diagonal se cuenta dos veces.
  - Diagonal: $C_j/n=2^{-j}$ y $(1-(2^j-1)\theta)_+/2^j$, con $C_1-C_2\ge(1-\theta)/4$.
  - §3: comprobé (6), $g\ge1+|s-t|$, $\sup g\le1/t$, la identidad $\int g=e-1+e\int e^{-s}E$, las dos cotas y el trinomio. Todo es exacto.
  - §4: $-r_j'$ es correcto. El cociente es $\le2\cdot\tfrac43\cdot\tfrac14$, con un factor $\le1$ omitido que no afecta. Por tanto la serie dividida por $(1-\theta)^2$ no decrece.
  - El orden de los límites ($S_{2r}\le S_\infty$ y luego $r\to\infty$) es válido.
- **Cómputo.**
  - `python3 -B cadenas.py` tarda 0,12 s y da `19068 852 11274`, coincidente.
  - `constantes_cadenas.py`: la serie interior vale 0,36788 en $t=0$ (igual a $1/e$) y alcanza un máximo de 0,4220 hacia $t\approx0{,}4..0{,}6$. Es simétrica y nunca baja de $1/e$. La serie exterior dividida tiene su mínimo exacto en $\theta=0$.
- **Antecedentes.** Davis no mejora $1/8$; lo comprobé. Pero su página sí da, en un esbozo, la pérdida $(1-\theta)^2/8$ para bloques trasladados con $T_i/M_i\to\theta$. cadenas.md presenta el factor $(1-\theta)_+^2$ sin atribuirle esa forma.
- **Discrepancias.** Ninguna de fondo. README l. 21 dice «al introducir un punto ajeno del intervalo»: el intervalo es el periodo $[0,v)$, no $[0,L]$.
- **Corrección mínima.**
  - Añadir en cadenas.md: «Davis esboza la forma $(1-\theta)^2/8$ para bloques trasladados».
  - En README, decir «un punto de $[0,v)$ ajeno módulo $v$».
  - No hay búsqueda de novedad del $1/(2e)$ más allá de las consultas listadas.

## proofs/cadenas-campos.md
- **Enunciado.** Para las tres familias hay una alternativa. O bien $\tau$ es la identidad salvo $O(1)$ marcas, o bien, para cada $j$ fijo, el vector $(a,\tau a,\tau\phi a,\dots)/v$ se equidistribuye en $[0,1]^{j+1}$ uniformemente en el cambio afín y en $x$.
- **Veredicto: CORRECTO CON RESERVAS.** Es un esbozo denso, pero no encontré pasos falsos.
  - Singer: $Z=XY/\delta$ tiene coeficientes en $W$ porque la traza se anula como polinomio de grado 2 en $q>2$ puntos. No hay punto base, ya que las órbitas de $\alpha,\gamma$ son disjuntas. Se cumple $\phi(\alpha)=\phi(\gamma)=\alpha$. Las fibras $\phi^{-i}(\gamma)$ son disjuntas entre profundidades, también tras conjugar. Cada fibra se define sobre $E$, de modo que el carácter local queda aislado y es no trivial para $v\nmid ha$.
  - Bose–Chowla: comprobé las fórmulas de $\tau$ y $\phi$, la traza 0 y el determinante $(e-1)N(\delta)$. Para $\gamma=\alpha$ con $\lambda$ finito, el argumento por polos es correcto. `algebra_familias.py` lo confirma en 3316 casos con $p\in\{3,5,7,11,13\}$.
  - Ruzsa: comprobé $\tau,\phi$ en 2712 casos. La fase aditiva tiene polos disjuntos, y la frecuencia aditiva de $e(hM/v)$ es $-h\bmod p$, no nula.
  - Reservas:
    1. Wan, teorema 2.1(i), y Cochrane–Pinner, teorema 1.1, no se pudieron leer en la fuente. Las cotas que se usan son estándar: Weil para caracteres de Dirichlet en $\mathbb F_q[Z]$ y sumas mixtas de Weil.
    2. En Singer, la combinación de caracteres locales de un mismo módulo sobre $K$ se razona en una frase. Convendría escribir explícitamente que solo la fibra sobre $\gamma$, y no las de $\gamma^{q},\gamma^{q^2}$, aparece en $Y\circ\phi^i$.
    3. La comprobación de la revisión (1332 elecciones) es efímera y no está en el repositorio.
- **Cómputo.** Ver `algebra_familias.py`.

## proofs/periodica.md
- **Enunciado** (asistido por ordenador). Para las reglas de Ruzsa $(p,g,m,L)=(199,149,185,34693)$, $(499,349,481,231893)$ y $(1171,1057,1127,1292900)$, todo Sidon $B\subset\mathbb Z$ con $m-1$ marcas y diámetro $\le L-3$ cumple $|A\setminus B|\ge31,87,201$, respectivamente. §5: las seis reglas y la cúbica bloquean todos los cortes con $P>L$.
- **Veredicto: CORRECTO.**
  - Repasé la lógica de §2–3. Hay una marca exterior porque $G_D(m-1)=L-2$. Los grupos disjuntos son válidos. Se elige $x$ máximo en $(k_x,x)$. $E_x$ y $P_x$ son cotas superiores. Por tanto $k_x\le t\le2+P_x+E_x$.
  - El código de `traslados.cpp` implementa exactamente esto: verifica las igualdades y la disjunción con `uso[]`, toma las altas periódicas en $D-v,D,D+v$ con $\max(izq,der)$, y cuenta como candidatas $y$ solo las anteriores en el orden.
  - «Más de la sexta parte» es cierto: 31/185 = 0,1676.
  - La identidad $g^j=2/(g+1)$, $j\equiv-1/(g+1)$ está comprobada.
- **Cómputo.**

  | Programa | Tiempo | Salida | ¿Coincide? |
  |---|---:|---|---|
  | `periodica.py` | 3,2 s | 6 filas y controles 34033@22, 230022@432, 1262953@58 | sí |
  | `traslados` (-O3) | 14,8 s | `185 30 209 26 5 19 -8`, `481 86 2532 77 12 22 -53`, `1127 200 3411 180 24 2 -164` | sí, tabla idéntica (el texto dice 11,1 s; la diferencia se debe a la carga) |
  | `contraste_periodica` (-O2) | 25,4 s | 219 primos, 53184 generadores, 6 filas; máximos −13, −51, −137 | sí, con review |
  | `extremos.py` | 1,2 s | totales 68834 … 2933518 | sí, $=2L-3m+3$ |

- **Discrepancias.** Ninguna con README l. 43 ni con el journal.

## proofs/cubica.md
- **Enunciado.** En Bose–Chowla con $q=Q^3$, $Q=2^k$, imponer $0,1,Q^2,L-Q-1,L-2,L$ obliga a que $k$ sea impar y a que $(L-2)/v\to$ $2/15$, $14/15$ o $1/3$. Se dan solo condiciones necesarias. Por tanto $L/m^2\ge15/14-o(1)$. Ejemplo con $Q=8$: 492 marcas y $L=253823$. Bloquea los 506173 cortes y se acorta con 3 bajas y 2 altas, con diámetro 253785.
- **Veredicto: CORRECTO.**
  - Rehíce a mano (1), $\epsilon\in\mathbb F_2$, el polinomio mínimo $X^3+CX+UC$, la norma y $b$.
  - La identidad $u^3+Cu+UC=U^2(u+1)^2$ en $\mathbb F_2[u]$, $bB=(J+1)w+J$ y la tabla $c=13,1,2$ según $k\bmod4$ y $\epsilon$ están verificadas en `algebra_familias.py` para $k$ impar $\le79$.
  - $(L-2)/v=14/15+33/945$ coincide con el ejemplo.
  - Dependencia: la equidistribución que da $m/q=L/v+o(1)$ se toma de `residuos.md` (4), de otro bloque. Para Bose–Chowla es estándar.
- **Cómputo.** `cubica.py` tarda 0,11 s y da `2 0 0`, `4 0 0`, `492 4742 506173`, `8 36 36`, todo coincidente. Lo comprobé alterando un `assert`: el programa calcula de verdad.
- **Discrepancias.** Journal l. 241 («fracción $1/15$ del periodo») es coherente.

## Revisiones previas
`review/2026-12-21-{rigidez,cortes,ventana}.md`, `2026-12-22-{cadenas,periodica}.md`: sus objeciones están resueltas en el texto actual. Hay dos cambios:
- la cita de Garefalakis–Kapetanakis (característica impar) se sustituyó por Wan;
- la hipótesis de Sidon sobre $B$ en periodica ya está explícita.

Sus cifras coinciden con las mías: discriminante $-4/147$, mínimo $1/42$, $d=75$, $e=198$, 459/8083/14282 candidatas, 11310572 pares. Son revisiones internas de agentes.

## Resumen

| Archivo | Veredicto | Una línea |
|---|---|---|
| rigidez.md | CORRECTO | 1/8 dentro de $[0,L]$; atribuciones a Davis y Hexagon comprobadas; ejemplo de 121 reproducido de forma independiente |
| cortes.md | CORRECTO CON RESERVAS | Bloqueo de los cortes centrales correcto; la cita «Wan 2.1(ii), $4\sqrt q$» no se comprobó en la fuente (basta Weil) |
| ventana.md | CORRECTO | Asintótico; la «Mejora posterior» depende de interseccion/iteracion (fuera del bloque) |
| cadenas.md | CORRECTO | $1/(2e)$ verificado analítica y numéricamente; falta atribuir a Davis la forma $(1-\theta)^2$ |
| cadenas-campos.md | CORRECTO CON RESERVAS | Esbozo sin errores encontrados; fórmulas BC/Ruzsa contrastadas; citas de Wan y Cochrane–Pinner no leídas |
| periodica.md | CORRECTO | Dos programas independientes reproducen 31/87/201 y los cortes |
| cubica.md | CORRECTO | Álgebra y ejemplo reproducidos; equidistribución tomada de residuos.md |

## Frases de README/active.md que habría que matizar

1. README l. 21: «La prueba por cadenas eleva la fracción de bajas forzadas de $1/8$ a $1/(2e)$ … al introducir un punto ajeno del intervalo». Debería decir «un punto de $[0,v)$ ajeno módulo $v$», añadir que es una cota inferior con revisión solo interna y que no hay búsqueda de novedad cerrada.
2. README l. 25: «Para las reglas densas de la ventana, la pérdida … sube a $(3-\sqrt5)/2-o(1)$». No se verificó en este bloque, porque depende de interseccion/iteracion. Mantenerla solo si la valida el bloque correspondiente.
3. README l. 21: «Los cortes de bloques pueden fallar simultáneamente en todos los índices…». Es correcta, pero conviene añadir «para términos suficientemente grandes de una sucesión de Singer».

No encontré en active.md ninguna afirmación de este bloque que haya que retirar. «La rigidez de ciertas reglas densas limita los cambios interiores» es exacta.
