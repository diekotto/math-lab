**Objetivo científico.** Demostrar que es imposible conservar 1533 aristas del hipercubo de dimensión nueve sin completar un cuadrado. Como ya existe una construcción de 1532, esto demostraría que es óptima y cerraría el caso de dimensión nueve.

# C · Descartar 1533

## Cerrar los dos casos

- [x] 2026-12-18 · [Reducir la exclusión a dos tipos de corte](../proofs/mitades.md#qué-mitades-merece-la-pena-buscar). Si cada mitad admite como máximo 682 aristas, al menos tres cortes de una hipotética solución de 1533 tendrían uno de estos dos tamaños.
- [ ] **682 y 682.** Probar que siempre hay 88 aristas comunes sin extremos compartidos. Quedarían como máximo 168 puentes. Los 87 pares de la [ruta B](descartar-1534.md) dejarían abierta la posibilidad de 169.
- [ ] **682 y 681.** Probar que siempre hay 87 aristas comunes sin extremos compartidos. Quedarían como máximo 169 puentes. Empezar por las mitades de 681 que admiten una arista más. Al quitarla de la ampliación se pierde como máximo un par del caso anterior. Tratar por separado las de 681 que no admitan ampliación.

## Cuándo hemos terminado

- [ ] Auditar ambos casos para todas las posiciones relativas. Una clasificación limitada a cuadrados con uno o tres lados dejaría casos fuera. Si aparece una pareja que admite los puentes necesarios, construir y verificar el contraejemplo en [A](construir-1533.md).
- [ ] Comprobar la exclusión de forma independiente y [publicar](../roadmap.md#3-publicar-la-aportación) la igualdad junto con la [construcción atribuida a Bil812](../literature.md). Todo ejemplo mayor se reduciría a 1533 quitando aristas.
