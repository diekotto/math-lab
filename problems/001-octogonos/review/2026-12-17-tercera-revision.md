# Tercera revisión interna · 17 de diciembre de 2026

Revisa la [segunda revisión](2026-12-17-contraste-auditoria.md) y el [plan de Lean y publicación](2026-12-17-lean-publicacion.md), commit `d530aa0`. También la realiza una IA.

**Veredicto.** La segunda revisión es correcta y cierra las lagunas de la primera. Para proponer el término a OEIS falta sobre todo trabajo humano y Lean no es requisito. Para Lean no estamos todavía: no hay herramientas instaladas y conviene recortar el plan antes de empezar.

## Sobre la segunda revisión

- Sus dos correcciones a la [primera auditoría](2026-12-17-auditoria.md) son ciertas. La condición n ≥ 3 sobraba. El dato de ocho hilos era una suposición mía: el script no fija los trabajadores.
- He leído [revisar_cierre.py](../experiments/revisar_cierre.py). Impone las mismas seis disyunciones con máscaras de bits y exige volver al par inicial. Es otra implementación del cierre y cubre n = 8 y n = 9, que yo había dejado fuera. Reproducido en 20 s.
- [tramos.py](../experiments/tramos.py) reproducido en 1,4 s: 61 clases, 54 fallan a los dos pasos, una a los cuatro y seis necesitan el cierre.

## Dos comprobaciones nuevas

```bash
.venv/bin/python experiments/directo_milp.py    # 1 min 27 s
.venv/bin/python experiments/sin_simetria.py    # 16 s
```

- **Otros dos solvers.** [directo_milp.py](../experiments/directo_milp.py) resuelve el modelo directo con SCIP y con HiGHS. Ambos dan 68, 138 y 165 para n = 7, 10 y 11, con estado óptimo y cobertura verificada. Para n = 11 tardan 60 s y 4 s. Con CP-SAT son tres motores de familias distintas sobre un modelo de una restricción por vértice, sin parejas, perfiles ni simetrías. Los tres vienen empaquetados en OR-Tools 10.0.0rc1.
- **Sin simetrías.** [sin_simetria.py](../experiments/sin_simetria.py) enumera los perfiles sin fila mínima ni tope de 39. Salen 1815 y ninguno admite cierre. La exclusión no necesita el giro ni la traslación.

## Sobre el plan de Lean

- El esquema del enunciado y la advertencia sobre `Domina` son correctos. Empezar por la banda de 165 es el primer hito adecuado.
- El plan no estima el esfuerzo. El cálculo es lo fácil. Lo caro es demostrar en Lean que toda solución con 164 o menos produce un perfil de la lista: la reducción por intercambios, las disyunciones y la cuenta de holguras.
- Con 1815 perfiles se puede prescindir del giro y la traslación, que son de lo más incómodo de formalizar. Más cálculo y menos demostración.
- El certificado con estados por paso no ahorra trabajo: para comprobar que incluye todos los sucesores, Lean tiene que calcularlos igualmente.
- La [guía de validación](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) confirma `#print axioms` y los tres axiomas estándar. La evaluación nativa aparece como axiomas con `_native` en el nombre. Si solo admitimos los tres estándar, el cierre debe evaluarlo el núcleo y hay que medir antes si llega.
- Lean no está instalado en esta máquina. No existe carpeta `lean/`.

## Sobre el plan de publicación

- La [política de IA de OEIS](https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions), revisión aprobada el 5 de diciembre de 2026, dice lo que resume el plan. Exige autor humano que verifique los términos y entienda los programas, y prohíbe generar con IA el texto completo de los comentarios y pegar respuestas de IA a los editores. La verificación formal se pide para pruebas asistidas por IA de conjeturas existentes, con «should». Añadir un término a Data no cae en ese apartado.
- La política cita a Tao: quien no pueda dar una charla clara y correcta sobre el resultado no debería publicarlo. Ese es el requisito que nos falta.
- Con tres solvers de acuerdo, el término se puede defender como un cálculo estándar sobre un modelo de quince líneas. La prueba por parejas vacías pasa a ser un contraste independiente. Es más fácil de explicar y de revisar por un editor.
- El plan dice que solo pudo leer la copia indexada de OEIS. Está desfasado: la ficha se ha leído en directo tres veces hoy. Sigue en la revisión 5, con diez términos.
- Comprobado en las [normas de envío de E-JC](https://www.combinatorics.org/ojs/index.php/eljc/about/submissions): hay que reescribir con palabras propias las pruebas obtenidas con IA y responder de cada paso, y ningún autor puede haber enviado otro artículo en los tres meses anteriores. No aparece ninguna regla sobre preprints. La [referencia de Alanko y otros](https://doi.org/10.37236/628) existe y es la que se describe.
- Un solo término no da para un artículo. La vía de revista depende de un resultado para todo n.

## Novedad

Dos búsquedas más, por «truncated square lattice graph» con «total domination number» y por la teselación 4.8.8 en el toro. Aparecen dominación por difusión en la misma teselación ([Cervantes y Harris, arXiv:2408.13331](https://arxiv.org/abs/2408.13331)), códigos identificadores y dominación total en cadenas de octógonos. Ninguna da la dominación total del grafo toroidal. No he podido ver borradores pendientes en OEIS, que requieren cuenta.

## Lo que falta para proponer el término

1. Que el autor ejecute y entienda `contraste.py` y `directo_milp.py`, y pueda explicar el modelo y el grafo.
2. Que entre con su cuenta y compruebe si hay ediciones pendientes en A394109.
3. Decidir dónde se enlaza el material y redactar él mismo la línea de Extensions y el enlace.
4. Autorización expresa para enviar.
