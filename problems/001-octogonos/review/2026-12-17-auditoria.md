# Auditoría de la prueba de a(11) = 165 · 17 de diciembre de 2026

Revisión de [proofs/once.md](../proofs/once.md), [once.py](../experiments/once.py) y [contraste_once.py](../experiments/contraste_once.py), leídos desde cero con intención de rechazarlos. No he encontrado ningún hueco. Es una revisión interna, hecha por una IA. No sustituye a la revisión externa.

## Objeciones y respuestas

1. **¿Puede una solución con dos marcas opuestas en un cuadrado escapar a la reducción?** No. Al quitar una de las dos, sus vecinos interiores siguen cubiertos por la otra y ella misma conserva sus tres vecinos. Solo su vecino exterior puede quedar sin cubrir, y entonces sus dos vecinos interiores estaban sin marcar, de modo que marcar uno no crea otra pareja doble. Hace falta n ≥ 3 para que esos vértices sean distintos.
2. **¿Hay parejas vacías suficientes para rellenar hasta 164?** Sí. Con m marcas en parejas distintas quedan 242 − m vacías y hacen falta 164 − m.
3. **¿Son necesarias las dos familias de restricciones?** Sí. Las he vuelto a deducir vértice a vértice: una pareja vertical vacía obliga a marcar el O del cuadrado derecho y el E del izquierdo, y una horizontal vacía obliga a marcar el S de arriba y el N de abajo. Cada disyunción de la tabla sale de ahí o de la ausencia de parejas dobles.
4. **¿Valen el giro y la traslación?** Sí. El giro de 90 grados es un automorfismo que intercambia parejas verticales y horizontales, y la traslación de filas conserva la suma de los bᵢ. De ahí Σbᵢ ≤ 39 y b₀ = mín bᵢ ≤ 3.
5. **¿Coincide el código con el texto?** Sí. La holgura 242 − 3 × 78 = 8 se agota exactamente, el cierre reutiliza b₀ y b₁, y `siguientes` impone las seis disyunciones. La búsqueda es exhaustiva sobre condiciones necesarias, que es la dirección correcta para excluir.
6. **¿Excluye el método algo que sí existe?** No en los casos que he podido contrastar. Ver comprobaciones.
7. **Las dos búsquedas comparten la reducción.** Cierto, y el texto lo reconoce. El modelo directo de abajo no la usa.

## Comprobaciones

```bash
.venv/bin/python -I -S experiments/once.py       # 2,5 s
.venv/bin/python experiments/contraste_once.py   # 3 s
.venv/bin/python experiments/auditoria.py        # 2 min 39 s, 8 hilos en el último paso
```

Python 3.15.3, OR-Tools 10.0.0rc1, Apple Silicon. [auditoria.py](../experiments/auditoria.py) comprueba cuatro cosas.

- La recursión de perfiles con n y el número de marcas como parámetros da los mismos 247 perfiles que `once.py`.
- El mismo método admite a(n) y excluye a(n) − 1 para n = 2, 3, 4, 5, 6, 7 y 10.
- Prohibir parejas dobles no cambia el mínimo para n = 2…10.
- El modelo directo para n = 11, una variable por vértice y sin reducción ni simetrías, da `OPTIMAL` con 165 en 54 s.

## Alcance y lagunas

- n = 8 queda sin contrastar con el método: 129 046 perfiles para 91 marcas, sin terminar en 150 s. n = 9 no se ha ejecutado.
- `once.py` fija 11, 78, 39 y 247 en el código. La auditoría lo reutiliza cambiando sus variables de módulo. Sería más limpio que aceptara n y el número de marcas.
- Toda la evidencia con solver viene de CP-SAT en una versión candidata. La exclusión principal no depende de él.
- Sin formalización en Lean ni revisión externa.
