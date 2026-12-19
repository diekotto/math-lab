# Siete colores para 79 · Diario

## 19 de diciembre de 2026 · Apertura

**Pregunta.** ¿Admiten los números de 1 a 79 una coloración con hasta siete colores que dé al menos tres colores en cada progresión aritmética de cuatro términos?

**Decisión.** Abrimos la [partida 003](README.md) con el hipercubo en pausa. A petición del jugador, primero explicamos el [plan](roadmap.md) y esperamos antes de programar o lanzar búsquedas. En la apertura solo se han contrastado las fuentes y preparado la partida.

### Controles previos

El 19 de diciembre, durante la [selección del reto](../../research/erdos/problems/0160.md#valoración), se hicieron estas comprobaciones. Para reproducirlas desde la raíz del repositorio con Node 24.17.0 y Lean 4.37.1 se usaron los siguientes comandos.

```bash
node research/erdos/experiments/tanteo-160.mjs
lean +leanprover/lean4:v4.37.1 research/erdos/experiments/Control160.lean
```

- [Control de Lean](../../research/erdos/experiments/Control160.lean). `sieteEn78` verifica las 975 progresiones del [ejemplo publicado](literature.md#resultados-finitos). `ochoEn79` verifica las 1001 al **anteponer** la cifra 7, un octavo color. Ambos usan `propext` y `Classical.choice`. La definición local `Valida` numera desde cero. Falta demostrar formalmente su equivalencia con el enunciado matemático.
- [Tanteo de inserciones](../../research/erdos/experiments/tanteo-160.mjs). Sobre el ejemplo principal, 79 huecos por siete colores dan 553 intentos. El mínimo fue de dos fallos. Al anteponer un 1 fallan $(1,3,5,7)$ y $(1,7,13,19)$. Manteniendo la cifra insertada, tampoco bastaron hasta seis cambios entre las 78 cifras originales. El algoritmo ramifica sobre los puntos libres de una progresión fallida y exige un cambio por cada conjunto disjunto de puntos libres. El resultado solo cubre esas reparaciones de esa lista.

**Nivel 1 · reproducción local.** Los controles dan ejemplos verificables para 78 con siete y 79 con ocho. La pregunta de 79 con siete sigue pendiente, sin resultado propio que presentar ni envío externo.

### Próxima comprobación

El [artículo adjunto](literature.md#qué-aprendemos-de-la-construcción-de-78) explica cómo dos fallos en un mismo extremo permitieron cambiar la ventana de 77 posiciones y completar 78. Cuando el jugador indique que empecemos, [reproducir esa extensión](roadmap.md#1-comprobar-el-punto-de-partida) antes de ensayar la estrategia de los dos extremos.

## 19 de diciembre de 2026 · Los dos extremos

El jugador dio paso al plan. Desde esta carpeta, `node experiments/extremos.mjs` reproduce la extensión de 77 a 78 del artículo. Para los colores de 0 a 6, los números de fallos por la derecha son **0, 2, 4, 3, 6, 3, 0** y por la izquierda **3, 2, 3, 2, 3, 2, 3**. Se recuperan exactamente las dos opciones anunciadas a la derecha.

El [recuento por partes](proofs/extremos.md) coincide fila por fila con el verificador directo para las 49 parejas de cada uno de siete interiores válidos. El de Canli deja al menos tres fallos. Las seis ventanas distintas de la familia de 78 dejan al menos dos. También se ensayaron interiores dañados y el control positivo de ocho colores. **Nivel 1, reproducción y comprobación local** de estos casos.

Tras medir 1,47 segundos de CPU para cuatro millones de cambios, el jugador autorizó hasta 30 minutos de CPU local en un solo núcleo entre búsqueda y SAT, con parada si aparece una solución y sin AWS. Las pruebas breves previas se indican por separado.

## 19 de diciembre de 2026 · Un fallo

**Objetivo parcial, nivel 1.** La [lista `casi`](experiments/casos.json) da 683 progresiones con tres colores, 317 con cuatro y una con dos. Falla exactamente $(2,27,52,77)$, con colores 4, 1, 1 y 1. Hay que cambiar al menos una de las tres últimas posiciones de esa progresión. El mínimo global de fallos está en $\{0,1\}$. Sigue abierta la pregunta original.

El [verificador independiente](experiments/verificar.mjs) rechaza esta lista. En Lean 4.37.1 se comprobaron la [equivalencia general del verificador](lean/Erdos160/Problema.lean) y [el único fallo y los dos controles positivos](lean/Erdos160/Controles.lean). La novedad queda por revisar. Sin envío.
