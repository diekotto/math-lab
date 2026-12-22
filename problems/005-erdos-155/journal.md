# Diario · 005

## 21 de diciembre de 2026 · Apertura

¿Hay infinitos $N$ con $F(N+3)>F(N)+1$? La [partida](README.md) empieza por este caso del 155. Las cuatro anteriores siguen en pausa. [Fuentes y alcance de la búsqueda](literature.md).

Primero reproducir el control de Yu y el [tanteo](ficha.md). Después imponer los recortes simultáneos de H1 y buscar un contraejemplo a H2. Se empieza con enumeraciones locales pequeñas sin gasto ni envío.

## 21 de diciembre de 2026 · Los tres fallos

**Nivel 1 · [Separación](proofs/separacion.md).** El control reproduce los 12 de Yu. Para tres fallos desde 64, los dos recorridos dan 11 pares al tope 37 y ninguno menor, luego la separación total es al menos 35 frente a 29 en Yu y 32 al aplicar directamente A010895. [Tanteo](experiments/tanteo.py) y [contraste](experiments/alternos.py), Python 3.15.3, ejecución local determinista en segundos.

H1 falla para los recortes estudiados. Con separaciones 16 y 19 sobrevive el [ejemplo](proofs/separacion.md#límite-del-modelo-de-recortes). La desigualdad a cuatro recortes usa la suma de las dos separaciones. Restar además la distancia al primer fallo sería ilegítimo. Quedan la revisión, novedad y la pregunta asintótica. Siguiente comprobación, H2 en reglas pequeñas.

## 21 de diciembre de 2026 · Quitar el umbral y poner a prueba H2

**Nivel 1 · [Cotas desde 1](proofs/separacion.md).** La [revisión independiente de 0569934](review/2026-12-21-extremos.md) reproduce el tanteo y aporta el tratamiento de los índices bajos. El primer fallo es real en $N=1$. Si tres fallos tienen amplitud 35, los dos últimos distan al menos 15.

**Nivel 1 · [Contraejemplo a H2 sin optimalidad](proofs/cambio.md).** Entre las 2630 reglas de al menos cuatro marcas con los extremos forzados y diámetro hasta 36, una sola resiste la baja con un traslado. Comprobada por diferencias y por sumas con `python3 experiments/cambio.py` en Python 3.15.3. Tiene ocho marcas y admite dos traslados. No es óptima. El siguiente paso es averiguar qué obstrucciones sobreviven en reglas de longitud asintóticamente óptima.

## 21 de diciembre de 2026 · Cambios interiores y libres

**Nivel 1 · [Rigidez interior](proofs/rigidez.md).** En una familia de longitud asintóticamente óptima con huecos 1 y 2, cualquier acortamiento de tres unidades con una marca menos dentro del intervalo original pierde al menos una fracción $1/32-o(1)$ de las marcas. El punto delicado era distinguir congruencia e igualdad entera. La suma de (1) lo hace para todo conjunto perfecto de diferencias cíclicas. Permitir desplazamientos deja los cambios de ventana en la extensión periódica como posibilidad para cambios sublineales. Falta revisión independiente.

**Nivel 1 · [Ejemplo de 121](proofs/rigidez.md#4-ejemplo-finito-con-desplazamiento-libre).** Verificado con `python3 experiments/singer.py` (Python 3.15.3). El mínimo de 45 ternas por punto prohibido impone al menos 12 bajas en el intervalo. Permitir desplazamiento reduce el mínimo a exactamente cinco. Por ello la diferencia entre las dos formulaciones de H3 es material. No hay conclusión acerca de los óptimos exactos. Siguiente comprobación, buscar una obstrucción con desplazamiento libre o explicar por qué la construcción no la da.

## 21 de diciembre de 2026 · Prueba formal y revisión independiente

**Nivel 1 · [Lean 4.37.1](review/2026-12-21-lean.md).** El proyecto formaliza el criterio general, los casos 1 y 2, el criterio del salto de 2 y las cotas 12 y 35 para todo $N\ge1$. Se detuvo la reducción monolítica a los dos minutos. Dividir la misma comprobación en ramas verificadas por el núcleo permitió completar el proyecto en limpio. No se asume el resultado de los programas Python. El resto del trabajo sigue separado de este certificado.

La [revisión adversarial de 73cc21c](review/2026-12-21-rigidez.md) reprodujo los cálculos finitos y no dejó objeciones de validez sobre la rigidez. Se precisó el cuantificador eventual para la ventana desplazada. Quedan la novedad y el control del fallo aislado.

## 21 de diciembre de 2026 · Los primeros tamaños sin óptimo conocido

**Nivel 1 · [218 posiciones](proofs/intervalos.md).** El dual sin restricciones de extremos da 584,676 aproximadamente para el diámetro de 29. Fijar huecos 1 y 2 no lo aumentó de manera útil. Para 30 da 630 por redondeo, ya superado en Leaps in Bounds. La idea útil es saltar un tamaño. Combinando seis construcciones conocidas y seis certificados de pesos se descartan fallos en [586,674], [681,723], [748,773], [785,825] y [860,878]. La verificación entera y la prueba en Lean no requieren conocer óptimos. No se afirma novedad de las cotas individuales.

El primer valor pendiente tras el tramo citado por Yu es 585. En [Lean](lean/Erdos155.lean) se reduce exactamente a dos diámetros óptimos. Ni la tabla de 28 ni la relajación lineal deciden el segundo. Siguiente paso, estudiar qué exige un diámetro de 587 con extremos 1 y 2.

La [revisión de 008d61c](review/2026-12-21-intervalos.md) confirmó por separado las seis construcciones y las cargas de los 75 grupos. Se corrigieron dos riesgos de reproducción, la pérdida del archivo generado ante un error de validación y la desactivación de aserciones con Python optimizado.

## 21 de diciembre de 2026 · La primera distancia ausente

**Nivel 1 · [las distancias 1 a 99](proofs/ausencia.md).** Con los pesos de 29, la primera desigualdad triangular impide omitir una distancia menor que 98. La paridad de la fila de seis pares llega hasta 98. Al probar 99, resolver las seis ecuaciones restantes daba una suma de dos distancias de 68,4. Para evitar depender de la eliminación usamos dos paridades y una congruencia módulo 5. Lean prueba ahora el enunciado para toda regla de 29 marcas de diámetro a lo sumo 587. Ninguna de las reglas conocidas acredita que exista una en ese diámetro.

El filtro de extremos por las tres primeras filas, adaptado del [antecedente de 30](literature.md#longitudes-de-28-a-35-marcas), conserva 5271 perfiles. Un recorrido directo del centro crece enseguida y se abandonó como método de exclusión. Estudiaremos las sumas de las dos posiciones a igual índice desde cada extremo, para reducir los grados de libertad antes de ramificar. Primera prueba, suponer que falta 100 y contrastar el recuento por separado.

## 21 de diciembre de 2026 · Los dos extremos a la vez

**Nivel 1 · [dos cálculos de 29 marcas](proofs/sumas.md).** Tras eliminar los coeficientes del centro, la integralidad excluyó la ausencia de 99. Para 100 quedaron 73 sistemas. Un primer recorrido descartó los 73 y un segundo código reprodujo las cuentas hasta cada profundidad. Se trató después de una vez la ausencia de alguna distancia de 1 a 105. Se descarta con dos verificaciones completas, por sumas en Python y por diferencias y proyecciones en C++. Es un resultado de cómputo. El certificado formal sigue llegando hasta 99.

El control sin suponer huecos ausentes excluye 585 y reproduce así [Badaoui y Vaughan](literature.md#diámetro-585-y-distancias-obligatorias). Eliminar varias restricciones en el control por sumas deja 622 configuraciones de veinte marcas frente a dos por diferencias. Ambos agotan el centro sin hallar una extensión a 29. Al evaluar la novedad apareció la prueba en Lean de esos autores, atestiguada el 19. No se reivindica una cota numérica nueva.

En un tanteo de 586 limitado al primer perfil se cortó el recorrido al superar 250000 visitas a una profundidad sin agotar siquiera ese perfil. El tiempo de ese tanteo no permite estimar el recorrido completo por extrapolación lineal. La siguiente jugada es reforzar la poda y medir su alcance antes de plantear un cálculo mayor. Para decidir 585 importa el diámetro 587 con huecos 1 y 2, no basta excluir 586.

La [revisión adversarial de 22492d4](review/2026-12-21-proyeccion.md) ha confirmado los recuentos, los cortes, los nueve finales y el control positivo de 623. Se detalló el límite de la suma de las terceras posiciones. Antes de plantear un cálculo mayor pasamos a [cortes circulares](hypotheses.md#h4--cortes-circulares), una vía que se aplica también con índices arbitrariamente grandes.

## 21 de diciembre de 2026 · Cortes y suma de huecos consecutivos

**Nivel 1 · [arcos](proofs/arcos.md).** Si $A$ es un óptimo de $m$ marcas con salto 2, todo entero $P$ entre $L+1$ y $L+2{,}5001m-9/2$ debe ser suma de dos de sus distancias positivas. La simple cuenta de los arcos de orden dos daría coeficiente $5/2$. La nueva cota se obtiene con siete órdenes y un cuadrado de módulo. En la recta, al menos $\lfloor m/10^{12}\rfloor$ marcas tienen a sus vecinas separadas por más de $2{,}5001m$. En esos cortes se precisa dónde ha de aparecer la colisión, incluso sin suponer la regla modular. Se perdió el control de la media al descartar los huecos enormes. Se recuperó contando las diferencias que quedan hasta el orden $10^6$.

[Control local](experiments/arcos.py) con Python 3.15.3 y fracciones, 1322 reglas, 5656 círculos válidos y 49304 cambios de corte. El argumento es analítico. No resuelve la existencia de un corte libre ni mejora por sí solo el primer valor pendiente de 585. Pendientes revisión y prioridad.

La [revisión de c0cddf0](review/2026-12-21-arcos.md) encontró que el enunciado auxiliar permitía un valor de $b$ que no justificaba la estimación intermedia. Se limitó el lema al intervalo que necesitan las dos aplicaciones. El revisor comprobó de nuevo el cambio y sus consecuencias. Permanecen la cota $2{,}5001$ y la condición de colisión.

## 21 de diciembre de 2026 · Recortes de Singer

**Nivel 1 · [cortes de bloques](proofs/cortes.md).** La búsqueda por el problema 44 localizó [dos antecedentes](literature.md#inserciones-y-cortes) que daban mejores cotas de inserción en Singer que el primer argumento de rigidez. Adoptamos la de Davis, $1/8$ de pérdidas, y en la [prueba elemental](proofs/rigidez.md) pasamos de $1/32$ a $1/20$ para conjuntos perfectos cíclicos arbitrarios contando separadamente los errores por arriba y por abajo.

Una pareja de intervalos restringe los sumandos a un lado del corte. La involución excluye el caso de conjugados de orden tres. Se obtienen reglas con extremos 1 y 2 de longitud asintótica $m^2$ en las que ningún corte con al menos dos marcas por lado permite acortar en tres tras una baja. La cuenta cubre todos esos cortes simultáneamente. Aún podría funcionar uno de los de una sola marca.

Python 3.15.3, [cortes.py](experiments/cortes.py) y [singer.py](experiments/singer.py). Contrastados 19346 cortes con sumas directas. Hay una salida de 51 en ocho marcas y ninguna de 29474 en el ejemplo de 121. Las cuatro inserciones periódicas del ejemplo continúan siendo posibles. Quedan la revisión adversarial y los dos cortes de los extremos en la sucesión infinita. No se ha comprobado optimalidad exacta.

La [revisión de 03214db](review/2026-12-21-cortes.md) pidió justificar la estimación de caracteres en característica dos con una fuente que no fije característica impar. Se verificó el teorema 2.1(ii) de Wan y se corrigió la prueba. Se confirmaron por sumas los dos recuentos de cortes.

## 21 de diciembre de 2026 · Desplazamientos en ambas direcciones

**Nivel 1 · [ventana ampliada](proofs/ventana.md).** Para H6 se han separado las marcas que se fuerzan por Frobenius y las que aparecen por accidente. La cuenta de raíces permite prescribir todas las marcas cercanas en la extensión periódica, hasta una distancia asintótica $\sqrt m/\log_2 m$. Se mantiene la cota de un octavo menos un error que tiende a cero en la fracción de marcas perdidas. Para cambios de hasta unas $\log_2 m/(2\log_2\log_2 m)$ marcas solo puede servir una salida por la izquierda más allá de ese margen. Se excluye así otro corte.

Con Python 3.15.3, [singer.py](experiments/singer.py) verifica el radio crítico 458 para bajar de doce pérdidas en el ejemplo independiente. La cuenta asintótica no depende de la enumeración. El método de raíces evita coincidencias en intervalos cortos y no asegura que la antepenúltima marca esté lo bastante cerca del extremo derecho para impedir el traslado de la última hacia la izquierda. Falta revisar el argumento y tratar la única dirección que aún podría dar un corte válido. No se presupone que los ejemplos sean óptimos.

La [revisión de a0bf292](review/2026-12-21-ventana.md) validó los cuantificadores y sugirió medir el último corte por la paridad de las distancias desde la derecha. Si la distancia a la antepenúltima es par, el corte funciona siempre en esa familia. Buscar términos de distancia impar sigue siendo necesario para obstruirlo.

## 21 de diciembre de 2026 · Cuatro fallos

**Nivel 1 · [separación 71](proofs/cuatro.md).** La condición de los dos huecos, con ocho marcas en cada lado, eleva a 73 el diámetro máximo mínimo de las dos reglas frente al 70 tabulado sin esa condición. Los dos recorridos de [cuatro.cpp](experiments/cuatro.cpp) dan los mismos trece pares con tope 73 tras reproducir los controles de cuatro y seis marcas. El primer tanteo limitado a 76 se detuvo al alcanzar el tope de visitas, con un ejemplo de 73. Después se verificó de forma completa solo el dominio necesario hasta 73 inclusive. Se evitan los índices pequeños con una regla de siete marcas y la cuenta de diferencias.

Los [recortes mixtos](experiments/repartos.py) dejan tres de esos pares. La igualdad en 71 permite 172 repartos en el modelo, todos con testigos locales. Esto mejora los 59 de Yu, desde 1, con dos programas de enumeración en C++ y un contraste en Python, sin prueba del nuevo número en Lean. Quedan la prioridad, la revisión independiente y la finitud de los fallos. Siguiente paso, usar las desigualdades de sumas para una cantidad variable de fallos.

En la [revisión de d7a4ac5](review/2026-12-21-cuatro.md) un tercer recorrido que empieza por la derecha reprodujo los trece pares. La clasificación de los repartos se verificó aparte. Adaptamos el verificador de los repartos a Python 3.9.6.

## 21 de diciembre de 2026 · La escala de una separación media

[Borrador de H7](proofs/energia.md). Para dos reglas con diferencias disjuntas, el método de ventana triangular de Cintioli se puede promediar sobre ambas. Si la cota anterior es precisa hasta orden lineal, el error cuadrático queda acotado en unidades de la separación media. Estudiamos el coste cerca de ambos extremos y la variación del recuento en el centro. La identidad propuesta aporta otro $8/9$ de término lineal, incluso para una sola regla. Para bloques de $t$ fallos con $F(N_1)\ge2t-1$ se obtendría $8t^2-(32/3)t^{3/2}+(64/9-o(1))t$. Pendiente de revisión independiente, de contraste bibliográfico adicional y de precisar el resto.

**Nivel 1 · [término lineal de $16/9$](proofs/energia.md).** La [revisión de 4bb1133](review/2026-12-21-energia.md) verificó el límite y el corolario del 155. Se precisaron el representante de la función de borde y la diferencia de medidas, y se incluyó el perfil que exigiría la igualdad. La prueba es analítica. La prioridad sigue pendiente. Para dar una tasa de error ensayaremos una prueba distinta con un promedio de copias trasladadas de la misma ventana.

## 21 de diciembre de 2026 · Segunda prueba con control del error

[Borrador cuantitativo de H8](proofs/traslaciones.md). Un promedio con pesos positivos obliga a tener en cuenta el crecimiento del número de marcas hacia el interior. Una combinación con signos permite eliminar del déficit los puntos lejanos. Para justificar el recuento en la autocorrelación se recorta la parte negativa de la ventana y se normaliza. El coste en la escala de la separación media es $O(H^2/W)$ frente al error $O(1/H)$ del perfil de los pesos. Con $H=W^{1/3}$ el resto del diámetro de una regla es $O(n^{5/6})$. El argumento incluye reglas cortas y deja variar el tamaño de la familia. Falta revisión nueva de la versión cuantitativa.

**Nivel 1 · [segunda prueba cuantitativa](proofs/traslaciones.md).** La [revisión de 210a76a](review/2026-12-21-traslaciones.md) comprobó los signos, la normalización, la cobertura de los dos extremos y la uniformidad en los parámetros. Al [invertir](proofs/incrementos.md), para una regla el sumando $4/9$ de [Umaru](literature.md#cardinalidad-y-tercer-término) se sustituye asintóticamente por $O(N^{-1/12})$. Para los incrementos de paso $h\le N+1$ se obtiene el mismo lado derecho con $h/2$ en lugar de $N$. El coeficiente de la raíz cuarta permanece inalterado. No se fija umbral numérico en la nueva estimación ni se ha formalizado. Preparar una versión reproducible del argumento analítico para examen humano, sin envío.

## 21 de diciembre de 2026 · Borrador analítico

El [manuscrito de nueve páginas](paper/README.md) prueba directamente la contracción del perfil mediante un núcleo positivo y obtiene su norma a partir de la identidad de traslación. Incluye una prueba de estabilidad por igualdad asintótica en Cauchy. LaTeX con Tectonic 0.17.0 se ha ejecutado de nuevo en un directorio con solo el fuente y la caché local de paquetes, sin referencias sin resolver ni cajas desbordadas. Se revisó cada página renderizada. Falta examinar de forma independiente el texto completo. La reproducción del PDF por sí sola no acredita su contenido. Siguiente intento, una versión explícita que use solo dos traslaciones y permita una comparación numérica con Umaru.

**Nivel 1 · [revisión del manuscrito](review/2026-12-21-manuscrito.md).** La lectura independiente localizó un contraejemplo a la lectura aislada del corolario de estabilidad si se omite la hipótesis sobre diferencias. La hemos repetido y hemos delimitado el comentario de existencia al caso de Sidon entero. Las páginas afectadas se han revisado de nuevo. El primer tanteo de [H9](hypotheses.md#h9--un-umbral-efectivo) indica que una media uniforme continua de traslaciones puede ser más eficaz a escala finita que las dos traslaciones discretas.

## 21 de diciembre de 2026 · Cota efectiva

[Propuesta de H9](proofs/efectiva.md). La media uniforme de traslaciones en $[0,7/4]$ y un recorte de $1/4$ de la tabla en cada extremo dejan una pérdida que se puede mayorar por un polinomio cúbico. Al restar la mitad del término diagonal antes de aplicar Cauchy, ya no hace falta estimar por separado el número de marcas en los extremos. La elección se exploró con aritmética flotante. La prueba usa solo desigualdades analíticas y racionales, con margen $7/18000$ antes del error exponencial. Se propone $1/5$ en lugar de $4/9$ desde $2^{22}$, también para familias si se mide el diámetro máximo con el factor $\gamma/p$. La aplicación al 155 invierte la desigualdad para $t\ge1046$ fallos. Pendiente de revisión independiente, de contraste adicional de prioridad y de comparación de las dos formulaciones para incrementos.

**Nivel 1 · [cota efectiva](proofs/efectiva.md).** La [revisión independiente](review/2026-12-21-efectiva.md) verificó el margen $61/180000$, la condición conjunta de las diferencias y la aplicación a los fallos. Se han añadido al [manuscrito](paper/README.md) las secciones 10 a 13 y un ejemplo con efecto en el redondeo en infinitos tamaños. En $2^{30}$ la cota de tamaño baja de 32939 a 32938 frente a Umaru. Falta la revisión humana. Para el objetivo original, retomar el caso de un solo fallo y los límites de los argumentos por traslado.

## 22 de diciembre de 2026 · Residuos tras una baja

En 585 probamos en local una relajación con capacidad para cada distancia y posiciones fraccionarias para las marcas sin fijar. Admitía incluso el diámetro 585 de 29 marcas en el perfil de margen máximo y se abandonó como método de exclusión. Al separar las dos sumas por lado de forma independiente, los topes numéricos de los órdenes 9 y 10 tampoco bastaban. Se interrumpió ese tanteo al completar los órdenes de 1 a 13. Ninguna de las dos exploraciones interviene en la prueba.

[H10](hypotheses.md#h10--huecos-obligatorios-al-reducir-módulo-un-periodo) conduce a una [cuenta de residuos ausentes](proofs/residuos.md) al eliminar $t=o(m)$ puntos cualesquiera de una regla de $m$ marcas y diámetro asintótico $m^2$. La pérdida es al menos $(2/5-o(1))mt$ residuos, simultáneamente para todo periodo mayor que el diámetro. En un fallo de paso tres se aplica al óptimo del tamaño anterior obtenido por recorte.

Para [29 marcas de diámetro a lo sumo 587](proofs/periodos.md), proponemos que al borrar cualquiera de ellas la regla resultante no puede ser circular con periodo menor que 777. Los 19 certificados por suma conjunta de las dos listas se han regenerado en un directorio de prueba. Se han contrastado los emparejamientos en 44360 casos y el verificador ha rechazado una copia con el primer peso anulado. Pendientes revisión independiente y contraste de antecedentes. Esto no descarta un óptimo no circular en 585.

**Nivel 1 · [Residuos](proofs/residuos.md) y [periodos](proofs/periodos.md).** La [revisión independiente](review/2026-12-22-residuos.md) confirmó los certificados y mejoró el error finito en las intersecciones. Queda excluido como recorte de un fallo en 585 todo óptimo circular de periodo menor que 777. El ejemplo conocido es circular de periodo 757. Si hubiese fallo habría al menos dos óptimos inequivalentes de 28 marcas. Esta última deducción también se obtiene simplemente de la ausencia de la distancia 2 tras cortar. Queda abierta la existencia de un segundo óptimo que admita la extensión.

## 22 de diciembre de 2026 · Colisiones encadenadas

Al estudiar el último corte de [H6](proofs/ventana.md), la duplicación de Singer sigue enviando cada nueva marca a izquierda a una marca a distancia par por la derecha. Si la primera distancia interior después de 2 es par, permite un corte. No se ha conseguido imponer una distancia impar suficientemente próxima en una familia infinita. En cambio, al revisar los desplazamientos que obligan a abandonar la extensión periódica apareció [H11](hypotheses.md#h11--cadenas-de-colisiones-para-una-marca-ajena). Comprobar la selección de colisiones en reglas pequeñas por búsqueda directa, probar la distribución de las cadenas y optimizar el coste según la posición exterior. Esto reforzaría H3 para marcas no periódicas. No descartaría un desplazamiento enteramente periódico.

**Corrección bibliográfica.** La [relectura de las pp. 17–19 del preprint de Hexagon](literature.md#cadenas-de-colisiones) identifica la cuenta de $1/20$ de los conjuntos perfectos y el $2/5$ del caso modular como ya conocidos. Se actualizan las atribuciones. Quedan como diferencias respecto a ese antecedente la pérdida para recortes que aún tienen colisiones, el control explícito en periodo y el criterio de 777.

[Selección por longitudes impares](proofs/cadenas.md) y [distribución de las cadenas](proofs/cadenas-campos.md). La prueba candidata da $1/(2e)$ en las tres familias para un punto ajeno del intervalo y el factor $(1-\theta)_+^2$ para desplazamientos exteriores. En 19068 casos pequeños se ha contrastado la cota combinatoria con la búsqueda por subconjuntos, incluidas 852 instancias con ciclos. La distribución y la constante requieren la prueba analítica. Pendiente de revisión independiente.

**Nivel 1 · [Cadenas](proofs/cadenas.md).** La [revisión independiente](review/2026-12-22-cadenas.md) confirmó el coeficiente $1/(2e)$ para las tres familias. Se ha completado el argumento de Singer en característica tres y añadido la fórmula de Bose. La prueba mejora la pérdida al introducir un residuo ajeno en H3 y H6. El control de ciclos no da en general una selección máxima. La siguiente pregunta es cuánto mejora el límite si la regla nueva también tiene tamaño asintótico $\sqrt v$.

## 22 de diciembre de 2026 · Cuántas marcas tendría que cambiar un óptimo

[H12](hypotheses.md#h12--separación-respecto-de-las-construcciones-clásicas). Si una segunda regla casi tan grande contiene alguna alta, la igualdad de las distribuciones límite de altas y bajas obliga a que ambas tengan soporte pleno. Para las colisiones con suma cerca del periodo podemos reunir altas en cada parte del intervalo y contar las bajas de dos maneras. La [prueba de intersección](proofs/interseccion.md) propone un solapamiento máximo de $2/3+o(1)$ con cada modelo clásico del tamaño del recorte de un fallo. La hipótesis de densidad de ambas reglas permite mejorar la pérdida de una sola alta. Las [correlaciones](proofs/interseccion-campos.md) se han contrastado para los signos en característica dos en 2648 elecciones no diagonales de los parámetros. Pendiente de revisión independiente. No da una cota numérica para 28.

**Nivel 1 · [Intersección](proofs/interseccion.md).** La [revisión independiente](review/2026-12-22-interseccion.md) comprobó los promedios, los dos órdenes de límite y los casos de característica dos e impar. Se explicita la cercanía de tamaños requerida y se da un ejemplo de que no se puede suprimir. En [H6](proofs/ventana.md) el mínimo de bajas dentro de la ventana sube a una fracción $1/3-o(1)$ y se obtiene una alternativa para los desplazamientos libres. Para un fallo de paso tres el óptimo obtenido por recorte difiere al menos en esa fracción de cada modelo clásico del mismo tamaño. Estudiar por separado qué cota efectiva se puede dar para 28.

## 22 de diciembre de 2026 · La mitad en 585

[H13](hypotheses.md#h13--intersecciones-efectivas-para-585). La compatibilidad con seis marcas de los extremos dejó ocho combinaciones de copia y pareja de extremos para las que se llegaba a 19 coincidencias. Al probar umbrales menores por esta vía aumentó demasiado el coste. Se detuvieron los tanteos acotados, incluido un recorrido lento que probaba todas las posiciones de nuevo en cada extensión. No se usaron esos recuentos en la prueba.

Al separar las colisiones por parejas y ternas y conservar los candidatos admisibles de cada extensión, el [recorrido completo](proofs/mitad.md) para 15 coincidencias se ejecutó en unos 14 segundos en un proceso local. De 10435201 selecciones pasaron 1349752 al intento de extensión y ninguna alcanzó las 29 marcas. Una [clasificación independiente](experiments/orden27.py) por órbitas confirma que las 63588 copias del ejemplo publicado son todos los modelos perfectos de periodo 757. Queda una cota candidata de 14 para la intersección del recorte de un hipotético fallo en 585 con cada uno de esos modelos. Pendiente de revisión independiente. No se ha recorrido el caso de 14 o menos.

**Nivel 1 · [Catorce coincidencias](proofs/mitad.md).** La [revisión independiente](review/2026-12-22-mitad.md) corrigió una deducción del texto sobre la suma de las posiciones cuartas. El programa conservaba un filtro válido. Un segundo recorrido por diferencias positivas sin truncar los mínimos ahorra 1665 selecciones y confirma la cota de 14 para todos los modelos perfectos de periodo 757. El caso 585 sigue abierto para reglas alejadas de todos esos modelos. Antes de ampliar el cálculo interesa extraer más información de los pares con las dos posiciones ya fijadas.

## 22 de diciembre de 2026 · La condición de 115 distancias

[H14](hypotheses.md#h14--el-orden-de-las-parejas-de-posiciones-en-la-frontera). En el perfil con mayor margen, la relajación de sumas permite aún posiciones de la octava marca entre 108 y 147 para diámetro 586. El intento por programación lineal para cada posición no escala. En una prueba temporal de ocupación por bits se detectó una poda incorrecta al sumar huecos no usados hasta una marca que no era la vecina más próxima de las fijadas. Al corregirlo se recuperaron los dos controles. El [programa que se conserva](experiments/proyeccion.cpp) utiliza solo diferencias y límites por proyección.

Al cambiar el orden de las parejas a $7,9,8,4,5,6$, la cuenta preliminar hasta 111 dejó 6423 configuraciones de veinte marcas. El control por bits dio una menos. El motivo se reproduce quitando las posiciones 99 y 478 a la lista ordenada $(0,1,4,10,21,68,99,133,149,172,407,426,450,478,510,532,572,580,585,587)$. Las diez diferencias positivas más pequeñas no usadas por las 18 marcas suman 240 y las diez separaciones del centro tendrían que sumar $407-172=235$. El control por bits aplicaba esta poda opcional. En ambos casos se descartan todas las extensiones.

La [ampliación hasta 115](proofs/sumas.md#ampliación-hasta-115) abarca también los perfiles que no exigen 1 y 2 en los extremos. Pasan 106 iniciales y 65745 configuraciones con veinte marcas. El intento de añadir las nueve del centro no llega a 29 en ningún caso. Son unos 25 segundos de CPU en el equipo local. Pendiente de revisión independiente. El recorrido general de 586 sin ausencias sigue excediendo el tamaño de los ensayos pequeños.

**Nivel 1 · [Distancias de 1 a 115](proofs/sumas.md#ampliación-hasta-115).** La [revisión independiente](review/2026-12-22-distancias.md) reprodujo por completo el conjunto de 65745 configuraciones y dio un cierre adicional por sumas. Se ha vuelto a ejecutar la prueba y el verificador con la emisión de las veinte posiciones de cada configuración. El tamaño máximo de un grupo central compatible dos a dos es cuatro. Esto mejora la condición necesaria de 105, sin elevar la cota 99 de Lean ni excluir un fallo en 585. En la vía general se examinará la igualdad en la estimación de intersección.

## 22 de diciembre de 2026 · Dobles bajas

[Propuesta de H15](proofs/cinco-octavos.md). Al contar una terna con los dos sumandos borrados, queda una unidad que la cuenta de H12 desaprovecha. Una suposición de independencia sería injustificada, ya que muchos exteriores pueden dar involuciones de un mismo haz. El [lema de grupos](proofs/haces.md) reduce las correlaciones grandes a ese caso. La [cuenta de las dos raíces](proofs/haces-campos.md) permite obtener positividad contra los pesos de Fourier que producen esas involuciones. Al aplicarla dos veces, la cota de coincidencias pasa de dos tercios a cinco octavos. Pendientes revisión independiente y contraste de antecedentes, en particular para extensiones de cuerpos y en característica dos. La conclusión es asintótica y no cubre todos los óptimos posibles.

**Nivel 1 · [Cinco octavos](proofs/cinco-octavos.md).** Las [tres revisiones independientes](review/2026-12-22-cinco-octavos.md) confirmaron la cota. Se precisaron la orientación del recorte, la clasificación de subgrupos y el descarte de fases constantes. Ningún argumento obliga a que los óptimos enteros de un tamaño sean próximos a los modelos conocidos. Para [H16](hypotheses.md#h16--volver-a-usar-la-coincidencia-doble) se intentará conservar la doble baja en una estimación con peso sobre el resultado. Una coincidencia de raíces entre pasos contiguos podría anular el carácter. Hay que separar el caso de la traslación de una subfamilia de marcas.

## 22 de diciembre de 2026 · Seis involuciones

Para [H16](hypotheses.md#h16--volver-a-usar-la-coincidencia-doble) se ha escrito una [estimación para las palabras](proofs/palabras.md) que admite dos pesos arbitrarios en los sumandos. Una raíz común a muchas fibras implica que las altas correspondientes son un traslado de marcas. Si la fase es aditiva, la derivada en esa raíz distingue las altas, así que se pueden excluir las cancelaciones en los pasos contiguos. El resto de los casos usa las dos raíces. La [iteración](proofs/iteracion.md) propone el límite $(\sqrt5-1)/2$ para las coincidencias. Pendientes revisión independiente y contraste de antecedentes.

**Nivel 1 · [Iteración](proofs/iteracion.md).** Las [dos revisiones independientes](review/2026-12-22-iteracion.md) confirmaron la cota $(\sqrt5-1)/2+o(1)$ de coincidencias, también al simplificar la prueba a rectángulos interiores y parejas de marcas conservadas. Al pasar al óptimo recortado no se presupone que todo tamaño tenga modelo. El obstáculo para bajar aún más la cota es la posible correlación entre la baja de un sumando y la baja del resultado. Para volver a la pregunta de acortamiento, revisar la construcción de H6 permitiendo que una de las marcas de base tenga orden pequeño.

## 22 de diciembre de 2026 · Alternativas para el último corte

En la notación de la [ventana](proofs/ventana.md), una marca impar $d$ unidades antes del extremo derecho tendría exponente $(2-d)T+d$ multiplicado por $y$. En el tanteo temporal de órbitas de potencias de dos hasta exponente de cuerpo 79, con $4q<s<0{,}15v$ y $T-1$ invertible, no apareció un caso en que las marcas de la propia órbita bloqueasen los dos cortes. Esto no controla las otras marcas. Al pasar a una clase de orden pequeño, la razón $y/(y'-y)$ de dos puntos del plano de traza queda en una malla más corta, pero faltaría imponer a la vez que $dy+(2-d)y'$ también tenga traza cero y que $y'-y$ sea unidad. Ninguna de estas consideraciones excluye el último corte para la familia infinita. Se probará [H17](hypotheses.md#h17--filtrar-asignaciones-parciales-en-diámetro-586) en una muestra local.

**Corrección sobre H17.** La [tabla de antecedentes](literature.md#longitudes-de-28-a-35-marcas) ya recoge $G(29)\ge587$ al aceptar $G(28)=585$, pues los dos huecos extremos de una regla son distintos y el mayor ahorra al menos dos unidades. El ensayo no resolvería la frontera en 585, solo podría dar otra prueba independiente del cálculo de 28. La relajación lineal dejaba pasar las asignaciones interiores de la muestra que acababan llegando a veinte marcas. Una versión temporal por máscaras y eliminación directa de las sumas $p_4,p_5,p_6$ reprodujo los tres controles de 2, 7 y 6423 configuraciones. Una muestra de una de cada 128 ramas tras la primera pareja nueva estimó unos cinco a seis minutos por recorrido completo en un núcleo local. Se retiró la petición de ampliar el cálculo y no se ejecutó el barrido. El foco vuelve a longitudes que sí pueden añadir valores al intervalo certificado sin usar OGR-28.

## 22 de diciembre de 2026 · Pasar al entero siguiente en 31 y 35 marcas

[H18](hypotheses.md#h18--el-siguiente-entero-tras-la-cota-dual). Para 35 marcas, repartir el margen 974 entre las diez filas restantes dio 21 381 647 repartos en un prototipo temporal. Al invertir las nueve últimas filas, 969 035 daban sumas enteras, 225 613 pasaban las condiciones sobre diferencias de sumas y ninguna rama llegaba a 22 marcas en el orden 4, 11, 7, 10, 8, 9, 6, 5, 12. Para 31 marcas, el ensayo inicial de disponibilidad entre los índices 3 y 7 seguía pidiendo tres huecos aun cuando ya se había fijado el índice 6. Se eliminó esa poda. Una muestra corregida de una de cada 64 ramas tras 10 y 7 estimó unos 40 segundos en un núcleo local. Límite fijado en un minuto por caso.

El [recorrido común](proofs/siguientes.md) reprodujo las dos hojas sin extensión de la prueba de 29 y agotó 31 y 35 sin alcanzar la última pareja. Dos ejecuciones de 31 dieron los mismos recuentos en 29 y 34 segundos. Ninguna usa el filtro erróneo de disponibilidad. Quedan pendientes la revisión adversarial y un segundo recorrido del caso de 31. Los incrementos de diámetro añaden 675 y 879. Sigue pendiente 585.

## 22 de diciembre de 2026 · Simetría al buscar pesos

**Nivel 1 · [H19](hypotheses.md#h19--otras-ventanas-sin-fallos).** La búsqueda anterior superaba 200 rondas en 37 marcas. Se ha reducido el número de huecos durante la búsqueda y se ha reflejado cada restricción que lo necesitaba. Los seis certificados previos se reproducen sin cambios y se añaden trece. El programa comprueba las sumas con repetición de las construcciones, la carga por marca, la disjunción de las 18 ventanas y la cuenta de 568 enteros. Lean prueba el resultado en esas ventanas sin imponer simetría. [Prueba y reproducción](proofs/intervalos.md). Los casos de 675 y 879 se cuentan aparte.

Los dos generadores reprodujeron los pesos y los términos de Lean byte a byte en un directorio temporal. Compilación limpia en 120 segundos con un núcleo y límite de 150 segundos. Los 23 trabajos terminaron y las dieciséis consultas de axiomas solo devolvieron los tres axiomas habituales o un subconjunto. No interviene el optimizador en la verificación. Pendiente comprobar si las filas pequeñas permiten añadir enteros sin recorrer todas las marcas.

**Nivel 1 · [H18](proofs/siguientes.md).** La [revisión independiente](review/2026-12-22-siguientes.md) confirmó 675 y 879 mediante reparto de excesos para 35 y otra generación de las restricciones por proyección para 31. Los contrastes de las máscaras y las cuentas de los controles coincidieron. Total en este punto, 570 enteros, 568 de ellos en Lean.

## 22 de diciembre de 2026 · Una fila de catorce pares

[H20](hypotheses.md#h20--las-primeras-catorce-distancias-de-los-extremos). En 56 marcas, la paridad de la fila de seis agota suficiente margen para exigir las distancias 1 a 14 en la fila de catorce. La suma de los dos primeros triángulos determina la posición de las terceras marcas y contradice la presencia de las dos cuartas. Se han escrito la [prueba a mano](proofs/intervalos.md#las-catorce-distancias-de-los-extremos), el contraste por sumas y la [formalización en Lean](lean/Erdos155/Catorce.lean). La compilación terminó con 25 trabajos y 18 consultas de axiomas. El intervalo llega ahora a 2418, con 569 enteros en las dieciocho ventanas.

Para 44 marcas con diámetro 1444, el [recorrido por proyecciones](proofs/siguientes.md) solo deja una elección de las cinco primeras marcas de cada lado y ninguna rama que alcance doce por lado. El ensayo independiente mediante la inversión de diez de las once filas que quedan tras fijar los cinco pares, excluyendo la de peso 16, dio 726 419 repartos y todos tenían sumas enteras. De ellos pasaron los mínimos por parejas 52 479. Se probaron solo diferencias en el mismo lado, en el orden 10, 8, 9, 7, 5, 11, 6, 12, 13, 14. Quedaron 29 estados tras el 11 y ninguno tras el 6. El incremento añade 1442 a los dos valores de H18. Se repitieron los controles 29 y 35 y los generadores de datos. Pendiente la revisión independiente de H19 y H20.

**Nivel 1 · [H19 y H20](review/2026-12-22-ventanas.md).** El segundo recorrido de 44 verificó los 726 419 repartos eliminando una fila distinta. Los diecinueve testigos y las dieciocho ventanas coincidieron. Se compiló la versión ampliada desde una copia limpia en 122 segundos, con tope de 150. Los generadores reprodujeron los archivos. Conclusión verificada, 569 en Lean y tres más por cálculo finito. No resuelve 585 ni decide la finitud. Volvemos al último corte en [H6](proofs/ventana.md).

## 22 de diciembre de 2026 · Crecimiento entre dos tamaños

En [H21](hypotheses.md#h21--cuántos-fallos-caben-en-un-tramo-intermedio), la varianza con ventana fija de orden $M^{3/4}$ pierde un factor $M^{1/160}$ con la cota inferior clásica. Al centrar el intervalo de búsqueda de primos y tomar una ventana de orden $\sqrt{hR}$ se obtiene una [cota candidata para los incrementos](proofs/tramos.md). A partir de $(1+\varepsilon)M^{1/4}/(2\sqrt2)$ fallos en un tramo que termina en $M-3$, el espaciado exigido es de orden al menos $M^{59/80}$. Se identifica por separado lo que implicaría el preprint de Li.

Con [pesos de coseno](proofs/suavizado.md) y $h\sim\sqrt M$, el segundo término pasa de orden $M^{1/8}$ en $h=\lfloor\sqrt M\rfloor$ a $M^{11/120}$. Se corrigió el factor dos dentro de las raíces cúbicas al evaluar $q/2$. El [control finito](experiments/tramos.py) comprobó 111986 cotas rectangulares y 296140 con pesos en todos los subconjuntos de Sidon no vacíos de cada intervalo de 1 a 14 posiciones, en menos de un segundo. Pendiente revisar la uniformidad, las constantes y la aplicación a los fallos.

**Nivel 1 · [H21](review/2026-12-22-tramos.md).** La revisión independiente comprobó la uniformidad en $h$ y los dos términos con pesos. Se debilitó la dependencia de la cuenta de fallos a la no consecutividad de los índices finales. El control por convolución directa incluyó tres grupos y el resto. El problema persiste para fallos aislados. Se estudiará cómo limita la energía los cortes en partes desiguales de la misma regla.

## 22 de diciembre de 2026 · Cortes de tamaños desiguales

Para [H22](hypotheses.md#h22--cortar-una-regla-en-partes-desiguales), una tabla lineal en cada tramo da $(\sqrt n-\sqrt p)^2$ tras reescalar. Sustituir solo una de las tablas por el perfil de Cintioli hace que $p$ pase a $p-1/9$. El error exponencial sin cuantificar era insuficiente para intervalos cortos. La [cota del resto](proofs/perfil.md) usa una contracción por dos de la primitiva centrada y polinomios de Bernstein. La diferencia entre la integral y la suma en las posiciones de rango $i$ deja margen para cubrir todos los tamaños mayores que el número de listas. [Teorema de los cortes](proofs/huecos.md).

Al invertir la desigualdad en dos listas con el mismo límite de diámetro, se debe dividir la holgura por dos. Reservar solo $1/2$ en (10) no bastaba para esta prueba. Al conservar $5/8$ y usar la comparación precisa en (11) quedan márgenes racionales de $119/16200$ y $19/2880$. [Cotas de cardinalidad y para fallos](proofs/puntas.md). Se verificaron los 19 coeficientes del certificado con [fracciones exactas](experiments/perfil.py), y [los 13527 cortes, 3780 con marca compartida y 55 controles de máximos e incrementos](experiments/puntas.py) en intervalos hasta 14, en menos de un segundo. Python 3.15.3. Pendiente de revisión independiente. El tamaño de un hueco interior no permite decidir si el salto entre dos óptimos puede seguir siendo 2.

**Nivel 1 · [H22](review/2026-12-22-huecos.md).** La revisión confirmó las dos cotas. Se obtuvo otra prueba de la cota de trapecios y se reprodujo el certificado por interpolación. Las 4840 familias de control incluyeron tamaños desiguales y empates. El resultado con sumando $4/9$ cubre ahora todos los $N$ y las dos puntas. Se estudiará lo que impone contar a la vez todos los tramos que terminan en el último fallo.

## 22 de diciembre de 2026 · Todos los tramos con el mismo final

[H23](hypotheses.md#h23--tramos-que-terminan-en-un-mismo-fallo). [La cota de energía](proofs/escalas.md) se aplica a una función escalonada de pesos decrecientes. Optimizar el ancho da una desigualdad cuadrática para cualquier lista de fallos. El precio del primer peso es $\sqrt{T/2}$ y solo hacen falta las dos puntas del último óptimo. Se deducen un factor logarítmico para algún tramo, una suma de recíprocos y una [alternativa de separación para dos tamaños](proofs/dos-escalas.md). Esta última usa H21 para permitir recortes grandes que se solapan. No se exige que los fallos elegidos sean consecutivos.

[Segunda prueba](proofs/rangos.md) por saltos de índice y suma triangular de distancias. El teorema entero para filas de saltos arbitrarios se formalizó en Lean, junto con la reducción desde los fallos y la posibilidad de usar la mitad redondeada hacia arriba en cualquier lista. Compilación limpia local de estos dos teoremas en 123 segundos con un núcleo y límite de 150, 27 trabajos y veinte consultas de axiomas. Se añadió después el ejemplo de 25 y 100 con trece filas. La compilación incremental comprobó también ese teorema. Para que la evaluación en el núcleo decidiera las condiciones de la lista se desplegó la definición de validez. Los corolarios sobre logaritmos y los pesos reales no están formalizados. Pendiente de revisión independiente.

**Nivel 1 · [H23 y H24](review/2026-12-22-escalas.md).** El revisor simplificó el paso de las filas a los pesos reales. Se rehízo el caso de solapamiento usando solo la equivalencia clásica y la varianza finita. La [media cuadrática de incrementos](proofs/momentos.md) se dedujo aplicando Hardy a recuentos de una ventana y tratando aparte los términos por encima de la mitad del intervalo. Es uniforme en la posición final. El revisor comprobó estos cambios y los tres enunciados de Lean. Para controlar la finitud sigue faltando un argumento que afecte a un solo fallo arbitrariamente alejado.

## 22 de diciembre de 2026 · Seis marcas

[H25](hypotheses.md#h25--las-tres-primeras-y-las-tres-últimas). Al intentar fijar una tercera distancia impar en la derecha y una tercera distancia corta en la izquierda aparecen [dos ecuaciones simultáneas](proofs/seis-marcas.md). La primera vía, prescribir las dos ternas dentro de una misma órbita de potencias de dos, fuerza también numerosas distancias pares. El argumento de los cocientes alcanza todas las copias afines invertibles en tres familias. En Singer y Bose–Chowla se acota el grado del cuerpo, en Ruzsa el propio primo.

Control con Python 3.15.3 sin optimización, un núcleo, 0,21 segundos locales. El [recorrido](experiments/seis_marcas.py) incluye característica dos y tres y comprueba la igualdad en Singer de orden 32. Se alcanzan allí las 30 primeras coordenadas forzadas por Frobenius. Queda por saber si en la ventana se puede hacer que la primera distancia impar posterior al 2 sea suficientemente temprana respecto de las pares. Pendiente de revisión independiente.

**Nivel 1 · [Revisión de H25](review/2026-12-22-seis-marcas.md).** El segundo cálculo reproduce la igualdad por el determinante de conjugados y los tres conteos por modelos alternativos. Añadidas dos mejoras por paridad y una prueba por norma para Ruzsa que permite dividir la cota por $\binom a2^2$. Se comprobaron los cambios. La siguiente vía es intentar prescribir una distancia impar usando el subcuerpo de una extensión de grado impar en Bose–Chowla.

## 22 de diciembre de 2026 · Cambios con desplazamiento libre

[H27](hypotheses.md#h27--saltos-de-2-en-una-familia-periódica-fija). Mientras se estudiaba la tercera distancia de [H26](hypotheses.md#h26--una-tercera-distancia-impar-en-bosechowla) se comprobó otra condición suficiente para impedir cualquier cambio de ventana dentro del modelo. Basta que haya un salto de 2 entre los mejores tramos consecutivos de $m-1$ y $m$ marcas en la extensión periódica. En [Ruzsa](proofs/periodica.md) el primer ejemplo aparece con $p=199$. La ampliación hasta $p<1420$ con al menos el 85,5 % del periodo de diámetro da seis ejemplos. Coste local 2,2 segundos en un núcleo. Se ha comprobado por diferencias que tres se acortan globalmente incluso sin perder ninguna marca en cardinalidad.

En las reglas de 185, 481 y 1127 marcas se exigen respectivamente 31, 87 y 201 bajas para ahorrar tres unidades y terminar con una marca menos, aun permitiendo traslados arbitrarios. Al considerar una sola posición de residuo ajeno salían 26, 77 y 180. La mejora usa las bajas que pueden compartir las posiciones, más las posibilidades de ganar marcas periódicas en los extremos. Compilado sin avisos, 11,1 segundos con límite de 45. Falta contraste independiente. Para toda esta cuenta es irrelevante que la selección de ternas sea la mejor posible.

**Nivel 1 · [Revisión independiente](review/2026-12-22-periodica.md).** El segundo cálculo de bajas usa diferencias en lugar de sumas y otras selecciones disjuntas. Confirma los tres umbrales. [Los cinco grupos](proofs/periodica.md#5-cinco-grupos-de-cortes) excluyen todos los cortes de los seis ejemplos de Ruzsa. El recorrido alternativo verificó individualmente todas las parejas de índice y desplazamiento.

## 22 de diciembre de 2026 · La extensión cúbica de Bose–Chowla

**Nivel 1 · [H26](proofs/cubica.md).** Con $q=Q^3$ se puede imponer la tercera distancia impar $Q+1$ en orden $Q=8$. La regla resultante bloquea los 506173 cortes que reducirían su diámetro en tres, aunque puede acortarse con tres bajas y dos altas. La norma del paso en el subcuerpo solo admite tres posiciones asintóticas para $L$. Se pierde al menos una fracción $1/15-o(1)$ del periodo. [Revisión por aritmética polinómica independiente](review/2026-12-22-periodica.md#extensión-cúbica). Intentar aumentar el grado tres sustituyendo el polinomio de la traza por otros polinomios primitivos binarios.

## 22 de diciembre de 2026 · Dos ternas de tamaño subpolinómico

[H28](hypotheses.md#h28--aumentar-el-grado-en-bosechowla). Al sustituir el polinomio de la traza cúbica por un polinomio primitivo binario aparece [la curva de Carlitz](proofs/carlitz.md). El primer intento solo controlaba la norma $N(\beta)$, lo que deja sin comprobar los divisores primos del periodo que no dividen a $Q^2-1$. Se usa en cambio una transformada de las valoraciones de todos los conjugados y una progresión de grados que evita los primos excepcionales. El [recuento de pasos primitivos](proofs/paso.md) emplea una cubierta de género lineal en su grado. Con ello se obtiene una [familia con las dos ternas a distancia casi igual al periodo](proofs/grado.md). Quedan dos grupos de desplazamientos, de tamaños acotados por $Q^2$ y por $Q$, que son subpolinómicos en el número de marcas.

Primer control de $b=3$ con $P=T^3+T^2+1$. En $k=4$ no se encontró un paso de la clase buscada. En $k=10$ se encontraron por eliminación lineal sobre el cuerpo primo $y^Q+y=1$ y $r$ que satisface la ecuación de H26 y $P(f)(r)=0$. Se fijó un testigo en [el comprobador](experiments/grado.py) para que no sea necesario repetir la búsqueda. Se verifican el orden completo y las marcas de las dos puntas por traza en 2,9 segundos locales. Falta trasladar las estimaciones asintóticas al tamaño del testigo. Pendiente de revisión independiente.

## 22 de diciembre de 2026 · Más de diez elevado a veintiuno

[H29](hypotheses.md#h29--todos-los-cortes-en-un-ejemplo-de-más-de-1021-marcas). El [testigo de orden $2^{70}$](proofs/grande.md) permite comprobar todos los cortes con aritmética exacta en dos ventanas y una estimación cuantitativa de las ternas en el resto. El primer control de generación usó inicialmente un cofactor aún compuesto. Se descompuso y se verificó de nuevo el orden con la lista de primos completa antes de fijar el comprobador. Este verifica cada primalidad por división y el producto total. Se reproducen las dos ventanas en 3 segundos locales. Se verificaron también por enteros el margen de la cota trigonométrica y la razón $L/v$. Cualquier regla con una marca de residuo exterior que ahorre tres unidades y pierda una marca en cardinalidad exige perder al menos $2^{56}$ posiciones del ejemplo. Se permiten traslaciones. El desplazamiento libre que solo usa posiciones periódicas sigue abierto fuera de las dos ventanas. Pendiente de revisión independiente.

**Nivel 1 · [H28 y H29](review/2026-12-22-grado.md).** Las dos revisiones confirmaron la construcción asintótica y las ventanas del testigo, estas últimas por recurrencias binarias independientes. Sumando por mil franjas en lugar de utilizar un cuadrado fijo se obtiene una pérdida superior a $3q/25$ cuando se introduce una marca de residuo exterior, aun con desplazamiento libre. Dentro de la ventana comprobada ese residuo es forzoso. Queda fuera el cambio de ventana usando exclusivamente puntos de la prolongación periódica. El [control con Ruzsa](proofs/grande.md#5-comparación-con-el-óptimo-global) demuestra que la regla explícita dista del óptimo global. No se conoce una sucesión infinita con las dos zonas extremas totalmente libres de cortes y $L\sim m^2$. Intentar excluir las marcas restantes por la acción de la potencia $Q^2$ en las raíces de $P(f)$.

## 22 de diciembre de 2026 · Arcos de orden variable

Las dos ventanas de [H28](proofs/grado.md) siguen abiertas. Al exigir traza uno en la posición $j$ se obtiene la misma condición con cada conjugado de $r$ bajo la potencia $Q^2$. Así la debe cumplir todo el núcleo no nulo de $P(f)$, pero para grado fijo la longitud del núcleo no crece con $Q$. La cota del número de ceros por grado pierde orden $H^2$ para $H$ posiciones y no basta al llegar a $Q$ o a $Q^2$.

**Nivel 1 · [H30](proofs/ordenes.md).** La prueba de dos huecos se amplía a todos los órdenes a la vez. Cuando el orden es grande, se comparan las desviaciones de dos bloques de treinta marcas respecto de una progresión. La media de las distancias entre bloques domina la media interna y esta se acota usando la dispersión de las diferencias. Para órdenes pequeños se usó una suma de fases. El primer intento de comparar los cuantiles posteriores omitía el desplazamiento del resto de la lista por las marcas que caen por debajo del umbral. La estimación (4) incluye ese término con su signo.

La cota de dos huecos pasa de $2{,}5001$ a $2{,}50025$ en el coeficiente lineal, con otra fracción explícita de índices en la recta. La misma corrección sobre la media más medio se logra para todos los órdenes a partir de dos. Para el primero queda pendiente elevar $0{,}00006$ a $0{,}00025$. [Revisión independiente](review/2026-12-22-ordenes.md), con 70440 arcos contrastados. Intentar eliminar la pérdida de comparar individualmente los cosenos con las leyes ideales mediante una combinación lineal que acote su suma directamente.

**Nivel 1 · [Pesos para H30](proofs/fases.md).** Con pesos cuadráticos centrados en nueve marcas y fase $11\pi/4$ se obtiene la corrección $0{,}00025$ en todos los órdenes y $0{,}001$ en el segundo. En vez de sumar errores absolutos, se integra el máximo de ocho funciones penalizando la masa de los arcos demasiado cortos. La programación lineal se usó para encontrar dos tablas. Las cotas se comprueban con enteros y fracciones en [el verificador](experiments/fases.py), unos 0,2 segundos. [Revisión independiente](review/2026-12-22-ordenes.md#pesos-en-las-fases), con otra integración y 31886 cortes. La obligación de producir colisiones no excluye aún los saltos de dos. Volver a la frontera de 585 con una muestra del árbol completo.

## 22 de diciembre de 2026 · Cuánto cuesta el caso 585

[H31](hypotheses.md#h31--diámetro-587-sin-suponer-distancias-ausentes). El prototipo temporal, con el orden 7, 9, 8, 6, 4, 5 y sin suponer ausencias en 587, reprodujo los controles de 2 y 7 configuraciones de los cálculos de [sumas](proofs/sumas.md). Desde 5271 perfiles hay 2455462 parejas del índice 7 que pasan los filtros. Tres muestras de 298, 598 y 1190 parejas de ese nivel tardaron unos 1,3, 3 y 11,7 segundos respectivamente en un núcleo, incluidos unos 0,23 segundos de preparación. El peso de las ramas de margen grande varía mucho. La extrapolación orientativa es de 3 a 7 horas de CPU con ese prototipo. Se pidió presupuesto antes de cualquier ampliación. No se ha hecho el recorrido completo ni se deduce una exclusión de los tanteos.

## 22 de diciembre de 2026 · Qué proporción de los tramos se dispersa

**Nivel 1 · [H32](proofs/frecuencia.md).** Las desigualdades por rangos y la cuenta de Hardy por ventanas dan cuatro proporciones. En la aplicación a una regla individual se eleva al cuadrado el término que se restaba de 1 en [el corolario 2 anterior](literature.md#frecuencia-y-modelos-de-las-dos-puntas). El [modelo en bandas](proofs/bandas.md) conserva todas las filas, los huecos 1 y 2 y los recortes mixtos. Muestra qué constantes son óptimas con el mero límite acumulado de diferencias. Al principio los incrementos de ejemplo no formaban parejas a distancia dos. Se corrigieron los umbrales pares y se comprobaron de nuevo los recortes. [Revisión independiente](review/2026-12-22-bandas.md). Para avanzar en la cota sin el logaritmo en el denominador se estudiará la distribución obligatoria de las marcas hasta cada umbral.

## 22 de diciembre de 2026 · La constante de la cota cuadrática

**Nivel 1 · [H33](proofs/raiz.md).** Para algún $j$ entre $\sqrt t$ y $t$ se tiene $h_j/j^2\ge 2\log t+2{,}262033\ldots-o(1)$. La estimación con pesos decrecientes tenía sumando $2-4\log2$. A partir de $j=\lceil\sqrt t\rceil$ se usa toda la cota inferior para la cuenta de marcas en cada extremo. Se interpola linealmente entre los cuadrados de los recuentos enteros de una ventana. Esa última corrección aporta aproximadamente $0{,}08145$. El [ejemplo cuadrático](proofs/cuadratica.md) deja una diferencia de menos de $0{,}82$ entre las constantes en el modelo con repeticiones. [Revisión independiente](review/2026-12-22-raiz.md). Intentar ahora una versión formalizada con bloques de rangos entre potencias de dos.

## 22 de diciembre de 2026 · La separación logarítmica en Lean

**Nivel 1 · [H34](proofs/bloques.md).** Para $2\cdot4^u\le t+1$ se verifica que algún tamaño $j$ entre $4^u,4^u/2,\ldots,2^{u+1}$ cumple $6u h_j>(4u-1)^2j^2$. Otra elección mediante cocientes enteros conserva incluso el coeficiente principal 2 tras una estimación a mano por la suma armónica. En 127 fallos se obtiene $h_j>9j^2$ para alguno de nueve tamaños. [Revisión independiente y compilación en limpio](review/2026-12-22-bloques.md). Preparar la versión para revisión humana con las pruebas, el alcance exacto de Lean y la enumeración corta.

## 22 de diciembre de 2026 · Manuscrito de separación

**Nivel 1.** El [borrador autónomo](paper/spacing.tex) trata en un solo argumento los tramos de los últimos fallos, el segundo momento, las densidades, los ejemplos del modelo acumulado y las separaciones 12, 35 y 71. La [revisión en contexto nuevo](review/2026-12-22-manuscrito.md) precisó dónde se exige disjunción y qué resultados se formalizaron. Se repitió la [extracción y ejecución del programa del artículo](paper/README.md#reproducción) y la compilación aislada de ambos manuscritos. Sin envíos. Volver a los dos posibles cortes de un extremo en la [familia de grado creciente](proofs/grado.md) y estudiar la condición de traza en toda la órbita.

## 22 de diciembre de 2026 · Cortes desplazados y potencias conjugadas

**Nivel 1 · [H35](proofs/rotaciones.md).** La condición de traza para una marca de exponente $j$ se puede comprobar en la curva con tres conjugadas si se elige un múltiplo de $j$ con cifras pequeñas en base $Q$. Las valoraciones en el infinito descartan todas las identidades ajenas a las marcas prescritas, incluso si el multiplicador es par. Esto permite ventanas de radio $\sqrt Q/k^4$ frente al anterior $Q^{1/3}$ y excluye muchos exponentes alejados del cero. [Revisión interna](review/2026-12-22-rotaciones.md) y 302 controles de sustitución. Siguen sin excluirse los exponentes arbitrarios. La próxima comprobación es cuantificar el crecimiento de $k$ que se necesita al aumentar $b$.

## 22 de diciembre de 2026 · Cuánto periodo se pierde al prescribir las dos ternas

**Nivel 1 · [H36](proofs/parametros.md).** La progresión anterior dependía de todos los primos de una identidad de Bézout. Se pueden elegir las congruencias por factores del orden de la transformada, usando que la suma de las probabilidades de los sucesos que tocan una misma variable es pequeña después de ponderar. Se obtuvo $\log k\asymp b^2/(\log b)^2$ y una pérdida relativa de orden $2^{-2b}$, incluida la criba para conservar las ventanas. [Revisión independiente y ejemplo de multiplicidad](review/2026-12-22-parametros.md). Quedan los desplazamientos no cubiertos y la optimalidad exacta. Pasar ahora a la posible rigidez en la igualdad de la cota de coincidencias de H16.

## 22 de diciembre de 2026 · Cuántas marcas pueden proceder de una segunda traslación

**Nivel 1 · [H37](proofs/dos-copias.md).** Con más de media regla clásica y un margen relativo $\epsilon>0$, cada otra traslación del mismo modelo aporta a lo sumo $O(\epsilon^{-3}\log^2(2/\epsilon)q^{2/3})$ marcas. Para una regla modular basta el factor $\epsilon^{-2}$. La [norma en una cónica](proofs/conica.md) se obtiene contando productos de tres matrices de traza cero. La primera prueba en los enteros perdía cinco potencias de $1/\epsilon$. Agrupar los índices por su primer bit distinto aprovecha la dependencia de la norma en el número de matrices. En Ruzsa hay ejemplos de dos mitades exactas. [Revisión independiente](review/2026-12-22-conica.md). Queda el caso de muchas altas repartidas. Estudiar primero la relación entre el resultado y un sumando cuando las altas se concentran en una copia reflejada.

## 22 de diciembre de 2026 · Altas en una copia reflejada y sobre curvas arbitrarias

**Nivel 1 · [H38](proofs/curvas.md).** El cambio de signo da una ecuación con tres sumandos. Se ha obtenido un resultado más general para las altas en cualquier curva de grado acotado del plano de los elementos del grupo. Cada curva aporta $O_{\epsilon,d}(q^{7/8})$ altas si se conserva más de media regla con margen fijo. Para las rectas se usa H37 y para las demás componentes se demuestra un [lema de mezcla](proofs/cajas.md). La idea es evaluar la media condicionada de los dos pesos de entrada en la cuenta con tres de cuatro resultados fijados. La separación de las ramificaciones permite cualquier característica. [Revisión independiente y corrección de los inversos auxiliares](review/2026-12-22-curvas.md). No se puede ampliar el último cuadrado a todo el plano sin perder dos potencias de $q$. Estudiar qué se puede deducir de la dispersión de las altas y de la unicidad de las diferencias en las dos reglas.

## 22 de diciembre de 2026 · Cinco fallos

[H39](proofs/cinco.md). El resultado de unicidad de Shearer lleva a una separación de 120. Los topes simultáneos de recorte permiten excluir la igualdad. Se ensayó la prolongación alterna de las dos listas, con poco beneficio al sumar más rangos. Fijar primero la lista que termina en 122 y prolongar la otra por máscaras permite terminar en 68 segundos tras reproducir las dos, siete y tres parejas de control. Hay 160267282 y 134314762 primeras listas admisibles según la orientación. Ninguna extensión. Pendiente el contraste independiente.

## 22 de diciembre de 2026 · Presupuesto de H31

Se autorizó el cálculo local de 585 con **30 minutos por ejecución**, sin límite agregado, permitiendo paralelismo y memoización. También se recibió autorización para el cálculo auxiliar de diámetro 586. El Mac informa de diez núcleos lógicos. Usar lotes reanudables, comprobar los casos más pequeños y el reparto de las ramas por congruencias e insistir en la reproducción independiente. La prioridad es la pareja de huecos 1 y 2 en diámetro 587. No se contratará cálculo.

## 22 de diciembre de 2026 · Reanudar desde el índice 7

La [versión por lotes](proofs/barrido.md) incorpora los límites de las tres últimas sumas y los controles de simetría, signo, eliminación y margen. El control de eliminación detectó que se habían intercambiado los vectores para 8 y 9 al extraer las tablas del prototipo. Se corrigió antes de las búsquedas. En diámetro 585 dan las mismas cuentas la ejecución única y el reparto en cuatro lotes. Se reprodujeron también las 7 y 65745 configuraciones en 587 para las ausencias 105 y 115. Tras el índice 7 se cuentan 115897 ramas para 586 sin fijar huecos y 2455462 para 587 con huecos 1 y 2. Continúan los recorridos. Las ramas parciales no deciden ninguna de las dos ausencias.

## 22 de diciembre de 2026 · La separación sin la unicidad de Shearer

**Nivel 1 · [H39](proofs/cinco.md#ambos-diámetros-libres).** El [recorrido de revisión](review/2026-12-22-cinco.md) cubre ambos diámetros hasta 122 y las 1368315723 primeras listas sin usar el resultado externo. Queda la separación 121 para cualquier selección de cinco fallos. El siguiente ensayo elige el tope 125 y calcula los menores topes que admitirían las parejas supervivientes, si las hay.

## 22 de diciembre de 2026 · Todos los huecos en diámetro 586

**Nivel 1 · [Cota de 587](proofs/barrido.md#hasta-el-diámetro-586).** Los dos árboles cubren los 709 perfiles y las 115897 parejas del índice 7 en 16 lotes. Coinciden en las 6668815 configuraciones de veinte marcas, las 740854 con nueve posiciones individuales, la suma de control y la ausencia de regla de 29. El comprobador rechazó la tabla del segundo recorrido cuando solo tenía 15 lotes y pasó con los 16. Las ejecuciones tardaron 316 y 364 segundos de reloj con un trabajador cada una, a la vez que otras pruebas. Esta cota se conocía por el óptimo de 28 marcas. Aquí se reproduce sin usar esa dependencia. El orden 7, 8, 9, 6, 5, 4 del contraste daba el mismo resultado en las muestras pero con muchas más elecciones antes del último par. Se conservó 7, 8, 9, 4, 6, 5. Falta el diámetro 587 para H31 y el contraste de todos sus huecos.

## 22 de diciembre de 2026 · Una sola pareja de diez marcas

**Nivel 1 · [H40](proofs/cinco.md#ampliación-y-clasificación-de-la-igualdad) y [H41](proofs/anteriores.md).** El recorrido hasta 125 terminó en 801 segundos. De las tres parejas halladas, una sola sirve con los topes de 124. La cuenta por diámetros exactos 122 a 124 encontró la misma y ninguna más. Los dos diámetros pueden alcanzar como máximo 124 con el primer y último fallo distantes 122. La igualdad admite 872 repartos en el modelo de recortes. Dos índices consecutivos más de cada punta obligan a una separación de al menos 134 con cualquier fallo anterior. [Revisión independiente](review/2026-12-22-cinco.md#ampliación-a-122-y-prolongación-de-la-pareja). Pendientes la reproducción de las secciones nuevas del manuscrito y el cálculo de las 29 marcas.

## 22 de diciembre de 2026 · Control positivo de H31

**Nivel 1 · [Revisión del cálculo de diámetro 586](review/2026-12-22-barrido.md).** En copias temporales que permiten el diámetro 623, los dos programas recuperan las nueve marcas centrales de la regla publicada. El control funciona también con una ausencia hasta 116. Se verificaron las 406 diferencias. La revisión reconstruyó por otra vía las 3384638 ramas del índice 7 en 587. Quedan por completar y comprobar los lotes de ese diámetro.

## 22 de diciembre de 2026 · Reproducción del artículo de separación

**Nivel 1 · [Versión de diecinueve páginas](review/2026-12-22-manuscrito.md#ampliación-a-cinco-fallos).** Se extrajeron los dos programas del manuscrito y se ejecutaron íntegros con el límite de tiempo por ejecución. Se reprodujeron las tres parejas de la sección 17 y los 872 repartos. La nueva sección 19 deduce la separación con un fallo anterior. Pendiente el control de diámetro 587 y la comparación de las sumas de distancias para seis fallos.

## 22 de diciembre de 2026 · Dos reglas con diferencias disjuntas

**Nivel 1 · [H42](proofs/triangulos.md).** La programación lineal reproduce la columna $I=2$ de Shearer para $10\le J\le20$. Al añadir solo los topes simultáneos para doce marcas, la relajación inicial seguía dando 161 al redondear. En las cuatro puntas se puede usar que las tres primeras marcas de cada una participan tanto en las distancias cortas como en las largas. En un prototipo se cortaba al encontrar la primera combinación cuyo total excedía el margen, pero el orden lexicográfico no ordena las sumas. Se eliminó ese corte. Los controles definitivos recorren todas las permutaciones de los cuatro huecos pequeños. La [revisión](review/2026-12-22-triangulos.md) por composiciones da las mismas tres filas extremales. Se obtienen ocho mejoras de una unidad respecto de esa tabla y separaciones para seis a diez fallos. La columna de once marcas está superada por el resultado recogido en OEIS. Pendientes las extensiones del diámetro 162, el caso de muchas reglas y el resto de los recorridos de 587.

## 22 de diciembre de 2026 · El límite de las sumas de diferencias

**Nivel 1 · [H44](proofs/shearer.md).** La igualdad de las sumas por rangos complementarios da la comparación con el argumento de distancias cortas de Ma y Yi. Al medir con longitudes continuas se perdía el redondeo de los recuentos. La cuadratura a media unidad lo recupera. Una primera versión recortaba demasiado poco del centro y se corrigió tras la [revisión independiente de ambas cotas](review/2026-12-22-programa.md). La prueba usa el perfil de Akwei y la correlación de Chen en la formulación de Cintioli. Se obtiene el término lineal $59/36$ uniformemente, frente a la cota inferior $16/9$ para reglas enteras. Así se cuantifica qué limitación tiene usar solo esas filas para muchos saltos. En paralelo siguen H31 y la extensión de las cuatro puntas de H43. Siguiente comprobación analítica, acotar el resto de forma cuantitativa y comparar con la otra cota de Ma y Yi, por Fourier.

## 22 de diciembre de 2026 · Qué distancias se pueden cubrir

**Nivel 1 · [H46](proofs/frecuencias.md) y [H47](proofs/limite.md).** Una sola frecuencia alcanza el límite de todas las restricciones de Fourier agregadas en seis y siete marcas. Un primer argumento de redondeo aleatorio se reemplazó por dos sumas geométricas que permiten incluso identificar la forma de un óptimo para todo diámetro suficientemente grande. La [revisión](review/2026-12-22-frecuencias.md) cubre también la comparación con el programa de Shearer.

El paso que faltaba para aproximar el óptimo de reglas completas era controlar el peso compartido por dos distancias después de redondear. Desplazar todas las marcas igual conserva las cotas superiores de carga pero no da independencia. Desplazamientos independientes en la vuelta y el teorema de Kahn dan [el límite preguntado por Kløve](proofs/limite.md) y una familia de mallas con error controlado. La [revisión](review/2026-12-22-limite.md) mejoró la fórmula del supremo añadiendo una lista con solo dos valores. La [malla de 71 puntos](proofs/malla.md) supera las dos cotas de Fourier para las familias enteras, con dos recorridos exactos. El parámetro fijo aquí es el número de marcas por regla. En Erdős 155 cambia ese parámetro y hay que aprovechar la optimalidad al recortar una única regla. Pendientes los recorridos de H31, las extensiones H43 y el resto de H45.

## 22 de diciembre de 2026 · Error uniforme en la aproximación fraccionaria

**Nivel 1 · [H45](proofs/resto.md).** La prueba cualitativa de H44 pasaba a un límite en los extremos y luego fijaba dos parámetros en la construcción. Un ensayo con la exponencial de la igualdad y la cancelación de la energía de las correcciones dan $O(n^{3/4})$ en las dos direcciones. [Revisión independiente](review/2026-12-22-programa.md#resto-de-orden-tres-cuartos). El cotejo del artículo original de Akwei abre [H48](hypotheses.md#h48--una-ley-de-reglas-para-la-conjetura-de-akwei). H31 sigue en marcha. El primer tanteo de H43 sin recortes en 163 agotó el tope interno de 620 segundos. Se va a comprobar por partes, sin dar por terminada esa exclusión.

## 22 de diciembre de 2026 · De matrices a leyes de subconjuntos

**Nivel 1 · [H48](proofs/ley.md).** La primera consulta bibliográfica se quedó en el archivo de septiembre. La [revisión independiente](review/2026-12-22-ley.md) encontró la prueba posterior de Akwei para las matrices. El aporte que se estudia aquí es la realización de momentos admisibles mediante [conjuntos aleatorios](proofs/akwei.md) y el segundo término para familias de reglas en el límite de Kløve. Hay que promediar las colisiones. Una regla que sea de Sidon en todas las realizaciones necesitaría otra idea. Siguiente comprobación, fijar un intervalo para el término lineal y trasladar las cotas superiores de cardinalidad al programa de pares. En paralelo continúan H31 y H43.

## 22 de diciembre de 2026 · El término lineal del límite de Kløve

**Nivel 1 · [H49](proofs/nucleos.md).** La primera estratificación perdía una constante indeterminada en la cardinalidad. Al usar la densidad de una de las marcas como núcleo de la siguiente lista, el exceso de parejas a distancias cortas se cancela al promediar. El orden de los límites sigue siendo primero el número de reglas y luego el de marcas por regla. El coeficiente lineal queda entre $16/9$ y $17/9$ en el sentido de límites inferior y superior. [Revisión independiente](review/2026-12-22-nucleos.md). Queda saber si conviene deformar los núcleos o la distribución de las marcas en cada celda. La siguiente prueba es intentar preservar el término constante al discretizar y al exigir momentos de indicadores.

## 22 de diciembre de 2026 · Mezcla de diámetros en las celdas de borde

**Nivel 1 · [H52](proofs/ponderacion.md).** Conservar copias de las densidades de punta producía un coste en la suma de longitudes. Ponderando las generaciones como sugirió la revisión y dejando todos los átomos en la partición se podrían generar picos sin límite uniforme de altura. Al acortar aleatoriamente solo las listas que proceden de una celda de borde se controla el coste del último pico por la integral de la autocorrelación. La cota superior para $C_n$ llega a $n^2-2cn^{3/2}+(17/9)n-2c\sqrt n+O(1)$ con $c=2\sqrt2/3$. [Revisión independiente](review/2026-12-22-nucleos.md#mayor-precisión-en-la-dirección-superior). Sigue habiendo un margen de $1/9$ en el coeficiente lineal. La discretización de H51 se estudia con la versión de H49 de alturas controladas.

## 22 de diciembre de 2026 · Cuánto puede certificar un programa de pares

**Nivel 1 · [H50](proofs/matrices.md) y [H51](proofs/ocupacion.md).** La positividad de la matriz aumentada conserva el centrado y los términos diagonales. El sumando superior $1/5$ se transfiere desde $2^{22}$ y el resto asintótico es $O(N^{-1/12})$. En la otra dirección, retirar copias al discretizar costaba hasta media marca. Reponer masa por separado, rebajar el peso de los átomos y mezclar diámetros próximos permite acotar por abajo el resto con $-1/18-O(N^{-1/4})$, incluso para una distribución de subconjuntos y con sumas. [Revisión independiente](review/2026-12-22-ley.md#restos-para-los-dos-programas-y-la-ley). Es una barrera para este tipo de certificado superior. No proporciona una construcción de Sidon. Sigue abierta la posibilidad de explotar restricciones de tres o más marcas para el 155.

## Pausa de la partida 005

22 de diciembre de 2026 · Pausa solicitada. No quedan procesos de la partida en ejecución. No se envió ningún resultado a terceros.

**Pregunta abierta.** Para $k=3$ falta decidir si hay infinitos saltos de 2 entre diámetros óptimos. Los resultados para varios fallos dejan en pie la posibilidad de saltos aislados cada vez más separados. El objetivo conceptual es aprovechar a la vez la optimalidad de la regla y la de su recorte. La [rigidez](proofs/rigidez.md) y el [ejemplo de todos los cortes bloqueados](proofs/grande.md) explican por qué densidad y huecos exteriores por sí solos no bastan para esos métodos. Se conserva la valoración inicial de dificultad, 76/100.

**Nivel 1.** Separaciones acreditadas de [12 y 35](proofs/separacion.md), [71](proofs/cuatro.md), [122](proofs/cinco.md#ampliación-y-clasificación-de-la-igualdad) y [160](proofs/triangulos.md#de-seis-a-diez-fallos) para dos a seis fallos. Se volvió a comprobar el acuerdo de los dos registros de diámetros 585 y 586, que dan $G(29)\ge587$. Los [manuscritos locales](paper/README.md) quedan para revisión humana. La formalización y la revisión interna tienen el alcance indicado en cada resultado. No hay publicación ni aceptación acreditadas.

**Cómputo interrumpido.** En H31 el [registro de cobertura](proofs/barrido.md#pausa-en-diámetro-587) y los lotes completos quedan en da7853a. Los trabajadores interrumpidos no aportan filas. La búsqueda principal de 587 tiene pendientes 110 de 512 lotes de huecos 1 y 2 y el contraste general 304 de 512. En [H43](review/2026-12-22-extensiones.md), d2e4c3a conserva los dos recorridos completados de diámetro exacto 163 y el segundo de 164 con topes. Se detuvo el primero de 164 sin acreditar cobertura. Quedan los controles inferiores y la revisión de las extensiones. No se eleva ninguna cota con estas salidas parciales.

**Siguiente jugada al retomar.** Ejecutar los [dos comandos de H31](proofs/barrido.md#pausa-en-diámetro-587) y cotejar los archivos completos antes de concluir sobre $N=585$. Se mantiene el límite acordado de 30 minutos por ejecución local, con paralelización y reanudación. Esperar indicación para retomar la partida.

## 22 de diciembre de 2026 · Auditoría completa

**Pregunta.** ¿Es verdad, reproducible y está bien atribuido todo lo acumulado hasta `de30c06`? Nada tenía revisión humana. Las revisiones que se llamaban «independientes» eran de subagentes. La partida sigue en pausa y no se relanzó ningún barrido de 587.

**Evidencia.** El [índice de la auditoría](review/2026-12-22-auditoria.md) recoge los doce informes y los comandos reproducibles de `experiments/auditoria/`.
- **Lean.** Se recompiló en limpio. Los teoremas finales coinciden con la prosa.
- **Programas.** Se volvieron a ejecutar todos los citados salvo 587 y H43, y sus cifras coinciden con las publicadas. Cada bloque añadió contrastes independientes. El más pesado es el buscador conjunto que confirma 122 y la pareja única de cinco fallos, en cuatro tramos de unos diez minutos.

**Qué queda probado.** No se encontró ningún paso falso. Los niveles 1 registrados se mantienen con estas salvedades:
- El resto $O(n^{3/4})$ y el $59/36$ del programa de Shearer pasan a no verificados. Solo hay numérica compatible hasta $n=80$.
- La cota con $4/9$ para todo $N$ ya la tenía Voskresenskii en Lean (20-21 de diciembre). Lo propio es el argumento $N-1$ y la versión para incrementos.
- La mitad superior de [akwei.md](proofs/akwei.md) es un corolario del teorema 7.7 de Akwei.

**Correcciones.**
- El corolario de [arcos](proofs/arcos.md) es vacío para $m\le29$, y las fracciones de arcos lo son por debajo de $10^{12}$ a $10^{14}$ marcas. Se dice en el README.
- Se corrigieron [cinco](proofs/cinco.md), [barrido](proofs/barrido.md), [dos-copias](proofs/dos-copias.md), [incrementos](proofs/incrementos.md), [puntas](proofs/puntas.md), [cadenas](proofs/cadenas.md), [ordenes](proofs/ordenes.md) y [rangos](proofs/rangos.md).
- Se corrigieron también [literature.md](literature.md), el README, `research/active.md` y la hoja de ruta.

**Dudas abiertas.**
- La pregunta original de Kløve, que no se pudo leer en la fuente.
- La novedad frente a las tablas de Shearer posteriores a 1999.
- Las atribuciones y la declaración de uso de IA de `paper/sidon.tex`, que quedan para decisión humana.

**Siguiente comprobación.** Sigue siendo [reanudar H31](proofs/barrido.md#pausa-en-diámetro-587) cuando se pida retomar.
