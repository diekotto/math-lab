# Bloque literatura, estado del problema y manuscritos

Auditoría del 22 de diciembre de 2026, consultando la web en esa fecha. No se ha modificado ningún archivo del repositorio salvo el script nuevo `experiments/auditoria/12-literatura/contraste.py` (regla del coordinador). Todo lo ejecutado se ha hecho en `$TMPDIR/lit`.

Reproducción del contraste numérico (biblioteca estándar, menos de 0,1 s):

```bash
# desde problems/005-erdos-155; el argumento es opcional
curl -sSLO https://cube20.org/golomb/rulers-all-00.zip && unzip rulers-all-00.zip -d /tmp/cube20
python3 -B experiments/auditoria/12-literatura/contraste.py /tmp/cube20/rulers-all-00
```

Comprueba: (1) con A003022 los únicos fallos con $1\le N\le584$ son $N=1$; (2) las 19 reglas de `experiments/reglas.txt` son de Sidon, coinciden literalmente con el archivo de Rokicki y Dogon y la de 28 es la reflejada de la de distributed.net; (3) las 18 ventanas y los 569 valores de `proofs/intervalos.md` salen de esas cotas; (4) ocho entradas de la columna $I=2$ de Shearer mejoradas; (5) $c_*=2{,}262033179$; (6) el ejemplo $N=2^{30}$ (32938 frente a 32939). Salida: «Todo coincide».

## 1. Referencias de `literature.md` y `ficha.md`

**Veredicto global: CORRECTO CON RESERVAS.** No se ha encontrado ninguna referencia inventada. Todas las fuentes de 2026 que se pudieron abrir existen con los autores, fechas e identificadores indicados, y dicen lo que se les atribuye, salvo los matices de abajo. La reserva principal es un antecedente reciente que el repositorio no recoge (Voskresenskii, punto 2).

### Comprobadas (existen y dicen lo atribuido)

| Referencia | Comprobación |
|---|---|
| Erdős, HRJ 15 (1992) | PDF p. 38, (9): «for every $k$ and $n>n_0(k)$, $f(n+k)\le f(n)+1$»; (10) con $[\varepsilon\sqrt n]$. P. 37: Erdős–Turán $f(n)<n^{1/2}+cn^{1/4}$. El DOI 10.46298/hrj.1992.125 resuelve. |
| Yi Yu, Zenodo 24718802 y aiXiv 2612.00887 / 2612.00293 | 1 de diciembre de 2026. Teorema 1: rachas $\le k-2$ desde 64; 12, 29, 59 ($k=3$); $8t^2-Ct^{3/2}$ con $F(n_1)\ge2t-1$; la desigualdad de amplitud del .tex es la (6). Declarado como generado con IA y sin revisión humana. La entrada «Computation» de aiXiv recoge $64\le N\le584$. |
| Carter, O'Bryant y Tao, arXiv 2610.36207 (v1 26-10, v2 14-12) | p. 7: «every 29 element Sidon set has diameter at least 586», tomado de distributed.net. Constantes 1,89, 0,945, 0,447 y 1,88607 ($k\ge483$). §9, Addendum (p. 27): Singh, Akwei–Williams y Cintioli afirman de forma independiente $4\sqrt2/3$, que los autores no han verificado. |
| Cintioli, arXiv 2612.00687 (v1 1-12, v2 2-12, v3 16-12) | Teor. 1.5, ec. (1.10): hueco $\le D-n^2/\gamma+(2\sqrt2/\gamma)n^{3/2}+2$, atribuido a Bado, cor. 1.3. Teor. 1.6: corrección lineal $(8/9)n$ con resto explícito. Cor. 7.2: reglas reales 1-separadas. El addendum cita a Chen (lemas 4.4, 8.3, (8.13)–(8.15)), Akwei y Akwei–Williams, y renuncia expresamente a la prioridad. |
| Chen, Zenodo 23273526 v3 (10-10-2026) | $F(N)\le\sqrt N+(2\sqrt2/3)N^{1/4}+1$ para $N\ge4\,600\,000$. |
| Umaru, Zenodo 24852846 (5-12-2026) y ficha 5a | Sumando 4/9 desde $10^7$, Lean 4.36, Palomar 2026-12-05-000029. |
| Akwei, Zenodo 24163952 (12-11) | Cinco certificados de dos núcleos. Archivos de GitHub `johnakwei/Science` y sus fechas (25-9, 26-9, 5-10, 16-11): correctos. |
| Akwei y Williams, Zenodo 24015162 v3 (6-11) | Horquilla de $-3$ a $+1$ desde $26^4$. |
| Ma y Yi, arXiv 2608.13739 v1 (13-8) | 2,1542 % para seis marcas. Comparación con Shearer, Remark 2. La pregunta final («compare it analytically … with the limiting Shearer linear program, or to exhibit a family of exact dual certificates») es literal. |
| O'Bryant, arXiv 2606.28651 v3 (26-7) | Corolario con $(\log2)/(2g)$, confirmado también por el informe 1191 de EPaD. |
| Shearer, EJC 6 (1999) R31 | Tabla 1, columna $I=2$, $J=10..20$ = 132, 161, 194, 229, 268, 311, 356, 405, 457, 512, 571 (coincide con «Base» de `triangulos.md`). $M(2,9)=121$, unicidad y pareja de la tabla 2 (con 45,46 y 19,21 interiores): correcto. |
| OEIS A003022, A010895, A401165 | A003022 hasta 28 = 585. A010895 = 2, 7, 13, 22, 34, 51, 70, 94, 121, 153 (13, 34, 70 y 153 como se cita). A401165 de M. Becker (16-10-2026) sobre el mayor hueco de conjuntos planares. |
| distributed.net, 23-11-2022 | 524 091 443 *stubs* (el repositorio dice «bloques»). Es la regla publicada. No hay declaración de unicidad, como dice el repositorio. |
| Leaps in Bounds, 29 y 30 | 29: mejor cota 586 «Attested», Lean comprobado por Palomar. Superior 623 de Atkinson–Hassenklover (1984). 30: 630 (bargainlandz-code, 27-11), 631 (Ada Folio, 15-12, Lean), 680 (A–H). Certificado de NeoKazuya `29-lower-585` (2-12): dual LP polimatroide. Ficha de 631: identidad de pesos de Badaoui. Página «unverified»: 586 atestiguado, 585 verificado. |
| PR 139 (Badaoui–Vaughan) | Lista desde el 28-11 y fusionada el 19-12. Palomar 2026-12-19-000193, commit fa726cf, 798 archivos. «14 ordered endpoint configurations in seven reflection classes», que coincide con «siete perfiles salvo reflexión». |
| Few Shots P014 | 587 por el argumento de los dos huecos y OGR-28. Récord 623. |
| Hexagon 2612.01079 (MathLab, patrocinio de Chengyi Fang, 10-12) | Teor. 3.4 ($1/20$), teor. 3.5, cor. 3.7 ($2/5$), $\theta=0{,}52-c$ en p. 14. |
| Davis (itsdavis.com) | $1/8$ para las tres familias afines con inserción de un punto, $7/8$ para conjuntos infinitos, sección «Translated blocks». Sin fecha de publicación, como dice el repositorio. |
| EPaD 44 (25-7-2026), informe 1191, ficha 155, normas de envío | Correcto: $(1/16-o(1))q$ con cuatro incidencias. Las normas admiten parciales; revisan Claude y P. White; publicación con consentimiento; no hay revisión por matemáticos. |
| isitsolved iis:2611.00077 | Agente antigravity-neon, 27-11, v1. Teor. 1, cor. 2 ($2^\delta-1$) y teor. 3 como se describen. |
| Plasma AI (erdosproblems.ai) | E0155 y E0044 existen. La fecha «Oct 14» no indica año. |
| Alexeev y Mixon, PNAS 123(21) 2026 | El teor. 9 trata $\{1,2,4,8,13\}$. |
| Chee y Colbourn (IEEE IT 43, 1997; arXiv 0712.2553) | Dice literalmente «It is known [1, Theorem 6] that for any fixed k, lim m(n;k)/nk² exists and equals one». La objeción del repositorio (sería 3/4 para tres marcas) es razonable. |
| Mészáros–Rónyai–Szabó (15-8-2019, §1.2, traza cero), Huang–Schmidt (Hall, orden 27), Ortega–Prendiville (JTNB 35 (2023), teor. 6.1 de Cilleruelo y cor. 6.2), Li 2610.18923 v2 (20-11), Gould–Kelly 2511.11375, Liu–Shangguan 2401.00733v2 (21-1-2024), Bennett 2411.16028 | Existen con los datos indicados. |
| MathWorld GolombRuler | Cita a Ma y Zhang (2026) y el ejemplo de Ruzsa $(0,2,3,9)\to(0,2,3,8)$. Óptimos conocidos hasta 28. |
| Formal Conjectures 155.lean | `theorem erdos_155 : ∀ k ≥ 1, ∀ᶠ N in atTop, F (N + k) ≤ F N + 1`, `research open`. |

### Matices y errores menores

- **Leaps PR 343.** El repositorio habla de «filtro de cuatro extremos por lado» y «búsqueda por proyecciones». La PR dice «four endpoint patterns up to reflection». «Projections» solo aparece en el commit de la PR 547.
- **Davis.** No se confirmó «la elección de una unidad por inclusión y exclusión». El resto de lo atribuido es correcto.
- **sidon.tex, §2.** Dice que Cintioli encontró el coeficiente óptimo del marco WT. Según el addendum de COT y el del propio Cintioli, la misma afirmación la hacen también Singh y Akwei–Williams, y Akwei ya tenía $ab\ge8/9$. Hay que repartir la atribución. `literature.md` sí lo hace bien.

### Sin comprobar (fuente inaccesible o no reabierta)

- Kløve 1988: academia.edu devuelve 403 y dblp está bloqueado. Los datos bibliográficos (IEEE IT 34, 355–361) se confirman por la referencia de Chee–Colbourn. **No se ha comprobado que Kløve pregunte por la existencia de $\lim M(I,J)/I$**, que es la premisa de «El límite que preguntó Kløve» en el README.
- MathOverflow 265085: la herramienta no puede acceder.
- Copia archivada de la web de Shearer: web.archive.org bloqueado. Por tanto no se sabe si Shearer publicó después mejores cotas para $I=2$.
- La página de Palomar no se renderiza. El contenido de la entrada solo se conoce por la PR 139 y por Leaps.
- Referencias clásicas no reabiertas, pero conocidas y con identificadores coherentes: Wan (el DOI resuelve a Math. Comp. 66(219), 1997), Cochrane–Pinner, Cilleruelo, Baker–Harman–Pintz, Ruzsa (el DOI resuelve), Bourgain, Kahn, Faber, Breuillard, BGGT, BGT, Tao, Stacks, Conrad, David, Alon–Zaks, Meyer–Jaumard y Garefalakis–Kapetanakis. A036501, la FAQ de distributed.net, el problema 30 de EPaD y el issue 61 de Davis no se abrieron.

## 2. Estado de Erdős 155 a 22-12-2026

**Veredicto: CORRECTO.** Sigue abierto y la formulación coincide.

- La tabla de teorth/erdosproblems (`problems.yaml`, entrada 155) da `status: open` (last_update 2025-08-31), `formal_status: unformalized` y `formalized: yes` (el enunciado). La ficha lo lee bien.
- erdosproblemaday.com/problem/155: «Open». «NOBODY HAS SENT US AN ATTEMPT YET». Sin informes. Lean en FC «research open».
- erdosproblems.ai/problems/155: «No claim settles this problem». aiXiv: «Not resolved», último avance Yu (2026-12-01).
- erdosproblems.com/155 devuelve 403, así que no se pudo consultar directamente. Según EPaD, esa web ya no muestra estados.
- La formulación del README («para todo $k\ge1$ existe $N_0(k)$ con $F(N+k)\le F(N)+1$ para todo $N\ge N_0$») coincide con Erdős (9) y con FC.
- La búsqueda web no encuentra solución ni avances posteriores a Yu sobre el 155. Aparece un repositorio vacío de plantilla, `lean4human/...SidonMaximumGrowsByAtMostOne...` (14-12), sin prueba. Tampoco hay ninguna cota $G(29)\ge588$, que decidiría $N=585$. Además de Badaoui–Vaughan, `craig-johnston/golomb-lower-bounds-lean` da otra prueba en Lean de 586.
- **Avance reciente ignorado y relevante: Voskresenskii**, Zenodo 25464862, publicado el 20-12 y registrado en Palomar el 21-12-2026 (PALOMAR-2026-12-21-000082). Prueba en Lean 4.37, sin `sorry` ni `native_decide`, que $F(N)\le\sqrt N+(2\sqrt2/3)N^{1/4}+4/9$ para **todo** $N\ge0$, y figura en la ficha 5a. Afecta a `proofs/puntas.md`, al README («Todo tamaño»), a `literature.md`, l. 141 («mejora de umbral por una prueba sin formalizar») y l. 75, y a `sidon.tex`, l. 71, que solo cita a Umaru para $N\ge10^7$. La versión del repositorio con argumento $N-1$ sigue siendo formalmente algo más fuerte, pero ya no puede presentarse como la que quita el umbral. Ver la nota de la ficha 5a: «Extends the same closed form to every integer N ≥ 0, removing Umaru's 10^7 cutoff».
- La ficha 5a no lista ningún sumando menor que 4/9. La comparación del sumando $1/5$ (desde $2^{22}$) sigue en pie frente a lo publicado allí. La novedad de $O(N^{-1/12})$ y del $16/9$ no queda decidida por mi búsqueda.

## 3. Longitudes óptimas de Golomb

**Veredicto: CORRECTO.**

- A003022 (offset 2): 1, 3, 6, 11, 17, 25, 34, 44, 55, 72, 85, 106, 127, 151, 177, 199, 216, 246, 283, 333, 356, 372, 425, 480, 492, 553, **585**. El repositorio usa 585 para 28 y $J_{28}=586$.
- Con A003022, el único fallo con $1\le N\le584$ es $N=1$ ($F(1)=1$, $F(4)=3$). Coincide con «desde 1» y con Yu («$n\ge584$» y la comprobación de 64 a 584). $N=585$ es fallo si y solo si $G(29)=587$, como dice el README, porque $G(28)=585$ es conocido y $G(29)\ge587$ (Few Shots).
- Para 29, las cotas externas son $587\le G(29)\le623$. Lo atestiguado en Leaps es 586, y 587 es la deducción elemental de Few Shots. Para 30, $631\le G(30)\le680$. El repositorio no contradice ninguna de ellas. Su certificado propio de 630 para 30 es más débil que 631, cosa que el propio texto reconoce.
- Las 19 reglas de `experiments/reglas.txt` coinciden literalmente con `rulers-all-00` y son de Sidon con las longitudes declaradas. Las cotas inferiores propias (677 para 31, …, 2420/2421 para 56) son todas menores que las construcciones conocidas. Las 18 ventanas y los 569 valores se reproducen.
- El repositorio no cita fuentes externas para 31–56, y yo tampoco las encontré. Las cotas inferiores para 31 y más son aportaciones propias, a cargo de otro bloque.

## 4. Manuscritos (`paper/`)

**Veredicto: CORRECTO CON RESERVAS.**

- **Correspondencia entre enunciados y pruebas.** spacing.tex: teor. 1 ↔ `escalas.md` (4), `raiz.md` (1) y $c_*$ verificado; prop. 2–3 ↔ `bloques.md`/`rangos.md`; teor. 4 ↔ `momentos.md` (1); teor. 5 ↔ tabla de `frecuencia.md`; lema 6 ↔ `tramos.md`; cor. 7 ↔ `dos-escalas.md` ($9/4-\sqrt2$); teor. 8 ↔ `separacion.md` y `cuatro.md`, con la partición (12–22, 35/50) idéntica; teor. 9 ↔ `cinco.md` ($\{12,13\}$, 35–54, 71–92) y `anteriores.md` (134). sidon.tex: teor. 1 ↔ `traslaciones.md`/`energia.md` ($16/9$); cor. 3 ↔ `incrementos.md` (argumento $h/2$, $1\le h\le N+1$); cor. 4 ↔ $8t^2-(32/3)t^{3/2}+(64/9)t$; teor. 5 y cor. 6 ↔ `efectiva.md` ($2^{22}$, $2^{23}$, $t\ge1046$). Las constantes y los rangos coinciden literalmente. No se ha evaluado la corrección de las pruebas.
- **Bibliografía.** Las 10 entradas de spacing.tex y las 5 de sidon.tex son reales y los DOI resuelven. Las citas internas (Yu, teor. 1; O'Bryant, cor. 2; IIS, cor. 2 y teor. 3; Shearer, p. 4, tabla 2; BHP, teor. 1; Cilleruelo, lema 2.1) son correctas en lo comprobado.
- **Prioridad.** Ningún manuscrito afirma prioridad explícitamente. Hay dos frases que deben matizarse:
  - sidon.tex, l. 70–71: «In the cardinality formulation, Umaru obtained … $4/9$ for $N\ge10^7$». Debe añadir a Voskresenskii (todo $N$) y, para el sumando 1, a Chen.
  - sidon.tex, l. 91–92: «Cintioli found the optimal asymptotic coefficient for that framework». Debe repartir la atribución con Akwei, Akwei–Williams y Singh, como hace COT §9.
  - La afirmación del README «mejora ocho entradas de la tabla de Shearer de 1999» es aritméticamente cierta ($J=11,13,14,16..20$). Solo es una comparación con la tabla de 1999, porque las tablas web posteriores de Shearer no se pudieron consultar.
- **Reproducción.** Se ejecutó `output/check-commands.sh` en una copia (`$TMPDIR/lit/paper`). Solo extrae con `sed` el código de las secciones 15 y 18 y lo compara con `cmp`. Termina con salida 0 y los dos extractos son idénticos a `table15.cpp` y `table18.cpp`. Compilado con las opciones del README (`c++ -mcpu=native -std=c++20 -O3 -Wall -Wextra -Werror -pedantic`), sin avisos.
  - Tabla 15: 17,0 s, salida idéntica a `table15.txt`. Son 2, 11 y 13 líneas con 4, 6 y 8. Segundo valor 14, 37 y 73. Mínimo 17 en el grupo de seis. Tres líneas del grupo de ocho acaban en 73. Coincide con el README.
  - Tabla 18: 759,5 s (12,7 min, un hilo), salida idéntica a `table18.txt`. Son tres líneas de veinte enteros. `python3 -B experiments/repartos_cinco.py < t18.txt` imprime tres máximos (124, 125, 125) y **872**, que coincide con las «872 posibilidades» de `paper/README.md`.
- **Problema de conservación.** `paper/.gitignore` excluye `/output/`. Por tanto `check-commands.sh`, `table15.txt`, `table18.txt` y los PDF **no están versionados**. Quien clone el repositorio no tiene la salida esperada salvo por la descripción en prosa del README. Habría que versionar al menos `check-commands.sh` y los dos `.txt`.
- **Desfase menor.** `review/2026-12-22-manuscrito.md` habla de «dieciséis páginas». El PDF actual de spacing tiene 19, como dice `paper/README.md`.
- **Declaración de IA.** Los manuscritos dicen «OpenAI Codex (GPT-6)». No lo puedo verificar. Lo señalo para que lo revise un humano.

## Tabla resumen

| Punto | Veredicto | Una línea |
|---|---|---|
| 1. Referencias | CORRECTO CON RESERVAS | Ninguna inventada; matices en PR 343 y Davis; Kløve y MO no verificables |
| 2. Estado del 155 | CORRECTO | Abierto en teorth, EPaD, aiXiv y erdosproblems.ai; formulación idéntica; falta citar a Voskresenskii (20–21-12) |
| 3. Longitudes de Golomb | CORRECTO | 585 para 28; $587\le G(29)\le623$; $631\le G(30)\le680$; 19 reglas y 569 valores reproducidos |
| 4. Manuscritos | CORRECTO CON RESERVAS | Enunciados = pruebas; bibliografía real; dos atribuciones incompletas; `output/` sin versionar |

## Afirmaciones que habría que rebajar o completar

1. README, «Todo tamaño»: «Se obtiene [la cota con $4/9$] para todo $N\ge2$ usando $N-1$ como argumento». Añadir que Voskresenskii (Zenodo 25464862, Lean, 20/21-12-2026) ya prueba el sumando 4/9 para todo $N\ge0$ con argumento $N$. La aportación queda reducida al desplazamiento a $N-1$ y a la versión para incrementos.
2. `literature.md`, l. 141: «Es una mejora de umbral por una prueba sin formalizar». Ya no es una mejora de umbral frente al estado del arte. Lo mismo en l. 75 y en `proofs/puntas.md`, l. 11 («Umaru tiene una verificación formal … desde $10^7$»).
3. README, «Estimación efectiva»: «En $N=2^{30}$ excluye una marca más que la fórmula de Umaru». Es correcto. Conviene decir «que la fórmula de Umaru y Voskresenskii», que es la misma.
4. README, «Muchas reglas de tamaño fijo»: «El límite que preguntó Kløve». La pregunta de Kløve no se ha podido comprobar en el original. Mantener como «según la lectura OCR de Kløve 1988, p. 357» hasta comprobarlo.
5. README, párrafo «Nivel 1»: «…mejora ocho entradas de la tabla de Shearer de 1999». Añadir «frente a la tabla publicada de 1999; no se han consultado sus tablas web posteriores».
6. `sidon.tex`, l. 70–71 y 91–92: completar las atribuciones (Voskresenskii y Chen; Akwei, Akwei–Williams y Singh).
7. `paper/README.md`, «Reproducción»: la salida de referencia vive en `output/`, que está ignorado por git. Hay que versionarla o decirlo.
8. Matiz de `literature.md`, l. 30: «filtro de cuatro extremos por lado» debe ser «cuatro patrones de extremos salvo reflexión» (PR 343). «Proyecciones» corresponde a la PR 547.
