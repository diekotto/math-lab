# 1532 aristas con 320 cuadrados de dos lados contiguos

**Construcción.** Existe un subgrafo de $Q_9$ con 1532 aristas, 624 cuadrados con un lado, 320 con dos lados contiguos y 3664 con tres lados. En cada una de las 18 caras de dimensión ocho hay cuadrados pares. La [lista completa](../experiments/testigo_320.txt) se reconstruye con el [generador](../experiments/testigo_320.py).

La construcción alcanza la cota inferior de [Bil812](../literature.md#pregunta-y-cotas) fuera de la familia de cuadrados impares. Queda por ganar una arista.

## Un cambio en seis capas

Escribimos los vértices como $x+16y$ con $0\le x<16$, $0\le y<32$. Cada valor de $y$ determina una capa de cuatro dimensiones. En un entero usado como máscara, el bit de índice cero es el menos significativo.

Partimos de un grafo $H$ de cuadrados impares. Sea $s_v$ el bit $v$ del entero hexadecimal siguiente, cuyas dos líneas se concatenan.

~~~text
bdcdd04226a87dcedd53348770c21d50190430978f3dd90770c222fc8f3d70c2
ccdb250f70c20cd88f3df7238f3d8f3d8f3dcc8b8f3d8f3d8f3d70c2195470c2
~~~

Para cada $i$ de cero a ocho y cada $v$ con el bit $i$ apagado, elegimos la arista de $v$ a $v+2^i$ si

$$s_v+s_{v+2^i}+\sum_{j<i} v_j=0\pmod2.$$

En cada cuadrado los términos $s$ aparecen dos veces. De las dos sumas por dirección solo cambia la de la dirección mayor. Luego hay uno o tres lados elegidos. El recuento por dirección, de menor a mayor, da $170,172,168,172,170,170,170,170,170$ y suma 1532.

Tomemos $U$ indicado por la máscara hexadecimal $\mathtt{5C3A}$ en $Q_4$ y $V=\{y:d(y,1)\le1\}$ en $Q_5$, con distancia de Hamming. En las seis capas de $V$ invertimos las aristas que cruzan el corte $\delta U$. Hay 16 por capa. Para cada una de las dos máscaras de signos de estas capas, $\mathtt{1954}$ en el centro y $\mathtt{70C2}$ o su complemento en los vecinos, la fórmula anterior elige ocho de las 16. Se intercambian 48 aristas por otras 48.

Dentro de cada capa se conserva la paridad de los cuadrados porque un corte los atraviesa un número par de veces. Las aristas de las cinco direcciones restantes se conservan. Por tanto solo cambian de paridad los cuadrados mixtos indexados por $\delta U\times\delta V$. Hay $16\cdot20=320$, pues de cada uno de los cinco vecinos del centro salen cuatro aristas de $\delta V$.

En los extremos de cada arista de $\delta V$ las máscaras de 16 bits en $H$ son $\mathtt{70C2}$ o su complemento, como se lee en las posiciones a distancia uno y dos del centro. Complementar todos los bits de una capa conserva sus aristas. Así los dos lados de la dirección de $Q_4$ empezaban iguales. Los otros dos diferían por paridad. Tras invertir exactamente uno de los primeros, queda un lado de cada dirección, necesariamente contiguos. Esto prueba que ningún cuadrado se completa.

## Cómo usarlo en la ruta A

El generador ensambla el mismo grafo a partir de la cara de bit 8 apagado. Coloca los puentes en sus 170 vértices de grado a lo sumo cinco. Copia las aristas en el corte de los puentes y las complementa en el resto. Invierte además las del corte $\delta U$ en las capas a distancia uno del centro de cuatro bits verticales. Esta corrección tiene 64 aristas y lleva el cambio de radio uno de la primera cara al de radio cero de la segunda.

En el **corte del bit 2** hay 682 aristas a cada lado, con 120 cuadrados pares en cada cara, y 168 puentes. El [emparejamiento](mitades.md#con-las-mitades-fijas) da 88 aristas comunes disjuntas. Para llegar a 169 puentes hay que modificar al menos una cara. En los otros ocho cortes también se alcanza el máximo para las caras fijadas.

Los 320 cuadrados pares se [compensan](compensacion.md) en todos los vértices. Para mejorar hay que permitir cambios que rompan esa compensación. La prueba de existencia del ejemplo y la verificación de la lista son independientes de ese criterio.

## Comprobaciones

Desde la carpeta del problema, con Python 3.15.3 y su biblioteca estándar,

~~~sh
python3 -B experiments/testigo_320.py | cmp - experiments/testigo_320.txt
~~~

El generador revisa las aristas, los 4608 cuadrados, los vecinos comunes y los nueve emparejamientos. La siguiente construcción independiente usa la máscara de nueve bits y comprueba el cambio de las seis capas.

~~~sh
python3 -B - <<'PY'
from pathlib import Path
from collections import Counter

s = int("bdcdd04226a87dcedd53348770c21d50190430978f3dd90770c222fc8f3d70c2"
        "ccdb250f70c20cd88f3df7238f3d8f3d8f3dcc8b8f3d8f3d8f3d70c2195470c2", 16)
h, f = set(), set()
for i in range(9):
    for v in range(512):
        if v >> i & 1:
            continue
        w = v + 2**i
        if ((s >> v) ^ (s >> w) ^ (v % 2**i).bit_count()) & 1 == 0:
            h.add((v, w))
        if (i < 4 and ((v >> 4) ^ 1).bit_count() <= 1
                and (0x5C3A >> (v % 16) ^ 0x5C3A >> (w % 16)) & 1):
            f.add((v, w))
assert (len(h), len(f), len(f & h)) == (1532, 96, 48)
assert [Counter(x ^ y for x, y in h)[2**i] for i in range(9)] == [170,172,168,172]+[170]*5
assert Path("experiments/testigo_320.txt").read_text() == "".join(
    f"{x} {y}\n" for x, y in sorted(h ^ f))
PY
~~~

Para repetir el control de Lean, en **una copia** del problema, ejecutar

~~~sh
python3 -B experiments/generar_lean.py experiments/testigo_320.txt 1532
cd lean
lake build
lake env lean Control1532.lean
~~~

El generador de Lean reemplaza la lista de esa copia. El núcleo comprueba la longitud, el orden, la validez, la coherencia de las máscaras y la ausencia de cuadrados completos. El recuento por tipo se comprueba en Python. La [prueba en Lean](../review/2026-12-19-solucion.md) deduce que el grafo tiene 1532 aristas distintas del cubo y carece de ciclos simples de longitud cuatro.
