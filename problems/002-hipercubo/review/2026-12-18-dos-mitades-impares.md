# Revisión interna de la exclusión de dos mitades impares

**Pregunta.** ¿Se ha impuesto sin querer que los cuadrados transversales sean impares? En la [prueba](../proofs/dos-mitades-impares.md) solo las dos extensiones auxiliares cumplen esa condición. Las aristas reales de las caras no tienen por qué repartirse todas las aristas del cubo dentro de los puentes. El término $z$ cuenta exactamente las que faltan en ambas. Una arista común en ese conjunto sí cerraría un cuadrado.

**Hipótesis externas.** La cota de Wang se puede sustituir por la [prueba local](../proofs/cuadrados-impares.md). La cota general de Zhou y colaboradores en dimensión ocho se usa para limitar la suma de desequilibrios de los cortes restantes. Sin ella los dos casos de soportes de tamaño total diez necesitan otro argumento. No hemos reproducido sus certificados.

**Comprobaciones.** Con Python 3.15.3, desde el problema, `python3 -B experiments/contraste_dos_mitades.py` reproduce las cotas bipartitas y comprueba las identidades de la prueba en las nueve direcciones de los dos testigos. Para cada pareja se probaron los puentes originales, la supresión de uno, el conjunto vacío y una elección voraz con semilla 1533. Se comprobaron directamente los cuadrados de las 144 extensiones auxiliares. La exclusión se deduce de la prueba escrita. Los experimentos son controles.

**Casos límite.** El soporte se mide primero por la suma de cuadrados, no por el número de entradas. Un peso 2 junto a unos puede dar una estrella de peso alto. Sus hojas están en una sola paridad, lo que excluye ese caso al comparar con el soporte de tres. En la última rama, dos vértices con al menos dos omisiones incidentes cada uno obligan a tres omisiones distintas incluso si son vecinos. Haber elegido solo 1533 aristas tampoco restringe la exclusión, porque podemos retirar puentes sin cambiar las caras.

## Por qué queda trabajo en la ruta A

Una cara de 682 puede tener cuadrados pares. He aquí un contraejemplo reproducible a la implicación que cerraría la búsqueda demasiado pronto. En la mitad alta de Bil812 se cambia el corte en las posiciones de la tercera fila local de dieciocho. La arista ausente 227–231 solo completaría el cuadrado sobre 163, 167, 227 y 231. Retirar 163–167 a cambio deja 682 aristas, con 295 cuadrados de un lado, 12 de dos y 1485 de tres.

Desde `problems/002-hipercubo/experiments` basta la lista original.

```bash
python3 -B - <<'PY'
from contraste_cuadrados_impares import lados
from otras_mitades import cara
from verificar_desplazamientos import leer_original

b = cara(leer_original(), 0, 1)
for x in [2,3,11,15,18,27,35,51,143,146,147,155,179,199,207,211,215,231]:
    b ^= {tuple(sorted((x, x ^ (1 << i)))) for i in range(8)}
b.remove((163, 167))
b.add((227, 231))
if len(b) != 682 or lados(b, 8) != {1: 295, 2: 12, 3: 1485}:
    raise SystemExit("Falló la construcción de la cara")
print("682 aristas y doce cuadrados pares")
PY
```
