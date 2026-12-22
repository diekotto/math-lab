# Bloque dos traslaciones y curvas

Repositorio sin cambios, salvo los dos scripts nuevos en `problems/005-erdos-155/experiments/auditoria/07-curvas/` (solo biblioteca estándar; semilla fija). Ninguno de los siete archivos de prueba cita programas propios. El único resultado de `grep` en `experiments/` (`sumas.py`, «cajas») es una coincidencia de nombre sin relación.

Comandos de reproducción (desde la raíz del repositorio):

```
python3 problems/005-erdos-155/experiments/auditoria/07-curvas/modelos.py          # 0,5 s
python3 problems/005-erdos-155/experiments/auditoria/07-curvas/curvas_hipotesis.py # 0,5 s
```

`modelos.py` comprueba tres cosas en Singer (p=3..13), Bose y Ruzsa (p=5..19), con 6 traslaciones aleatorias por orden y aritmética exacta en F_p. (1) Cada involución parcial t↔c, definida por t+c−(a−h)∈D, es una homografía de traza cero en el parámetro del modelo. (2) Sus clases están en una única cónica no degenerada y no en una recta. (3) Las matrices explícitas de Bose y de Ruzsa de dos-copias §1 coinciden con la homografía. Resultado: 0 fallos. Los casos p≤7 con menos de 4 parejas o menos de 7 matrices quedan «indeterminados», porque son demasiado pequeños para que la prueba discrimine. Además mide en coma flotante la norma de Σ_{a∈B}P_a sobre las funciones de media cero (q=31 en Bose y Ruzsa, q=13 en Singer). Siempre está entre 3,7 y 10,4, por debajo de 2√|B| y muy por debajo de 4q^{1/3}√|B| (23 a 69). Reproduce también el ejemplo de la mitad: en Bose, para q=5..23, |A∩D| y |A∩(D+v/2)| valen (q∓1)/2; en Ruzsa, para p=5,13,17,29, ambas valen n/2. En los dos casos A es de Sidon módulo v.

`curvas_hipotesis.py`: para Bose y Ruzsa con q=13,23,31 y la copia reflejada X=(h−D)∖D, las τ_x son todas distintas (parte racional de la hipótesis 1 de cajas). Para cada pareja (a,c) hay como máximo 2 altas con φ_x(a)=c, como predice Bézout para la hipótesis 3. La norma del operador medio es comparable a la de un conjunto aleatorio de exteriores del mismo tamaño (0,31 a 0,48 frente a 0,32 a 0,51). Son controles de coherencia; ninguno prueba una cota asintótica.

## dos-copias.md
- Enunciado: D son los n representantes en [0,v) de una copia afín invertible de Singer, Bose–Chowla o Ruzsa con parámetro q. A⊂[0,v) es una regla de Sidon entera con |A∩D|≥(1/2+ε)n y 0<ε≤1/2. Entonces, para todo h≢0 mod v, |A∩(D+h)| ≤ C·ε^{-3}log²(2/ε)·q^{2/3} con C absoluta. Si A es de Sidon módulo v, basta ε^{-2}. §3: el umbral 1/2 no se puede bajar. §4: si un recorte contiene dos grupos de tamaño ≥δn procedentes de dos traslaciones, cada uno tiene a lo sumo n/2+O_δ(q^{8/9}log^{2/3}q) marcas.
- Veredicto: CORRECTO CON RESERVAS.
- Comprobado a mano:
  - Singer: matriz JG con G de Gram simétrica. Los coeficientes de Norm(ξ)/ξ ∝ (g^q+s)(g^{q²}+s) son una base por el polinomio mínimo de g. El determinante es ∝Norm(ξ)Tr(ξ); en característica 2 su derivada no se anula porque el factor cúbico irreducible no puede formar parte de un cuadrado.
  - Bose: matriz [[d, −d²+(1−e)(dT+eN)],[e,−d]] con det=(e−1)Norm(δ). Lo deduje a mano y coincide.
  - Ruzsa: matriz [[rs,−rs(s−d)],[1,−rs]]. Coincide.
  - Paso modular: N(Z,U,C)≤N(Y,U,C), y de ahí |X|≪ε^{-2}q^{2/3}.
  - Paso entero: |L_x|−|R_x|≥εn−2m. La inyección a↦b=x+c−a∈(c,x) es correcta; la descomposición diádica da un error ≪log(2/ε)(q^{5/6}√(|X'||C|)+q). Con |C|≍εq se obtiene exactamente ε^{-3}log²(2/ε)q^{2/3}.
  - §3: |Σ(−1)^a|²=q−1−(q−2)=1, y 1+v/2 es una unidad.
  - §4: ε³≪_δ q^{-1/3}log²q, luego εn≪q^{8/9}log^{2/3}q.
- Primer paso problemático (menor): «El umbral 1/2 no se puede bajar uniformemente en estas familias». El ejemplo de §3 solo existe en Bose (q impar) y Ruzsa (p≡1 mod 4). En Singer v=q²+q+1 es impar y no hay elemento de orden 2, así que la afirmación no está probada para Singer.
- Dependencias no auditadas aquí: cadenas-campos (tabla de modelos), cortes §1, e iteracion.md, que da la colocación de la regla grande en [0,v) usada en §4.
- Cómputo: `modelos.py` (véase arriba) · 0,5 s · coincide: fórmulas explícitas y estructura de cónica sin fallos, ejemplo de la mitad exacto.
- Discrepancias: research/active.md dice «aporta a lo sumo $O(n^{2/3})$ marcas» sin la dependencia en ε; debe ser O_ε. README y diario coinciden con la prueba.
- Corrección mínima: «no se puede bajar uniformemente en Bose–Chowla y Ruzsa»; en active.md, O_ε(n^{2/3}).

## conica.md
- Enunciado: sea M(t)=P+tR+t²S con P,R,S una base de las matrices de traza cero sobre F_q (en característica 2, R no escalar), y B un conjunto de parámetros con M(t) invertible. Entonces ‖Σ_{t∈B}π_t‖ ≤ 4q^{1/3}√|B| sobre las funciones de media cero de P¹(F_q). De ahí sale la cuenta (2) con error 4q^{1/3}√(|B||U||C|).
- Veredicto: CORRECTO.
- Comprobado:
  - D(t)=[RP+2tSP+t²SR], usando que RS+SR es escalar.
  - Equivalencia Δ≠0 ⇔ independencia de (3). En característica impar se obtiene por conmutadores; en característica 2, por el plano R^⊥ y la traza de RM(t)=(det M)'.
  - grado Δ ≤ 6+15=21, y Schwartz–Zippel da ≤21|B|² ternas singulares.
  - Multiplicidad ≤7³ por el levantamiento de Hensel en K((w)) (Bézout daría 6³).
  - Identidad de Schur Σ_s|⟨π(s)f,g⟩|²=(|G|/q)‖f‖²‖g‖², con la representación de dimensión q.
  - Cota final: 21|B|²+√343·|B|^{3/2}·q ≤ 64q|B|^{3/2} para |B|≤q, ya que 21/√q+18,52≤64.
- Cómputo: `modelos.py` §4. La norma observada es ≈2√|B| (por ejemplo 10,26 frente a una cota de 68,82 en Bose q=31): la cota se cumple con mucho margen, de modo que el exponente 1/3 sale de la prueba, no de la realidad. dos-copias ya lo admite: «no establece que 2/3 sea óptimo».
- Discrepancias: ninguna.

## curvas.md
- Enunciado: en las mismas condiciones que dos-copias, para toda curva plana 𝒞 de grado ≤d en el plano de los elementos del grupo (las coordenadas de cada modelo están fijadas en el texto), |(A∖D)∩𝒞| ≪_{ε,d} q^{7/8}, uniformemente en 𝒞. Corolario (2): |A∩(h−D)| ≪_ε q^{7/8} uniformemente en h.
- Veredicto: CORRECTO CON RESERVAS.
- Comprobado:
  - Reducción por componentes. Las no definidas sobre K aportan O_d(1) puntos. Las rectas son traslaciones de D (se aplica dos-copias, que da q^{2/3}≤q^{7/8}) o clases laterales de subgrupos de orden ≤q, que aportan O(√q) por diferencias enteras distintas.
  - Hipótesis 2 y 3 de cajas, a partir de la caracterización de E como los parámetros no regulares. En Singer, τ_x(e)=e obligaría a fijar los tres conjugados; τ_x(e)∈E contradice que φ_x fija E. Bézout entre una recta trasladada y 𝒞.
  - Cuenta final: ε²≪_d (q^{7/8}/N)^{1/4}+1/q, luego N≪ε^{-8}q^{7/8}.
  - Separabilidad: un morfismo de grado 2 con automorfismo no trivial no es puramente inseparable.
- Reservas:
  - «Las fórmulas citadas dan a lo sumo dos parámetros racionales por clase» y «a lo sumo cuatro» en característica 2 remiten a interseccion-campos §3–4, que no está en este bloque. Hay un argumento independiente con la misma conclusión: en característica impar, el par de ramificación {c₁,c₂} fija 2(f₁−f₂)=c₁−c₂, lo que deja O(1) altas por la torsión de orden 2 y la unicidad de diferencias. Basta, porque solo se necesita que el número esté acotado.
  - El paso «x∈(a−c)+D» se apoya en palabras §1.
- Cómputo: `curvas_hipotesis.py` · 0,5 s · máximo de #{x: φ_x(a)=c} = 2 en los 12 casos; τ_x distintas.
- Discrepancias: ninguna en README, diario ni hoja de ruta. active.md escribe n^{7/8} en vez de q^{7/8}; es equivalente porque n≍q.

## cajas.md
- Enunciado: sea U el conjunto de puntos racionales de una curva plana de grado ≤d (con condiciones extra de complejidad acotada), y φ_x, x∈U, aplicaciones separables de grado 2 que cumplen las hipótesis 1–3. Para X⊆U con N=|X|≥√q y pesos |f|,|g|,|l|≤1: |E_{x,a} f(x)g(a)(l(φ_x a)−E l)| ≪_d (q^{7/8}/N)^{1/4}, en cualquier característica.
- Veredicto: CORRECTO CON RESERVAS.
- Comprobado:
  - Exponentes: I^4 ≤ N^{-2}Q^{-2}(Q³·O(q^{3/4})+O(q^{7/2})) = O(q^{7/4}/N²), y √I = (q^{7/8}/N)^{1/4}.
  - Segundo momento ΣR² ≤ 32²|U|⁴+4(q+1)²(d²+1)|U|²: curvas de bidegrado (2,2) con ≤8 puntos comunes y birracionalidad por la hipótesis 1.
  - La eliminación de salidas cuesta O(q^{7/2}) por Cauchy.
  - Recuento de dimensiones de §2: C(m+5,5) frente a O_d(m⁴).
  - Disjunción lineal de L_x y L_y. La intersección sería no ramificada (un punto ramificado de E arrastraría al otro punto simple de su fibra, fuera de E) y por tanto trivial en P¹ por Riemann–Hurwitz; esto vale con ramificación salvaje.
  - (4): Lang–Weil con m componentes fijas por Frobenius.
- «Cualquier característica»: los ingredientes usados (Lang–Weil, Riemann–Hurwitz para cubiertas no ramificadas, separabilidad de φ_x, cuerpos de escisión de polinomios separables B(c,u^{p^i})) son independientes de la característica. No encontré ningún paso que requiera característica grande.
- Reservas:
  - Es un esbozo denso. La correspondencia entre componentes y Frobenius tras las dos sustituciones (purezas inseparables, nilpotentes) se afirma en dos frases, y la construcción de V_s con «fibras geométricas finitas» no se detalla.
  - No hay explicitud de constantes ni formalización.
  - Lang–Weil y BGT A.4 se citan, no se reprueban; es aceptable.
- Cómputo: no hay programa.
- Discrepancias: el README dice «El [lema de cuatro valores] se aplica en característica arbitraria». Puede leerse como si el lema de Tao (arXiv:1211.2894, característica grande) valiera en toda característica. Lo que se prueba es un lema propio para familias de aplicaciones cuadráticas, inspirado en ese método.
- Corrección mínima: «Nuestro lema de mezcla para aplicaciones cuadráticas, adaptado del argumento de cuatro valores de Tao, no requiere característica grande.»

## haces.md
- Enunciado: sean f,g con |f|,|g|≤1 sobre P¹(F_q) y ε>0 fijo. Si al menos εq involuciones s de PGL₂(F_q) cumplen |⟨f,π(s)g⟩−f̄ḡ|>ε, entonces, para q≥q₀(ε) no explícito, al menos q^{0,99} de ellas están en una recta del plano de traza cero.
- Veredicto: CORRECTO CON RESERVAS (cualitativo).
- Comprobado:
  - §2: grado mínimo (r−1)/2, |χ(s)|≤√|C_H(s)|=O(√r), proyección invariante O(r^{-1/2}), y de ahí O_ε(q^{3/4}) involuciones del subcuerpo en S.
  - §3: las clases laterales de estabilizadores dan rectas. En el caso del subcuerpo, el rango de tr(uh)=0 sobre F_r da ≤r+1 puntos o el propio subgrupo (r²+r+1≤q^{1−η} si r≤q^{1/3}).
  - §4: tamaños |G|^{1/10}≤|P|≤|G|^{9/10} y la cota final por Plancherel √(|G̃|/q)·q^{-5/4}=O(q^{-1/4}).
- Reservas: no he releído los enunciados exactos del lema 3.8 de Breuillard ni de la proposición 3.3 de BGT; la forma en que se usan es la estándar (Bourgain–Gamburd). q₀ no es efectivo.
- Discrepancias: ninguna en las frases del README de este bloque. Se usa en cinco-octavos/iteracion, de otro bloque.

## haces-campos.md
- Enunciado: (2) (1/n)Σ_{c∈D}H(c)e_j(c)=O(q^{-1/2}) y (3) E_{x∈X₀}(1/n)Σ_a f(a)H(φ_x a)e_j(φ_x a)=O(q^{-1/4}) para |X₀|≫q, con H un carácter no trivial de una coordenada regular de haz.
- Veredicto: CORRECTO CON RESERVAS.
- Comprobado:
  - Correspondencia entre rectas y matrices de traza cero: z'=(−mz−k)/(lz+m).
  - Racionalidad del centro de un haz con ≥2 rectas racionales.
  - Forma u(τ_x a)=k_x−u(a).
  - Lugares de e_j en los no regulares (en Singer, el carácter es trivial en K^×, así que no hay lugar en ∞) y de H en las raíces regulares: son disjuntos, luego Weil/Wan da (2).
  - Las fibras de puntos distintos son disjuntas, así que e_j∘φ_x no cancela H∘φ_x.
  - En §6, una fibra entera determina x.
  - El carácter local de un polo simple aditivo es no trivial (P'(ρ) libre).
- Reserva: §5 (O(1) altas de fase constante) usa las correlaciones de interseccion-campos, que no están en este bloque.
- Discrepancias: ninguna.

## palabras.md
- Enunciado: para |X₀|≫q y pesos complejos de módulo ≤1, |E_x ω(x)(1/n)Σ_a f(a)g(τ_x a)H(φ_x a)| = O(q^{-1/30}).
- Veredicto: CORRECTO CON RESERVAS.
- Comprobado:
  - (2) y la unicidad del x común.
  - Fórmula (3) φ'_x(z)=det(L_z,L_d)/det(L_r,L_d), por derivación de la identidad de grupo, y su inyectividad.
  - Convexidad ‖Ug‖⁶≤⟨g,(U*U)³g⟩.
  - Balance de exponentes: q^{-1/5}+q^{3/2}M^{-3}+q^{-1/4} con M≥q^{3/4}, luego ‖Ug‖≪q^{-1/30}. El resto <q^{19/20} cuesta q^{-1/20}.
- Reserva: la gestión de lugares en los seis pasos (exclusiones O(1) por paso en los bloques de condición fija) es verosímil pero muy comprimida; no la he reconstruido línea a línea.
- Discrepancias: ninguna.

## Revisiones previas
- review/2026-12-22-conica.md: sus objeciones (característica 2, fibras, posiciones enteras, extremos) están resueltas en el texto actual. Afirma controles numéricos «sin archivos de cálculo conservados»; `modelos.py` los sustituye ahora por un control reproducible.
- review/2026-12-22-curvas.md: la objeción de los inversos auxiliares está corregida en cajas §2 (la relación P_u solo se pide para las seis coordenadas originales). Los controles numéricos del revisor no se conservaron; `curvas_hipotesis.py` cubre una parte.
- Ninguna revisión señala el alcance de «estas familias» en dos-copias §3 ni la ambigüedad de «lema de cuatro valores».

## Resumen

| Archivo | Veredicto | Una línea |
|---|---|---|
| dos-copias.md | CORRECTO CON RESERVAS | Exponentes y constantes salen; la mitad como límite solo se prueba en Bose y Ruzsa, no en Singer |
| conica.md | CORRECTO | 4q^{1/3}√\|B\| verificado; la norma real ≈2√\|B\| |
| curvas.md | CORRECTO CON RESERVAS | q^{7/8} sale de cajas; las multiplicidades de cubiertas remiten a interseccion-campos |
| cajas.md | CORRECTO CON RESERVAS | (q^{7/8}/N)^{1/4} verificado; vale en toda característica; esbozo denso |
| haces.md | CORRECTO CON RESERVAS | Cualitativo, q₀ no efectivo; citas BGT/Breuillard no releídas |
| haces-campos.md | CORRECTO CON RESERVAS | Weil/Wan bien aplicados; §5 depende de interseccion-campos |
| palabras.md | CORRECTO CON RESERVAS | Exponente 1/30 sale; contabilidad de lugares comprimida |

## Afirmaciones que habría que matizar
- research/active.md: «cada otra traslación aporta a lo sumo $O(n^{2/3})$ marcas» → «$O_\epsilon(n^{2/3})$».
- README, «Altas sobre curvas»: «El [lema de cuatro valores](../../proofs/cajas.md) se aplica en característica arbitraria» → «Nuestro lema de mezcla para aplicaciones cuadráticas, adaptado del argumento de cuatro valores de Tao, vale en cualquier característica».
- dos-copias.md (no está en README): «El umbral $1/2$ no se puede bajar uniformemente en estas familias» → limitar a Bose–Chowla y Ruzsa. La frase del README «La mitad se alcanza en Ruzsa» es correcta; también se alcanza en Bose, con (q±1)/2.
- README, sobre las revisiones: «[Revisión independiente]» se refiere a revisiones internas con subagente, sin cálculos conservados. Convendría decir «revisión interna» y enlazar los scripts de esta auditoría.
