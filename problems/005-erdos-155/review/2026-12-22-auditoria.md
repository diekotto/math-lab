# Auditoría completa de la partida 005 · 22 de diciembre de 2026

Revisión de todo lo acumulado hasta `de30c06`, pedida porque nada estaba comprobado por una persona. Doce revisores con contexto nuevo, uno por bloque, recibieron el [mismo encargo](2026-12-22-auditoria/encargo.md) sin veredicto previo. Cada uno releyó las pruebas desde el enunciado, volvió a ejecutar los programas en copias temporales y escribió contrastes propios. El proyecto Lean se compiló aparte.

**Alcance.** Es una revisión interna hecha por agentes. No es revisión humana ni por pares. Las revisiones anteriores de `review/` que se presentaban como «independientes» también eran internas, de subagentes. Varios de sus controles citados no se conservaron y no se pueden reproducir. Lo que sigue sustituye a esas etiquetas.

## Resultado global

- **Nada falso.** Ninguna de las 76 pruebas tiene un paso que refute su enunciado. Todas las cifras de los programas reproducidos coinciden con lo publicado.
- **Una prueba sin verificar.** El resto $O(n^{3/4})$ de [resto.md](../proofs/resto.md) no se ha podido comprobar. El coeficiente $59/36$ del [programa de Shearer](../proofs/shearer.md) es coherente pero solo tiene evidencia numérica débil: el coeficiente efectivo vale 1,234 en $n=80$, frente a $59/36\approx1{,}639$.
- **Un antecedente ignorado.** Voskresenskii (Zenodo 10.5281/zenodo.25464862, 21-12-2026) prueba en Lean $F(N)\le\sqrt N+(2\sqrt2/3)N^{1/4}+4/9$ para todo $N\ge0$. Deja sin aportación la «mejora de umbral» de [puntas.md](../proofs/puntas.md). Lo propio queda en el argumento con $N-1$, la desigualdad estricta y la versión para incrementos.
- **Menos aportación propia en las leyes de listas.** Akwei probó el 16 de noviembre lo que el repositorio llamaba conjetura 7.7. En [akwei.md](../proofs/akwei.md) solo es nueva la realización con un conjunto aleatorio genuino.
- **Afirmaciones vacías en tamaños reales.** El corolario de módulos prohibidos de [arcos.md](../proofs/arcos.md) se deduce del recuento de diferencias para todo $m\le29$, incluida la frontera de 585. Las «fracciones positivas» de arcos y cortes son vacías por debajo de $m\approx10^{12}$ a $10^{14}$.
- **Muchas cotas no efectivas.** Los resultados de coincidencias y curvas son asintóticos con constantes no efectivas, y no dicen nada sobre $N=585$.

## Lean

Desde una copia limpia sin `.lake`, `lake build` con Lean 4.37.1 completa 29 trabajos en 109 s. No hay `sorry`, `admit`, axiomas propios ni `native_decide`. Los 25 `#print axioms` del módulo raíz devuelven solo `propext`, `Classical.choice` y `Quot.sound`, o un subconjunto.

Las definiciones `Regla`, `Cabe`, `J`, `F` y `Fallo` modelan fielmente el enunciado. Estos teoremas finales dicen lo que afirma la prosa:

| Teorema | Enunciado |
|---|---|
| `dos_fallos`, `tres_fallos` | 12 y 35 |
| `ventanas` | 18 ventanas, 569 valores contados |
| `frontera` | `Fallo 585 ↔ J 28 = 586 ∧ J 29 = 588` |
| `noventaNueve` | toda regla de 29 marcas de diámetro ≤ 587 realiza 1–99 |
| `tramos127` | separación logarítmica |

La desigualdad por filas que usan `Bloques`/`Rangos` se demuestra en la cadena `escalas → escalasMitad → sumaGeometrica`; no se supone. Los datos de `Datos.lean` se regeneran byte a byte con `datos_lean.py`.

## Estado por resultado

C = correcto, R = correcto con reservas, NV = no verificado. «Cómputo» indica si los programas se volvieron a ejecutar con éxito y si hubo un contraste independiente.

| Bloque | Pruebas | Veredicto | Cómputo | Informe |
|---|---|---|---|---|
| Separaciones finitas | separacion, cambio, cuatro, cinco, anteriores, triangulos | C (cinco: R) | Todo reproducido; buscador conjunto propio confirma 122 y la pareja única | [01](2026-12-22-auditoria/01-separaciones.md) |
| · H43 | extensiones | NV | No ejecutado; declarado provisional | [01](2026-12-22-auditoria/01-separaciones.md) |
| Frontera 585 | intervalos, ausencia, sumas, mitad, periodos, residuos | C | Todo reproducido; 585/586 byte a byte con los dos programas | [02](2026-12-22-auditoria/02-frontera-585.md) |
| · | siguientes, barrido | R | Un solo programa conservado para 675/879/1442 y para la ampliación a 115 | [02](2026-12-22-auditoria/02-frontera-585.md) |
| Rigidez y cortes | rigidez, ventana, cadenas, periodica, cubica | C | Todo reproducido; ejemplo de 121 por otro método | [03](2026-12-22-auditoria/03-rigidez.md) |
| · | cortes, cadenas-campos | R | Citas de Wan y Cochrane–Pinner no leídas en la fuente; basta Weil | [03](2026-12-22-auditoria/03-rigidez.md) |
| Arcos | fases | C | Certificado entero reproducido con otras cotas | [04](2026-12-22-auditoria/04-arcos.md) |
| · | arcos, ordenes | R | Corolario vacío para $m\le29$; fracciones vacías si $m<10^{12}$ | [04](2026-12-22-auditoria/04-arcos.md) |
| Carlitz | carlitz, seis-marcas | C | Reproducido con construcción independiente | [05](2026-12-22-auditoria/05-carlitz.md) |
| · | paso, grado, grande, rotaciones, parametros | R | En el ejemplo de $10^{21}$ solo se calculan las ventanas; el resto es analítico | [05](2026-12-22-auditoria/05-carlitz.md) |
| Coincidencias | interseccion, interseccion-campos, cinco-octavos, iteracion | R | Cadena larga de lemas, no efectiva; controles previos perdidos | [06](2026-12-22-auditoria/06-interseccion.md) |
| Traslaciones y curvas | conica | C | Contrastes propios en modelos pequeños | [07](2026-12-22-auditoria/07-curvas.md) |
| · | dos-copias, curvas, cajas, haces, haces-campos, palabras | R | Esbozos densos; Breuillard y BGT no releídos | [07](2026-12-22-auditoria/07-curvas.md) |
| Energía y cardinalidad | traslaciones, incrementos, efectiva, perfil, huecos, puntas, tramos, suavizado | C | Constantes con fracciones exactas; 32938 frente a 32939 en $2^{30}$ | [08](2026-12-22-auditoria/08-energia.md) |
| · | energia | R | Pasos al límite esbozados | [08](2026-12-22-auditoria/08-energia.md) |
| Escalas | escalas, rangos, dos-escalas, momentos, frecuencia, cuadratica, bloques | C | $c_*=2{,}262033179$ recalculada | [09](2026-12-22-auditoria/09-escalas.md) |
| · | bandas, raiz | R | Óptimo solo en el modelo; raiz depende de tramos | [09](2026-12-22-auditoria/09-escalas.md) |
| Shearer y Kløve | limite, malla, comparacion | C | Malla y comparación con enumerador y aritmética exacta propios | [10](2026-12-22-auditoria/10-shearer.md) |
| · | shearer, programa-inferior, programa-superior, limite-error, frecuencias §4–5 | R | Numérica hasta $n=80$ compatible con $59/36$, no concluyente | [10](2026-12-22-auditoria/10-shearer.md) |
| · | resto | NV | Constantes y uniformidad sin comprobar | [10](2026-12-22-auditoria/10-shearer.md) |
| Leyes de listas | ley, akwei, nucleos, ponderacion, ocupacion, matrices | R | Dependen de traslaciones, efectiva y limite; Akwei ya tenía la parte superior | [11](2026-12-22-auditoria/11-leyes.md) |
| Literatura y manuscritos | — | R | Ninguna referencia inventada; falta Voskresenskii; atribuciones incompletas en `sidon.tex` | [12](2026-12-22-auditoria/12-literatura.md) |

## Comprobaciones nuevas en el repositorio

Desde `problems/005-erdos-155`. Biblioteca estándar y `c++` del sistema. Los tiempos son de un Mac con Apple Silicon y un hilo.

| Bloque | Comando | Tiempo |
|---|---|---|
| 01 | `python3 -B experiments/auditoria/01-separaciones/comprobaciones.py` y el buscador `pares.cpp` (comandos en el [informe](2026-12-22-auditoria/01-separaciones.md)) | 4 × 9–11 min |
| 02 | `python3 -B experiments/auditoria/02-frontera-585/verifica_frontera.py` | 0,7 s |
| 03 | `python3 -B experiments/auditoria/03-rigidez/{constantes_cadenas,algebra_familias,ejemplo121}.py` | < 2 s |
| 04 | `cd experiments/auditoria/04-arcos && python3 -B fases_independiente.py && python3 -B constantes_independiente.py && python3 -B circulos_independiente.py 101 2003` | 6 s |
| 05 | `cd experiments/auditoria/05-carlitz && python3 -B constantes_grande.py && python3 -B seis_marcas_contraste.py && python3 -B rotaciones_contraste.py` | 7 s |
| 06 | `cd experiments/auditoria/06-interseccion && python3 -B constantes.py && python3 -B signos.py` | 4 s |
| 07 | `python3 -B experiments/auditoria/07-curvas/modelos.py` y `curvas_hipotesis.py` | 1 s |
| 08 | `cd experiments/auditoria/08-energia && python3 -B comprobaciones.py` | 0,7 s |
| 09 | `cd experiments/auditoria/09-escalas && python3 -B constantes.py && python3 -B raiz_finita.py && python3 -B modelo.py` | 50 s |
| 10 | `python3 -B experiments/auditoria/10-shearer/malla_independiente.py`, `frecuencias_contraste.py`, `programa_shearer.py 80 80` | 3,5 s, 9 s, 2 min |
| 11 | `python3 -B experiments/auditoria/11-leyes/comprobar_constantes.py` | 0,2 s |
| 12 | `python3 -B experiments/auditoria/12-literatura/contraste.py [rulers-all-00]` | < 0,1 s |

## Correcciones aplicadas

- README, `research/active.md` y hoja de ruta:
  - «revisión independiente» pasa a «revisión interna».
  - Se rebajan las frases señaladas por los informes: arcos, coincidencias, Shearer, Kløve, leyes y el umbral de $4/9$.
  - Se precisan los resultados que dependen de un solo programa.
- [literature.md](../literature.md): se añaden Voskresenskii, COT26 y Hou–Zhao, se retira la «mejora de umbral» y se corrige la cita de la PR 343.
- Pruebas:
  - [cinco.md](../proofs/cinco.md): proposición inicial.
  - [dos-copias.md](../proofs/dos-copias.md): umbral de la mitad.
  - [incrementos.md](../proofs/incrementos.md): frase desfasada.
  - [puntas.md](../proofs/puntas.md): antecedente.
  - [cadenas.md](../proofs/cadenas.md): atribución a Davis.
  - [barrido.md](../proofs/barrido.md): deducción de los huecos 1 y 2.
  - [arcos.md](../proofs/arcos.md): alcance del corolario.
  - [ordenes.md](../proofs/ordenes.md): «R ≥».
  - [rangos.md](../proofs/rangos.md): notación.

## Pendiente

- Verificar [resto.md](../proofs/resto.md) y el coeficiente $59/36$. La primera prueba útil es resolver el programa de Shearer para $n$ entre 100 y 200 con un resolutor exacto o con certificado dual racional.
- Leer Kløve (1988) en la fuente para confirmar qué pregunta.
- Conservar un segundo programa para 675/879/1442 y para la ampliación a 115.
- `paper/sidon.tex` (decisión humana):
  - completar las atribuciones de las líneas 70–71 y 91–92 (Voskresenskii, Chen, Akwei, Akwei–Williams, Singh);
  - revisar la declaración de uso de IA, que atribuye el trabajo a «OpenAI Codex (GPT-6)».
- `paper/output/` está excluido por `.gitignore`. La salida de referencia de la reproducción no está versionada.
- Revisión humana de todo lo anterior. Ningún resultado tiene revisión externa.
