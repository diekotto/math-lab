# Revisión de la cota de cinco octavos

22 de diciembre de 2026 · Commit examinado `c483298` · [Prueba](../proofs/cinco-octavos.md) · [Grupos](../proofs/haces.md) · [Aritmética](../proofs/haces-campos.md)

Tres revisiones internas con contexto nuevo examinaron respectivamente la prueba de intersección, el lema de involuciones y las fibras. Se contrastaron las [fuentes de los lemas](../literature.md#involuciones-y-haces). Las comprobaciones auxiliares con cuerpos pequeños son sondeos efímeros. No son premisas de la demostración.

## Cuenta y aplicación

- Borrar la última marca solo garantiza otro óptimo si se orienta el hueco 2 a la derecha. Por ejemplo en $(0,2,3)$ borrar 3 deja $(0,2)$. Se ha precisado el extremo y definido el diámetro óptimo. La estimación de la intersección se conserva tras cualquiera de los dos recortes.
- Se ha hecho explícito el coste de la parte negativa en la positividad y la pérdida cuadrática exacta en la franja. El coste por frecuencia fija es $O_j(q^{-1/5})$. La norma de Fourier después de promediar en el haz es a lo sumo $(1+o(1))q^{1/200}$. El revisor confirmó el orden de los límites, la transferencia en los dos usos de positividad y la desigualdad $3\alpha-8\alpha^2\le0$ para la pérdida.

## Subgrupos

- El caso (9) de Faber da igualdad con uno de dos grupos, antes de ampliar al grupo proyectivo. La mera contención no habría excluido el cuerpo total. Se ha precisado el orden de esas dos operaciones y el elemento que intercambia cero e infinito al justificar la doble transitividad.
- Se verificaron la ausencia del carácter de signo en la representación de permutación, la norma de las proyecciones en el tensor y el exponente $3/4$ de las excepciones. En las clases externas de los subcuerpos de tamaños 2, 3 y 5 se contaron como máximos 2, 4 y 6 involuciones, y 2, 8 y 12 elementos en los centralizadores internos.
- Se contrastaron la norma de conteo en el lema de aplanamiento, la masa tras sumar en el subgrupo aproximado y el enunciado del producto en el recubrimiento especial lineal. La pérdida de masa admisible es estrictamente menor que la que exigiría el subgrupo aproximado.

## Caracteres y fibras

- Se comprobó el uso de módulos con potencias en Wan y el de la traza sobre cuerpos finitos en característica pequeña. Se ha escrito el factor multiplicativo por órbita y se han descartado directamente las composiciones constantes salvo un número acotado de términos. Que una fase sea constante en los puntos racionales de un cuerpo pequeño no implica que todos sus caracteres locales sean triviales. Solo se usa la implicación recíproca.
- Además de reproducir el [control binario](../experiments/interseccion.py), se enumeraron parejas homogéneas en Singer y Bose de tamaños de cuerpo 8, 9, 11, 16 y 25 y en Ruzsa con 11. En 2316 exteriores no escalares se probaron 23301 incidencias con centros dobles o partidos y 22166 con centros conjugados. En 452187 evaluaciones de traslaciones de un parámetro regular cuadrático se comprobó la inyectividad. Las multiplicidades máximas observadas de parámetros con las degeneraciones de fases estudiadas fueron 1 en Singer y 2 en Bose y Ruzsa.

No quedaron objeciones de validez abiertas. La prueba es asintótica, no excluye los fallos aislados y carece de verificación formal y de evaluación externa. La revisión no acredita prioridad.
