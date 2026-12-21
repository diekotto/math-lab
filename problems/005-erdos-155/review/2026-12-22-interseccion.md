# Revisión de la intersección con un modelo clásico

22 de diciembre de 2026 · Commit examinado `42930fe` · [Teorema](../proofs/interseccion.md) · [Correlaciones](../proofs/interseccion-campos.md)

Un revisor interno con contexto nuevo comprobó las hipótesis de Wan y Cochrane–Pinner y la consecuencia para la [fórmula (9) de Erdős](https://hrj.episciences.org/125/pdf#page=5).

- **Cuantificadores.** La cota es secuencial cuando $|A|/n\to1$. Se ha precisado la versión uniforme con $\epsilon,\delta,n_0$. No se fija un error en función de $n$ independiente de la cercanía de las cardinalidades. Se incorporó el contraejemplo del revisor con $q=5^j$ al omitir la hipótesis de tamaño.
- **Dependencias.** Basta una sola pareja de sumandos en la primera sección, por lo que se ha explicado la cuenta de Davis. Para la extensión a traslaciones libres basta conservar una ventana de $v$ posiciones que incluya la marca ajena. La cuenta de diferencias controla lo que se pierde. Se incorporó esta simplificación.
- **Términos excepcionales.** Al usar un grupo fijo de altas, las parejas con la misma segunda coordenada en Ruzsa cuestan $O(n^{3/2})$. Al sumar sobre $b$ grupos se fija $b$ antes de hacer crecer $n$. El límite posterior da $1\le3\alpha$.
- **Primas impares.** El revisor hizo una comprobación independiente con productos por reducción en bases de cuerpo y normalización proyectiva, para los primos 3, 5, 7, 11, 13, 17 y 19. En Singer, Bose y Ruzsa contó respectivamente 16818, 14697 y 12944 comprobaciones del signo incluyendo los ceros, y multiplicidades máximas 1, 2 y 2.
- **Característica dos.** Reprodujo el [control local](../experiments/interseccion.py) con Python 3.9.6 y 3.13.18. En otra comprobación usó todas las cúbicas y cuadráticas mónicas irreducibles sobre los cuerpos de 4 y 8 elementos y las tres primeras de cada grado sobre el de 16. Fueron 111424 pruebas en Singer y 24056 en Bose, incluido el punto del infinito cuando procede. Los signos reducidos concordaron salvo fase constante. Las mayores multiplicidades fueron 1 y 2.

Los sondeos adicionales fueron efímeros y no son premisas del razonamiento. No quedaron objeciones de fondo abiertas. La revisión no da un umbral efectivo para el tamaño 28 ni acredita novedad o evaluación externa.
