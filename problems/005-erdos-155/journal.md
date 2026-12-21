# Diario · 005

## 21 de diciembre de 2026 · Apertura

¿Hay infinitos $N$ con $F(N+3)>F(N)+1$? La [partida](README.md) empieza por este caso del 155. Las cuatro anteriores siguen en pausa. [Fuentes y alcance de la búsqueda](literature.md).

Primero reproducir el control de Yu y el [tanteo](ficha.md). Después imponer los recortes simultáneos de H1 y buscar un contraejemplo a H2. Se empieza con enumeraciones locales pequeñas sin gasto ni envío.

## 21 de diciembre de 2026 · Los tres fallos

**Nivel 1 · [Separación](proofs/separacion.md).** El control reproduce los 12 de Yu. Para tres fallos desde 64, los dos recorridos dan 11 pares al tope 37 y ninguno menor, luego la separación total es al menos 35 frente a 29 en Yu y 32 al aplicar directamente A010895. [Tanteo](experiments/tanteo.py) y [contraste](experiments/alternos.py), Python 3.15.3, ejecución local determinista en segundos.

H1 falla para los recortes estudiados. Con separaciones 16 y 19 sobrevive el [ejemplo](proofs/separacion.md#límite-del-modelo-de-recortes). La desigualdad a cuatro recortes usa la suma de las dos separaciones. Restar además la distancia al primer fallo sería ilegítimo. Quedan la revisión, novedad y la pregunta asintótica. Siguiente comprobación, H2 en reglas pequeñas.
