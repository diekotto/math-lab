# Revisión del borrador de espaciado

22 de diciembre de 2026 · [Manuscrito](../paper/spacing.tex) · [Reproducción](../paper/README.md)

Una lectura adversarial en contexto nuevo examinó las 879 líneas de la primera versión, huella Git `380981a2`, y los cambios de la versión `8be14420`. En la copia final `2f1fa4b9` se exige explícitamente orden estricto y se ha evitado una línea de cierre aislada. El texto sigue en revisión interna.

## Objeciones

- **Orden y listas disjuntas.** En el resumen se precisó que los fallos son distintos y se toman en orden creciente. En la sección 6 la hipótesis para cada lista es crecimiento estricto. Si se admitieran ceros repetidos, la cuenta de pares a distancia positiva no los detectaría. Lo que tiene que ser disjunto en la aplicación a $F$ son los intervalos antes de reflejar. Para $M=4$, $H=3$ y las marcas $1,2,4$ las listas transformadas comparten la coordenada 1. Los pares de marcas originales siguen siendo diferentes y el argumento solo cuenta diferencias internas.
- **Índices.** Se ha dejado claro que en la sección 4 los enteros son los $j_i$ para $i\ge1$. El punto inicial $R=\sqrt{T/2}$ puede no ser entero.
- **Relajación.** Las secciones 10 a 13 reemplazan la unicidad de diferencias por el límite para su número acumulado. Las dos listas de ejemplo tienen la misma cola. Son óptimos los coeficientes principales dentro del modelo. El valor exacto del término constante en la segunda cota del teorema 1 queda abierto incluso allí.
- **Alcance de Lean.** Se ha precisado que se comprueban las desigualdades enteras de la sección 3, el ejemplo de 127 y las separaciones para dos y tres fallos. La deducción asintótica de las constantes y la enumeración para ocho marcas por lado se justifican por separado.

## Comprobaciones

El revisor recalculó $c_*=2{,}26203317939\ldots$, la contribución del redondeo $0{,}08145138185\ldots$ y la diferencia entre los términos constantes $0{,}81941820245\ldots$. Examinó la varianza para los tramos que podrían solaparse y el paso de las cotas por ventanas a las dos densidades. Se cotejaron la fórmula (9) de Erdős, el teorema de Baker, Harman y Pintz, O'Bryant, el corolario 2 de iis:2611.00077 y A010895. Para Yu el revisor accedió al resumen de aiXiv. El laboratorio había leído [el teorema 1 de la versión en Zenodo](../literature.md#consulta-del-21-de-diciembre-de-2026).

La extracción del C++17 del texto y su ejecución dieron 2, 11 y 13 pares en el laboratorio y en la revisión. Para la prueba de 71 se comprobaron también los [dos árboles independientes y las condiciones de igualdad](../proofs/cuatro.md). Hay tres pares con $C_7\le73$ y 172 repartos realizables a nivel de los recortes. La revisión reconstruyó en limpio los ocho módulos de Lean 4.37.1 y los teoremas del módulo principal pertinentes a este trabajo. Los 18 informes de axiomas solo emplean `propext`, `Classical.choice` y `Quot.sound`. La [compilación completa](2026-12-22-bloques.md) incluye por separado las ventanas y los controles de 585.

Se compiló el manuscrito de forma aislada con Tectonic 0.17.0, se revisaron las dieciséis páginas y se comprobaron los comandos de extracción de la tabla. En los dos manuscritos se separó la línea de cabecera de las letras y se verificó la composición. No quedan objeciones de fondo en esta lectura. No se ha certificado prioridad, aceptación externa ni finitud de los fallos.
