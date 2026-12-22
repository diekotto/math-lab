# Bloque separaciones finitas

Auditoría del 22 de diciembre de 2026, contra el árbol limpio de `de30c06`. Todo programa auditado se ejecutó desde una copia en `$TMPDIR/aud01` (Apple Clang 21.0.0 en arm64, Python 3.15.3). Un hilo por ejecución y dos a la vez como máximo. El Lean de 12 y 35 no se ha compilado (lo revisa otra persona).

## Qué es el «modelo de recortes» y si está justificado

Para un fallo $N\ge2$ hay umbrales $J_{m-1}=N+1$ y $J_m=N+3$. Para $m\ge3$, borrar un extremo de un óptimo de $m$ marcas da $g\le J_m-J_{m-1}$ para cada hueco exterior $g$. Los dos huecos exteriores son distintos, así que valen 1 y 2. Borrar $i$ marcas por la izquierda y $j$ por la derecha deja $m-i-j$ marcas en longitud $L_m-a_i-b_j\ge L_{m-i-j}$. De ahí $a_i+b_j\le G_m-G_{m-i-j}$. Las desigualdades de umbrales $m_{t-s}\le m_t-2s$, junto con la monotonía estricta de $G$, dan $C_{2s}\le N_t-N_{t-s}$ y $C_{2s+1}\le N_t-N_{t-s}+2$. Si el óptimo tiene al menos $2n-1$ marcas, las $n$ primeras y las $n$ últimas comparten a lo sumo una, así que sus diferencias internas son distintas en conjunto. **Todo el modelo es una consecuencia demostrada de la optimalidad. No es una hipótesis añadida.** En la igualdad, la monotonía estricta fuerza además los índices $m_i=m-2(t-i)$. Cada archivo comprueba con las cotas de rangos 1 y 2, o con testigos de cotas superiores, que el óptimo final tiene suficientes marcas ($m\ge2n-1$). Revisé esas cuentas una por una. Es una relajación, porque ignora las diferencias cruzadas entre los dos extremos. Por eso los «repartos» (172 y 872) son compatibilidades con el modelo y no existencia de fallos. El repositorio lo dice expresamente.

## Programas propios de contraste

Están en `problems/005-erdos-155/experiments/auditoria/01-separaciones/` y usan solo la biblioteca estándar. No importan ningún programa auditado.

- `pares.cpp`. Búsqueda conjunta que alterna las dos listas con topes explícitos $a_i+b_j\le H_{i+j}$, máscaras de 128 bits y podas solo por sumas de huecos libres. Es un método distinto del de `cinco.cpp`/`contraste_cinco.cpp`, que fijan primero una lista entera.
- `modelo.py`. A partir de las salidas de `pares`, calcula desde cero los conjuntos de separaciones compatibles con el modelo para 2, 3, 4 y 5 fallos.
- `comprobaciones.py`. Testigos de Sidon, cotas por rangos, tabla de índices pequeños, enumeración propia de las cuatro puntas, verificación de los once certificados evaluando la identidad en 62 pares de reglas aleatorias, prolongaciones de `anteriores.md` y la obstrucción de `cambio.md` por fuerza bruta.

Reproducción, desde `problems/005-erdos-155`:

```bash
set -euo pipefail
c++ -O2 -std=c++20 -Wall -Wextra -o "$TMPDIR/pares" experiments/auditoria/01-separaciones/pares.cpp
mkdir -p "$TMPDIR/datos"
"$TMPDIR/pares" 8 caja 73 > "$TMPDIR/datos/p8.txt"                       # 8-12 s
for P in 0 1 2 3; do                                                      # 8,5-11,3 min cada parte
  "$TMPDIR/pares" 10 recortes 124 73 71 37 35 14 12 2 0 parte "$P" 4 > "$TMPDIR/datos/p10_$P.txt"
done
cat "$TMPDIR"/datos/p10_[0-3].txt > "$TMPDIR/datos/p10.txt"
python3 -B experiments/auditoria/01-separaciones/modelo.py "$TMPDIR/pares" "$TMPDIR/datos"   # 4 s
python3 -B experiments/auditoria/01-separaciones/comprobaciones.py                         # 1,5 s
```

El recorrido de diez marcas con los topes $H(124)$ se partió en cuatro ejecuciones de menos de 12 minutos. Las cuatro reparten los mismos 47 nodos y la unión de las partes es el árbol completo. Tardaron 678, 620, 556 y 508 s (unos $7{,}8\cdot10^{10}$ nodos). Medido antes en $D=105,110,114$, el árbol entero en una sola ejecución habría superado los 30 minutos.

---

## proofs/separacion.md
- Enunciado. Si $1\le N_1<N_2<N_3$ son fallos ($F(N+3)\ge F(N)+2$), entonces $N_2-N_1\ge12$ y $N_3-N_1\ge35$. También: el fallo de índice final 3 es $N=1$, todos los demás tienen índice al menos 8, y los índices finales crecen de dos en dos o más. Si la amplitud es 35, entonces $q\ge15$.
- Veredicto: **CORRECTO**.
- Primer paso problemático: ninguno. Comprobado: lema de los huecos, umbrales ($J_{m-1}=N+1$, $J_m=N+3$), exclusión de los índices 4 a 7, índices consecutivos imposibles (seis distancias en $[1,4]$), $J_m-J_{m-r}\le N_t-N_1+2$ con $r=2t-1$, $m\ge2r+1$ para $t\le3$ y el caso $N_1=1$ (26 y 43). El testigo $(0,1,4,10,12)$ no es óptimo (el óptimo de 5 marcas es 11), pero solo se usa como cota superior, así que vale.
- Cómputo:
  - `tanteo.py` · 0,7 s · coincide: 28/21/2, mínimo 14, y 5459/4596/11, mínimo 37.
  - `alternos.py` · 0,6 s · coincide.
  - Propio: `pares 4 caja 14` da las mismas 2 parejas. `pares 6 caja 37` da las mismas 11.
  - `modelo.py`: menor separación de dos fallos 12; menor amplitud de tres fallos 35; con amplitud 35, $q\ge15$; el ejemplo $(16,19)$ es compatible con el modelo. Coincide.
- Discrepancias: ninguna. README, diario, hoja de ruta y `active.md` dicen lo mismo.

## proofs/cambio.md
- Enunciado. Entre las reglas de Sidon de diámetro $6\le L\le36$, con 4 a 9 marcas y extremos $0,1,\dots,L-2,L$ (2630 en total), solo $A=(0,1,6,19,22,26,34,36)$ no admite «baja doble + alta» con diámetro $\le L-3$. No se usa optimalidad.
- Veredicto: **CORRECTO**. Es una observación sin optimalidad y el texto lo reconoce.
- Primer paso problemático: ninguno. Las tres filas (quitar $\{0,36\}$, $\{0,1\}$, $\{34,36\}$) cubren todos los casos con diámetro $\le L-3$.
- Cómputo:
  - `cambio.py` · 0,4 s · coincide: «2630 1» y la misma regla.
  - Propio (fuerza bruta sobre todas las bajas dobles y altas en $[-L,2L]$): 2630 reglas, solo resiste $A$. Los supervivientes tras evitar $D$ son 20 y 28 en la primera fila y ninguno en las otras.
  - $(-2,0,1,6,15,19,26)$ y $(0,1,4,9,15,22,32,34)$ son de Sidon.
- Discrepancias: ninguna.

## proofs/cuatro.md
- Enunciado. Para cuatro fallos, $N_4-N_1\ge71$. Si la amplitud es 71, en el modelo de recortes se requiere $12\le p\le22$ y $35+\mathbf1_{p\ge21}\le p+q\le50-\mathbf1_{p\ge21}$: 172 repartos, todos compatibles con el modelo.
- Veredicto: **CORRECTO**.
- Primer paso problemático: ninguno. Comprobado: exclusión de $m=8$ ($28-25=3$), caso $N_1=1$ ($\ge75$) y $m\ge15$ con a lo sumo una marca compartida. La derivación de las desigualdades del reparto a partir de las tres filas también es correcta ($C_5$ da $p\le22$; $C_3$ da $r\ge21$ o 22).
- Cómputo:
  - `cuatro.cpp | repartos.py` · 6,3 s · coincide: 28/2, 5459/11, 2547258/13 y «13 3 172».
  - Propio: `pares 8 caja 73` (8 s) da los mismos 13 pares, idénticos tras ordenar. `modelo.py`, con su propio cálculo de las compatibilidades para 2, 3 y 4 fallos (llamando a `pares` en modo `primera` para 4 y 6 marcas), da menor amplitud 71 y 172 repartos, iguales a la fórmula, todos realizables con los testigos citados.
  - A010895: el valor 70 para 8 marcas está confirmado en OEIS (34 para 6 marcas, 121 para 10).
- Discrepancias: ninguna.

## proofs/cinco.md
- Enunciado. Para cinco fallos, $N_5-N_1\ge122$. En la igualdad, la pareja de puntas de diez marcas es única:
  $a=(0,1,5,32,52,70,100,111,114,124)$, $b=(0,2,8,17,42,63,75,91,98,120)$.
  Además $p\in\{12,13\}$, $35\le u\le54$, $71+\mathbf1_{u\ge51}\le v\le92$ (872 repartos compatibles con el modelo).
- Veredicto: **CORRECTO CON RESERVAS**. Las reservas son solo de redacción.
- Primer paso problemático: no hay errores matemáticos. Comprobado: el vector $H(D)=(2,D-73,\dots,D)$ vale sin igualdad gracias a $m_{5-s}\le m_5-2s$. También el caso $N_1=1$ ($G_{15}\ge127$), $m_1\ge11$ y $m_5\ge19$, la poda de rangos 1 y 2 de `contraste_cinco.cpp` ($3b_9-4-g\le3D-4-d$) y los topes de la lista corta en `cinco.cpp`. Reservas:
  1. El archivo abre con «**Proposición.** … $N_5-N_1\ge121$». El teorema final, 122, aparece más abajo. Hay que leer hasta el final para saber cuál es el resultado.
  2. La primera vía depende de que Shearer (1999, p. 4) anuncie que la pareja $M(2,9)=121$ es única («The first two are unique»), cosa que el texto comprobé que dice. Esa vía queda superada por la vía sin Shearer.
- Cómputo:
  - `cinco.cpp` (por defecto) · 74,6 s · coincide (7/1, 5/1, 859/5, 799/2, 301926/1, 285006/2, 160267282/0, 134314762/0).
  - `cinco.cpp 122/123/124` · unos 340 s en total · coincide (172811684/0, 145357795/0; 190347603/0, 178632611/0; 208345278/1, 175830727/0; la pareja es la misma).
  - `contraste_cinco.cpp 122` · 280 s · coincide (1368315723, 1234568494, 0).
  - `contraste_cinco.cpp 125 | repartos_cinco.py` · 653 s · coincide (2095041176, 1980073408, 3 parejas; D mínimos 124, 125, 125; 872).
  - **Propio, independiente**: `pares 10 recortes 124 …` en 4 partes (unos 39 min de CPU) da exactamente 1 pareja con los topes $H(124)$, la indicada, y ninguna con $D\le123$. `modelo.py` reconstruye los 872 repartos desde cero e iguala la fórmula. No reejecuté con mi método el tope 125 (las otras dos parejas de $D=125$). Es un detalle descriptivo que no hace falta para el teorema.
- Discrepancias: los tiempos citados (68 s, 801 s, 425 s) difieren de los míos (75 s, 653 s, unos 340 s). Es irrelevante.
- Corrección mínima propuesta: cambiar la proposición inicial por «$N_5-N_1\ge122$ (teorema de la última sección); las dos primeras secciones dan 120 y 121».

## proofs/anteriores.md
- Enunciado. Si $N_5-N_1=122$, todo fallo anterior $N_0$ cumple $N_1-N_0\ge134$ y $N_5-N_0\ge256$. Con $k=F(N_1)+2$: $G_{k-1}-G_{k-2}\ge103$ y $G_{k-1}-G_{k-3}\ge134$.
- Veredicto: **CORRECTO**.
- Primer paso problemático: ninguno. Comprobado:
  - Las cotas 65, 78, 93 y 110 frente a los testigos 55, 72, 85 y 106 dan $k\ge15$ y $m=k+8\ge23$.
  - Por las doce primeras y últimas marcas, $G_m-G_{m-j}\ge C_j$ con $m-9=k-1$.
  - $m_0\le k-2$, y la implicación de la igualdad en 134.
  - Depende de la unicidad de la pareja de `cinco.md`, que confirmé de forma independiente.
- Cómputo:
  - `anteriores.py` · 0,05 s · coincide (16/25/124 con $C_{10}=227$; 4/18/1 con $C_{11}=258$).
  - Propio (prolongación recursiva hasta 300): con una marca más, izquierda $\{208\}$ y derecha $\{206,213,224,225\}$ por debajo de 227. Mínimo $C_{10}=227$, único. Con dos más, izquierda $\{(208,245),(208,251)\}$ por debajo de 258. Mínimo $C_{11}=258$, único, con $(208,258),(227,246)$.
- Discrepancias: ninguna. El README y `active.md` dicen «la igualdad obliga … a una separación de 134 respecto a cualquier fallo anterior», correcto y condicionado a la igualdad.

## proofs/triangulos.md
- Enunciado. Para dos reglas de $n\ge6$ marcas con diferencias distintas en conjunto, $R\ge32$ y $R+T\ge77$. En el caso separado (huecos exteriores 1 y 2 en reglas distintas), $d\ge2$, $R\ge36$ y $R+T\ge84$. Con los once certificados se obtiene la tabla de cotas inferiores para $M(2,n-1)$, $n=11,\dots,21$. Corolario: separaciones 160, 229, 310, 404 y 512 para 6 a 10 fallos.
- Veredicto: **CORRECTO**. Hay una reserva de novedad en lo que dice el README.
- Primer paso problemático: ninguno. Comprobado:
  - Los excesos $e_2,e_8,e_{12}$ y $E_c$ son no negativos. La combinación (1) exige $q\ge2r$, y todos los certificados lo cumplen.
  - La reducción del corolario: $D\le C_{2t-1}\le N_t-N_1+2$, caso separado.
  - La tabla de índices pequeños: 275, 338, 407, 483, 565; 283, 359, 441, 529; 389, 477, 572; 468, 569. Todas superan la cifra afirmada.
  - La «prueba corta» de 160 ($76\cdot161-12206=30$, $d=2$, $S\le11$, $x=5,y=3$ repite 5).
  - Nota: la regla de 16 marcas citada tiene diámetro 179 (el óptimo es 177). Vale como cota superior, pero la atribución «construcciones de Rokicki y Dogon» no la verifiqué.
- Cómputo:
  - `triangulos.py` · 0,04 s · coincide.
  - Propio: enumeración de las cuatro puntas con otros bucles. Da mínimo $R=32$ y $R+T=77$, con las dos mismas igualdades, y en el caso separado mínimo $R=36$ y $R+T=84$, con una sola igualdad, $(d,g,z)=(2,(1,8,2,3),(6,12,17,13))$.
  - Los once certificados, verificados como identidades afines evaluándolos en 62 pares de reglas aleatorias: los $f$, $B$ y las tres columnas coinciden.
  - **Contraste con Shearer**: descargué el PDF de EJC 6 (1999) R31. La columna $I=2$ de la tabla 1 para $J=10..20$ es 132, 161, 194, 229, 268, 311, 356, 405, 457, 512, 571. Es idéntica a la columna «Base». La columna «General» la supera en una unidad exactamente en ocho entradas ($J=11,13,14,16,17,18,19,20$), así que la cuenta de «ocho» es correcta. OEIS A010895 da $M(2,10)=153$ (exacto). Una búsqueda rápida (Shehadeh–Kingsford–Kschischang 2025, arXiv 2502.19517, que solo trae cotas superiores) no encontró cotas inferiores posteriores para $I=2$. No pude consultar la antigua web de Shearer.
- Discrepancias con el README: la frase «mejora ocho entradas de la tabla de Shearer de 1999» es literalmente cierta, pero se lee como novedad sin el matiz de que la búsqueda de cotas posteriores es incompleta. El propio `literature.md` (l. 218) lo reconoce.
- Corrección mínima propuesta: «sube en una unidad ocho cotas inferiores de la tabla 1 de Shearer (1999); no se ha comprobado si hay cotas posteriores».

## proofs/extensiones.md (H43)
- Enunciado: no hay ningún resultado. Es la descripción de un procedimiento con un registro de ejecuciones incompletas.
- Veredicto: **NO VERIFICADO**, como pedía el encargo. No ejecuté `extensiones.cpp` ni `contraste_extensiones.cpp`.
- Presentación en el repositorio: correcta. El archivo de prueba termina con «Falta la revisión adversarial»; `review/2026-12-22-extensiones.md` se titula «Registro provisional», no cuenta el recorrido detenido de 164 y advierte «antes de elevar las cotas». La hoja de ruta tiene «[ ] Cerrar y revisar H43». `active.md` dice «pendiente de completar y revisar». El diario (l. 375) dice «No se eleva ninguna cota con estas salidas parciales». Ni el README ni los manuscritos mencionan 163 o 164. No hay nada que rebajar.

## Revisiones previas (leídas después de formar juicio)
`2026-12-21-extremos.md`, `2026-12-21-cuatro.md`, `2026-12-22-cinco.md` y `2026-12-22-triangulos.md`: las objeciones que registran (índices bajos, uso del bit 74, comprobación del cero final, distinción entre la tabla de 1999 y A010895 para 11 marcas) están resueltas en el texto actual. La revisión de cinco no había repetido los recorridos completos de diez marcas ni el clasificador. Este informe sí lo hace, con un método propio, para el tope 124.

## Tabla resumen

| Archivo | Veredicto | Una línea |
|---|---|---|
| separacion.md | CORRECTO | 12 y 35 reproducidos con tres métodos; el modelo es consecuencia de la optimalidad |
| cambio.md | CORRECTO | 2630 reglas, solo resiste la indicada; confirmado por fuerza bruta propia |
| cuatro.md | CORRECTO | 13 pares a 73 y 172 repartos reproducidos con búsqueda conjunta propia |
| cinco.md | CORRECTO CON RESERVAS | 122 y la pareja única confirmados con un método independiente; la proposición inicial dice todavía 121 |
| anteriores.md | CORRECTO | 227 y 258 únicos, confirmados; 134 sigue |
| triangulos.md | CORRECTO | certificados e identidades verificados; «Base» = tabla 1 de Shearer; ocho mejoras de una unidad |
| extensiones.md | NO VERIFICADO | H43 incompleto y presentado correctamente como provisional |

## Afirmaciones del README y de active.md que habría que rebajar o precisar

1. README: «La desigualdad sirve también para dos reglas arbitrarias con diferencias disjuntas y mejora ocho entradas de la tabla de Shearer de 1999.» → precisar «en una unidad» y «sin comprobar cotas posteriores a 1999». La cifra 8 es correcta.
2. README: «Para cinco fallos la separación llega a 122 con dos comprobaciones.» → correcto. Si se quiere, citar esta tercera comprobación independiente, que son los programas de `experiments/auditoria/01-separaciones/`. No hace falta rebajar nada.
3. Ninguna afirmación de `research/active.md` sobre este bloque es más fuerte que lo probado. «separación 35», «71», «122» y «134 respecto a cualquier fallo anterior» (condicionado a la igualdad) son correctas tal como están.

No hay afirmaciones falsas en este bloque. El único cambio de texto recomendado en las pruebas es la proposición inicial de `cinco.md` (121 en lugar de 122).
