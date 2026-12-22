# Bloque energía, cardinalidad y cota efectiva

Auditoría del 22 de diciembre de 2026. Escribí desde cero un contraste propio en `P/experiments/auditoria/08-energia/comprobaciones.py`, con biblioteca estándar y sin leer archivos. Para reproducirlo:

```bash
cd problems/005-erdos-155/experiments/auditoria/08-energia && python3 -B comprobaciones.py   # 0,7 s
```

El script comprueba las identidades del perfil L. Calcula L con el método de pasos y extrapolación de Richardson, y obtiene ∫(L−J)=∫(L²−J)=0,66666666, ‖Δ_hL‖²=h y |L−1|≤2^{−k} en [k,k+1). Contrasta las fórmulas cerradas de B y max|B| en [1,2] (0,00824). Verifica con fracciones exactas las constantes de `efectiva.md`, incluido el polinomio del exceso para todo W≥64, y la cifra 32939 frente a 32938 en N=2^{30} y en toda la sucesión 2^{8j+6}. También contrasta P(Ht)/H y la desigualdad (4) de `traslaciones.md`, el álgebra de la sección 6, la inversión de Q, las constantes de `huecos.md` y `puntas.md` y los pesos de coseno de `suavizado.md`. Todo pasa.

Los programas del repositorio se copiaron a `$TMPDIR` y se ejecutaron con Python 3.15.3:

```bash
T=$(mktemp -d); cp experiments/{perfil,puntas,tramos}.py "$T"; cd "$T"
python3 -B perfil.py; python3 -B puntas.py; python3 -B tramos.py
```

## Contexto bibliográfico (web, 22-12-2026)

El coeficiente de N^{1/4} **no** es un récord nuevo y el laboratorio no lo reclama. La ficha [5a de Tao](https://teorth.github.io/optimizationproblems/constants/5a.html) recoge, entre otras, estas cotas para el coeficiente de N^{1/4}:

- BFR21 da 0,998, O'Bryant22 da 0,99703 y Carter–Hunter–O'Bryant (Acta Math. Hungar. 2025) da 0,98183. El encargo atribuye 0,998 a Carter–Hunter–O'Bryant, pero ese valor es de Balogh–Füredi–Roy.
- Hou–Zhao, de julio de 2026, da 0,9435. COT26 (arXiv:2610.36207v2, cor. 1.2) da √N+0,94304N^{1/4}+0,44466 desde k≥483, y para todo k da √N+0,945N^{1/4}+0,447.
- Umaru (5 de diciembre, Lean) da √N+(2√2/3)N^{1/4}+4/9 desde N≥10^7.
- **Voskresenskii (21 de diciembre de 2026, Lean 4.37, [Zenodo 10.5281/zenodo.25464862](https://doi.org/10.5281/zenodo.25464862)) da √N+(2√2/3)N^{1/4}+4/9 para todo N≥0.** Este antecedente falta en `literature.md` y en el manuscrito.

Cintioli (arXiv:2612.00687v3, teorema 1.6, leído en el PDF) da D≥(n²−q*n^{3/2}+(8/9)n)/γ−O_γ(√n). Al invertir se obtiene el sumando 4/9. No hallé ninguna fuente con corrección lineal 16/9, con un sumando que tienda a cero ni con el sumando 1/5. Busqué en la ficha 5a, en su historial, en arXiv y en buscador general. La aportación del bloque está, por tanto, en el término constante y no en el coeficiente 2√2/3. No es una afirmación extraordinaria frente al coeficiente publicado, pero sí sería nueva en el sumando. La prioridad sigue sin probarse.

## energia.md
- **Enunciado.** Fijados p y γ, para familias de p reglas reales de n marcas, con ≤γ diferencias en cada [a,a+1) y diámetro medio D, se cumple liminf_n ((γ/p)D−n²+(4√2/3)n^{3/2})/n ≥ 16/9. También da una condición de igualdad, con perfil g_e=(3/2)(1−3x/4)_+, y el corolario para fallos 8t²−(32/3)t^{3/2}+(64/9−o(1))t.
- **Veredicto: CORRECTO CON RESERVAS.**
- **Primer paso problemático.** No hay ninguno falso. Los pasos al límite están esbozados, no detallados. Son la convergencia vaga sin átomos, «f_j(0−)→e−1» por la energía en [−K,0], Fatou en las zonas y la identificación τ=ν a partir de V(h)≥0. Los comprobé y se sostienen. Las cuentas (3), (5), (6), (7), (9), (10) y la igualdad de Cauchy 4/9→8/9 cuadran. El teorema es además un caso particular de `traslaciones.md` (b fijo), así que no es crítico.
- **Cómputo.** No cita programas. La comprobación numérica del perfil está en mi script.
- **Discrepancias.** No hay.
- **Corrección mínima.** Indicar que el enunciado se sigue de `traslaciones.md`. Solo aporta de forma independiente la condición de igualdad.

## traslaciones.md
- **Enunciado.** Para n, p≥1, γ>0, b=γ/p y p reglas reales con la condición de ventanas unitarias: bD ≥ n²−(4√2/3)n^{3/2}+(16/9)n−O(n^{5/6}+b√n), con constante absoluta. Aplicado a los fallos da N_t−N_1 ≥ 8t²−(32/3)t^{3/2}+(64/9)t−O(t^{5/6}) si F(N_1)≥2t−1.
- **Veredicto: CORRECTO.** Revisé las secciones 1 a 6 una por una:
  - La cuenta (2) y (3) por Plancherel.
  - P(0)=4/3 y P≤(a−x)_+ + O(1/H) en [0,2], con P≤0 después por convexidad y signo.
  - ω≥0 en [0,W] y ‖g−ω‖₁=O(H²/W²).
  - Las normas (6) y (7).
  - El déficit P(d)/W por simetría de ψ⊗ψ y la cota (8): √(a³/3)=8/9.
  - Las reglas cortas, el álgebra final λ²B−8/9−32/(27W) y el caso b>W.
- **Primer paso problemático.** No hay.
- **Cómputo.** Las comprobaciones de (4) y de la sección 6 están en mi script.
- **Discrepancias.** No hay.

## incrementos.md
- **Enunciado.** F(N)≤√N+cN^{1/4}+O(N^{−1/12}). Para 1≤h≤N+1, F(N+h)−F(N)≤√(h/2)+c(h/2)^{1/4}+O(h^{−1/12}). Para t fallos en [N,N+L], t≤√(L/8)+(2^{1/4}/3)L^{1/4}+O(L^{−1/12}).
- **Veredicto: CORRECTO** (depende de `traslaciones.md`). La inversión es correcta: Q(z)≥y, Q'(u)−u=(√u−c)(√u−2c), y numéricamente m−z→0 como y^{−1/4}. Las dos puntas comparten como mucho un entero y ningún par.
- **Discrepancias.** El texto dice «No damos todavía una constante explícita para el error ni un umbral». Quedó desfasado con `efectiva.md`. Además compara solo con Umaru.
- **Corrección mínima.** Remitir a `efectiva.md` y citar a Voskresenskii y COT26.

## efectiva.md
- **Enunciado.** Para p listas reales de n marcas, con diámetro ≤D y Σ_j#{0<y−x≤r}≤γr, si Y=γD/p≥2^{22}, entonces n<√Y+(2√2/3)Y^{1/4}+1/5. Corolarios:
  - F(N)<√N+cN^{1/4}+1/5 para N≥2^{22}.
  - El incremento con h/2, para 2^{23}≤h≤N+1.
  - N_t−N_1>2(√(2t+1/45)−√2/3)⁴−2 para t≥1046.
- **Veredicto: CORRECTO.** Comprobé lo siguiente:
  - (2) por conjuntos de nivel y la monotonía de la autocorrelación de g.
  - G exacto, con E|h|=a/3 y E|h|³=a³/10.
  - Las normas de T y de Δ_hT y la cota del error exponencial.
  - La contracción a la mitad: el núcleo e^s(1−1_{t≤s}e^{−t}) es ≥t, con masa común 1/2, lo que da |L−1|≤2·2^{−t}. Es más fuerte que el ρ=1−1/e de Cintioli y también es correcta.
  - La pérdida φ(d)=(2−d)_+³/(3a²).
  - La cancelación exacta de la diagonal con m_e−1/(2δ), la convexidad de φ, I₁ e I₂.
  - La contradicción final 1/5≤1/5−61/180000.
- **Primer paso problemático.** No hay.
- **Cómputo.** Todo exacto con fracciones:
  - I₁/8=395307/6422528 y residuo 253954587732967/4511594708992000000>0. Ambos coinciden.
  - A(64)=0,588447<1177/2000.
  - El exceso n_*G−(2W/3+8/9−a/3) tiene término principal −0,5111/W y es negativo para W≥64. Coincide.
  - 2048+128/3+1/5=31363/15<2092.
  - **N=2^{30}: Umaru da ⌊32768+512/3+4/9⌋=32939. La nueva cota da <32938,867, es decir, ≤32938.** Coincide. El efecto vale para toda N=2^{8j+6} con j≥3. Con j=2 la cota nueva también aplica, pero Umaru no.
- **Discrepancias.** No hay.
- **Corrección mínima.** En la comparación de redondeo, mencionar que Voskresenskii (4/9 para todo N) y COT26 (+0,44466) dan la misma cifra o una peor. La conclusión no cambia.

## perfil.md
- **Enunciado.** B(z)=−2∫_z^∞(L−1) cumple |B(z)|≤2^{1−⌊z⌋}/100 para z≥1.
- **Veredicto: CORRECTO.** Las dos identidades integrales (renovación y cobertura) son correctas. Al restar t·b(t) se obtiene un núcleo ≥0 de masa 1/2, con contracción 1/2 del supremo. Las fórmulas cerradas de B en [0,2] son correctas: las derivé y además las comparé numéricamente. El certificado de Bernstein con e∈(2,7182; 2,7183) y E₇≤e^{−s}≤E₈ es correcto. Se apoya en ∫(L−J)=2/3: está probado en la sección 3 del manuscrito y yo lo comprobé numéricamente.
- **Cómputo.** `python3 -B perfil.py` tarda 0,01 s. Da las filas 8 y 9 idénticas a las del texto y márgenes 119/16200 y 19/2880. Coincide con el diario. Mi cálculo independiente da max|B| en [1,2] = 0,00824.
- **Discrepancias.** No hay.

## huecos.md
- **Enunciado.**
  - Teorema 1: para p listas reales con n>p marcas en total y Σ#{0<y−x≤u}≤γu, se cumple γΣD_j > n(√n−√(p−1/9))². En consecuencia, el hueco máximo cumple g < D−n²/γ+(2√17/(3γ))n^{3/2}−17n/(9γ) para n≥3.
  - Teorema 2: con p∈{1,2}, d=n/p e Y=γmaxD/p, se tiene d<√Y+cY^{1/4}+4/9.
- **Veredicto: CORRECTO.** Comprobé lo siguiente:
  - La suma de trapecios (5) por fuerza bruta.
  - La cobertura 1+r(1−r)²/2 de la tabla lineal y (7).
  - (9) y sus casos v<8/3 y v≥8/3: z≥(3/5)(v−1), U≥13/10, (18/13)²<2 y la reserva 0,632>5/8.
  - La identidad de (11) y el factor 41/40, junto con 15/64>41c²/160.
  - El tramo pequeño: H cóncava, H>0 en [3/2,7] con mínimo 0,0453, y Y≥d(d−1)/2.
- **Cómputo.** Los márgenes de `perfil.py` coinciden. 2√17/3=2,7487 frente a 2√2=2,8284 de Bado y Cintioli (sus (1.10), leídos en el PDF).
- **Discrepancias.** La novedad del coeficiente 2√17/3 no está establecida, porque no se ha localizado el preprint de Bado. El texto ya lo dice.

## puntas.md
- **Enunciado.**
  - (1) F(N)<√(N−1)+c(N−1)^{1/4}+4/9 para N≥2, y la versión con (h−1)/2 para 2≤h≤N+1.
  - (2) L>2(2t−c√(2t−2/9))²−2.
  - (3) Cota de los huecos de las puntas, que asintóticamente es ((16√26−64)/3+o(1))t^{3/2}.
- **Veredicto: CORRECTO** (matemáticamente). Los índices de los recortes cuadran (m=F(N_t)+2≥4t−1, J_m−J_{m−2t+1}≤L+2) y las expansiones también: 32/9 y (16√26−64)/3, comprobadas numéricamente.
- **Cómputo.** `python3 -B puntas.py` tarda 0,16 s y da «13527 cortes, 3780 con marca compartida, 55 máximos e incrementos». Coincide con el diario y con `review/2026-12-22-huecos.md`. Es solo un contraste en intervalos de hasta 14, no una prueba.
- **Discrepancias.** La «cota con 4/9 para todo N≥2» **no es una mejora de umbral**. Voskresenskii (21-12-2026, formalizado en Lean) ya da ≤√N+cN^{1/4}+4/9 para todo N≥0. Lo propio se reduce al argumento N−1 con desigualdad estricta, que es un refinamiento menor, y a la versión para incrementos y para fallos.
- **Corrección mínima.** Citar a Voskresenskii y reformular la novedad.

## tramos.md
- **Enunciado.** Con δ=21/80, uniformemente en 1≤h<M: −(1/2+o(1))S ≤ E(M)−E(M−h) ≤ B/√2+(1/√2+o(1))S. De ahí F(M)−F(M−h)≤(1/√2+o(1))M^{1/4} si h=o(M^{59/80}). Si t≥(1+ε)M^{1/4}/(2√2), entonces L≥(ε²−o(1))M^{59/80}.
- **Veredicto: CORRECTO** (condicional a Baker–Harman–Pintz, teorema publicado). Comprobé lo siguiente:
  - El primo centrado y la construcción de Ruzsa en (4).
  - La varianza (5) y (6), y los tres regímenes de x.
  - En x→x₀, el mínimo min(√α+x₀/2,(1/2−α)/x₀)≤1/√2.
  - La deducción de (3).
- **Cómputo.** `python3 -B tramos.py` tarda 0,13 s y da «2984 reglas, 111986 cotas rectangulares, 296140 cotas con pesos». Coincide con `suavizado.md` y la revisión. Las cuentas rectangulares contrastan (6) tal como está escrita.
- **Discrepancias.** No hay. La novedad frente a Cilleruelo no está establecida; el texto no la afirma.

## suavizado.md
- **Enunciado.**
  - Si √M=O(h) y h=o(R), d≤(B/√2)[1+((π²/8)^{1/3}+o(1))(h/R)^{2/3}].
  - Si h~√M, d≤M^{1/4}/√2+((π²/24)^{1/3}/√2+o(1))M^{11/120}.
- **Veredicto: CORRECTO.** La desigualdad finita (3) es correcta: K(d)≥a−bd²/2 y ‖f_A‖² está entre las dos cotas. Los pesos de coseno dan c=w, a=3w/2 y b=2w·sin²(π/w); lo comprobé para w=3…59. El óptimo es q³=4π²v con valor (π²v/2)^{1/3}. La equidistribución de las puntas da v=1/12, y el exponente (8δ−1)/12=11/120.
- **Cómputo.** El mismo de `tramos.py`, ya citado.
- **Discrepancias.** No hay. El README dice O(M^{11/120}), que es más débil que la constante explícita y por tanto coherente.

## Manuscrito paper/sidon.tex

Los teoremas 1 y 5 y los corolarios 2, 3, 4 y 6 enuncian lo mismo que `traslaciones`, `energia` (igualdad), `incrementos` y `efectiva`. La contradicción final 1/5−61/180000 equivale a la de `efectiva.md` (−7/18000+1/20000). La sección 3 usa la contracción 1−1/e y `efectiva.md` usa 1/2; las dos son válidas. No encontré errores matemáticos. Sí hay defectos bibliográficos y editoriales:

- Solo cita a Umaru para el sumando 4/9. Faltan Voskresenskii (todo N), COT26 cor. 1.2 (0,94304 y 0,44466), Hou–Zhao y Chen (sumando 1 desde 4,6·10⁶, recogido en `literature.md`).
- La declaración final atribuye el trabajo a «OpenAI Codex (GPT-6)». La autoría y la declaración de uso de IA quedan para revisión humana.

## Revisiones previas

En `review/2026-12-21-{energia,traslaciones,efectiva,manuscrito}.md` y `review/2026-12-22-{huecos,tramos}.md`, las objeciones registradas están resueltas en el texto actual:

- La condición conjunta de diferencias en `efectiva`.
- El representante de L.
- Las hipótesis del corolario 2.
- La no consecutividad en `tramos`.

Ninguna revisión detectó la omisión de Voskresenskii, que se publicó el 21 de diciembre.

## Resumen

| Archivo | Veredicto | Nota |
|---|---|---|
| energia.md | CORRECTO CON RESERVAS | Límites esbozados; el teorema es corolario de traslaciones |
| traslaciones.md | CORRECTO | 16/9 con resto O(n^{5/6}+b√n); todas las constantes comprobadas |
| incrementos.md | CORRECTO | Inversión correcta; el texto sobre «sin constante explícita» está desfasado |
| efectiva.md | CORRECTO | 1/5 desde 2^{22} verificado con fracciones; 32939→32938 exacto |
| perfil.md | CORRECTO | Certificado reproducido; max\|B\|=0,00824 en [1,2] |
| huecos.md | CORRECTO | 2√17/3 frente a 2√2; novedad sin confirmar (falta Bado) |
| puntas.md | CORRECTO | Pero «4/9 para todo N» ya lo tiene Voskresenskii (Lean) |
| tramos.md | CORRECTO | Condicional a BHP (publicado); 59/80 correcto |
| suavizado.md | CORRECTO | 11/120 y constantes correctas |
| perfil.py / puntas.py / tramos.py | Salidas coinciden | Contrastes finitos; no son pruebas de lo asintótico |

## Afirmaciones que rebajar o retirar

1. `README.md`: «Se obtiene [la cota con $4/9$](../../proofs/puntas.md) para todo $N\ge2$ usando $N-1$ como argumento». Hay que añadir que Voskresenskii (21-12-2026, Lean) ya prueba ≤√N+cN^{1/4}+4/9 para todo N≥0. Lo propio es el argumento N−1, la desigualdad estricta y la versión de incrementos.
2. `literature.md` (línea 141): «Es una mejora de umbral por una prueba sin formalizar». Hay que retirarla. Además, la sección «Cardinalidad y tercer término» debe añadir Voskresenskii, COT26 cor. 1.2 (0,44466) y Hou–Zhao.
3. `journal.md` (línea 213): «El resultado con sumando $4/9$ cubre ahora todos los $N$». Hay que precisar que no es nuevo.
4. `proofs/incrementos.md`: «No damos todavía una constante explícita para el error ni un umbral de comparación». Está desfasada; remitir a `efectiva.md`.
5. `README.md` («Estimación efectiva») y `paper/sidon.tex`: la comparación «frente a Umaru» es correcta, pero conviene añadir Voskresenskii y COT26. No hace falta rebajar la cifra 32939→32938.
6. `research/active.md`: sin frases que rebajar en este bloque. Sus menciones de 16/9, del sumando 1/5 desde 2^{22}, de M^{59/80} y de la «cota de incrementos para todo tamaño» se ajustan a las pruebas.

La prioridad del sumando que tiende a cero y del 1/5 sigue sin acreditar, aunque no encontré antecedentes. Recomiendo un lector humano especializado antes de cualquier difusión. También valdría la pena formalizar `efectiva.md`, que es finita y está en el estilo de Umaru y Voskresenskii.
