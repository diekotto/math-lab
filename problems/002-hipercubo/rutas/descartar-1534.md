**Objetivo científico.** Demostrar que cualquier conjunto de 1534 aristas del hipercubo de dimensión nueve contiene un cuadrado. Reduciríamos la cota superior a 1533 y dejaríamos dos valores posibles para el máximo. Esta mejora se puede publicar aunque siga sin saberse si caben 1533.

# B · Descartar 1534

## Forzar un puente menos

- [x] 2026-12-18 · [Contar los déficits](../proofs/mitades.md#qué-mitades-merece-la-pena-buscar). Bajo la cota de 682 por mitad, 1534 aristas exigirían al menos cinco cortes con dos mitades de 682 y 170 puentes.
- [x] 2026-12-19 · [Excluir dos direcciones inactivas](../proofs/proyecciones.md) si $Z-O\le1$. Si $Z\le O$ la única inactiva posible tiene exactamente 172 aristas.
- [x] 2026-12-19 · [Excluir la partición de dos direcciones frente a siete](../proofs/diagonales.md) si todo cuadrado par tiene dos lados contiguos y usa una dirección de cada grupo.
- [ ] Consultar los [certificados de Zhou y colaboradores](https://github.com/zhelizhou/hypercube-c4). ¿Enumeran o clasifican los subgrafos de 682 aristas en dimensión ocho? Con una lista completa salvo simetría, la exclusión sería un cálculo finito con 10 321 920 posiciones relativas como máximo por pareja de clases. Sin ella no sabemos todavía cómo cubrir todas las parejas.
- [x] 2026-12-19 · Si todos los cuadrados pares tienen dos lados contiguos, [cualquier conjunto de seis direcciones contiene uno](../proofs/seis-horizontales.md). [Reproducción de la prueba local](../review/2026-12-19-seis-horizontales.md).
- [ ] Probar primero el caso límite. ¿Pueden dos mitades sin cuadrados de 682 aristas tener una intersección cuyas aristas se cubran con solo 86 vértices? Si aparece una cubierta así, los otros 170 vértices dan los puentes de [D](construir-1534.md).
- [ ] Para excluirlo, demostrar que **toda** pareja de ese tamaño, en cualquier posición relativa, comparte al menos 87 aristas sin extremos comunes. Obligan a omitir 87 de los 256 puentes. Quedan como máximo 169.

## Cuándo hemos terminado

- [ ] Justificar que se han cubierto todas las parejas, incluidas las ajenas a las construcciones conocidas. Si usamos enumeración, acreditar simetrías, podas y cobertura con una comprobación independiente.
- [ ] [Publicar](../roadmap.md#3-publicar-la-aportación) la cota superior, la prueba y su dependencia del [teorema 1.2 de Zhou y colaboradores](../literature.md). Si también se completa [A](construir-1533.md), unir las pruebas para fijar el máximo en 1533.
