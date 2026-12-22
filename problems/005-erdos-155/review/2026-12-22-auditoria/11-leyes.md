# Bloque leyes de listas y programa de pares

Auditoría del 22 de diciembre de 2026. Versiones examinadas (SHA-256 abreviado): ley 93ca96155ebf, akwei 818a01ad9ca4, nucleos 2c82080e539f, ponderacion 61e24b94ed14, ocupacion e7cbfb45742c, matrices 0bca1506b8b2. Coinciden con las versiones que citan las revisiones internas, así que el texto no cambió después de esas revisiones.

**Fuentes descargadas y leídas** (copias en `$TMPDIR/aud11/dl`, fuera del repositorio):
- Akwei, *The limit of vector-valued smoothing…*, versión GitHub del 5 de octubre de 2026 (blob 15609b5a…): §7.2 a §7.4, definición 7.2, lemas 7.4 y 7.5, (7.7) a (7.9), teorema 7.6 y conjetura 7.7.
- Akwei, la misma obra, versión del 16 de noviembre (`limit_vector_smoothing.pdf`, árbol 6142ad44…): introducción, §7 completa, apéndice E y tablas 4, 5 y E1.
- Akwei y Williams, *An effective four-unit bracket…*, Zenodo 24015162, v3 del 6 de noviembre: PDF y ZIP de material complementario. Se leyó también la ficha de Williams en Zenodo 23607543 (v1.6.0, 24 de octubre).

**Script de comprobación propio:** `python3 problems/005-erdos-155/experiments/auditoria/11-leyes/comprobar_constantes.py`, ejecutado desde la raíz del repositorio. Tarda unos 0,2 s y pasan los 18 controles. Comprueba lo siguiente:
- el ejemplo N=3, en aritmética exacta;
- las inversiones a 80 dígitos que dan 4/9, 0 y −1/18;
- los desarrollos 17/9 y −2c√n, junto con n+C'/2−c²;
- la identidad de masa λ²S=n²/(√S+c)²;
- el Taylor de M en ponderacion;
- la ley triangular del redondeo con desplazamiento común, de forma exacta;
- la desigualdad (2) de ocupacion en unos 3000 casos aleatorios exactos;
- las fracciones de efectiva.md que hereda matrices.md (395307/6422528, 253954587732967/4511594708992000000 y el margen 61/180000);
- la comparación con la tabla 5 de Akwei.

**Qué probó Akwei, exactamente y dónde.**
1. **Versión de octubre.** La definición 7.2 introduce el programa ĥ2(N). La proposición 7.3 da la cota superior con constante c. La construcción (7.7)–(7.9) usa el agujero de Fejér con perfil triangular de anchura ℓ≈√N. El teorema 7.6 comprueba la cota inferior numéricamente en 10^4–10^7, con un déficit de unos 1,03. La conjetura 7.7 afirma ĥ2(N)=√N+cN^{1/4}+O(1). Las restricciones de sumas y de Sherali–Adams aparecen en §7.4.
2. **Versión del 16 de noviembre, teorema 7.7 y apéndice E.** La conjetura queda demostrada, con estas partes:
   - (a) cota inferior con déficit 2+(8/3)D₊≈2,608;
   - (b) cota superior +4/9+3C/(32√2)+o(1);
   - (c) el mismo resultado con sumas y Sherali–Adams.

   El texto dice que la primera prueba es de Akwei, del 14 de octubre ([3], «V6 Theorem 6.6»), y que Williams dio otra efectiva de forma independiente (v1.6.0: −2572 y +1 desde 2^60). El apéndice E ya promedia todo el perfil sobre la ventana de ℓ sitios y rebaja H.
3. **Akwei y Williams, v3 (6 de noviembre).** Dan −3 ≤ ĥ2⁺ − (√N+cN^{1/4}) y ĥ2 − (√N+cN^{1/4}) < 1 para N ≥ 26^4. El «1/18 lower reserve» de ese trabajo es un margen técnico de su prueba (E(x)<1/18, con 26/9+1/18=53/18<3). No tiene relación con el −1/18 de ocupacion.md. Conviene dejarlo escrito para que nadie los confunda.
4. **Lo que no hay en esas fuentes.** No se demuestra que los momentos procedan de un conjunto aleatorio genuino. La tabla 6 de Akwei solo hace genuinos los átomos. Tampoco se trata el límite de Kløve. La mejor constante inferior es ≈2,6 en Akwei y 3 en Akwei y Williams; Akwei indica que ≈1,11 sería alcanzable. La mejor superior es 4/9+… en Akwei y +1 en Akwei y Williams.

## ley.md
- **Enunciado.**
  - Para c=2√2/3, todo a>0 y todo Y suficientemente grande (en función de a) hay una ley sobre listas de n=√Y+cY^{1/4}+O_a(1) reales distintos en [0,Y], con n fijo, que cumple E Σ_{x<y} w(y−x) ≤ ∫_0^Y w para toda w≥0.
  - La intensidad f cumple ‖f‖∞ ≤ 2Y^{-1/4} y la densidad de pares es ≤ f(x)f(y). Además ∫f² ≤ 2−aY^{-1/4}.
  - Corolario (7): C_n = n²−(4√2/3)n^{3/2}+O(n) para C_n = lim_I M(I,n−1)/I. La cota inferior procede de traslaciones.md y la superior de esta ley mediante limite.md §5. También se deduce el límite de la fracción no cubierta de Ma y Yi.
- **Veredicto:** CORRECTO CON RESERVAS.
- **Primer paso problemático:** ninguno falso. Se comprobaron estos pasos:
  - (5) en d=0, que da (3) si 2A>a;
  - la cota ≥p_ℓ(y−x) para la probabilidad de compartir celda, que sale de v(y)−v(x) ≤ δ(y−x) ≤ (y−x)/ℓ;
  - (6), que sale de g ≤ δ y ‖δ1−g‖₁=O(δH);
  - el balance H²/(2ℓ) ≤ S−CH, que se obtiene con A>C/√2;
  - los tres rangos de d y el átomo opuesto, que solo actúa en [S−ℓ, Y];
  - el desarrollo de §4: √Y+cY^{1/4} = n+C'/2−c²+O(n^{-1/2}), verificado numéricamente.

  Reservas:
  1. La «constante absoluta C» de (6) y la elección de A no se cuantifican.
  2. Depende de shearer.md (9) (identidad (5.3) de Cintioli / lema 7.4 de Akwei) y de limite.md §5 (forma continua y Kahn), que no forman parte de este bloque.
  3. La mitad inferior de (7) depende de traslaciones.md.
  4. No se ha simulado numéricamente la construcción.
- **Cómputo:** no cita programas. Controles de §4 en el script: coinciden.
- **Discrepancias:** el README dice «una distribución de listas da C_n=…+O(n)». Solo da la mitad superior; la inferior es traslaciones.md.
- **Atribución:** es correcta. El déficit triangular es el agujero de Fejér de Akwei (7.7)–(7.9) y la convolución de todo el perfil está en el apéndice E. Lo propio es realizarlo con una ley de listas (partición con origen aleatorio en la variable de masa) y la aplicación a Kløve. No consta en las fuentes leídas. Sobre el límite de Kløve, la búsqueda fue muy limitada y la prioridad sigue sin comprobar.
- **Corrección mínima propuesta:** ninguna en la prueba. Para el resumen, ver la lista final.

## akwei.md
- **Enunciado.**
  - ĥ2(N)=√N+cN^{1/4}+O(1).
  - Lo mismo vale para el máximo restringido a momentos (p,Γ) de un conjunto aleatorio A⊆{0,…,N−1}, con las sumas de §7.4 de Akwei impuestas en esperanza.
  - §2 da una cota superior independiente P ≤ √N+cN^{1/4}+4/9+O(N^{-1/4}).
- **Veredicto:** CORRECTO CON RESERVAS.
- **Primer paso problemático:** no es un error, sino una presentación que exagera lo propio. «Con esto se reproduce el teorema 7.7 en orden de magnitud del resto y se obtiene también para el máximo restringido a leyes de subconjuntos.» La parte superior para leyes de subconjuntos es un corolario inmediato de Akwei 7.7(b), y también de Akwei y Williams (+1), porque toda ley de subconjuntos es factible para ĥ2. La prueba de §2 es correcta: E_h(p) ≤ P(h+h²) por Γ⪰pp^T y Γ≥0, comparación con σ, peso 4t y cuadrática en √P. Las cuentas dan 4/9, verificado. Pero es una variante de la proposición 7.3 de Akwei y del método de Chen, y matrices.md la supera.

  La aportación real es la mitad inferior para leyes genuinas (§1). Pasos comprobados:
  - la ley triangular del redondeo con θ común, verificada de forma exacta;
  - la pérdida por duplicados ≤ 1/2;
  - la cota de sumas ½∫f²+‖f‖∞ ≤ 1−Y^{-1/4} con a=6;
  - Sherali–Adams, que se cumple automáticamente.

  El ejemplo N=3 se verificó de forma exacta: (3I−J)/8, media 3/2 y varianza 0. Prueba que el conjunto factible es estrictamente menor, no que lo sea el óptimo, y el archivo lo reconoce.
- **Cómputo:** no cita programas. Script: N=3 y 4/9 coinciden.
- **Discrepancias:**
  - README: «Akwei ya había establecido el segundo resultado para matrices semidefinidas». Es ambiguo y no da la fecha de prioridad (14 de octubre, V6 teorema 6.6) ni el resultado efectivo con sumas.
  - hypotheses.md H48 todavía dice «La conjetura 7.7 de Akwei da…». Desde el 14 de octubre es un teorema.
- **Corrección mínima propuesta:**
  1. En §2, sustituir la última frase por: «La cota superior para leyes de subconjuntos es consecuencia inmediata de Akwei, teorema 7.7(b); esta sección solo da otra prueba, superada por matrices.md».
  2. Citar explícitamente Akwei V6 (teorema 6.6, 14 de octubre) y Williams v1.6.0 (24 de octubre) como primeras pruebas.

## nucleos.md
- **Enunciado.** Con c=2√2/3: 16/9·n−O(n^{5/6}) ≤ C_n−n²+2cn^{3/2} ≤ 17/9·n+O(√n). La cota inferior procede de traslaciones.md. La superior se obtiene con una ley de n marcas reales en [0,L], L=(√n−c)²+1+B/√n, cuya densidad de distancias es ≤ n.
- **Veredicto:** CORRECTO CON RESERVAS.
- **Primer paso problemático:** ninguno. Se comprobaron estos pasos:
  - (2): M=n+l−1−B/√n+O(1/√n);
  - (3): átomo 2m²=M, densidad ≤ M para |z| ≤ S/3;
  - (5), una identidad exacta;
  - las tres propiedades de las generaciones: π_j=O(1/n), reinicio O(n^{-2}), E|l−1|=O(1/√n);
  - (6), donde el sentido de la desigualdad es el que hace falta porque el estado reiniciado tiene R≤1;
  - el telescopado, que da ≤4/n;
  - el rango d ≥ L/4, donde el átomo opuesto vale (M/2)E‖q‖∞ ≤ 3n/4+O(1);
  - c²+1=17/9, verificado.

  Reservas: depende de shearer.md (9) y limite.md §5, y la mitad inferior de traslaciones.md. Las constantes no se cuantifican: el revisor interno dio 44/n, 968/n² y 5324/n, que no he rehecho.
- **Cómputo:** no cita programas. Script: 17/9 coincide.
- **Discrepancias:** README, diario y hoja de ruta coinciden con el enunciado. Lo que el README llama «revisión independiente» es una revisión interna por un agente.
- **Corrección mínima propuesta:** ninguna.

## ponderacion.md
- **Enunciado.** C_n ≤ n²−2cn^{3/2}+(17/9)n−2c√n+O(1).
- **Veredicto:** CORRECTO CON RESERVAS.
- **Primer paso problemático:** ninguno. Se comprobaron estos pasos:
  - el invariante q≥2/5, que da l_i≤5/2;
  - (2): Σl_i=L−h;
  - (3): E_ρ l=(L−E_ν h)/n=1−2c/t+O(1/n);
  - el Taylor M=n−(1+c/t)Δ+O(1/n), verificado: error·n se estabiliza en valores acotados para Δ∈[−3,2];
  - (4), por medias armónica y aritmética;
  - la identidad clave E_ν[M(1+R_q)]=H_j(1+Z_j) y E_ν Σ R_{q_i}=nZ_{j+1}, exacta, que elimina la correlación entre l y R_q;
  - el telescopado sobre n³ generaciones, que da O(n^{-3/2});
  - el átomo opuesto con un recorte h uniforme en [0,8/t]: (n/2)(3/2+2/8)=7n/8.

  Nota: la mejora −2c√n+O(1) solo afina el resto de la cota superior. Como el hueco entre 16/9 y 17/9 sigue siendo lineal, no fija nada nuevo del desarrollo de C_n.
- **Cómputo:** no cita programas. Script: −2c√n+D coincide.
- **Discrepancias:** ninguna. active.md enlaza ponderacion.md para «entre 16/9 y 17/9», lo cual es correcto, aunque la cota 16/9 procede de traslaciones.md.
- **Corrección mínima propuesta:** ninguna.

## ocupacion.md
- **Enunciado.** Sea H(N) el máximo de E|A| para conjuntos aleatorios A⊆{0,…,N−1} con ≤1 par esperado por diferencia y ≤1 por suma (incluida la diagonal). Con Y=N−1:

  √Y+cY^{1/4}−1/18−O(Y^{-1/4}) ≤ H(N) ≤ ĥ2⁺(N) ≤ ĥ2(N) ≤ √Y+cY^{1/4}+O(Y^{-1/12}).

  La cota superior se toma de matrices.md.
- **Veredicto:** CORRECTO CON RESERVAS. Las reservas son las de nucleos.md y matrices.md.
- **Primer paso problemático:** ninguno. Se comprobaron estos pasos:
  - el relleno de Bernoulli, que da ocupación u_i exacta y media n exacta;
  - (2): covarianza igual a la de los complementarios, 1−e^{-D} ≥ D−D²/2 y (1−u_i)(1−u_j)(1−D/2) ≥ 1−2(u_i+u_j); verificada de forma exacta en unos 3000 casos;
  - T_{r,d}1=1/r;
  - los costes C₀=80, C₁=12 y D=185 > 2(C₀+C₁), donde el factor λ²≥1/2 se obtiene con W=√(2(S−D)) y 2m²=M−Dλ²;
  - las sumas: tamaños de las franjas, probabilidad ≥1/2 de |s−T| ≥ K√n/4 y la cota 2−K/(16√n);
  - §5: x=√Y+cY^{1/4}−1/18+O(Y^{-1/4}), verificado numéricamente a 80 dígitos;
  - la mezcla de dos tamaños con E R(n)=1, que da E n=x+O(1/x).

  Es una cota para una relajación con presupuestos en esperanza. El archivo lo dice: «no da una cota inferior análoga para F(N)».
- **Cómputo:** no cita programas. Script: −1/18 y (2) coinciden.
- **Discrepancias:**
  - El diario (línea 365) dice «Es una barrera para este tipo de certificado superior». Habría que precisarlo así: «ningún argumento que use solo los momentos de pares de un conjunto aleatorio, los presupuestos de diferencias y sumas en esperanza y Sherali–Adams puede bajar el término constante de −1/18».
  - Comparación con datos exactos de Akwei (tabla 5, ĥ2(N) por SDP para N≤180): ĥ2(N)−(√Y+cY^{1/4}) crece monótonamente de +0,10 (N=20) a +0,183 (N=180). No contradice O(Y^{-1/12}), porque Y^{-1/12}≈0,65 en N=180. Pero no hay ningún indicio numérico de que el exceso empiece a bajar hacia [−1/18,0], y la cota efectiva <1/5 desde 2^22 no se puede contrastar aquí.
- **Corrección mínima propuesta:** ninguna en la prueba. Añadir a la ficha la advertencia numérica.
- **Novedad:** −1/18 mejora el 2,608 de Akwei y el 3 de Akwei y Williams en las fuentes leídas. La prioridad no se ha comprobado fuera de ellas.

## matrices.md
- **Enunciado.**
  - Toda solución factible del programa base de Akwei (sin sumas) cumple P ≤ √Y+cY^{1/4}+O(Y^{-1/12}).
  - P < √Y+cY^{1/4}+1/5 si Y ≥ 2^22. También vale con Y=N.
- **Veredicto:** CORRECTO CON RESERVAS. Está condicionado a traslaciones.md (parte asintótica) y a efectiva.md (1/5), que no pertenecen a este bloque.
- **Primer paso problemático:** ninguno.
  - (2) es tr((Γ−pp^T)·Gram) ≥ 0.
  - (3) usa Γ≥0 y el presupuesto por distancia.
  - Revisé paso a paso que traslaciones.md §3–§6 y efectiva.md §2–§5 solo usan, en cada punto, cotas superiores de normas cuadráticas de sumas ponderadas (transferibles por (2)) y funcionales lineales en los pesos. La primera cuenta de §4 da exactamente PW+(s−P+W)W². En §4 de efectiva, la diagonal se cancela con w=1/(2δ). No se usa que los extremos sean marcas ni la integralidad.
  - Con s=Y/P ≥ (P−1)/2 se tiene s/W ≥ W/6, como se afirma.
  - La inversión 16/9 → resto O(Y^{-1/12}) está verificada: con 16/9 exacto el resto tiende a 0, y el error O(P^{5/6}) da O(P^{-1/6}).
  - Las fracciones 395307/6422528, 253954587732967/4511594708992000000 y el margen 61/180000 se verificaron de forma exacta.
- **Cómputo:** script, en 0,2 s. Todo coincide.
- **Discrepancias:**
  - Ver el aviso numérico de la tabla 5 en ocupacion.md: el exceso ya vale 0,183 en N=180 y sigue creciendo.
  - El umbral 2^22 ≈ 4,19·10^6 es mayor que el 26^4=456976 de Akwei y Williams, así que en [26^4, 2^22) solo vale +1. El archivo lo indica correctamente.
- **Corrección mínima propuesta:** ninguna en la prueba. Su validez depende de traslaciones.md y efectiva.md: si su auditoría encuentra un hueco, matrices.md y el lado superior de ocupacion.md caen con ellas.

## Revisiones previas
Se leyeron después de formar el juicio propio: review/2026-12-22-ley.md y review/2026-12-22-nucleos.md. Las objeciones registradas están resueltas en el texto actual, cuyos hashes coinciden con los revisados:
- arco de la circunferencia como desigualdad;
- presupuesto solo tras promediar;
- atribución a la versión de noviembre;
- independencia condicional de los Bernoulli;
- ordenar y restar la menor marca.

Las cifras del revisor 61/180000 y 253954587732967/… se reproducen. No reproduje los 28 756 y 54 896 casos del revisor; esos programas no están en el repositorio. Son revisiones internas hechas por agentes, no revisión por pares.

## Resumen

| Archivo | Veredicto | Una línea |
|---|---|---|
| ley.md | CORRECTO CON RESERVAS | La ley de listas realiza el agujero de Fejér de Akwei. La C_n superior depende de limite.md §5 y la inferior de traslaciones.md. |
| akwei.md | CORRECTO CON RESERVAS | Lo nuevo es solo la mitad inferior para leyes genuinas. La superior es corolario inmediato de Akwei 7.7(b), y §2 solo reprueba 4/9. |
| nucleos.md | CORRECTO CON RESERVAS | 17/9 por telescopado de autocorrelaciones. Dependencias fuera del bloque. |
| ponderacion.md | CORRECTO CON RESERVAS | −2c√n+O(1) con ponderación 1/M y recorte aleatorio. No cambia el hueco lineal de 1/9. |
| ocupacion.md | CORRECTO CON RESERVAS | −1/18 para H(N), una relajación en esperanza. No dice nada de F(N). |
| matrices.md | CORRECTO CON RESERVAS | Traslado válido de traslaciones.md y efectiva.md al SDP, condicionado a esas pruebas. Datos de Akwei para N≤180 aún crecientes (+0,183). |

## Frases de README/active.md que conviene rebajar o precisar

1. README: «Con c=2√2/3, [una distribución de listas](../../proofs/ley.md) da C_n=n²−2cn^{3/2}+O(n) para el límite de Kløve.» Precisar: «da la cota superior; la inferior procede de [traslaciones](../../proofs/traslaciones.md)».
2. README: «el término lineal queda acotado entre 16/9 y 17/9 con [revisión independiente]». Precisar que es una revisión interna por un agente y que la cota 16/9 depende de traslaciones.md.
3. README: «Akwei ya había establecido el segundo resultado para matrices semidefinidas.» Reescribir así: «Akwei ya demostró ĥ2(N)=√N+cN^{1/4}+O(1), también con sumas y Sherali–Adams (V6, teorema 6.6, 14 de octubre; teorema 7.7 de la versión del 16 de noviembre). Akwei y Williams (v3, 6 de noviembre) dan [−3,+1] desde 26^4. Aquí solo es nuevo que la cota inferior se alcanza con momentos de un conjunto aleatorio.»
4. README: «El resto queda entre −1/18−O(N^{−1/4}) y O(N^{−1/12}) en ambos modelos.» Añadir: «para las relajaciones con presupuestos en esperanza (H, ĥ2⁺, ĥ2); la cota inferior no dice nada de F(N); la superior está condicionada a traslaciones.md. Los valores exactos de Akwei para N≤180 aún muestran un exceso creciente de +0,18.»
5. active.md: «Los presupuestos de pares en esperanza dan un intervalo de anchura 1/18+o(1) para el óptimo de la relajación.» Es correcta en forma, pero hay que añadir que está condicionada a traslaciones.md y nucleos.md, sin revisión externa.
6. hypotheses.md H48 (no es README, pero queda desfasado): «La conjetura 7.7 de Akwei…» debe decir «el teorema 7.7».
7. journal.md, línea 365: «Es una barrera para este tipo de certificado superior.» Precisar qué clase de argumentos bloquea, según se indica en ocupacion.md.
8. literature.md: añadir que el «1/18 lower reserve» de Akwei y Williams es un margen técnico (26/9+1/18<3) y no el mismo −1/18.
