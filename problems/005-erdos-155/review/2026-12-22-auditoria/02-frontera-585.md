# Bloque caso 585, intervalos y 29 marcas

Auditoría del 22 de diciembre de 2026 sobre `main` en de30c06. Las copias de los programas se ejecutaron en `$TMPDIR/aud02`, con un hilo por ejecución y como mucho dos a la vez. No se relanzó ningún barrido de diámetro 587, tampoco los controles `587 105` y `587 115` de `barrido.cpp`/`contraste_barrido.cpp`. El Lean queda fuera de este bloque.

**Script propio de contraste**, solo biblioteca estándar. No importa nada de `experiments/`:
`python3 -B experiments/auditoria/02-frontera-585/verifica_frontera.py` (desde `problems/005-erdos-155`, 0,7 s). Hace lo siguiente:
- Comprueba las 19 reglas de `reglas.txt` por diferencias positivas distintas y su diámetro.
- Recalcula para cada $m$ la carga de cada hueco a partir de `pesos.txt` y exige que todas sean iguales a $D$. Calcula $T$ y $\lceil T/D\rceil$ con `Fraction`.
- Hace un recorrido directo del argumento de 56 marcas, con un control positivo aparte que da 8 soluciones si se libera $a_2+b_2$.
- Calcula las ventanas uniendo $[G(m-2)+1,\ G(m)-3]$.
- Enumera todos los vectores de excesos para la ausencia de una distancia hasta 99. Si se omite la congruencia módulo 5 sobreviven 2 casos y, con ella, ninguno.
- Recalcula los perfiles de 587 para cada pareja de huecos y la cobertura de los lotes de 587 a partir de los archivos guardados.

## intervalos.md
- **Enunciado.** $F(N+3)\le F(N)+1$ para los 569 enteros de 18 ventanas: de 586 a 674, de 681 a 723, …, de 2374 a 2418. Se basa en 19 reglas explícitas (cotas superiores de $G$) y en 19 certificados de pesos (cotas inferiores). La cota de 56 marcas se refuerza a $G(56)\ge2421$. La frontera dice que hay fallo en 585 si y solo si $G(28)=585$ y $G(29)=587$.
- **Veredicto: CORRECTO.** La parte de Lean no se revisó aquí.
- **Comprobaciones.**
  - Las 19 reglas son de Sidon y tienen los diámetros 585, 623, 680, 747, 784, 859, 987, 1005, 1099, 1146, 1282, 1305, 1397, 1507, 1703, 1804, 1887, 1958 y 2373. Coinciden con las mejores reglas conocidas que recuerdo: 28 es óptima, 585 según distributed.net en 2022. La de 36 marcas es la de 35 con 1005 añadido.
  - Las 19 cotas $G(m)\ge\ldots$ coinciden con la tabla de la prueba (630, 677, …, 2420). Las cargas son exactamente $(-D,0,\ldots,0,D)$.
  - Repasé a mano el argumento de las catorce distancias: $e_2=0$, $e_6$ impar e igual a 1, $e_{14}=0$, $\{1..14\}$, $a_2=4$, $b_2=7$, $b_3=13$ y la contradicción. Además lo recorrí exhaustivamente sin encontrar soluciones.
  - Mis ventanas dan exactamente los mismos 18 tramos y 569 valores.
  - La frontera es coherente con $G(27)=553$ y $G(28)=585$. $F(585)=27$ equivale a $G(28)\ge585$, y la regla de 585 da $F(586)=28$. Un fallo exige $F(588)\ge29$. $F(585)\ge28$ es imposible porque obligaría a $F(588)\ge30$ y $G(30)\ge630$. Con los dos huecos extremos distintos resulta $G(29)\in\{587\}$. La equivalencia no depende de OGR-28.
- **Cómputo.**
  - `python3 -B experiments/intervalos.py` · 0,04 s · coincide (569).
  - `python3 -B experiments/datos_lean.py` en una copia reproduce `lean/Erdos155/Datos.lean` **byte a byte** (SHA-256 55aa1eae…57e7).
  - `dual.py` con el `.venv` (Python 3.13.18, NumPy 2.5.5, SciPy 1.18.1, un hilo) regenera `pesos.txt` byte a byte en 5 s.
- **Discrepancias.** Ninguna. El diario (línea 35) habla de «seis construcciones» y 218 posiciones, que corresponde a una versión anterior. Es histórico.

## siguientes.md
- **Enunciado.** $G(31)\ge678$, $G(35)\ge882$ y $G(44)\ge1445$. Por tanto no hay fallo en 675, 879 ni 1442, lo que da 572 valores en total.
- **Veredicto: CORRECTO CON RESERVAS.**
- **Primer paso problemático.** No hay paso falso. La reserva es de verificabilidad. Solo se conserva una implementación, `siguientes.cpp`. Los dos recorridos independientes de las revisiones `2026-12-22-siguientes.md` y `-ventanas.md` eran temporales y no están en el repositorio. Tampoco hay control positivo, como el que `positivo.py` hace para `barrido.cpp`.
- **Lectura del código.**
  - Se acotan bien $p_1$, $p_2$ y $p_3$ y se recorren todos los perfiles con $a_1<b_1$.
  - La identidad de costes $S_s-\binom{s+1}2=\sum(z-s)_++\sum(s-z)$ es correcta y comprobé la derivación.
  - Los cortes de Fourier–Motzkin tienen signos no negativos y anulación verificados por aserción. Los redondeos de las divisiones son seguros. Con $v=0$ y $u>0$ no poda, lo cual es seguro.
  - Las podas por suma de huecos solo se aplican hasta la vecina fijada.
  - Las hojas recorren todo el centro.
  - El tope extra de 31 para el par (7,11) está justificado y comprobado por aserción.
- **Cómputo.**
  - Comando: `c++ -O3 -std=c++20 … siguientes.cpp`, después `{echo n; cat pesos*.txt} | ./sig`.
  - 29: 0,5 s · `7 110 1435 10294 18263 2516 2 | 2`.
  - 35: 0,08 s · `1 36 1816 77258 15736 20702 47 0 0 0 | 0`.
  - 44: 1,4 s · `1 1 57 4209 5984 59043 135030 17 0 0 0 0 | 0`.
  - 31: 38 s · `14 3817 179236 4513906 12367223 25886123 10056946 48303 0 | 0`.
  - Las cuatro filas coinciden exactamente con la tabla. Los márgenes 403, 297, 1363 y 15023 son correctos.
- **Discrepancias.** Ninguna.
- **Corrección mínima.** Conservar en `experiments/` un control positivo guiado, por ejemplo la regla de 31 marcas y 747 con los extremos fijados, o un segundo recorrido. También indicar en el texto que la segunda reproducción citada no es reproducible desde el repositorio.

## ausencia.md
- **Enunciado.** Toda regla de Sidon de 29 marcas y diámetro $\le587$ realiza las distancias 1 a 99. Una frontera con perfiles $(0,1,u,x)$ y $(0,2,v,y)$ deja 5271 pares de extremos, que es una condición necesaria.
- **Veredicto: CORRECTO.**
- **Comprobaciones.**
  - Mínimos (3, 21, 36, 1653, 3486, 5896, 8286, 8812, 12462, 15477), holgura 93 y valor 113179 ≢ 0 (mod 5).
  - Comprobé hueco a hueco las tres identidades: carga 1242, las dos paridades y la congruencia módulo 5.
  - La enumeración exhaustiva de excesos no deja ningún caso. Las dos paridades solas dejan 2, y los elimina la congruencia módulo 5, como dice el texto.
  - Los límites $u+v\le21$ y $x+y\le62$ y el margen 2805 se comprobaron.
- **Cómputo.** `python3 -B experiments/ausencia.py` · 0,09 s · `5271 ((0,1,4,10),(0,2,7,15),2805)`. Coincide. Mi recuento independiente de perfiles da también 5271 para (1,2).
- **Discrepancias.** Ninguna.

## sumas.md
- **Enunciado.**
  1. $G(29)\ge586$ sin OGR-28.
  2. Las distancias 1 a 105 son obligatorias en diámetro $\le587$. La ampliación llega a 1 a 115.
  3. Nada de esto decide el caso 585.
- **Veredicto: CORRECTO.**
- **Comprobaciones.**
  - Las deducciones 2434 y 1870 y los márgenes 403, 453 y 1017 son correctos.
  - Comprobé la identidad de consumos para $h_s=s$ y para $h_s=s+1$ con la distancia ausente.
  - Las cotas de 383, 82 y 74 en la ampliación son correctas.
- **Cómputo.**
  - `python3 -B experiments/sumas.py` · 35 s · `7/104233/40843/622/68` y `9/231571/103483/3810/517`. Coincide.
  - `proyeccion.cpp` · 29 s · `585 586 7 2`, `587 105 9 7`, `587 115 106 65745`. Coincide.
  - `proyeccion.cpp` con `-DEMITIR_CENTROS` seguido de `centro.py` · 4 s · reparto de máximos 103/11022/46454/8100/66 y huella `aabf5f71…629e`. Coincide con `review/2026-12-22-distancias.md`.
- **Discrepancias.**
  - La frase «de 1 a 115 por dos comprobaciones» de `active.md` es cierta, pero el segundo enumerador de la revisión no está guardado.
  - Las segundas comprobaciones reproducibles desde el repositorio son los controles `587 115` de `barrido.cpp` y `contraste_barrido.cpp`. No los relancé por la regla de no tocar 587.

## barrido.md
- **Enunciado.**
  - No hay reglas de 29 marcas con diámetro 585 ni 586. Junto con $1242L\ge726167$, de ahí sale $G(29)\ge587$ sin OGR-28.
  - Para 587 se registra una cobertura parcial con lotes reanudables.
- **Veredicto: CORRECTO CON RESERVAS.**
- **Primer paso problemático.** «En efecto, al quitar un extremo y ganar al menos dos unidades en la regla de 28 marcas y diámetro 585 se tiene $F(585)\ge27$. Un fallo da entonces al menos 29 marcas en diámetro 587 y los dos huecos indicados.»
  - Para forzar los huecos 1 y 2 no basta $F(585)\ge27$. Hace falta $F(585)=27$.
  - Es un hueco que se cierra en una línea: si $F(585)\ge28$, un fallo exigiría $F(588)\ge30$, contra $G(30)\ge630$. Por tanto $F(585)=27$, todo recorte de 28 marcas tiene diámetro $\ge585$ y los huecos extremos distintos dan 1 y 2 con $L=587$.
- **Lectura del código de `barrido.cpp`.**
  - Normalización por reflexión.
  - Límites de los perfiles.
  - Identidad $S_s=\sum c\,p-L\sum c$, con `rhs` comprobado por la aserción del presupuesto.
  - Costes válidos.
  - Convexidad en `entries`, que justifica la búsqueda binaria.
  - Podas por suma de huecos y por posiciones admisibles.
  - Eliminación de $x,y,z$ en las tres últimas parejas: verifiqué las seis combinaciones contra la tabla de coeficientes. Los redondeos hacia cero con numerador negativo solo debilitan las cotas, porque $p_i>0$.
  - Reparto en lotes determinista y disjunto.
  - Recorrido completo del centro.
  - Sin errores encontrados. La cota de 16 bits (32582) no la audité en detalle.
- **Cómputo, en una copia vacía y sin reutilizar filas.**
  - `python3 -B lotes.py barrido 585 0 0 4 1` y `… 586 0 0 16 1` · 0,8 s y 250 s.
  - Lo mismo con `contraste_barrido` · 0,9 s y 272 s.
  - Los cuatro archivos de resultados son **idénticos byte a byte** a los guardados.
  - `comprobar_barrido.py 585 586` da 585: 7, 110, 199, 2, 1, 3566638113326602497. Para 586 da 709, 115897, 390755217, 6668815, 740854, 4068731949830252910. Coincide con la tabla.
  - `positivo.py`, el control guiado a 623 con ASan y UBSan, recupera la regla con ambos programas para $d=624$ y $d=116$ (2,7 s).
- **Cobertura de 587, según mi recuento sobre los archivos.**
  - Huecos 1 y 2: lotes 0 a 401 de 512, contiguos, con 1 927 992 de 2 455 462 ramas.
  - Las otras 12 parejas: 111 de 111 lotes, 929 176 ramas.
  - Contraste: lotes 0 a 207 de 512, con 1 375 088 de 3 384 638 ramas.
  - Total del principal: 2 857 168 ramas.
  - Mi recuento independiente da 9016 perfiles por pareja, 5271 de ellos en (1,2).
  - Las cabeceras SHA-256 coinciden con las fuentes actuales. `comprobar_barrido.py 587` rechaza el estado parcial, como se dice.
  - **Todo exacto.** Ningún texto (README, diario, hoja de ruta, `active.md`, `literature.md`, `hypotheses.md` ni los manuscritos) presenta 587 como concluyente.
- **Discrepancias.**
  - Se mencionan «porcentajes» que no aparecen en la tabla.
  - «No abre nuevos lotes si le quedan menos de dos» significa dos minutos (120 s).
  - `active.md` dice «Los demás huecos están cubiertos por el primer recorrido». Es cierto, pero solo por un programa, sin contraste completo.

## mitad.md
- **Enunciado.** Sea $A$ una regla de Sidon de 29 marcas en $[0,587]$ que contiene $\{0,1,585,587\}$, y sea $B=A\setminus\{587\}$. Entonces $|B\bmod757\cap D|\le14$ para todo conjunto de diferencias perfecto $D$ de 28 elementos módulo 757.
- **Veredicto: CORRECTO**, como proposición asistida por ordenador.
- **Comprobaciones.**
  - Rehíce el argumento del multiplicador. $\sum e_g=784$ y $\sum e_g^2=1540$, de modo que $\sum(e_g-1)=27$ y $\sum(e_g-1)^2=729$. Hay un único $g$ y $3D=D+g$.
  - $3^9\equiv1\pmod{757}$, con 84 órbitas.
  - El criterio de colisiones de `mitad.cpp`: individual, pareja y terna con una marca de $E$, más la imposibilidad puramente modular en $C$. Es completo.
  - Las estimaciones mínimas de $u,v,x,y$ son cotas inferiores válidas en un filtro monótono.
  - Las extensiones son exhaustivas.
- **Cómputo.**
  - `orden27.py` · 0,13 s · `[(43,220),(68,193),(148,167)] 84 63588`.
  - `mitad.cpp < reglas.txt` · 15 s · `84 63588 185346074 10435201 2728828 1349752 40235007 21`.
  - `contraste_mitad.cpp` · 25 s · `84 63588 10435201 2728828 1348087 40222554 21`.
  - Todo coincide con la prueba y la revisión.
- **Discrepancias.** El README dice «según dos recorridos independientes». Comparten el multiplicador 3 y la desigualdad de extremos, como reconoce la propia revisión.

## periodos.md
- **Enunciado.** Sea $A$ una regla de 29 marcas con $L\le587$, sea $x\in A$ y $B=A\setminus\{x\}$. Entonces $|M_P(B)|\ge18$ para $757\le P\le774$ y $\ge20$ para $P\ge775$. Si $B$ es de Sidon módulo $P$, se cumple $P\ge777$.
- **Veredicto: CORRECTO.**
- **Comprobaciones.**
  - Comprobé (3), la involución, las cotas de los rótulos con multiplicidad 2 y la desigualdad de las dos caras con $2P-L\ge927$ y $\ge963$.
  - En el caso de una sola cara, rehíce las cuatro cuentas: márgenes 415, 55, 18 y 0, este último con la desigualdad estricta. Comprobé la cota $2z\le2L-P+2\ell$ y las de las nueve y diez mayores marcas.
  - La reducción de los certificados ($\lambda Q\ge Z-hL\ge U-587h$, con $h\ge0$) es correcta.
- **Cómputo.**
  - `periodos.py` · 0,18 s · `19 502 4420762` y `44360`. Coincide. Incluye la aserción de que la regla de 28 cubre los 756 residuos módulo 757.
  - `dual_periodos.py` (`.venv`) regenera `periodos.txt` byte a byte.
- **Discrepancias.** Ninguna.

## residuos.md
- **Enunciado.** Con $L\sim m^2$, al borrar $t=o(m)$ marcas se cumple $|M_P(B)|\ge mt(2-\tfrac85(2-P/L)_+-o(1))$, uniforme en $P>L$. Corolario: la regla recortada de un fallo no es circular con $P\le n^2-(3/5+\epsilon)n$.
- **Veredicto: CORRECTO.** No contrasté el antecedente de Hexagon.
- **Comprobaciones.**
  - (4): segundo momento $\int C^2\le mh+h^2$, varianza, Cauchy–Schwarz y $\eta=o(1)$ con $h=m^{3/2}$.
  - Integrales de cuantiles $k^2/(2m)-k\eta$ y $k^2/(4m)-k\eta$, y $k/m\le\frac45(\cdot)$.
  - Convexidad para $(2-P/L)_+$.
  - Intersecciones $\le2$, con resto $-t^2-3t$.
  - El paso del corolario: $P\le L-2$ acortaría la regla, y el arco de cierre es máximo, luego $P>L$.
- **Cómputo.** No tiene cómputo propio. El control de `periodos.py` se pasó.
- **Discrepancias.** Ninguna.

## Revisiones previas

Las objeciones registradas en `review/2026-12-21-intervalos.md`, `2026-12-22-siguientes.md`, `-ventanas.md`, `2026-12-21-proyeccion.md`, `2026-12-22-distancias.md`, `-residuos.md`, `-mitad.md` y `-barrido.md` están resueltas en el texto actual. Hay dos ejemplos. La cota $x+y\le62$ corregida en `mitad.md` está bien y su perfil extremo deja 67 unidades. Los márgenes 415, 55, 18 y 0 de la revisión de residuos coinciden con los míos. La única debilidad es la que ya señalé: varios contrastes independientes de esas revisiones (los de 31, 35 y 44, y el de 115) no se conservaron en el repositorio.

## Resumen

| Archivo | Veredicto | Línea |
|---|---|---|
| intervalos.md | CORRECTO | Reglas, 19 certificados, refuerzo 56 y 569 valores reproducidos de forma independiente. `Datos.lean` sale byte a byte. |
| siguientes.md | CORRECTO CON RESERVAS | Las cuatro cuentas coinciden. Hay una sola implementación conservada y ningún control positivo. |
| ausencia.md | CORRECTO | 1 a 99 por enumeración exhaustiva propia y 5271 perfiles. |
| sumas.md | CORRECTO | 585 excluido y 105/115 reproducidos (35 s y 29 s). El segundo contraste de 115 no se conserva o es de 587. |
| barrido.md | CORRECTO CON RESERVAS | 585 y 586 rehechos byte a byte con los dos programas, luego $G(29)\ge587$ por cálculo exhaustivo no formal. La cobertura de 587 está bien registrada y es parcial. Hay un hueco de redacción sobre $F(585)=27$. |
| mitad.md | CORRECTO | Clasificación y dos recorridos reproducidos. Comparten la reducción. |
| periodos.md | CORRECTO | Lógica rehecha, certificados verificados y regenerados byte a byte. |
| residuos.md | CORRECTO | Prueba asintótica verificada paso a paso. |

**Afirmaciones que conviene matizar.** Ninguna es falsa.
1. README: «según [dos recorridos independientes](../../review/2026-12-22-mitad.md)». Propuesta: «según dos recorridos que comparten la reducción por el multiplicador 3 y la desigualdad de los extremos».
2. `research/active.md`: «Los demás huecos están cubiertos por el primer recorrido». Propuesta: añadir «solo por el primer recorrido; el contraste los cubre parcialmente».
3. `research/active.md`: «[de 1 a 115 por dos comprobaciones]». Precisar que las reproducibles desde el repositorio son `proyeccion.cpp` y los controles `587 115` de los dos barridos. El segundo enumerador de la revisión no se conservó.
4. README: «[Tres diámetros adicionales](../../proofs/siguientes.md) cubren 675, 879 y 1442 por ordenador». Añadir que los respalda un solo programa conservado, o conservar un control positivo o un segundo recorrido.
5. `journal.md` (pausa): «los dos registros de diámetros 585 y 586, que dan $G(29)\ge587$». Precisar «junto con $1242L\ge726167$, por cálculo exhaustivo no formalizado».
6. `proofs/barrido.md`: añadir la línea que justifica $F(585)=27$ a partir del fallo. Corregir también la mención a «porcentajes».

**Reejecuciones**, desde copias en `$TMPDIR/aud02` (por ejemplo `cp barrido.cpp contraste_barrido.cpp lotes.py comprobar_barrido.py ausencia.py pesos29.txt "$R"`):
- `python3 -B lotes.py {barrido,contraste_barrido} {585 0 0 4,586 0 0 16} 1`, seguido de `cmp` contra `experiments/resultados/` y `comprobar_barrido.py 585 586`.
- Los demás comandos son los indicados en cada prueba.

No reejecutado:
- Los barridos 587 y los controles `587 105/115` de barrido y contraste, por la regla del encargo.
- La compilación de Lean, que corresponde al coordinador.
