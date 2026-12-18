# Partida 002 · Hoja de ruta

**En pausa desde el 18 de diciembre de 2026.** [Último resultado y punto de retorno](journal.md#18-de-diciembre-de-2026--pausa-de-la-partida).

## 1. Entender las 1532 aristas

- [x] 2026-12-18 · Revisar [cotas, versiones y lagunas](literature.md).
- [x] 2026-12-18 · [Reducir el problema](proofs/mitades.md) a dos tipos de parejas bajo la cota de 682 en dimensión ocho.
- [x] 2026-12-18 · Reproducir la construcción y [certificar los nueve cortes](journal.md) con [contraste en dimensión tres](experiments/contraste.py).

- [x] 2026-12-18 · Comprobar las 1532 aristas con el [núcleo de Lean](lean/Hipercubo/Comprobacion.lean), sin `native_decide`. [Alcance](journal.md#18-de-diciembre-de-2026--puede-el-núcleo-de-lean-comprobar-las-1532-sin-native_decide).
- [x] 2026-12-18 · [Verificar el cambio de testigo](journal.md#18-de-diciembre-de-2026--cambiar-de-testigo) con una permutación de coordenadas y una lista de tamaño distinto.

## 2. Recolocar una mitad

- [ ] **Siguiente jugada** · Probar los [256 desplazamientos por XOR](hypotheses.md) de la mitad alta del corte 0. Recuperar 88 pares con la identidad y comprobar si alguna posición admite 169 puentes.
- [ ] Si falla, identificar qué impide reducir el emparejamiento y elegir entre permutar direcciones o cambiar las mitades.

## 3. Resolver el caso de dimensión nueve

- [ ] Construir y comprobar 1533 aristas o certificar su imposibilidad con cobertura completa y verificación independiente.
- [ ] Revisar el argumento contra el [enunciado](README.md), auditar las dependencias, comprobar la novedad y evaluar la formalización en Lean.
