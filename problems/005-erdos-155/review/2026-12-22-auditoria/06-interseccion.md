# Bloque coincidencias con modelos clásicos

Commit examinado: `de30c06`. Archivos: `proofs/interseccion.md`, `proofs/interseccion-campos.md`, `proofs/cinco-octavos.md`, `proofs/iteracion.md` y el programa `experiments/interseccion.py`. Para comprobar la iteración, los subcuerpos y la característica 2 he leído también las dependencias directas `proofs/haces.md`, `proofs/haces-campos.md`, `proofs/palabras.md` y `proofs/residuos.md` §2. A `proofs/cadenas-campos.md` solo le he echado un vistazo. Estas dependencias son las que más riesgo concentran.

Scripts propios, en `problems/005-erdos-155/experiments/auditoria/06-interseccion/`. Se ejecutan desde esa carpeta:
- `python3 -B constantes.py` (0,03 s). Comprueba con `fractions` todas las cuentas finales: área de la franja, $1\le3\alpha$, la equivalencia $1+2\beta\alpha-\beta^2\le3\alpha\iff3\alpha\le8\alpha^2$, la minoración (5) de cinco octavos, el desarrollo de $\nu$ en (2) de la iteración, $\nu(S_h)$, la recurrencia y su umbral $(3-\sqrt5)/2$, y los exponentes de `palabras.md` §4. Todo pasa.
- `python3 -B signos.py` (3,7 s). Contraste combinatorio que no usa las fórmulas (3) y (4). Construye desde el cuerpo los conjuntos reales de Singer ($q\le32$, incluidos $q=2,4,8,16,32$ y $9,25,27$), de Bose–Chowla ($q\le49$) y de Ruzsa ($p\le53$). Para cada exterior calcula $\tau_x$, $R_x$ y todas las correlaciones $\sum_c(2R_x-1)(2R_{x'}-1)$.

## interseccion.md
- Enunciado: sea $D\subset[0,v)$ el conjunto de $n$ representantes de una copia afín invertible de Singer, Bose–Chowla o Ruzsa de periodo $v$. Sea $A\subset[0,v)$ un Sidon entero con $|A|/n\to1$ y $A\not\subseteq D$. A lo largo de toda sucesión, $|A\cap D|\le(2/3+o(1))n$. Consecuencias: (a) en un fallo con $n+1$ marcas, la regla grande (diámetro $G(n)+2<v$) y por tanto su recorte cumplen la misma cota frente a cada modelo de $n$ marcas, módulo $v$ y tras traslación o multiplicador; (b) §4, una regla de diámetro $v+o(v)$ con algún residuo ajeno cumple la misma cota.
- Veredicto: CORRECTO CON RESERVAS.
  - Lo he comprobado paso a paso:
    - el $1/2+t-t^2$ de Davis, que da $\alpha\ge1/8$;
    - la equidistribución de $A$ por `residuos.md` (4), que solo exige $|A|\sim\sqrt v$, y de ella la igualdad de las medidas límite de altas y bajas;
    - el soporte pleno: con $a/v,b/v\in[t+3\epsilon/2,t+2\epsilon]$ el resultado queda en $[t+\epsilon,t+5\epsilon]$;
    - el paso de las dos propiedades de correlación a (2) por segundo momento y Cauchy, uniforme en los subconjuntos;
    - en §3, $h/2+1/b^2=1/(2b)$, de modo que $I_i\subset(0,1)$ y las igualdades son enteras; el área $h-h^2/4$; la cobertura $2h|Y|+|Y_i|$; el orden de los límites; el resultado $1\le3\alpha$;
    - en la consecuencia para $k=3$: $G(n)\le v-\lceil v/n\rceil$ al cortar por el mayor hueco, y la reducción de la traslación y la reflexión a otra copia afín de $D$;
    - en §4, la ventana $[\max(\min A,x-v+1),\,\cdot+v-1]$, con $o(n)$ marcas fuera por la cuenta de diferencias.
  - Reserva: la prueba depende por completo de `interseccion-campos.md` y de la distribución en el cuadrado y el cubo de `cadenas-campos.md` (este último fuera de mi bloque). Es puramente asintótica y no efectiva.
- Primer paso problemático: ninguno de fondo. Imprecisión menor en la consecuencia: dice «la regla óptima del tamaño anterior obtenida por recorte» sin precisar que hay que recortar el extremo del hueco 2. El recorte del hueco 1 no es óptimo. La cota vale con cualquiera de los dos recortes y `cinco-octavos.md` ya lo precisa.
- Cómputo: no tiene programa propio. Ver `interseccion-campos.md` y `constantes.py`, que coinciden.
- Discrepancias: el roadmap («Solapamiento asintótico de hasta dos tercios») y el diario coinciden con el texto. El ejemplo de $q=5^j$ con $x=0$ da $3/4$ con $|A|\approx3n/4$. Es correcto e ilustra la hipótesis de tamaño.
- Corrección mínima propuesta: añadir «por el extremo del hueco 2» en la consecuencia.

## interseccion-campos.md
- Enunciado: (i) para todas las altas salvo $O(1)$, $(a,\tau_x a)/v$ se distribuye en el cuadrado, y para todas salvo $o(k^2)$ parejas, $(a,\tau_xa,\tau_{x'}a)/v$ se distribuye en el cubo; (ii) para todas las parejas salvo $O(n)$, $\sum_{c\in D}(2R_x(c)-1)(2R_{x'}(c)-1)=O(\sqrt n)$. Abarca las tres familias, en característica impar y par.
- Veredicto: CORRECTO CON RESERVAS.
  - He rehecho a mano las identidades.
    - (3) de Singer y $A+BC\ne0$.
    - (4) de Bose: compruebo que en $z=-\vartheta$ los factores son $-\vartheta$ y $\delta^q-\vartheta^q=d+(e-1)\vartheta^q$.
    - $F_x(-\vartheta)=(d+B+(e+2C)\vartheta-2\vartheta^2)^2$, porque la forma se anula en $T=\vartheta$ y el discriminante es el cuadrado de $2W\vartheta+V$.
    - Unicidad en Singer: si $\rho^2\in K$ y $\rho\in\mathbb F_{q^3}$, entonces $\rho\in K$; el coeficiente $-2\ne0$ fija la escala.
    - Bose con $e=0$ y Ruzsa.
    - Característica 2: $d=er+B$; las cuatro expresiones de $\ell^2$, con coeficientes principales $(BC+A)^2$ y $T^2$ no nulos; Bose con polo en el infinito, $\ell=d/(d+T)^2$.
  - Las hipótesis de las sumas de caracteres se cumplen.
    - Weil multiplicativo: carácter cuadrático y polinomio de grado $\le4$ que no es constante por cuadrado salvo proporcionalidad.
    - Weil aditivo en característica 2: fases $\psi(\ell/(z+r))$ distintas que dejan al menos un polo simple y ninguno de orden par, también con el polo en el infinito.
  - Reserva: la distribución en el cubo (§1) se apoya en el criterio de `cadenas-campos.md` §1, que solo he revisado por encima. Lo que comprobé: las órbitas disjuntas de $\alpha,\gamma_x,\gamma_{x'}$; que $\gamma_x$ determina $\tau_x$ y que $\tau_x$ determina $x$; en Ruzsa, la cuenta $O(n^{3/2})$ de parejas con el mismo $c$ por la clase módulo $p-1$. Además, el cambio afín de índices sustituye el carácter generador por otro generador, $\chi\mapsto\chi^\lambda$, con frecuencia fija $h$. Así que las cotas siguen siendo uniformes en el cambio afín.
- Primer paso problemático: ninguno.
- Cómputo:
  - `python3 -B interseccion.py` sobre una copia en `$TMPDIR` (0,24 s). Salida: 15/63/255/1023 exteriores de Singer y 10/54/238/990 de Bose, multiplicidades máximas 1 y 2. Suman 1356 y 1292: coincide con lo que afirma el texto. El código hace lo que dice. Recorre todos los exteriores con $V\not\equiv0$, compara el test directo de escisión (con $W=0$ como escindido) con la fase reducida en todos los $z\ne r$, y comprueba la fórmula $\ell=p+\sqrt h$, equivalente a las del texto. Límites: solo prueba un polinomio cúbico y uno cuadrático por cuerpo y valida identidades algebraicas, no el conjunto de Singer. El propio texto declara que el control no interviene en la prueba.
  - `signos.py`, contraste independiente sobre los conjuntos reales:
    - todos son de Sidon módulo $v$ y tienen el tamaño esperado;
    - $\tau_x$ es una involución con a lo sumo 2 puntos fijos, salvo exactamente un exterior diagonal ($\tau_x=\mathrm{id}$) en característica 2, tanto en Singer como en Bose (es el multiplicador 2). El texto admite $O(1)$ casos así;
    - $|2\#\mathrm{rep}-n|\le2$;
    - exteriores distintos dan $\tau_x$ distintas (salvo Ruzsa con $p=5$, donde $\tau$ solo está definida en 2 puntos);
    - para $q\ge16$, el número de compañeros con $|{\rm corr}|\ge n-6$ es a lo sumo 0 en Singer, 1 en Bose y 1 en Ruzsa, dentro de las cotas 1, 2 y 4 del texto;
    - el resto de correlaciones da $\max|{\rm corr}|\le3{,}00\sqrt q$, compatible con Weil, $\le3\sqrt q+O(1)$.
- Discrepancias:
  - La revisión `2026-12-22-interseccion.md` cita controles con $p\le19$, 111424 pruebas, etc., que no están guardados en el repositorio («sondeos efímeros»). No son reproducibles.
  - En `literature.md` se cita una vez Wan 2.1(ii) y otra 2.1(i) para el mismo uso. Es una incoherencia menor.
- Corrección mínima propuesta: ninguna en la prueba. Conservar `signos.py` como control reproducible.

## cinco-octavos.md
- Enunciado: con las mismas hipótesis, $|A\cap D|\le(5/8+o(1))n$. Se extiende a ventanas $v+o(v)$ con residuo ajeno y al recorte del extremo del hueco 2 en un fallo.
- Veredicto: CORRECTO CON RESERVAS.
  - Verificado:
    - (4): primera línea por expansión en caracteres de $\Gamma$ con `haces-campos.md` (3), más $e_j(c)=e_j(a)e_j(\tau_xa)e_{-j}(x)$ y la distribución en el cubo; segunda línea por el segundo momento de $R_x$;
    - la prueba de (3): partición en $m$ intervalos, ternas no enteras con ambos sumandos en $[0,\ell]$ o en $[1-\ell,1]$, coste $2\ell^2$ y $2|I|^2/m$ en total, coste de $g_-$;
    - §3: elección de $\epsilon q$ altas; medias $\ge-o(1)$; aplicación del lema de `haces.md`, que exige involuciones distintas (confirmado en `signos.py`); el operador $T$, autoadjunto, positivo, con $\|\widehat{Tg}\|_1\le\sqrt{|\Gamma|/|X_1|}\le q^{1/200+o(1)}$; las dos aplicaciones de positividad, con $g_0=\mathbf1_{B<0}$ y después $B$;
    - §4: la medida $\beta(\mu\otimes\lambda+\lambda\otimes\mu)-\beta^2\lambda\otimes\lambda\ge0$ porque $\mu\ge\beta\lambda$; la minoración (5); el desenlace $3\alpha\le8\alpha^2$, que da $\alpha\ge3/8$ (`constantes.py`).
  - En `haces.md`:
    - subcuerpos (§2): ausencia del signo en las dos órbitas de $\mathrm{PGL}_2(\mathbb F_r)$; proyección invariante $O(r^{-1/2})$; $|\chi(s)|=O(\sqrt r)$ por ortogonalidad de columnas, lo que da $O(r^{-1/2})$ en media y $O_\epsilon(q^{3/4})$ involuciones de $S$;
    - clases laterales (§3): un punto o una pareja preservados dan una recta; $\operatorname{tr}(uh)=0$ tiene rango $\ge2$ sobre $\mathbb F_r$ salvo si $u$ es proporcional a una matriz sobre $\mathbb F_r$; queda solo el caso $r=\sqrt q$;
    - aplanamiento (§4): umbral $q^{-5/2}$, Plancherel en la Steinberg y perfección de $\mathrm{SL}_2$ para $q>3$.
  - He contrastado con el PDF de arXiv 1309.1975 (p. 12) que la proposición 3.3 de BGGT es exactamente el teorema del producto que se usa: $|\tilde G|^{\delta'}$-subgrupo aproximado con $|\tilde G|^\delta\le|A|\le|\tilde G|^{1-\delta}$ implica que genera un subgrupo propio del recubrimiento acotado.
  - No he consultado el lema 3.8 de Breuillard ni el teorema D de Faber. Son la forma estándar de Bourgain–Gamburd y de la clasificación de Dickson.
  - Reservas: la cadena de dependencias es larga y nunca la ha revisado un humano; no hay formalización; el resultado es asintótico y no efectivo.
- Primer paso problemático: ninguno de validez. Imprecisión: en §3, «al menos $\epsilon q$ altas … $<-2\epsilon$» necesita cambiar $\epsilon$ por $c\epsilon$ según $|X_0|/q$. El texto lo cubre con «ajustando $\epsilon$».
- Cómputo: no tiene programa. `constantes.py` confirma el álgebra final.
- Discrepancias: el README enlaza «refinamiento a cinco octavos» a la revisión en lugar de a la prueba. La revisión cita conteos de involuciones de subcuerpos («2, 4 y 6») y de exteriores («2316 … 452187») que no están guardados. El diario habla de «tres revisiones independientes que confirmaron la cota»; fueron revisiones internas de agentes sin evidencia conservada.
- Corrección mínima propuesta: en el README, enlazar `proofs/cinco-octavos.md` y describir la revisión como interna.

## iteracion.md
- Enunciado: con las mismas hipótesis, $|A\cap D|\le((\sqrt5-1)/2+o(1))n$, con las mismas extensiones a ventanas $v+o(v)$ y al recorte en un fallo.
- Veredicto: CORRECTO CON RESERVAS.
  - Verificado:
    - $P(0)$, y que $P(\lambda)$ implica $\lambda\le\alpha$;
    - (2) mediante las dos aplicaciones de positividad: solo usa $P(\lambda)$ y $\|\widehat{Tg}\|_1\le q^{1/200+o(1)}\le q^{1/100}$;
    - el desarrollo exacto que da $\nu$ (`constantes.py`);
    - (3) con `palabras.md`, con $\omega=1$ y $f,g=z\mathbf1_{I_i}$, y coste $q^{1/100-1/30}$;
    - §3: $h/2+\ell^2/2=\ell/2$, de modo que la franja da igualdades enteras con $c/v\in J$; $y(c)\ge z(a)z(b)$; la cadena de cuatro desigualdades, con el coste de $g_-$ y $\bar g\ge-o(1)$; $\nu(S_h)$; la estimación $\langle\mathbf1_Jg\rangle=\ell\bar g+O(\ell^2)+o(1)$ por sustitución de $\{c\in J\}$ por $E$, que evita las sumas incompletas no uniformes en $j$;
    - §4: el incremento $1-2\alpha+(2\alpha-1)\lambda-\lambda^2$ es decreciente y vale $1-3\alpha+\alpha^2>0$ en $\lambda=\alpha$ si y solo si $\alpha<(3-\sqrt5)/2$; el número de pasos es finito (para $\alpha=0{,}381$ bastan 3).
  - La iteración en sí no tiene huecos.
  - `palabras.md` (palabra de seis involuciones):
    - $\|Ug\|^6\le\langle g,(U^*U)^3g\rangle$; $U^*$ tiene la misma forma porque $\phi_x\circ\tau_x=\phi_x$;
    - partición en bloques por condición $(z,r)$ racional con $\ge q^{3/4}$ exteriores, o bloque disperso $\ge q^{19/20}$;
    - en los tres casos (disperso, multiplicativo con la fibra de $s$, aditivo con los polos $w_0,\dots,w_6$) he comprobado que las prohibiciones excluyen $O(1)$ o $O(q^{3/4})$ elecciones, que las fibras guardadas sobreviven en el producto y que la reconstrucción desde $E$ ($|E|\le24$) es $O(1)$. En el caso multiplicativo, la inducción «los puntos guardados no tocan $z$» se sostiene porque $\tau_{x_i}^{-1}(z)=d_{x_i}\in S_{x_i}$;
    - la fórmula de la derivada $\phi_x'(z)=\det(L_z,L_{d_x})/\det(L_r,L_{d_x})$, inyectiva en $d_x$;
    - la cuenta final $O(q^{-1/5}+q^{3/2}M^{-3}+q^{-1/4})$, que da $q^{-1/30}$.
  - Característica 2:
    - polo doble aditivo: $\psi(\xi(A/w^2+B/w))=\psi((\sqrt{\xi A}+\xi B)/w)$;
    - los caracteres multiplicativos tienen orden impar, así que no hay fibras dobles con $\chi^2$ trivial;
    - la cónica $V^2-4UW$ solo se usa en característica impar.
  - Reservas: las mismas que para cinco octavos, más `palabras.md`, que es el lema más nuevo y el menos contrastado. La revisión dice que comprobó 8018 y 3048 palabras en $\mathbb F_8$, pero no conservó el código.
- Primer paso problemático: ninguno.
- Cómputo: `constantes.py` coincide: umbral $0{,}381966\ldots$ y cota $0{,}618034\ldots$.
- Discrepancias: el README dice que «la última revisión verifica la iteración». Es más fuerte de lo que hay: es una revisión interna de agentes sin evidencia reproducible guardada. El roadmap marca [x] los tres hitos citando solo esas revisiones. `research/active.md` no menciona estas cotas, así que no hay nada que corregir allí.
- Corrección mínima propuesta: rebajar la frase del README (ver abajo) y declarar que la verificación es interna y no formal.

## Revisiones previas
Las objeciones que registran las tres revisiones están incorporadas al texto actual: extremo del hueco 2, orden de las operaciones en Faber, coste de $g_-$, exponente de la norma de Fourier, polo doble en característica 2 y simplificación a rectángulos. Ninguna conserva sus scripts de control, contra la regla de AGENTS.md de guardar el código en `experiments/`. Las cifras que citan no se pueden reproducir. Lo que sí he podido reproducir (`interseccion.py`) coincide.

## Resumen

| Archivo | Veredicto | Una línea |
|---|---|---|
| interseccion.md | CORRECTO CON RESERVAS | La cuenta de $1\le3\alpha$ y las extensiones son correctas; depende de los lemas de cuerpos. |
| interseccion-campos.md | CORRECTO CON RESERVAS | Identidades rehechas a mano; `interseccion.py` reproduce 1356/1292; `signos.py` confirma $O(1)$ excepciones y correlaciones $\le3\sqrt q$. |
| cinco-octavos.md | CORRECTO CON RESERVAS | Positividad, doble aplicación y $3\alpha\le8\alpha^2$ verificadas; `haces.md` (subcuerpos, BGGT 3.3) correcto en lo revisado. |
| iteracion.md | CORRECTO CON RESERVAS | La iteración es correcta; `palabras.md` (seis involuciones) es coherente en los tres casos, incluida la característica 2; sin verificación externa ni formal. |

Todas las reservas son de la misma clase: una cadena de lemas analíticos largos, revisada solo por agentes, sin Lean, con teoremas externos (Wan, Weil, Cochrane–Pinner, Faber, Breuillard, BGGT) de los que solo he cotejado BGGT 3.3. Los resultados son asintóticos y no efectivos, y no dicen nada sobre $N=585$ ni sobre la existencia de fallos. No he evaluado la novedad.

## Afirmaciones del README y de active.md que habría que rebajar
1. README: «La [última revisión](../../review/2026-12-22-iteracion.md) verifica la iteración.» Proponer: «Revisión interna por agentes, sin evidencia conservada; auditoría con controles reproducibles en `experiments/auditoria/06-interseccion/`. Sin revisión humana ni formalización.»
2. README: «El [refinamiento a cinco octavos](../../review/2026-12-22-cinco-octavos.md) trata también los subcuerpos y las excepciones binarias.» El enlace debería apuntar a `proofs/cinco-octavos.md` y `proofs/haces.md`. Basta con decir «el refinamiento intermedio a cinco octavos», ya superado.
3. README: «solo puede coincidir en una fracción $(\sqrt5-1)/2+o(1)$». Matizar a «a lo sumo, asintóticamente y sin cota efectiva, solo si hay infinitos fallos y en los tamaños $n$ en que existe un modelo clásico». Hoy se dice en parte, pero falta que no es efectivo.
4. README: «Para las reglas densas de la ventana, la pérdida al introducir una marca ajena sube a $(3-\sqrt5)/2-o(1)$». Es correcto si `ventana.md` excluye el caso enteramente periódico. Ese caso lo trata `ventana.md` l. 74, que no es de mi bloque.
5. Diario, ll. 139, 163 y 169: «revisión independiente … confirmó». Rebajar a «revisión interna por agentes».
6. `research/active.md`: no menciona estas cotas, así que no hay nada que rebajar.
