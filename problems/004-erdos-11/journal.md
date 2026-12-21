# Diario

## 21 de diciembre de 2026 · Elegir las 25 potencias

**Pregunta.** ¿Qué 25 exponentes positivos maximizan la proporción de impares representables? Elegimos la variante del [11](literature.md) sugerida al revisar el tablero. La 003 sigue en pausa.

**Primer intento.** Reprodujimos los dos histogramas de Rakhmanov y calculamos el del revisor R. Los momentos se cruzan. En vez de buscar un mínimo simultáneo global intentamos evitar que se eliminasen nueve etiquetas. La primera lista, obtenida cruzando las parejas de la segunda fila, fue 3, 5, 6, 15, 17, 18, 19, 20, 21, 22, 24, 25, 28, 29, 30, 31, 32, 33, 34, 44, 47, 48, 56, 58, 67. Da 110 ternas de ocho y ninguna de nueve. Sustituir 18 y 48 por 36 y 60 baja 110 a 106. La [prueba](proofs/optimo.md) explica por qué ese segundo patrón basta.

**Nivel 1 · comprobada localmente.** [Prueba asistida por cálculo entero](proofs/optimo.md) y [contrastes](review/2026-12-21.md). A maximiza D entre todos los conjuntos de 25 exponentes positivos y deja menos del 48 % de la densidad de fallos de R. La aportación frente al envío es la optimalidad global en 25. No hay afirmación de prioridad, validación formal ni publicación. La conjetura de Erdős permanece abierta.

Reproducción desde la raíz con Python 3.15.3, biblioteca estándar, sin azar. El cálculo local termina al cubrir las diferencias hasta 64, los cocientes hasta 25, las 11025 ternas por lista y los 1800 perfiles finales. Unos segundos a un núcleo, sin gasto externo.

```bash
python3 -B problems/004-erdos-11/experiments/verifica.py
python3 -B problems/004-erdos-11/experiments/contraste.py
```

Deben salir 37 histogramas, mínimos 11025, 45225, 93575, 114495, 85526, 39246, 10794, 1640, 106 y confirmación de órdenes, histogramas y cuadrados. [Siguiente comprobación](roadmap.md).

<a id="rutas"></a>

## 21 de diciembre de 2026 · Tres rutas

**Pregunta.** ¿Qué se necesita para pasar de 25 exponentes a cualquier tamaño? Quedan definidas [A · óptimos](rutas/optimos.md), [B · crecimiento](rutas/crecimiento.md) y [C · coberturas](rutas/coberturas.md). Priorizamos la planificación de A. La revisión de 25 sigue pendiente.

**Alcance.** A separa una aproximación con error absoluto a lo sumo k/Y del problema de alcanzar exactamente el supremo. La reducción a árboles de dígitos es un borrador pendiente de revisión. No hemos resuelto 26 ni lanzado su búsqueda. B exige uniformidad en cada intervalo y C necesita una cobertura completa. [Antecedentes y convenciones](literature.md#al-definir-las-tres-rutas--21-de-diciembre-de-2026).

**Controles locales · nivel 1.** Python 3.15.3, enteros, sin azar. Reproducir desde la raíz. Los histogramas cuentan residuos que eliminan cero, una o dos etiquetas. Se comprueba también el primer fallo de B y el máximo para los tres periodos de C, sin inferir nada sobre los demás primos.

```bash
python3 - <<'PY'
from collections import Counter
from itertools import product

for exps, esperado in [([1], (9216, 1809)), ([1, 2], (7567, 3298, 160)),
                       ([1, 421], (9216, 0, 1809))]:
    h = Counter(sum(any((n - 2**a) % m == 0 for m in (9, 25, 49))
                    for a in exps) for n in range(11025))
    assert tuple(h[j] for j in range(len(exps)+1)) == esperado

assert next(n for n in range(3, 30, 2) if any((n-2) % (p*p) == 0 for p in (3, 5))) == 11

def cubiertos(x, y, z):
    return len(set(range(x, 420, 6)) | set(range(y, 420, 20)) | set(range(z, 420, 21)))

assert max(cubiertos(*v) for v in product(range(6), range(20), range(21))) == cubiertos(0, 1, 1) == 110
PY
```

**Pendiente.** [Contrastar los dos recorridos de A1](rutas/optimos.md#primer-control) antes de usar la criba para descartar rivales.

## 21 de diciembre de 2026 · A1 · Criba hasta 7

**Pregunta.** ¿Las uniones de bloques reproducen, con todas sus multiplicidades, el recuento directo módulo 11025? Los programas de 25 tienen límites propios de ese caso. El primero exige 25 exponentes y el segundo reserva diez posiciones. Los conservamos intactos y escribimos [dos recorridos para cualquier tamaño positivo](experiments/criba7.py).

**Nivel 1 · comprobación local.** Coinciden los 425 controles previstos y cuatro casos adicionales. Las 420 diferencias dan [siete histogramas de pares](proofs/criba7.md#los-420-pares). El testigo de 25 reproduce 106 ternas de ocho eliminaciones y ninguna de nueve. Las pruebas detectaron cinco alteraciones deliberadas. [Comandos, versiones, resultados y revisión](review/2026-12-21-a1.md).

La aportación de A1 es un control reutilizable del modelo truncado. Incluso con cobertura completa en ese modelo pueden quedar impares sin representar por efecto de otros primos. Falta [A2 · comprobar la reducción por dígitos](rutas/optimos.md#idea-para-la-comparación-exacta), en particular la compatibilidad de las ramas que omiten niveles diferentes.

## 21 de diciembre de 2026 · A2 · Del supremo a una familia finita

**Pregunta.** ¿Se puede elegir un mismo patrón que refine a una lista en todos los módulos, aun con ramas de distinta profundidad? ¿Se pueden realizar todas las particiones de un corte con una sola lista?

**Intento y resultado · nivel 1.** Saltar niveles sin separación era válido. [Repartir los dígitos libres](proofs/digitos.md) mejora la altura a $\lceil(k-1)/(q-1)\rceil$ en cada base prima $q$. La igualdad de los primeros dígitos nuevos implica la de los originales. Combinar las potencias primas por el teorema chino realiza cada corte. La cota uniforme $k/Y$ identifica el supremo con el máximo entre los patrones. A diferencia de la aproximación anterior, la familia que hay que comparar es finita e independiente de $Y$. Para 25, el múltiplo que contiene los periodos con posibles colisiones baja de 193 a 26 cifras, todavía demasiado grande para construir la potencia de dos asociada.

**Contrastes.** [Lean](lean/Erdos11.lean) comprueba el refinamiento, el límite de los módulos con colisión, la realización, los periodos y la inyección de fallos finitos. Dos comprobadores aceptaron la exportación en limpio. Pasaron 14 pruebas de Python, incluidas las 351 combinaciones de cuatro etiquetas y la [fórmula con $k$ productos comunes](proofs/digitos.md#qué-queda-de-la-parte-infinita) truncada hasta 7. Se reprodujeron los controles anteriores de 25. [Comandos, versiones, objeciones y alcance](review/2026-12-21-a2.md). Sin cómputo externo, revisión humana ni afirmación de novedad.

**Límite.** El paso a densidad y el criterio de mejora estricta se justifican por escrito. Una lista óptima debe reproducir las particiones de algún patrón ganador en los periodos efectivos. El [contraejemplo mínimo en cuatro etiquetas](proofs/digitos.md#7-dos-límites-de-la-realización) muestra por qué exigir todos los módulos sería demasiado. Falta saber si siempre se alcanza el supremo. Al retomar, [A3 · comprobar el comparador con el certificado de 25](roadmap.md#generalización).

## 21 de diciembre de 2026 · A3 · Comparador

**Pregunta.** ¿Cómo comparar dos listas o patrones de igual tamaño sin dar por buena una relajación ni confundir una cota inconcluyente con un empate?

**Nivel 1 · comprobación local.** El [comparador](experiments/comparador.py) conserva los primos sin capacidad suficiente y contrasta primero los momentos y después los cocientes. Cuando ambos se cruzan, [acota el fallo absoluto](proofs/comparador.md#4-si-todavía-se-cruzan-las-cotas) contando las asignaciones de primos distintos y corrigiendo golpes repetidos. Distingue la cola individual probada de una relajación favorable al rival. La división de prueba tiene un límite explícito de coste. Se puede obtener «indeterminado» sin que haya empate.

**Resultado.** Recuperadas las cotas del [certificado de 25](experiments/certifica25.py) y los mínimos sobre 1800 casos. De 666 pares de histogramas distintos, 477 se deciden por momentos y 189 por cocientes. El testigo reduce los fallos de la lista del revisor entre el 58,61382933 % y el 58,61382936 %. El [contraste por productos de Euler](experiments/contraste25.py) confirma el intervalo y las 666 decisiones. Ambos métodos reproducen también la comparación publicada entre los primeros 25 y el cambio del 25 por el 27. [Antecedentes y alcance de la búsqueda](literature.md#comparación-certificada-de-a3--21-de-diciembre-de-2026).

**Revisión.** Se rechazó el histograma adulterado y se reprodujo el cruce sin decidir. Se corrigieron tres coeficientes copiados a mano en Lean y se añadió la comparación automática de sus dos filas con el recuento directo. Pasaron 27 pruebas, los controles negativos y la comprobación de siete resultados de [Lean](lean/Erdos11/Comparador.lean). La estimación de la cola y la clasificación de las seis celdas siguen dependiendo de la demostración escrita y del cálculo. [Evidencia, límites y comprobación en limpio](review/2026-12-21-a3.md).

~~~bash
bash problems/004-erdos-11/review/verifica-a3.sh
~~~

**Al retomar.** [A4 · óptimo en 26](roadmap.md#generalización). Verificar antecedentes, medir una muestra pequeña y proponer límite de parada antes de ampliar el cálculo. No se ha iniciado la búsqueda de 26. Siguen abiertos los empates generales y la realización exacta. Sin envío ni afirmación de prioridad.

## 21 de diciembre de 2026 · A4 · Óptimo en 26

**Pregunta.** ¿Se puede dar una lista de 26 exponentes positivos y probar que ningún rival, por grande que sea, tiene mayor densidad? Se revisaron [los antecedentes](literature.md#óptimo-de-26--21-de-diciembre-de-2026) y se reprodujo el control de 25. [Muestra y límites de exploración](review/2026-12-21-a4.md#tamaño-del-cálculo).

**Intento.** Las 26 consecutivas dan 14 ternas de nueve eliminaciones. El intento de evitar las nueve, como en 25, falla. Para que un rival pueda empatar hay que dejar dos celdas de cinco en la misma fila. Las parejas comunes y las exteriores obligan a seis ternas de nueve. Se consiguió una [realización en 1 a 60](experiments/construye26.py) de los cruces de igualdad. El desempate aún exige comparar tres histogramas con 216 ternas de ocho. Los momentos se cruzan si se intenta usarlos antes de descartar.

**Nivel 1 · comprobación local.** La [prueba de optimalidad de B](proofs/optimo26.md) cubre los exponentes sin límite. Para empatar es necesario y suficiente el mismo histograma módulo 9, 25 y 49 y ausencia de colisiones para todos los primos desde 11. El [certificado](experiments/certifica26.py) reproduce los mínimos en 685 configuraciones con 47 histogramas. La propagación y los productos de Euler acotan la reducción de fallos frente a las 26 consecutivas en torno al 52,77413245 %. Son fallos del orden de $10^{-36}$.

**Verificación.** Se corrigió una repetición de 524287 en el múltiplo auxiliar y se distinguieron los 40 repartos etiquetados de los 35 tras renombrar en una columna con dos marcas. El control de 44 por 464 conserva el histograma e introduce una colisión en 11. Hay además un empate real. Pasaron 33 pruebas y dos verificadores de la exportación de doce resultados de Lean. La reducción combinatoria y el paso al límite cuentan con demostración escrita. [Reproducción, cifras y alcance](review/2026-12-21-a4.md).

~~~bash
bash problems/004-erdos-11/review/verifica-a4.sh
~~~

**Al retomar.** [A5 · generalidad](rutas/optimos.md#de-a4-a-a5). Empezar por la realización simultánea en los periodos efectivos. El criterio de los empates depende aquí de la dominación de momentos entre finalistas. Falta resolver los empates para tamaños arbitrarios. Sin envío, revisión humana ni afirmación de prioridad.

## 21 de diciembre de 2026 · Auditoría antes de una entrega parcial

**Pregunta.** ¿Resisten A1–A4 una revisión hostil y un contraste independiente antes de enviar el óptimo de 26?

**Resultado.** Sin errores. Se ha reproducido el paquete completo y un [contraste escrito desde cero](experiments/auditoria_a4.py) coincide en histogramas, colisiones, cocientes y densidades hasta la sexta cifra. A y B son mínimos locales y 67 recocidos no los mejoran. La reducción de cualquier rival a la familia final sigue comprobada solo a mano, y es lo que el árbitro de 7fa8wy no verificó en 25. [Objeciones y alcance](review/2026-12-21-a4-auditoria.md).

**Discrepancia.** La web muestra el envío [7fa8wy](https://erdosproblemaday.com/submission/7fa8wy) del resultado de 25, con dictamen PARTIAL, mientras que `research/active.md` dice que no se ha enviado nada. Pendiente de confirmar con el jugador.

## 21 de diciembre de 2026 · Certificado conjunto de 25 y 26

**Nivel 2 para la mejora sobre R.** Comprobada la [entrega pública de 25](https://erdosproblemaday.com/submission/7fa8wy) de la versión `2361c94`. El dictamen PARTIAL confirma $1-D(A)<0{,}48(1-D(R))$. La optimalidad global quedó sin verificar. No consta arbitraje por especialistas.

**Nivel 1 para los óptimos.** ¿Se puede verificar la cobertura sin confiar en la clasificación manual? El [programa autónomo](experiments/global_check.py) aplica la exclusión inicial de la [nota inglesa](paper/fixed-exponents.md) y recorre 322 y 248 distribuciones. Quedan perfiles en todas las líneas para 28 y 16 respectivamente. Los dos testigos alcanzan simultáneamente los mínimos de todos los coeficientes comparados. El argumento de cobertura y el límite de densidades siguen fuera de Lean.

Las tres muestras locales tardaron 0,163, 0,236 y 0,091 s. Con un límite de 10 s la reproducción conjunta tardó 5,32 s y usó unos 22 MB. En copia limpia pasaron 35 pruebas, los dos verificadores de Lean y el control negativo con histograma alterado. La [auditoría previa](review/2026-12-21-a4-auditoria.md) precede al nuevo programa.

~~~bash
python3 -B problems/004-erdos-11/experiments/global_check.py
bash problems/004-erdos-11/review/verifica-a4.sh
~~~

Autorizada la entrega conjunta con publicación nominal. La siguiente jugada matemática sigue siendo [A5](rutas/optimos.md#de-a4-a-a5).

## 21 de diciembre de 2026 · Recepción de la entrega conjunta

El formulario confirmó a las 13:09 CET que [xr4w3h](https://erdosproblemaday.com/submission/xr4w3h) quedó en cola. [Campos enviados y comprobaciones](review/2026-12-21-entrega-conjunta.md) de la versión `9b754f6`. Al llegar el dictamen se revisarán su alcance y la publicación. Se mantiene el nivel 1 para los óptimos de 25 y 26 y el nivel 2 para la mejora sobre R ya publicada.

## 21 de diciembre de 2026 · A5, máximo general y límites de la realización

**Pregunta.** ¿Podemos devolver una lista óptima y un certificado que termine para cada $k$, incluso si hay empates? ¿Puede no existir el máximo para la base 2? **A5 sigue abierto.** Los avances de esta sesión son de **nivel 1**. La [recepción de la entrega de 25 y 26](review/2026-12-21-entrega-conjunta.md) corresponde al trabajo anterior.

**Resultados exactos.** Con el [criterio de parada](proofs/decision.md), el [transporte por ciclos](proofs/cruces.md) y el [certificado entero de separación](proofs/separacion.md) se ha llegado a óptimos globales de [1 a 37](proofs/finalistas.md) y [38 a 43](proofs/convexidad7.md). El [equilibrio condicional de bloques](proofs/equilibrio.md) da 42, 60 y 84 sin enumerar las parejas de perfiles. Las pruebas no acotan la amplitud del rival. La separación al corte 7 llega a 121 etiquetas en el modelo individual, que ya es inalcanzable en 111. Las [amplitudes mínimas](proofs/amplitud.md) de 25 y 26 son 62 y 46. Ningún óptimo de 26 contiene uno de 25.

**Resultados generales.** La [aproximación relativa](proofs/aproximacion.md) entrega para cada $k,b$ un fallo a lo sumo $1+2^{-b}$ veces el ínfimo. Se han acotado la [pérdida en cajas](proofs/cajas.md) y la [tasa principal de las consecutivas y del óptimo](proofs/asintotica.md). La búsqueda exacta por histogramas termina si y solo si se alcanza el supremo y todas las tablas ganadoras de A2 comparten firma. Otra búsqueda se estabiliza con un número acotado de cambios sin detectar el último. Las identidades entre productos de Euler que podrían requerirse para empates de firmas distintas siguen sin decidirse.

**Intentos de realización.** La [frecuencia positiva](proofs/realizacion.md) y la existencia de una sola lista son afirmaciones diferentes. Los [cocientes primos](proofs/cocientes-primos.md), [las escalas](proofs/escalas.md) y [las ventanas de Fourier](proofs/fases.md) dan condiciones suficientes u obstrucciones necesarias. No se han demostrado las hipótesis de distribución. Exigir todas las tablas fuerza una [restricción por subgrupos](proofs/subgrupos.md). Para una sola tabla se han [reducido las consultas aritméticas](proofs/compatibilidad.md) y [acotado los módulos de obstrucción](proofs/modulos.md) bajo una cota uniforme de frecuencia. En una variante que conserva los órdenes ordinarios y cambia levantamientos módulo cuadrados no hay máximo en 25. No es una refutación en la base 2.

**Intentos locales.** La lista R requiere [dos sustituciones para mejorar y tres para ganar](proofs/intercambios.md). No sale por cambios individuales ni encadenando empates. Con etiquetas fijas se conserva la altura de A2. La [equivalencia para una posición libre](proofs/extensiones.md) muestra qué exigiría poder completar cualquier prefijo. Con dos fijas, la distancia tiene que ser suma o diferencia de dos índices de Mersenne libres de cuadrados. Están comprobadas las distancias hasta 591. En [el carácter módulo 3](proofs/ternario.md) las marcas de un divisor se resuelven por ecuaciones de paridad con los $g$ fijados. Los 5470 controles coinciden con la enumeración. En 10 una tabla óptima obliga a cambiar algo más que los dígitos ternarios para romper un ciclo.

**Reproducción.** [Revisión, controles negativos y límites de Lean](review/2026-12-21-a5.md) · [Fuentes y lagunas](literature.md). En una copia limpia pasaron 88 pruebas y los dos verificadores de Lean aceptaron la exportación de A5 con 4230 declaraciones incluidas sus dependencias. Se rechazaron también los seis controles negativos. Desde la raíz, el segundo comando requiere python-flint 0.9.0 para verificar los 260 primos de las listas largas.

~~~bash
bash problems/004-erdos-11/review/verifica-a5.sh
python3 -B problems/004-erdos-11/experiments/intercambios.py
~~~

**Siguiente comprobación.** Buscar una condición para cambiar los $g_{ij}$ sin alterar las particiones en los periodos efectivos que permita satisfacer los signos de una ganadora. Separar el caso de un solo divisor del de varias marcas mínimas y mantener abierta la cuestión de los empates. No se ha hecho una nueva entrega.

<a id="pausa-de-la-partida-004"></a>

## 21 de diciembre de 2026 · Pausa de la partida 004

Pausa por decisión del jugador. **A5 sigue abierto.** Se mantienen en nivel 1 los [óptimos de 1 a 43, 60 y 84](review/2026-12-21-a5.md) y la [aproximación relativa para cualquier tamaño](proofs/aproximacion.md). Para cerrar A5 falta alcanzar el supremo con una lista de enteros para cada tamaño y certificar el máximo incluso si empatan firmas distintas. Se conserva la [línea de los ciclos módulo 3](proofs/ternario.md).

**¿Qué dificultades podría documentar una nota parcial?** [Ningún óptimo de 26 contiene uno de 25](proofs/amplitud.md). Si se alcanzara el supremo al añadir un tercer exponente a dos fijos para infinitas distancias de la forma $6^j$, habría [infinitos primos $\ell$ con $2^\ell-1$ libre de cuadrados](proofs/extensiones.md#6-ya-con-dos-exponentes-fijos-aparece-un-problema-aditivo). La implicación se refiere a esa estrategia de extensión. A5 permite elegir todos los exponentes. El [criterio de parada](proofs/decision.md) se refiere al certificado por histogramas.

**Revisión interna de `b0170fd`.** Se conservan el [informe](review/2026-12-21-a5-adversarial.md) y los [scripts de contraste](experiments/revision-a5/README.md). El argumento de escalas tiene pasos pendientes. Quedan condicionadas las conclusiones que dependen de ellos. Lean cubre lemas y cálculos concretos. La revisión no reprodujo la [comprobación local con FLINT](review/2026-12-21-a5.md#cambios-en-la-lista-r) para los 42 factores mayores. Falta contrastar la novedad de la asintótica con el texto completo de Towell.

**Al retomar por petición del jugador**, delimitar la nota sobre obstáculos siguiendo la [revisión](review/2026-12-21-a5-adversarial.md#bloqueantes-antes-de-enviar). La nota de A5 sigue sin enviar. Cuando llegue el dictamen de la [entrega conjunta de 25 y 26](review/2026-12-21-entrega-conjunta.md), comprobar el alcance de lo verificado y el acceso público.
