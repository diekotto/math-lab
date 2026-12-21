# 005 · Los saltos de las reglas de Golomb

21 de diciembre de 2026 · [Ficha de partida](ficha.md) · [Hoja de ruta](roadmap.md) · [Diario](journal.md) · [Fuentes](literature.md) · [Hipótesis](hypotheses.md)

Un conjunto de enteros es de Sidon si todas sus sumas de dos elementos, con repetición y sin importar el orden, son distintas. Equivale a que todas las diferencias positivas entre sus marcas sean distintas. Basta reordenar una igualdad no trivial para pasar de una colisión a la otra. Una regla de Golomb es un conjunto de este tipo trasladado para que empiece en cero.

Sea $F(N)$ el máximo tamaño de un conjunto de Sidon en $\{1,\ldots,N\}$. Para $m\ge1$, sea $J_m$ el menor $N$ con $F(N)\ge m$. La longitud óptima para $m$ marcas es $J_m-1$. Existen reglas de todo tamaño, por ejemplo las potencias de dos trasladadas, pues la potencia de dos que divide exactamente una diferencia determina el menor de sus sumandos originales.

**Victoria · Erdős 155 · 84/100.** ¿Para todo entero $k\ge1$ existe un entero $N_0(k)\ge1$ tal que $F(N+k)\le F(N)+1$ para todo entero $N\ge N_0(k)$? Hay que probarlo o dar un $k$ fijo con infinitos fallos. Equivale a decidir si $J_m-J_{m-1}\to\infty$. Una ventana de $k$ enteros consecutivos contiene dos umbrales si y solo si contiene dos consecutivos, en cuyo caso su diferencia es menor que $k$. A la inversa, cada salto menor que $k$ da esa ventana empezando en el umbral anterior. Una cota sobre varios saltos juntos permite saltos cortos aislados.

**Primera fase · $k=3$ · 76/100.** Probar que solo hay un número finito de saltos de 2 o que hay infinitos. Para $m\ge3$ los huecos de los extremos de cualquier óptimo son distintos y a lo sumo $J_m-J_{m-1}$, por lo que este es al menos 2. Así se resuelven $k=1,2$ y un fallo para 3 obliga a extremos de huecos 1 y 2. La dificultad es aprovechar que la regla y su recorte por el lado de 2 son ambos óptimos.

**Nivel 1.** Yu da separación al menos 12 entre dos fallos desde 64 y 29 entre el primero y el tercero. Obtenemos [12 y 35 desde 1](proofs/separacion.md) y una [obstrucción a mover una marca](proofs/cambio.md) en una regla sin optimalidad. [Lean comprueba ambas cotas](review/2026-12-21-lean.md). Para cuatro fallos [dos recorridos dan 71 en lugar de 59](proofs/cuatro.md), con una caracterización de los repartos permitidos por los recortes en la igualdad. Estos límites parciales no deciden la finitud.

👤 **Defensa humana** · [Erdős Problem a Day](https://erdosproblemaday.com/submit) admite parciales y publica el dictamen con consentimiento. La verificación local y la revisión interna se registran por separado.

**Reglas densas.** La [rigidez dentro del intervalo](proofs/rigidez.md) excluye una estrategia basada solo en la densidad asintótica y un número sublineal de cambios interiores. Los [cortes de bloques](proofs/cortes.md) pueden fallar simultáneamente en todos los índices que dejan al menos dos marcas por cada lado. Al [ampliar la ventana original por ambos lados](proofs/ventana.md) en unas $\sqrt m/\log_2 m$ unidades, se puede seguir exigiendo una fracción positiva de bajas. El [ejemplo de 121 marcas](proofs/rigidez.md#4-ejemplo-finito-con-desplazamiento-libre) distingue permitir y prohibir desplazar la ventana.

**Intervalos sin fallos.** [218 valores desde 586](proofs/intervalos.md) verificados en Lean. En 585 hay fallo si y solo si los diámetros óptimos de 28 y 29 son respectivamente 585 y 587. Toda posible regla de 29 en esa frontera [realiza las distancias 1 a 99](proofs/ausencia.md), verificado en Lean. [Dos comprobaciones por ordenador](proofs/sumas.md) llegan hasta 105 y reproducen la exclusión conocida del diámetro 585.

**Fallos aislados.** [Los cortes circulares](proofs/arcos.md) imponen un intervalo de sumas de dos diferencias y precisan la posición de las colisiones. Para reglas arbitrarias, se obtiene una fracción positiva explícita de marcas interiores cuyos dos huecos suman más de $2{,}5001m$. La cota es analítica. Los [residuos perdidos al borrar marcas](proofs/residuos.md) obligan al recorte de un fallo en 585 a [tener colisiones en todo periodo inferior a 777](proofs/periodos.md). El óptimo conocido de 28 es circular módulo 757. Habría que encontrar otro.

**Bloques de longitud variable.** La [cota del diámetro medio](proofs/energia.md) da una corrección lineal de $16/9$ para una sola regla tras la resta de $(4\sqrt2/3)n^{3/2}$. Cintioli da $8/9$ con control explícito del resto. Para $t$ fallos con $F(N_1)\ge2t-1$ la [segunda prueba](proofs/traslaciones.md) da $N_t-N_1\ge8t^2-(32/3)t^{3/2}+(64/9)t-O(t^{5/6})$. [Primera revisión](review/2026-12-21-energia.md) y [revisión de la segunda prueba](review/2026-12-21-traslaciones.md). Prioridad pendiente.

**Cardinalidad.** La [inversión](proofs/incrementos.md) da $F(N)\le\sqrt N+(2\sqrt2/3)N^{1/4}+O(N^{-1/12})$. Para $h\le N+1$ se aplica el mismo lado derecho con argumento $h/2$ al incremento $F(N+h)-F(N)$.

**Estimación efectiva.** El [manuscrito](paper/README.md) incluye la [cota con sumando $1/5$](proofs/efectiva.md) desde $N\ge2^{22}$ y la versión para incrementos desde $h\ge2^{23}$. En $N=2^{30}$ excluye una marca más que la fórmula de [Umaru](literature.md#cardinalidad-y-tercer-término). [Revisión interna](review/2026-12-21-efectiva.md), sin formalización de la parte analítica.
