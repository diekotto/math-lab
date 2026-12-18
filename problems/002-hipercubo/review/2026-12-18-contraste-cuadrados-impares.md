# Contraste de la revisión de cuadrados impares · 18 de diciembre de 2026

**Dictamen sobre [la revisión](2026-12-18-cuadrados-impares.md) en `1203340`.** La [prueba](../proofs/cuadrados-impares.md) es correcta para la familia de cuadrados impares y reproduce el teorema 1.4 de [Wang](https://arxiv.org/pdf/2611.14906#page=3). Nivel 1. La pregunta general de 1533 sigue abierta en esta partida. Hay una precisión importante sobre la unicidad de los puentes.

## Dos empates al mezclar colores

En las 62 filas, elegir el color mayor $L$ siempre da un máximo. **En 60 filas es el único óptimo y en las otras dos hay exactamente dos óptimos.** Las posiciones se numeran en $Q_8$ desde cero y las filas desde uno.

| Archivo | Fila | Quitar | Añadir | Puentes en ambas elecciones | Aristas de $Q_9$ |
|---|---:|---:|---:|---:|---:|
| [corte_catorce.txt](../experiments/corte_catorce.txt#L5) | 5 | 188 | 156 | 156 | 1520 |
| `resultados_ruta_a/19/certificados.txt` | 4 | 118 | 119 | 155 | 1519 |

En el grafo común $H$, el puente que entra tiene como único vecino el que sale. Cada intercambio conserva la cardinalidad y deja un cuadrado con cero lados y trece con dos, ninguno con cuatro. Es un contraejemplo a la **unicidad**, compatible con la afirmación de que mezclar colores nunca mejora el máximo en estas filas.

**Cómo se contó.** Sea $R$ el otro color. Para cada $x\in R$ se forzó su inclusión. Se pierden sus vecinos en $L$ y se puede elegir un conjunto independiente del resto. Por bipartición y König, el máximo condicionado es

$$256-|N_H(x)|-\nu\bigl(H-(\{x\}\cup N_H(x))\bigr).$$

En las 6175 pruebas solo los dos vértices de la tabla igualaron $|L|$. Un óptimo distinto de $L$ debe tomar algún vértice de $R$. En cada empate solo puede tomar el indicado, y queda obligado a elegir el resto de $L$ salvo su único vecino. Como contraste, desde los vértices de $L$ libres en un emparejamiento que satura $R$, se recorrieron caminos alternantes. Todo óptimo incluye los libres, excluye a sus vecinos y por tanto incluye las parejas de esos vecinos. Quedaron sin excluir exactamente los mismos dos vértices de $R$.

### Reproducir ambos empates sin archivos locales del barrido

Desde `problems/002-hipercubo/experiments` con Python 3.15.3. El emparejamiento da la cota superior y `comprobar` inspecciona los 4608 cuadrados de cada una de las cuatro construcciones.

```bash
python3 -B - <<'PY'
from mitades import comprobar, emparejar
from otras_mitades import cara
from verificar_desplazamientos import leer_original

if not __debug__:
    raise SystemExit("Ejecutar sin -O")
E = leer_original()
A, B = (cara(E, 0, v) for v in (0, 1))
P = {x//2 for x, y in E if x ^ y == 1}
for T, sale, entra in [
    ({68,72,74,76,133,149,156,157,193,195,196,197,202,203}, 188, 156),
    ({2,3,11,15,18,27,35,51,119,143,146,147,155,179,199,207,211,215,247}, 118, 119),
]:
    L = P ^ T
    nueva = B.copy()
    for x in T:
        nueva ^= {tuple(sorted((x, x ^ (1 << b)))) for b in range(8)}
    assert len(A) == len(nueva) == 682
    H = A & nueva
    pares = emparejar(H)
    assert pares <= H and len({x for p in pares for x in p}) == 2*len(pares)
    assert len(pares) + len(L) == 256 and sale in L and entra not in L
    assert {v for e in H if entra in e for v in e} == {sale, entra}
    caras = {(2*x, 2*y) for x, y in A} | {(2*x+1, 2*y+1) for x, y in nueva}
    for puentes in (L, L ^ {sale, entra}):
        lados = comprobar(caras | {(2*x, 2*x+1) for x in puentes}, 1364+len(L))
        assert (lados[0], lados[2]) == ((0, 0) if puentes == L else (1, 13))
    print(len(T), len(L), sale, entra)
PY
```

## Prueba y atribución

- La identidad $u^\mathsf{T}(3I+M)u=1536-m$ vale en toda cara de una configuración de cuadrados impares. Para $m\ge1533$, dos caras opuestas de 682 permiten descartar $\|u\|^2=1$ en el corte elegido. El argumento de los grados de $Q_8$ es interno. El teorema general de [Zhou y colaboradores](https://github.com/zhelizhou/hypercube-c4/blob/main/paper/hypercube-c4.pdf) solo interviene al extender el argumento de los déficits a grafos sin restricción de paridad. Su referencia [19] cita a Wang para la cota inferior en dimensión diez.
- Para $2\le a\le9$, la cota $3a-2W$ con máximos bipartitos exactos alcanza su mínimo de 4 solo con dos unos. En partes de tamaños $b\le c$, los grados $d_i$ de la segunda parte cumplen $\sum_i\binom{d_i}{2}\le\binom b2$. A suma fija, el mínimo del lado izquierdo se consigue con grados que difieren a lo sumo en uno. Para 7, 8 y 9 vértices, probando $b$ desde 1, se obtienen respectivamente los topes $(6,6,7)$, $(7,7,8,9)$ y $(8,8,9,10)$. Los máximos de cada lista se alcanzan con un ciclo de seis con una hoja, tres caminos de longitud tres internamente disjuntos con extremos comunes y este último grafo con una hoja.
- Con un peso 2 y $t\le5$ unos, un bosque tiene a lo sumo $t$ aristas de peso a lo sumo 2. Una estrella alcanza $W=2t$. El único caso con ciclo posible sería el ciclo de seis, con $W=8$ frente a 10 de la estrella. Con dos pesos 2, el máximo es 4 si están solos y 6 si hay además un peso 1. Un peso 3 queda aislado.
- En la [sección 5 de Wang](https://arxiv.org/pdf/2611.14906#page=11), si $\sigma$ da los signos de conmutación, $q_x=-\sigma_x y_x$. El lema 5.3 requiere $q\ne0$. Nuestra variante excluye $\delta=3$ con caras de 682 en lugar de la caracterización general de la igualdad. No se encontró una clasificación de los óptimos de $Q_9$ en ese argumento. El texto acredita un preprint. No consta aquí su estado de revisión editorial.
- En [Marinari, Parisi y Ritort, pp. 3–4](https://arxiv.org/pdf/cond-mat/9410089#page=3), para $D=9$ y $m$ aristas satisfechas, la energía por espín es $-(2m-2304)/1536$. El valor $-380$ en la escala multiplicada por 768 da exactamente $m=1532$. En la línea 46 de la revisión corresponde escribir $-760/1536=-95/192\approx-0{,}494792$. También $-361$ es un redondeo en la [comparación de dimensión ocho](https://github.com/minamominamoto/c4free-hypercube/blob/main/c4free_hypercube_v5.tex#L1571-L1598).

## Reproducción y límites de los scripts

Desde la carpeta del problema, con Python 3.15.3 sin optimización.

```bash
python3 -B experiments/contraste_cuadrados_impares.py
python3 -B experiments/recocido_cuadrados_impares.py 8 400000
```

Para identificar las 62 filas exactas, esta orden desde la misma carpeta debe dar SHA-256 `44f42f836f855c6217a0900696f1f540b9f3b7d2bdf16364689643315c1f135a`. El resumen del contraste por sí solo no identifica las entradas.

```bash
set -euo pipefail
cat experiments/corte_*.txt experiments/resultados_ruta_a/{17,18,19}/certificados.txt | LC_ALL=C sort | shasum -a 256
```

- **Testigos y certificados.** Coinciden los dos testigos, las 18 caras de cada uno, los máximos ponderados y los recuentos de las 62 filas locales. Se reconstruyeron las mitades invirtiendo las ocho aristas incidentes en cada posición de $T$, se recalculó el emparejamiento por paridad del vértice y se verificó la ausencia de dos vecinos comunes por pareja. Pasaron los tres controles negativos de la revisión.
- **Cobertura.** El [contraste](../experiments/contraste_cuadrados_impares.py#L125) recorre los archivos presentes. En una copia de Git devuelve éxito con 30 filas y en una copia local con una fila retirada devuelve éxito con 61. Para las 62 hacen falta los tres `certificados.txt` [ignorados por Git](../experiments/ruta_a.md#reanudación-y-errores). Comprobar 30, 5, 12 y 15 filas y máximos 168, 159, 158 y 157 identifica el recuento esperado. Sigue pendiente acreditar la exhaustividad de 17 a 19.
- **Entradas alteradas.** Una posición de $T$ repetida se pierde al formar el conjunto. Una máscara con el bit 256 añadido conserva la parte leída. Ambas mutaciones pasaron el contraste. Las filas originales sí tienen posiciones distintas, del tamaño correcto y máscaras de 256 bits como máximo. Con `python3 -O` también se aceptan una máscara cero y un testigo alterado porque se omiten los `assert`. Para validar archivos conviene exigir la forma de entrada que ya comprueba [verificar](../experiments/verificar_corte_ocho.py#L34) y abortar si las aserciones están desactivadas.
- **Recocido.** En 325,73 s los máximos de las semillas 0 a 7 fueron 1525, 1530, 1530, 1525, 1526, 1527, 1532 y 1526. En 32 pruebas cortas de 2, 7, 31 y 128 barridos con esas semillas, una implementación que recalcula el grado directamente y cuenta las aristas al terminar cada barrido dio los mismos máximos. La [comprobación final](../experiments/recocido_cuadrados_impares.py#L35) usa los campos incrementales y el programa solo devuelve el mejor valor. Si superase la cota, harían falta los espines del mejor paso para verificar la configuración. Un solo barrido causa división por cero y con cero o menos se puntúa solo el inicio. Estas entradas no intervienen en el ensayo reseñado.
