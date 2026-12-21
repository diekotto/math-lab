# Diario

## 21 de diciembre de 2026 · Elegir las 25 potencias

**Pregunta.** ¿Qué 25 exponentes positivos maximizan la proporción de impares representables? Elegimos la variante del [11](literature.md) sugerida al revisar el tablero. La 003 sigue en pausa.

**Primer intento.** Reprodujimos los dos histogramas de Rakhmanov y calculamos el del revisor R. Los momentos se cruzan. En vez de buscar un mínimo simultáneo global intentamos evitar que se eliminasen nueve etiquetas. La primera lista, obtenida cruzando las parejas de la segunda fila, fue 3, 5, 6, 15, 17, 18, 19, 20, 21, 22, 24, 25, 28, 29, 30, 31, 32, 33, 34, 44, 47, 48, 56, 58, 67. Da 110 ternas de ocho y ninguna de nueve. Sustituir 18 y 48 por 36 y 60 baja 110 a 106. La [prueba](proofs/optimo.md) explica por qué ese segundo patrón basta.

**Nivel 1 · comprobada localmente.** [Prueba asistida por cálculo entero](proofs/optimo.md) y [contrastes](review/2026-12-21.md). A maximiza D entre todos los conjuntos de 25 exponentes positivos y deja menos del 48 % de la densidad de fallos de R. La aportación frente al envío es la optimalidad global en 25. No hay afirmación de prioridad, validación formal ni publicación. La conjetura de Erdős permanece abierta.

Reproducción desde la raíz con Python 3.15.3, biblioteca estándar, sin azar. El cálculo local termina al cubrir las diferencias hasta 64, los cocientes hasta 25, las 11025 ternas por lista y los 1800 perfiles finales. Unos segundos a un núcleo, sin gasto externo.

```bash
python3 -B problems/004-erdos-11/experiments/verifica.py
python3 -B problems/004-erdos-11/experiments/contraste.py
```

Deben salir 37 histogramas, mínimos 11025, 45225, 93575, 114495, 85526, 39246, 10794, 1640, 106 y confirmación de órdenes, histogramas y cuadrados. [Siguiente comprobación](roadmap.md).

<a id="rutas"></a>

## 21 de diciembre de 2026 · Tres rutas

**Pregunta.** ¿Qué se necesita para pasar de 25 exponentes a cualquier tamaño? Quedan definidas [A · óptimos](rutas/optimos.md), [B · crecimiento](rutas/crecimiento.md) y [C · coberturas](rutas/coberturas.md). Priorizamos la planificación de A. La revisión de 25 sigue pendiente.

**Alcance.** A separa una aproximación con error absoluto a lo sumo k/Y del problema de alcanzar exactamente el supremo. La reducción a árboles de dígitos es un borrador pendiente de revisión. No hemos resuelto 26 ni lanzado su búsqueda. B exige uniformidad en cada intervalo y C necesita una cobertura completa. [Antecedentes y convenciones](literature.md#al-definir-las-tres-rutas--21-de-diciembre-de-2026).

**Controles locales · nivel 1.** Python 3.15.3, enteros, sin azar. Reproducir desde la raíz. Los histogramas cuentan residuos que eliminan cero, una o dos etiquetas. Se comprueba también el primer fallo de B y el máximo para los tres periodos de C, sin inferir nada sobre los demás primos.

```bash
python3 - <<'PY'
from collections import Counter
from itertools import product

for exps, esperado in [([1], (9216, 1809)), ([1, 2], (7567, 3298, 160)),
                       ([1, 421], (9216, 0, 1809))]:
    h = Counter(sum(any((n - 2**a) % m == 0 for m in (9, 25, 49))
                    for a in exps) for n in range(11025))
    assert tuple(h[j] for j in range(len(exps)+1)) == esperado

assert next(n for n in range(3, 30, 2) if any((n-2) % (p*p) == 0 for p in (3, 5))) == 11

def cubiertos(x, y, z):
    return len(set(range(x, 420, 6)) | set(range(y, 420, 20)) | set(range(z, 420, 21)))

assert max(cubiertos(*v) for v in product(range(6), range(20), range(21))) == cubiertos(0, 1, 1) == 110
PY
```

**Pendiente.** [Contrastar los dos recorridos de A1](rutas/optimos.md#primer-control) antes de usar la criba para descartar rivales.

## 21 de diciembre de 2026 · A1 · Criba hasta 7

**Pregunta.** ¿Las uniones de bloques reproducen, con todas sus multiplicidades, el recuento directo módulo 11025? Los programas de 25 tienen límites propios de ese caso. El primero exige 25 exponentes y el segundo reserva diez posiciones. Los conservamos intactos y escribimos [dos recorridos para cualquier tamaño positivo](experiments/criba7.py).

**Nivel 1 · comprobación local.** Coinciden los 425 controles previstos y cuatro casos adicionales. Las 420 diferencias dan [siete histogramas de pares](proofs/criba7.md#los-420-pares). El testigo de 25 reproduce 106 ternas de ocho eliminaciones y ninguna de nueve. Las pruebas detectaron cinco alteraciones deliberadas. [Comandos, versiones, resultados y revisión](review/2026-12-21-a1.md).

La aportación de A1 es un control reutilizable del modelo truncado. Incluso con cobertura completa en ese modelo pueden quedar impares sin representar por efecto de otros primos. Falta [A2 · comprobar la reducción por dígitos](rutas/optimos.md#idea-para-la-comparación-exacta), en particular la compatibilidad de las ramas que omiten niveles diferentes.
