# Revisión de los 28 intercambios · 18 de diciembre de 2026

Revisión interna del [ensayo de la ruta A](../journal.md#18-de-diciembre-de-2026--los-28-intercambios) en el commit `8465c2e`. ¿Es cierto que, al intercambiar dos direcciones de la mitad alta del corte 0 y desplazarla, ninguna de las 7168 posiciones admite más de 144 puentes?

## Qué se sostiene

Con Python 3.15.3 se repitieron los cuatro comandos del diario. Dos ejecuciones del generador dieron los mismos 6 967 268 bytes en 7168 filas. La salida del verificador coincide byte a byte con [intercambios.tsv](../experiments/intercambios.tsv). El contraste por flujo reproduce el histograma y los controles pasan. Tiempos medidos, 3,2 s, 3,6 s y 6,2 s.

| Máximo de puentes | 128 | 130 | 132 | 134 | 136 | 138 | 140 | 142 | 144 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Posiciones | 2821 | 2740 | 1189 | 296 | 95 | 18 | 6 | 2 | 1 |

**La transformación es la que dice el diario.** El generador intercambia los bits $i$ y $j$ con aritmética de bits, el verificador con cadenas de nueve caracteres y el contraste con la inversa $P_{ij}(x \oplus t)$ sobre la mitad alta original. Las tres coinciden fila por fila. El bit $i$ de ocho bits es el bit $i+1$ de nueve y ocupa la posición $7-i$ de la cadena.

**Las posiciones son distintas.** [cobertura_intercambios.py](../experiments/cobertura_intercambios.py) coloca la mitad alta en las 7424 transformaciones (256 traslaciones y 7168 intercambios) sin importar otros programas. Salen 7424 conjuntos de aristas distintos. La original solo aparece con la identidad. La identidad es la única simetría de la mitad alta entre las transformaciones ensayadas. Ninguna la lleva a la mitad baja. Contamos conjuntos de aristas con los vértices etiquetados. Todas las imágenes de la mitad alta son isomorfas. Tarda 0,9 s.

```bash
python3 experiments/cobertura_intercambios.py
```

## Objeciones al commit original

1. **Los cinco controles originales detectaron cinco de doce omisiones.** La primera versión de la prueba desactivó por turno doce condiciones del contraste, del lector de bloques y del verificador. Estas siete omisiones pasaron inadvertidas.

   | Comprobación desactivada | Controles del commit | Alteración que sí la aísla |
   |---|---|---|
   | Contraste, recuento | no | máscara negativa con el mismo recuento, falta un par |
   | Contraste, cuadrado transversal | no | puentes movidos con el mismo recuento |
   | Verificador, 256 filas | no | falta una fila |
   | Verificador, rango de la máscara | no | máscara negativa con el mismo recuento |
   | Verificador, par no común | no | par `109-237` solo en la mitad baja |
   | Verificador, cota | no | falta un par |
   | Verificador, construcción | no | puentes movidos con el mismo recuento |

   **Los certificados pasan la verificación.** Sin omisiones, los dos rechazan las seis alteraciones nuevas y una fila sobrante al final del archivo. Los controles originales repetían dos fallos ya corregidos en los desplazamientos. `0-255` no aísla la pertenencia porque también repite un extremo. La máscara `-1` no aísla el rango porque cae además por recuento. Los controles originales aceptaban cualquier `ValueError` sin mirar el motivo.

   ```bash
   python3 experiments/intercambios.py | python3 experiments/omisiones_intercambios.py    # 3 s y 22 s
   ```

2. **Los cinco controles originales solo leían el primer bloque.** El relleno al final del archivo lo prueba ahora el mismo programa. Una etiqueta de bloque cambiada, con los certificados del bloque `0 2` presentados como `0 1`, también se rechaza.
3. **El intento descartado no se puede comprobar.** El diario cita un primer contraste que produjo la arista inválida (3, 4). No queda código. No afecta al resultado. El diario ya identifica la nota de sesión como única fuente.
4. **Los certificados no están guardados.** Son 7 MB. El resumen conserva el SHA-256 de cada bloque y el generador es determinista, así que la comparación con `cmp` los fija. Aceptable.

## Corrección y segunda comprobación

Con solo 512 filas, la primera versión de [omisiones_intercambios.py](../experiments/omisiones_intercambios.py) terminaba con éxito. Al añadir una fila del bloque inicial, ambos lectores esperaban el bloque siguiente y rechazaban la etiqueta. El script interpretaba cualquier rechazo como prueba de que sobraba una fila.

Ahora exige 7168 certificados y verifica los máximos fila por fila con ambos programas antes de alterar la entrada. Con una fila extra exige que se hayan leído los 28 bloques y las 7168 filas correctas y que ambos lectores indiquen `Sobran certificados`. Se comprobó el rechazo de entradas con 0, 512, 7167 y 7169 filas y de una entrada de longitud correcta con la última etiqueta cambiada.

Los [controles actuales](../experiments/controles_intercambios.py) incorporan las seis alteraciones a las cinco originales y exigen el motivo de cada rechazo. El contraste identifica explícitamente el certificado ausente. Se detectaron las doce omisiones de partida y la de esta nueva comprobación. Desactivar una condición compuesta no prueba por separado cada término. La fila sobrante se prueba aparte.

## Lo que el resultado dice de la búsqueda

El ensayo está bien ejecutado y su alcance está bien descrito. Son 7424 de las 10 321 920 transformaciones de una pareja.

De las 7423 posiciones distintas de la identidad, 6981 quedan entre 128 y 132 puentes (231 traslaciones y 6750 intercambios) y la mejor llega a 144. Hacen falta 169. El histograma describe esta muestra. No permite estimar la frecuencia de éxitos entre las demás permutaciones.

La propuesta de [variar el corte](../hypotheses.md#6-variar-el-corte--en-curso) parte de la identidad. Comprobamos la representación por $\delta S$ y encontramos una limitación. Para conservar 682 aristas hay que cambiar al menos ocho vértices. La [prueba](../proofs/mitades.md#cuánto-cuesta-cambiar-el-corte) trata también el caso de seis o siete, donde puede haber un ciclo y ya no basta el argumento del bosque.
