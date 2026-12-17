# Segunda revisión interna · 17 de diciembre de 2026

**Veredicto.** Se sostiene [la prueba de 165](../proofs/once.md) para el grafo descrito. He repetido los cálculos del commit `6e99ade` y revisado las [objeciones originales](2026-12-17-auditoria.md). Esta revisión también la realiza una IA. No implica revisión por pares ni verificación en Lean.

## Qué comprobé

- Las construcciones geométrica y por direcciones coinciden para n = 1…11. En 11 × 11 la banda tiene 165 marcas. De los 484 vértices, 473 tienen un vecino marcado y 11 tienen dos. Entre las propias marcas son 154 y 11 respectivamente.
- Al retirar uno de dos opuestos marcados, el otro conserva la cobertura de los dos vecinos interiores. Si el vecino exterior pierde su única marca vecina, sus dos vecinos interiores forman una pareja vacía. Se puede marcar cualquiera de ellos sin introducir una pareja doble. Disminuye estrictamente el número de parejas dobles. Añadir marcas después en parejas vacías preserva la dominación total.
- El giro intercambia orientaciones y permite reducir a un máximo de 39 parejas horizontales vacías. La traslación permite situar una fila mínima al principio. La suma de holguras es 8. El cierre exige volver al mismo par de filas. Cada A solo interviene en las dos restricciones de su propia fila, de modo que olvidarlo al avanzar es válido.
- Los 247 perfiles son distintos. El programa de la auditoría copia la recursión parametrizada y reutiliza el cierre original. La comprobación alternativa de los perfiles viene de CP-SAT en `contraste_once.py`. El modelo directo de `auditoria.py` prescinde de parejas, perfiles y restricciones de simetría añadidas por el programador. Exige estado `OPTIMAL` antes de devolver 165.

## Precisiones sobre la auditoría

- En el punto 1 la condición n ≥ 3 es excesiva para la eliminación de parejas dobles. Con n = 2 los dos cuadrados exteriores de una dirección pueden coincidir, pero los extremos a los que llegan las aristas son distintos. El intercambio sigue funcionando. Para n = 1 basta comprobar el tetraedro. Enumeré los 11 conjuntos de dominación total de ese grafo y los 14 161 de n = 2 sin encontrar un intercambio inválido.
- El dato de ocho hilos no viene fijado por el script. Una ejecución corta del mismo modelo con el registro del solver activado mostró `Setting number of workers to 10` en esta máquina. No se puede reconstruir el número de trabajadores de la ejecución anterior con los archivos disponibles. Los 54 segundos corresponden al informe original.
- El número 247 sirve de control de regresión. Las búsquedas por parejas y el modelo directo tienen fundamentos distintos. Ambas ejecuciones de OR-Tools usan el mismo motor CP-SAT. La prueba por enumeración de `once.py` sí funciona sin él.

## Reproducción

Python 3.15.3 y distribución ortools 10.0.0rc1 según los metadatos de instalación. `pip check` correcto y versiones coincidentes con `requirements.txt`. Desde la carpeta del problema:

```bash
.venv/bin/python -I -S experiments/once.py
.venv/bin/python experiments/contraste_once.py
.venv/bin/python experiments/auditoria.py
.venv/bin/python experiments/revisar_cierre.py
```

| Prueba | Resultado | Tiempo observado |
|---|---|---|
| Enumeración estándar | 165 cubre todo y 164 falla en 247 perfiles | 2,53 s |
| CP-SAT por perfiles | Mismo conjunto y 247 exclusiones | 3,12 s |
| Auditoría original | Controles de tamaños conocidos correctos y óptimo directo 165 | 191,87 s en total, 87 s para 11 |
| [Control adicional](../experiments/revisar_cierre.py) | 9 admite 108 y excluye 107. Para 8 y 11 se aceptan los controles de 92 y 165 y se excluyen 129 046 y 247 perfiles respectivamente | 20,99 s |

El control adicional para 8 y 11 reutiliza los tamaños generados por `auditoria.perfiles`, pero sustituye la búsqueda recursiva de cierre por relaciones entre pares de máscaras de bits. Cada fila permite pasar de (X,Y) a (Y,Z) si hay un conjunto A compatible con las dos condiciones de disjunción. Cada estado conserva los orígenes que llegan a él. Tras una vuelta hace falta que al menos un origen llegue a sí mismo. Es una implementación distinta del cierre, con la misma reducción. Para 9 se usa directamente el método de la auditoría.

## Fuentes

He consultado de nuevo el [JSON público](https://oeis.org/search?q=id:A394109&fmt=json) y el [historial de A394109](https://oeis.org/history?seq=A394109). La revisión pública más reciente es la 5, del 10 de marzo de 2026, con diez términos y último valor 138. El 165 no figura en ella. Esto no resuelve la prioridad ni descarta trabajos o borradores ajenos.

## Comprobación adicional del cierre

Al ejecutar `.venv/bin/python -B experiments/tramos.py` obtuve 61 clases por rotación de filas y reflexión. El programa encontró un fallo a los dos pasos en 54 clases y a los cuatro pasos en una. En las otras seis, repetí `primer_fallo(a, b, i)` para cada i de 0 a 10, ampliando los inicios que prueba `tramo`. Los 66 resultados fueron `None`. En esas seis clases hay recorridos de once pasos si se olvida el punto de partida. Para excluirlas con este método hay que conservar la exigencia de cierre.
