# Bloque arcos de huecos

Auditoría del 22-12-2026 de `proofs/arcos.md`, `proofs/ordenes.md` y `proofs/fases.md`, y de los programas `experiments/arcos.py`, `ordenes.py` y `fases.py`. Revisé cada prueba línea a línea desde el enunciado y formé mi juicio antes de leer `review/`.

Scripts propios, en `problems/005-erdos-155/experiments/auditoria/04-arcos/`. Solo usan la biblioteca estándar y se ejecutan desde esa carpeta.

- `python3 -B fases_independiente.py` (4,0 s). Comprueba de nuevo el certificado de `fases.md` sin importar `fases.py`. Cambia tres cosas respecto del original:
  - cotas de π de 14 decimales;
  - reducción de cos(πt) a [0,1/2], con cotas de Taylor de los dos signos;
  - malla de 1/1250 y resto de interpolación exacto.

  Todo se calcula con `Fraction`.
- `python3 -B constantes_independiente.py` (0,05 s). Recalcula desde el texto todas las constantes de `arcos.md` y `ordenes.md`: los C_r, el 1702, la cota del lema, los S_k, la sección 5, K(d) y R(d) por integración exacta, y las holguras de la recta. Añade un contraste en coma flotante de las tres identidades de cuadrado de módulo (60 casos aleatorios). Comprobé que el contraste detecta una perturbación del 0,05 %. También incluye la tabla de vacuidad para m ≤ 29.
- `python3 -B circulos_independiente.py 101 2003` (1,3 s). Recuenta por búsqueda en profundidad, con otro código, las 1322 reglas, 5656 círculos, 49304 cortes y 70440 arcos. Mide el exceso de los arcos en conjuntos de Singer con q = 101 y q = 2003 (m = 2004 ≥ 2000, donde el teorema no es trivial).

Programas del repositorio, ejecutados en copias en `$TMPDIR`, todos con `python3 -B`:

| Programa | Tiempo | Salida | ¿Coincide con el texto? |
|---|---|---|---|
| `arcos.py` | 0,23 s | `1702 -20087/87500`, `1322 5656 49304` | Sí |
| `ordenes.py` | 0,07 s | máximo `-4993/62500` en orden 2; cotas cruzadas 0,26709 > 0,26624; `5656 círculos y 70440 arcos` | Sí |
| `fases.py` | 0,11 s | k=1 → `-6058817457601/15000000000` (≈ −403,92); k=2 → `-15885844041037/375000000000` (≈ −42,36) | Sí, con la tabla de §3 y < −40 |

**¿Hay un certificado que se pueda comprobar sin confiar en coma flotante?** Sí, para los tres coeficientes.

- **2,5001** (`arcos.py`). Todo se calcula con `Fraction`, y π se sustituye por 22/7. Comprobé que en las dos desigualdades donde aparece, 2/(3π)·cos ≥ 0,21 y 8 − 56·0,21 + 6πε·1702 < −0,22, la cota superior de π va en el sentido seguro.
- **0,50025** (`ordenes.py`). Todo se calcula con `Fraction`. Usa ω = 3π − 1/2 < 9 con π < 22/7, cos(1/4) ≥ 31/32 por 1 − u²/2 y π² > 3,14². Los sentidos son correctos.
- **0,501** (`fases.py`). Usa enteros, techos de la serie de Taylor de grado 16, que es una cota superior válida para todo y, y π > 3,14159 en el sentido correcto. La programación lineal que encontró las tablas usó coma flotante, pero no interviene en la prueba: solo importan las dos tablas de 8×3 enteros. Mi verificación independiente da −406,89 (k=1) y −44,77 (k=2), ambos < −40.

La positividad del cuadrado de módulo es una identidad algebraica. Rehice la derivación y la contrasté numéricamente, sin que sea una prueba.

## arcos.md

- **Enunciado.** α = 2,5001.
  - (1) Sea A ⊂ ℤ/P un conjunto de m ≥ 3 marcas con todas las diferencias orientadas distintas módulo P. Su mayor arco de orden 2 cumple H > αm − 5/2.
  - (2) Toda regla de Golomb entera de m marcas tiene al menos ⌊m/10¹²⌋ índices interiores con a_{i+1} − a_{i−1} > αm. No se supone optimalidad.
  - Corolarios para un óptimo de m marcas y diámetro L con G(m) − G(m−1) = 2:
    - todo entero P ∈ [L+1, L+αm−9/2] está en D+D;
    - para cada índice de (2) y cada 1 ≤ h ≤ αm − 2 existe una colisión x ≤ y < z ≤ w en A∖{a_i}, con z+w−x−y = L+h, de modo que a_i separa x de y o z de w.
- **Veredicto: CORRECTO CON RESERVAS.** Las reservas son de alcance, no de validez.
- **Primer paso problemático.** No encontré ninguno. Comprobé estos puntos:
  - la identidad de cuantiles y la fórmula de D;
  - la cota «2D» para la masa superior en [U−3/2, U];
  - β_k ≤ (2k+4)ε, W_k ≤ (25k+12)ε y D ≥ 0 ⇒ 3(B−1) ≤ 2b+2η;
  - los C_r = (3,1,37,99,149,199,249) y Σ(8−r)C_r = 1702;
  - la integral de referencia −2cos(3πτ)/(3π);
  - el factor sinc ∈ [0,1] de Z;
  - la aplicación circular: D ≤ 2c − 1/m − 3/m² obliga a m > 5000 y b ∈ [−3ε, ε];
  - la aplicación en la recta: las parejas de los extremos, la cota de arcos buenos m·K·(1 − (K+1)ρ/2), B ≥ 1 − 3·10⁻⁶, la reposición en [−1,0] y [20,21] (que no corta arcos buenos porque X_7 ≤ 4α < 20), el cambio de media ≤ 22rρ y la variación de 𝒫 ≤ 336ρ.

  Los dos corolarios son correctos: la colisión módulo P > L solo puede ser P = d₁ + d₂, y en el corte tiene que ser j = ±1 y y < z porque la diferencia supera L.
- **Reservas.**
  1. **Primer corolario vacío en todo caso conocido.** Si P ≤ m(m−1), ningún conjunto de m marcas es circular módulo P, así que P ∈ D+D sin necesidad del teorema. Con los óptimos de A003022 (m ≤ 28) y con la frontera hipotética m = 29, L = 587, siempre se tiene ⌊L + 2,501m − 9/2⌋ ≤ m(m−1) (`constantes_independiente.py`, `vacuidad`). El corolario solo dice algo si L > m² − 3,5m aproximadamente, y no se sabe si eso ocurre para m grande. El propio texto lo admite en general («puede estar ya forzada»), pero el README lo presenta como restricción efectiva.
  2. **El punto (2) es vacío para m < 10¹².** «Fracción positiva explícita» significa ⌊m/10¹²⌋.
  3. **Mejora sobre la cuenta elemental.** La cuenta elemental da H ≥ 5(m−1)/2 + 2/m. Eso ya implica la cota con 2,5001 exactamente para m ≤ 141. La mejora es 10⁻⁴·m.
  4. **Superado.** `fases.md` lo supera: coeficiente 2,501, con fracción ⌊m/(4·10¹⁴)⌋. `arcos.md` solo conserva una fracción mayor (10⁻¹² frente a 2,5·10⁻¹⁵) para el umbral menor.
- **Cómputo.** `arcos.py`: 0,23 s y coincide (1702; −20087/87500 ≈ −0,2296 < −0,22; 1322/5656/49304). El control en reglas pequeñas solo comprueba casos con m ≤ 6, cubiertos ya por la cota elemental. Sirve para la equivalencia de colisiones y cortes, no para el coeficiente. Recuento independiente idéntico.
- **Discrepancias.**
  - El diario (l. 59–63) y la hoja de ruta coinciden con la prueba.
  - El README («Fallos aislados») omite que la inclusión en D+D está condicionada a un salto de 2 y es consecuencia del recuento para todo m conocido. También omite que la fracción es ⌊m/10¹²⌋.
- **Corrección mínima.** Añadir tras «Módulos prohibidos» una frase: «Para m ≤ 29, incluido L = 587, el intervalo cae en P ≤ m(m−1) y la inclusión se sigue del recuento».

## ordenes.md

- **Enunciado.** Sea 1 ≤ k < m, con c₁ = 0,00006 y c_k = 0,00025 para k ≥ 2.
  - (1) En todo círculo de Sidon de periodo P, H_k > k(m−1) + (1/2 + c_k)m − 1/2. Para m ≥ 2000 vale también con min(P/m, m) en lugar de m−1.
  - (2) En toda regla de Golomb hay al menos ⌊m/(10¹⁴k²)⌋ índices con a_{i+k} − a_i > (k + 1/2 + c_k)m.
  - Corolarios: [L+1, L+2,50025m−9/2] ⊆ D+D en un salto de 2. Y P > G(m−k+1) + H_k-cota para todo periodo circular válido; ahí la optimalidad no hace falta.
- **Veredicto: CORRECTO CON RESERVAS.** Las reservas son de redacción y alcance.
- **Primer paso problemático.** No hay ninguno de validez. Comprobé:
  - **Sección 1.** La pérdida (2k+r)(t+1)/m, la condición 60·31/10¹⁴ < δ y B ≥ K/(K+1)·(…)² ≥ 1 − 10⁻⁶/k. Las hipótesis m ≥ 2000 y C ≥ 1 − 1/2000 en los dos casos.
  - **Sección 2.** D_j = j(ε − ke) + (B−1)j(j−1)/2, la identidad (2) y la cota (3) = (2l+1)(ε+2δ).
  - **Sección 3.** La cota (4), con el término β²/2 + (j−β)β ≤ jβ. La desigualdad por tramos para k ≥ 2, que es igualdad en [U−2, U−1]. Para k = 1, las pendientes con b ≥ j ≥ r−1, el orden convexo de Z/r frente a Z y los w_j.
  - **Sección 4.** La identidad (5), la integral −2cos(1/4)cos(ωτ′)/ω < −0,213 y los S_k = 2831,53; 822; 472; 284; 210; 210; 252, que recalculé y coinciden. El máximo de las cotas es −4993/62500.
  - **Sección 5.** D ≥ D₀ vía ∫(F−G)², el rango 0 ≤ k−r ≤ 58 (también cuando w−u < 0), K y R con sus integrales (verificadas exactamente) y la desigualdad 0,26709 > 0,267 > 0,2663 > 0,26624. El margen es 8,5·10⁻⁴.
- **Reservas.**
  1. En la sección 1 pone «R = mK(1 − …)»; debe ser «R ≥». Es cosmético.
  2. «En un óptimo cualquiera … todo periodo circular válido» vale para cualquier conjunto de m marcas; la optimalidad sobra. No es un error.
  3. El punto (2) es vacío para m < 10¹⁴k².
  4. En el círculo, para k cercano a m el enunciado equivale a acotar el menor arco de orden m−k. En Singer q = 2003 el exceso mínimo normalizado es 0,4998, en k = m−1, frente a c = 0,00025. Esto confirma que el teorema no es contradicho, aunque está lejos de ser ajustado en ejemplos clásicos: para k = 1, 2 el exceso es 6,2 y 6,7.
- **Cómputo.** `ordenes.py`: 0,07 s y coincide (−4993/62500; 70440 arcos de 5656 círculos). El control en reglas pequeñas, otra vez, solo cubre m ≤ 6.
- **Discrepancias.** Diario (l. 259–261) y hoja de ruta correctos.
- **Corrección mínima.** Cambiar «R =» por «R ≥» y «En un óptimo cualquiera» por «En cualquier regla».

## fases.md

- **Enunciado.** En los dos teoremas de `ordenes.md` valen c_k = 0,00025 para k ≠ 2 y c₂ = 0,001. Por tanto, en un salto de 2:
  - [L+1, L+2,501m−9/2] ⊆ D+D;
  - en la recta, al menos ⌊m/(4·10¹⁴)⌋ índices interiores tienen colisión localizada para cada L+j con 1 ≤ j ≤ 2,501m − 2.

  Los demás k (k ≥ 3) se apoyan en `ordenes.md`.
- **Veredicto: CORRECTO.** El certificado se verificó de forma independiente con aritmética racional.
- **Primer paso problemático.** Ninguno. Comprobé:
  - el umbral del círculo: m ≥ 2000 para k=1 y m ≥ 500 para k=2, con c_k·m < 1/2 por debajo (0,00025·1999 = 0,49975; 0,001·499 = 0,499);
  - U_k − kb = k + 1/2 + c_k + holgura, y kb ≤ 0,004;
  - el soporte en [−1, 13] mediante ⌈r/k⌉U;
  - la identidad (2) con v_j = (j+1)(9−j) y ω = 11π/4;
  - el signo de los términos añadidos: bloques disjuntos, subaditividad y orden convexo, incluidos los términos en E con bloques unitarios y orden 3;
  - S < 0 con B ≥ 1−b;
  - la reducción a b = 0. En P_k(x) los términos añadidos se anulan en [x₀, U] porque x₀ > h. En P_r con r > k los términos restantes son ≤ 0, incluido el de (3−x)₊ en k=2, r=4, que fue la corrección de la revisión anterior;
  - la interpolación: todas las rupturas están en la malla y el resto es ≤ max w_r·81/(8·10⁶) < 1/3;
  - la cota del coseno.

  También comprobé de forma independiente |P_r| < 10⁹ y la holgura de las pendientes.
- **Cómputo.**
  - `fases.py`: 0,11 s y coincide exactamente con la tabla de §3: −19575864 / −8377535 y las dos integrales.
  - `fases_independiente.py`: 4,0 s, con mismas S y bases, cotas (4) = −406,89 y −44,77, ambas < −40.

  Para la contradicción basta que la cota sea < 0. Con k = 2 la cota es ≈ −42,4 (original) o −44,8 (independiente), así que el margen real es de unas 42 unidades.
- **Discrepancias.** El diario (l. 263) dice «unos 0,2 segundos»; medí 0,11 s, sin importancia.
- **Corrección mínima.** Ninguna.

## Revisiones previas (`review/2026-12-21-arcos.md`, `review/2026-12-22-ordenes.md`)

- **Objeción sobre b en `arcos.md`** (|b| ≤ 3ε frente a b ≤ ε): resuelta. El texto actual exige −3ε ≤ b ≤ ε, y ambas aplicaciones lo cumplen.
- **Frase de `fases.md` sobre el término (3−x)₊ activo en k=2, r=4:** resuelta. El texto actual dice «signo no positivo», que es lo correcto.
- **Cifras de la revisión** (−4993/62500, S = 283153/100 y 822, margen 0,000852, las dos cotas exactas de `fases.py`): coinciden con las mías. Sus cotas con malla 1/1250 (≈ −407,8 y −45,9) difieren de las mías (−406,9 y −44,8) solo por la forma de acotar el resto de interpolación; las dos son válidas.
- Ninguna de las dos revisiones señaló la vacuidad del corolario «módulos prohibidos» para m ≤ 29.

## Literatura y novedad

- Búsquedas el 22-12-2026: «perfect difference set consecutive gaps lower bound largest gap», «Sidon set modulo n largest gap between consecutive elements lower bound», «dense Sidon sets consecutive differences maximal gap».
- No encontré ninguna cota inferior del arco máximo de orden k en conjuntos de Sidon circulares que mejore el término (m−1)/2 de la cuenta elemental. Los resultados más cercanos van en otra dirección:
  - la pregunta de Banakh y Lucia en MathOverflow 265085 trata huecos grandes en Singer;
  - Görgen–Hyde (arXiv math/0408081) mencionan literatura sobre el mayor hueco de Sidon maximales, con cotas superiores;
  - Cilleruelo, *Gaps in dense Sidon sets*, da cotas superiores;
  - Bado y Cintioli dan cotas superiores en función del diámetro.
- El método (positividad de un cuadrado de fases más transporte de cuantiles) es del tipo Erdős–Turán/Lindström. El repositorio ya dice «sin afirmación de prioridad»; esa reserva debe mantenerse. La búsqueda fue limitada y no leí textos completos.

## Tabla resumen

| Archivo | Veredicto | Una línea |
|---|---|---|
| `proofs/arcos.md` | CORRECTO CON RESERVAS | Teorema válido. El corolario D+D es consecuencia del recuento para todo m ≤ 29; la fracción en la recta es vacía si m < 10¹²; superado por `fases.md`. |
| `proofs/ordenes.md` | CORRECTO CON RESERVAS | Prueba completa para todo k, con constantes exactas reproducidas. Solo hay que corregir «R =» por «R ≥» y quitar la optimalidad innecesaria. |
| `proofs/fases.md` | CORRECTO | Certificado de enteros reproducido con otro π, otra malla y otra cota del coseno: −406,9 y −44,8 < −40. |
| `experiments/arcos.py` | Coincide | Aritmética exacta y π en el sentido seguro. Los controles en reglas pequeñas solo cubren m ≤ 6. |
| `experiments/ordenes.py` | Coincide | Aritmética exacta. |
| `experiments/fases.py` | Coincide | Enteros. La programación lineal no forma parte de la prueba. |

## Afirmaciones de README/active.md que habría que rebajar o precisar

Ninguna hay que retirar.

1. README, «Fallos aislados»: «[Los cortes circulares] imponen un intervalo de sumas de dos diferencias y precisan la posición de las colisiones.» Debería decir que la restricción solo se aplica si un óptimo da un salto de 2 (G(m) − G(m−1) = 2). Para todo m ≤ 29, incluida la frontera L = 587, el intervalo [L+1, L+2,501m−9/2] queda bajo m(m−1)+1 y la inclusión se sigue ya del recuento de diferencias.
2. README, «Fallos aislados»: «Para reglas arbitrarias, se obtiene una fracción positiva explícita de marcas interiores cuyos dos huecos suman más de 2,5001m.» Debería precisar «al menos ⌊m/10¹²⌋, por tanto ninguna si m < 10¹²». Además, la cota está superada por 2,501 con ⌊m/(4·10¹⁴)⌋ (`fases.md`).
3. README, «Arcos de cualquier orden»: «En la recta da una fracción explícita de arcos por encima de (k+0,50025)m.» Debería precisar «⌊m/(10¹⁴k²)⌋ arcos, vacío para m < 10¹⁴k²».
4. `research/active.md`: «Los cortes circulares imponen colisiones en una fracción positiva de índices.» Debería decir: «en un hipotético óptimo con salto 2, al menos ⌊m/(4·10¹⁴)⌋ índices deben tener colisión localizada para cada desplazamiento; vacío para m < 4·10¹⁴».

«La cota para cualquier orden llega a 2,501 en dos huecos» es correcta tal cual.
