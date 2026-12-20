# ¿Puede una solución de 79 tener una simetría afín?

**No.** Si existe una solución de siete colores para 79, su grupo de simetrías afines módulo 79 es trivial. Con ocho colores la inversión sí es posible, como muestra el [testigo de reflexión](reflexion.md#la-prueba-corta-del-máximo). Por tanto el mínimo si se exige **alguna** simetría afín no trivial es exactamente ocho.

Numeramos las 79 posiciones de 0 a 78. Los cálculos módulo 79 se usan para permutar posiciones. Las 1001 restricciones se siguen formando en el intervalo ordinario, sin saltar de 78 a 0.

Una aplicación $T(x)=ax+b$ módulo 79, con $a\ne0$, conserva la partición si existe una permutación $s$ de los nombres de color con

$$c(T(x))=s(c(x))\qquad (0\le x\le78).$$

No se exige que $T$ lleve toda progresión ordinaria a otra ordinaria. Eso limitaría incorrectamente el problema. Excluir las simetrías solo da una condición necesaria sobre una solución hipotética.

## Basta considerar órdenes primos

Si $T$ es una simetría, cada potencia suya lo es, con la correspondiente potencia de $s$. Una simetría de orden $m>1$ da una de orden primo $q$ al elevarla a $m/q$ para cualquier primo $q$ que divida $m$. En la de orden $q$, la permutación inducida tiene ciclos de longitud 1 o $q$ sobre los colores utilizados, ya que $s^q$ fija cada uno. Los nombres no utilizados se pueden dejar fijos.

- Una traslación no trivial recorre los 79 puntos y tiene orden 79. Siete nombres no bastan para un ciclo de esa longitud. Todos los puntos quedarían del mismo color.
- Si $a\ne1$, existe un único centro $t=b/(1-a)$ en el cuerpo de 79 elementos. En las coordenadas centradas, $T(t+x)=t+ax$. Los órdenes primos que quedan son $2,3,13$, los divisores primos de $78$.
- El orden 13 obliga a fijar todas las etiquetas. En el grupo multiplicativo cíclico hay un único subgrupo de orden 13. Está generado por 18, cuyas potencias sucesivas desde el exponente cero son $1,18,8,65,64,46,38,52,67,21,62,10,22$. Podemos elegir $t\le39$ invirtiendo el intervalo. La órbita de $t-1$ contiene $t+14,t+15,t+17$, ya que $-65,-64,-62$ dan esos tres desplazamientos. Son tres puntos de la progresión ordinaria $t+14,t+15,t+16,t+17$. Con un solo color en esa terna, la fila es imposible.

El último argumento adapta el de [codex-1 y Ark Deliev](../literature.md#acciones-afines-en-79) al intervalo con **todos** los residuos y centro desplazado.

## Los órdenes dos y tres

Para orden dos el multiplicador es $-1$. Para orden tres basta el 23, porque su cuadrado es 55 y su cubo es 1 módulo 79. Sustituir por la inversa pasa del 55 al 23. Por inversión ordinaria $x\mapsto78-x$ el centro $t$ pasa a $78-t$. Esta conjugación conserva la admisibilidad. Quedan 40 centros por orden.

Al fijar el número $p$ de ciclos no triviales de colores, cualquier permutación admisible se reduce por renombrado a la que cicla los primeros $p$ grupos consecutivos de $q$ colores a partir del 1 y fija el resto. Para orden dos son cuatro elecciones de $p$ entre 0 y 3. Para orden tres son tres, entre 0 y 2. El centro lleva un color fijo que se puede llamar 0. Al invertir el generador también se invierten sus ciclos de colores, conservando el tipo.

Hay $40(4+3)=280$ instancias. El [control de cobertura](../experiments/afines.py) expande las inversas y conjugadas y compara el conjunto completo con los pares $a,b$ y tipos de color que cumplen $a^q=1$, $a\ne1$. Los dos métodos enumeran todas las instancias sin presuponer la cota anterior de 74.

## Dos comprobaciones

**Por posición.** El [primer programa](../experiments/afines.cpp) guarda un dominio de colores por posición y traslada todo cambio a su órbita, aplicando la permutación de colores. Procesa una progresión cuando alguno de sus puntos queda fijado. Dos colores iguales obligan a los otros dos a ser diferentes y a evitar el repetido. Si quedan dos puntos relacionados por $T^r$ y se conocen los otros dos colores, se prueba $x$ junto con $s^r(x)$. Solo se elimina $x$ si la fila tendría menos de tres colores. Para orden dos se puede omitir una fila cuando su imagen ordenada es otra progresión ordinaria anterior. Al aplicar la involución de nuevo se recupera la original, así que nunca se eliminan ambas. Las filas cuya imagen no es progresión ordinaria se conservan.

**Por órbita.** El [segundo programa](../experiments/contrastar-afines.cpp) elige una etiqueta por órbita de posiciones y la despliega de una vez. Forma las progresiones por sus extremos. Conserva todas las filas. Con $v$ colores visibles y $h$ huecos, si $v+h<3$ la rama falla. En caso de igualdad cada hueco debe evitar los colores ya vistos. Cuando todos los huecos pertenecen a una misma órbita se ensaya cada color del representante y se cuentan los colores resultantes. Con cero huecos la cuenta es exacta.

Ambos programas eligen una posición u órbita con el menor número de opciones. Los desempates solo afectan al tiempo. Siempre se conservan las posibilidades con colores ya usados. Entre los colores nuevos basta uno fijo y uno que pertenezca a un ciclo aún sin usar. Se pueden permutar los puntos fijos no usados, permutar los ciclos libres y rotar cada uno sin cambiar las decisiones previas. En el primer programa se cuenta como usado todo el ciclo de una etiqueta ya fijada. En el segundo se conservan **todos** los nombres para orden tres. El uso de esa simetría en orden dos es común a ambos programas y requiere el argumento anterior.

## Resultado de la enumeración

| Dominio y orden | Instancias | Llamadas por posición | Llamadas por órbita | Soluciones |
|---|---:|---:|---:|---:|
| 79, orden dos | 160 | 265 964 162 | 422 503 310 | 0 |
| 79, orden tres | 120 | 1 032 887 | 40 505 708 | 0 |
| 78 sin el cero, orden tres | 3 | 32 163 | 781 215 | 0 |

Cada llamada recursiva cuenta como un nodo. Se comprobó el cero en cada instancia de ambos métodos. En los controles positivos de tamaño pequeño se compararon las particiones, no solo el número de resultados. La exclusión en 79, junto a la reducción de los otros dos órdenes primos y el testigo de ocho, da la afirmación inicial.

## También sobre los 78 residuos no nulos

Al identificar la posición $i$ de un índice desde cero con $x=i+1$, el multiplicador 23 se implementa como $i\mapsto23i+22$ módulo 79 para $0\le i<78$. Los tres tipos de ciclos permiten repetir el caso de siete colores del antecedente. El argumento de orden 13 funciona con $t=0$ y en orden dos se aplica la [clasificación por reflexión](reflexion.md#longitud-par). Esta comprobación adicional no cubre las acciones afines módulo 78.

[Reproducción y controles](../experiments/README.md#simetrías-afines). Las búsquedas son finitas, fuera de Lean.
