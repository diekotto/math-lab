**Objetivo científico.** Demostrar en Lean que la lista de Bil812 define un subgrafo del hipercubo de dimensión nueve con 1532 aristas distintas y sin ciclos simples de longitud cuatro. La posible aportación es cerrar formalmente la distancia entre las comprobaciones sobre bits y el teorema sobre grafos. La construcción y la cota ya eran conocidas.

# E · Validar 1532 en Lean

## Pasar de la lista al grafo

- [x] 2026-12-18 · [Identificar la lista y su procedencia](../literature.md#datos-de-partida). Contrastar el recuento de cuadrados con el de [vecinos comunes](../experiments/contraste.py).
- [x] 2026-12-18 · [Verificar el testigo y los controles en Lean](../journal.md#18-de-diciembre-de-2026--cambiar-de-testigo). El núcleo acepta las comprobaciones sobre la lista y las máscaras sin usar `native_decide`.
- [ ] Comparar el enunciado propuesto con la prueba de Bil812 y otras formalizaciones. Si ya existe una prueba equivalente con las mismas garantías, documentar la reproducción y revisar si queda alguna incertidumbre concreta que resolver.
- [x] 2026-12-19 · [Enunciar la existencia del subgrafo](../lean/Hipercubo/Comprobacion.lean) sin usar los booleanos del verificador en la conclusión. Probar que el orden estricto evita duplicados, que cada par representa una arista del cubo y que las máscaras representan exactamente las aristas de la lista.
- [x] 2026-12-19 · [Demostrar](../lean/Hipercubo/Solucion.lean) que todo ciclo simple de cuatro aristas del cubo corresponde a un cuadrado recorrido por `sinCuadrados`. Deducir la ausencia de esos ciclos a partir de [`listaLibre`](../lean/Hipercubo/Comprobacion.lean).

## Cuándo hemos terminado

- [x] 2026-12-19 · [Compilar desde cero el teorema](../review/2026-12-19-solucion.md) sobre grafos, auditar sus axiomas y revisar que las hipótesis coinciden con el [enunciado](../README.md#tablero).
- [ ] Si se acredita una garantía nueva, preparar el [registro público](../roadmap.md#3-publicar-la-aportación) de la prueba con las atribuciones y dependencias. Evaluar [Palomar](../literature.md#vigencia-y-registro). Si solo reproducimos lo conocido, conservar el resultado como control de las construcciones futuras.
