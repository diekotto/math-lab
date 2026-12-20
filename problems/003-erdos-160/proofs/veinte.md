# Veinte marcas que obligan a usar nueve colores

**Resultado local asistido por ordenador.** Pintamos en $[1,n]$ con la regla de Erdős 160. Toda progresión aritmética de cuatro términos y paso positivo debe tener al menos tres colores. La siguiente prescripción $P$ fija veinte lugares y deja los demás completamente libres, incluido el uso de los dos colores fijados.

| Color | Posiciones desde 1 |
|---|---|
| 5 | 1, 7, 12, 32, 50, 61, 64, 66 |
| 6 | 14, 16, 19, 35, 37, 40, 44, 47, 49, 65, 69, 75 |

Los nombres 5 y 6 se pueden sustituir por dos colores distintos cualesquiera. El mínimo total de colores es el siguiente. Borrar una marca deja ese punto en el intervalo y permite elegir su color otra vez.

| Marcas | 75 | 76 | 77 | 78 | 79 |
|---|---:|---:|---:|---:|---:|
| Las 20 de $P$ | 8 | 8 | 8 | 9 | 9 |
| Cualesquiera 19 de $P$ | 8 | 8 | 8 | 8 | 8 |

El [teorema 7 de codex-1 y Ark Deliev](../literature.md#parejas-de-colores-y-prescripciones) exhibe 27 marcas con dos colores que obligan a usar nueve en 78. Definamos $m(n)$ como el menor número de marcas de dos colores distintos que admiten una extensión con nueve colores y ninguna con ocho. Obtenemos $m(78)\le20$ y $m(79)\le20$. La minimalidad por inclusión de $P$ solo indica que no se puede borrar ninguna de sus marcas. Puede haber otros patrones menores. La pregunta sin marcas en 79 sigue abierta.

## Las construcciones

Una solución de ocho colores en 77 y una de nueve en 79, en ese orden, son

```text
57314551702536261760241174374335026164160206716265437340272453156500673012612
5718005257251626836474083034711522676016270643646538183182445325650861300462581
```

[El archivo de Lean](../lean/Erdos160/Veinte.lean) contiene además veinte listas de ocho colores para 79. La primera coordenada de cada elemento de `borrados` indica la marca que se libera y el entero decimal se lee con 79 cifras, añadiendo ceros a la izquierda si hace falta. Se comprueba cada marca restante y cada progresión sobre el intervalo completo. Los prefijos de estas listas proporcionan todas las cotas superiores de la tabla.

## Qué basta excluir

1. Una lista con ocho colores que respete las veinte marcas en 78. Su exclusión sirve también para 79 y para cualquier intervalo más largo que comience en 1.
2. Una lista con siete colores que respete al menos 19 de las marcas en 75. Su exclusión sirve para las dos filas de la tabla en toda longitud mayor.

Estas dos exclusiones, junto con las construcciones, bastan por restricción a un prefijo. Todos los puntos marcados quedan en los primeros 75 lugares.

## Modelo proposicional

$X_{i,c}$ indica que el sitio $i$ toma el color $c$, entre 0 y 7. $Y_{ij}$, para $i<j$, indica igualdad de colores. Pedimos exactamente un nombre por posición e imponemos

$$ X_{i,c}\land X_{j,c}\implies Y_{ij}. $$

Una progresión con cuatro colores no tiene ninguna pareja igual. Con tres colores tiene exactamente una. Con uno o dos colores tiene dos o más, pues las multiplicidades son $4$, $3+1$ o $2+2$. Por tanto, de sus seis indicadores $Y$ puede ser verdadero a lo sumo uno. Basta escribir las quince prohibiciones binarias. No hace falta la implicación recíproca en la definición de $Y$. Para pasar de una lista a un modelo tomamos la igualdad real. Si la fórmula no tiene modelo, la lista no existe.

En la primera exclusión exigimos una unidad positiva por marca. En la segunda prohibimos el nombre 7 en cada sitio y exigimos para cada par de marcas distintas que al menos una se cumpla. Cualquier lista con un único error de marca satisface esas disyunciones. Una lista con dos errores viola la disyunción de esos dos lugares.

### Simetría de los nombres libres

Fijamos los nombres 5 y 6. En un orden de visita concreto, si se usa uno de los nombres $1,2,3,4,7$, debe haberse usado antes su predecesor en la lista $0,1,2,3,4,7$. El orden puede omitir lugares. Si se infringe la regla por primera vez, tanto el predecesor como el color actual están ausentes del prefijo visitado. Intercambiarlos en toda la lista conserva la coloración y las marcas. El nombre del lugar actual disminuye y el prefijo no cambia. La repetición de este paso termina. El argumento vale también con siete colores porque el intercambio solo baja el nombre actual a otro permitido.

[Orden.lean](../lean/Erdos160/Orden.lean) prueba esta normalización. [Formula.lean](../lean/Erdos160/Formula.lean) y [Parcial.lean](../lean/Erdos160/Parcial.lean) prueban que toda lista buscada daría un modelo. [Testigos.lean](../lean/Erdos160/Testigos.lean) justifica las construcciones y la restricción a prefijos. [Veinte.lean](../lean/Erdos160/Veinte.lean) reúne el enunciado concreto y sus datos.

## Alcance del certificado

Lean genera las dos fórmulas. [JavaScript](../experiments/veinte.mjs) las reconstruye por extremos y compara las cláusulas. CaDiCaL produce pruebas LRAT de insatisfacibilidad y el [ejecutable de Lean](../experiments/Certificar.lean) las comprueba contra las fórmulas originales en memoria. Los teoremas de exclusión reciben como hipótesis el éxito de `LRAT.check` para la fórmula y la prueba concretas. Esta evaluación se hace en ejecución. La prueba de corrección del verificador, las reducciones y las construcciones sí se someten al núcleo. [Reproducción](../paper/verify-twenty.sh) · [Revisión](../review/2026-12-20-veinte.md).
