# Diario · Romper todos los cuadrados

## 18 de diciembre de 2026 · ¿Basta con cambiar los puentes?

Abrimos la [partida G](README.md). La [revisión de fuentes](literature.md) deja como objetivo pasar de 1532 a 1533 o certificar que es imposible. Primera prueba local limitada a la lista de Bil812 y sus nueve cortes, sin búsqueda de otras configuraciones.

Desde esta carpeta con Python 3.15.3, sin dependencias ni azar, ejecutamos

```bash
python3 experiments/mitades.py
python3 experiments/contraste.py
```

[El primer programa](experiments/mitades.py) verifica 1532 aristas válidas distintas. De los 4608 cuadrados, 784 tienen un lado y 3824 tienen tres. En cada corte, baja y alta corresponden al bit fijo en 0 y 1. Numeramos desde el bit menos significativo. Los pares son aristas comunes disjuntas en extremos.

| Bit | Baja | Alta | Comunes | Pares | Puentes presentes y máximos |
|---:|---:|---:|---:|---:|---:|
| 0 | 682 | 682 | 430 | 88 | 168 |
| 1 | 680 | 682 | 450 | 86 | 170 |
| 2 | 682 | 680 | 414 | 86 | 170 |
| 3 | 682 | 680 | 432 | 86 | 170 |
| 4 | 682 | 676 | 410 | 82 | 174 |
| 5 | 680 | 682 | 418 | 86 | 170 |
| 6 | 680 | 682 | 424 | 86 | 170 |
| 7 | 682 | 680 | 416 | 86 | 170 |
| 8 | 682 | 680 | 430 | 86 | 170 |

En cada fila, pares y puentes suman 256. Por el [argumento de los pares disjuntos](proofs/mitades.md), los puentes ya son óptimos para esas mitades en su posición actual. Esta conclusión no depende de la cota de Zhou. El primer programa tardó unos 0,02 s en local.

[El contraste](experiments/contraste.py) calcula por fuerza bruta la cubierta mínima de cada uno de los 4096 subgrafos de $Q_3$ y la compara con el emparejamiento. En $Q_9$ revisa las 130816 parejas de vértices. Ninguna tiene dos vecinos comunes, que formarían un cuadrado. Recuenta los cortes por adyacencia. El verificador rechaza una lista incompleta, una repetición, una arista que cambia dos bits y una sustitución que crea seis cuadrados.

**Límite.** Solo hemos analizado una construcción. No hay mejora, exclusión global ni verificación en Lean. Para conseguir 169 puentes en el corte 0 hay que romper al menos uno de los 88 pares sin que aparezca otro emparejamiento igual de grande. [Próxima comprobación](roadmap.md#2-recolocar-una-mitad).
