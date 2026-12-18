# Revisión de los 256 desplazamientos · 18 de diciembre de 2026

Revisión interna del [ensayo de la ruta A](../journal.md#18-de-diciembre-de-2026--los-256-desplazamientos) sobre el árbol de trabajo posterior a `dd73e79`. ¿Es cierto que, al desplazar por XOR la mitad alta del corte 0 de Bil812, solo la posición original admite 168 puentes y las demás admiten 138 como máximo?

## Qué se sostiene

Con Python 3.15.3, `python3 experiments/desplazamientos.py | cmp - experiments/desplazamientos.txt` no encontró diferencias y el [verificador](../experiments/verificar_desplazamientos.py) reprodujo la tabla del diario. Tardaron 0,13 s y 0,15 s.

El [contraste independiente](../experiments/contraste_desplazamientos.py) no importa nada del generador, del verificador ni de `mitades.py`. Recalcula el emparejamiento máximo de cada posición con flujo máximo (Dinic). Comprueba que cada par pertenece a la intersección, que sus extremos son disjuntos y que los puentes reconstruidos no forman cuadrados, usando el criterio de vecinos comunes. Coincide con los certificados en las 256 filas. Tarda unos 1,1 s.

```bash
python3 experiments/contraste_desplazamientos.py
python3 experiments/controles_desplazamientos.py
```

| Máximo de puentes | 128 | 130 | 132 | 134 | 136 | 138 | 168 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Máscaras | 123 | 66 | 42 | 12 | 10 | 2 | 1 |

**El verificador es correcto para lo que afirma.** Cada par se busca en las dos mitades de la lista original. La segunda búsqueda usa el vértice $2(x \oplus t)+1$, que es la definición del desplazamiento. Exige extremos disjuntos y que pares y puentes sumen 256. Reconstruye el grafo de nueve bits y revisa todos los cuadrados. Con $m$ pares caben como máximo $256-m$ puentes y la fila los exhibe. No depende de que el emparejamiento del generador sea máximo.

**Cobertura.** Desplazar la mitad baja equivale a desplazar la alta con la misma máscara. Las 256 máscaras cubren todas las traslaciones relativas, sin podas.

## Objeciones

1. **Los controles del diario no eran reproducibles.** [controles_desplazamientos.py](../experiments/controles_desplazamientos.py) conserva el contraste de los puentes en los 4096 subgrafos de $Q_3$ y once alteraciones. Ambos programas deben rechazar cada una por la causa prevista.
2. **El verificador confía en la forma de la lista fijada por SHA-256.** No vuelve a comprobar que cada par sea una arista del cubo y lleva escrito el total 1364 de las dos mitades. Para esta lista lo cubren `mitades.py` y el contraste independiente. Hay que parametrizarlo antes de reutilizarlo con otras mitades, que es justo el paso pendiente de la [ruta F](../rutas/certificar-puentes.md). No afecta al resultado.
3. **La estimación de la siguiente jugada mezclaba dos costes.** La [ruta A](../rutas/construir-1533.md) separa ahora la generación y la verificación. Son extrapolaciones de las 256 traslaciones.

## Controles de regresión

El contraste inicial aceptaba un par repetido y la máscara de la identidad menos $2^{335}$. Esta conserva los 256 bits bajos y el recuento de unos del valor absoluto. Ahora se exige que el entero esté entre 0 y $2^{256}-1$ y se comprueban los pares antes de comparar el tamaño con el flujo.

El par de prueba `0-1` repetía el extremo 1 de `1-33`. Al sustituir el primer par por `35-99`, los extremos siguen disjuntos y solo falla la pertenencia a la mitad alta. En una copia en memoria, al omitir esa comprobación, el verificador aceptó la fila y el control detectó el fallo. Al omitir el límite de la máscara, el bit 256 provocó un rechazo por recuento y la máscara negativa pasó. Los controles detectaron ambos fallos.

## Lo que el resultado no dice

Solo cubre 256 de las 10 321 920 posiciones relativas de esta pareja de mitades. No dice nada de las permutaciones de direcciones ni de otras parejas.

La identidad está aislada. La segunda mejor posición pierde 30 puentes y todas las no nulas comparten entre 430 y 480 aristas, con emparejamientos de 118 a 128. No hay posiciones «casi buenas» entre las traslaciones, así que este ensayo no orienta la búsqueda entre las permutaciones.

## Segunda revisión · commit `eb1aafb`

¿Son ciertas las correcciones anteriores? Sí. Las pruebas «en una copia en memoria» no tenían código. [omisiones_desplazamientos.py](../experiments/omisiones_desplazamientos.py) las repite. Desactiva por turno cada una de las siete comprobaciones del verificador y del contraste y exige que algún control lo note. Tarda unos 7,4 s.

```bash
python3 experiments/omisiones_desplazamientos.py
```

- **Máscara negativa.** La identidad menos $2^{335}$ se escribe con signo, vuelve a leerse igual, conserva los 256 bits bajos y su valor absoluto tiene 168 unos. Sin el límite de la máscara la aceptan los dos programas, y el bit 256 cae por recuento.
- **Pares.** `0-1` está solo en la mitad baja y repite el extremo 1 de `1-33`. `35-99` está solo en la mitad baja y no toca ningún otro par. Sin la comprobación de pertenencia los dos programas aceptan esa fila. Sin la de extremos aceptan el par repetido.
- **Cobertura de los controles.** Las catorce omisiones se detectan. Se desactivan las siete condiciones asociadas a los mensajes de `MENSAJES` en cada programa, una por ejecución. Esto no cubre por separado cada término de una condición compuesta ni las comprobaciones adicionales de formato de entrada y de flujo.
- **Datos.** La fila 0 contiene exactamente los 168 puentes de Bil812. Tiempos y estimaciones del diario y de la ruta A coinciden con tres mediciones nuevas (0,13 s, 0,15 s, 1,14 s y 1,47 s).

**Matiz.** El contraste inicial no leía los pares. Además del par repetido aceptaba cualquier par, también uno no común o invertido. La corrección ya lo cubre.

La comparación con el flujo máximo no tiene control propio. Si las demás comprobaciones pasan, los pares disjuntos y los puentes compatibles ya certifican el óptimo. Una discrepancia también podría revelar un fallo del algoritmo de flujo.

**Reproducción.** Ejecutar primero `controles_desplazamientos.py` para comprobar los errores esperados sin mutaciones. Después, `omisiones_desplazamientos.py` detectó las 14 omisiones en 7,4 s, incluida la de recuento en el contraste, que cambió el motivo del rechazo. Confirmamos también la igualdad exacta de los 168 puentes de la identidad con los de Bil812.
