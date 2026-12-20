# Un hueco libre o una sola aparición de un color

Una lista sobre un conjunto de posiciones es válida si cada progresión aritmética de cuatro términos distintos contenida en él tiene al menos tres colores. Las posiciones se numeran desde 1. El **hueco** deja la posición vacía y elimina todas sus filas. Una **marca** ocupa esa posición con un color que no se usa en ninguna otra. En cada fila por la marca los otros tres puntos tienen que mostrar al menos dos colores.

Las longitudes incluyen el hueco, si lo hay. Dos listas pertenecen a la misma partición si solo cambian los nombres de los colores. Una clase permite además la inversión.

## Resultados asistidos por ordenador

- En seis colores y con un hueco libre, la longitud máxima es **60**, con diez clases. Hay 93 en longitud 59.
- En siete colores y con un color que aparece una sola vez, la longitud máxima es **59**, con cinco clases. Ninguna de las cinco admite ni una cifra adicional a izquierda o derecha, incluso permitiendo repetir la marca.
- Para todo $61\le n\le79$ y $1\le t\le n$, el mínimo al quitar $t$ de $[n]$ es **siete**. En particular la cota inferior de [71 a 79](hueco.md) se extiende hasta 61.
- En toda lista válida de longitud al menos 60 en siete colores, **cada tramo de 59 contiene cada color al menos dos veces**. Son 21 restricciones de este tipo para una lista de 79. No sabemos si hay tal lista.

## Por qué bastan cinco recortes

Supongamos que en un intervalo de longitud 59 hemos quitado una posición. Invertimos la lista entera si hace falta para que la posición $t$ sea al menos 30. La división de $t-30$ por seis da una representación única

$$t=p+s,\quad p\in\{30,36,42,48,54\},\qquad 0\le s\le5.$$

Las posiciones de $s+1$ a $s+54$ dejan el hueco en $p$. Es suficiente enumerar las listas de 54 con esos cinco huecos fijos y añadir cinco cifras en total. Las filas conservan el paso al recortar o invertir. En sentido contrario se añaden solo cifras que respeten las filas nuevas que evitan el hueco. Así, nunca se descarta un tramo de una lista válida.

Se eliminaron las filas que tocan $p$ y se aplicaron [dos recorridos](hueco.md#una-posición-vacía-entre-35-y-17). Uno fija los 82 101 patrones de once posiciones empezando en 11, 15, 18, 21 o 22, respectivamente. El otro parte con el hueco como único lugar fijado. El [controlador](../experiments/ausencias.py) permite repetir los cinco problemas desde cero. El primer cotejo reutilizó para 36 las listas de 53 de [la prueba anterior](hueco.md) ampliadas solo por la derecha y para 54 las [198 particiones de 53](seis.md) seguidas del hueco.

| Hueco en 54 | 54 | 55 | 56 | 57 | 58 | 59 | 60 | 61 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 30 | 386 527 | 119 798 | 24 750 | 5402 | 724 | 53 | 9 | 0 |
| 36 | 184 777 | 51 346 | 11 345 | 2515 | 391 | 40 | 3 | 0 |
| 42 | 4721 | 1182 | 280 | 49 | 6 | 0 | 0 | 0 |
| 48 | 149 | 42 | 23 | 0 | 0 | 0 | 0 | 0 |
| 54 | 198 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |

Cada fila de la tabla cuenta las clases que contienen su recorte o el inverso. En 59 se reúnen las [93 clases](../experiments/huecos59.txt). Desde 59 las ampliaciones por ambos extremos cubren todas las listas con un hueco. Siempre se puede retirar un extremo distinto del hueco. En longitud 60 hay dos clases comunes a los recortes de 30 y 36. La unión tiene $9+3-2=10$ clases. Al pasar a 61 no queda ninguna. Una lista mayor se puede recortar conservando el hueco hasta longitud 61.

## Cuándo se necesitan seis o siete

Los 93 ejemplos de 59 y los diez de 60 usan los seis colores. La enumeración permitía usar menos, así que, por exhaustividad, los índices siguientes son exactamente los que dejan el mínimo en seis.

| Longitud | Posiciones que admiten seis colores, contadas desde 1 |
|---|---|
| 59 | Todas las de 19 a 41, ambas incluidas |
| 60 | 23, 25, 27, 28, 30, 31, 33, 34, 36, 38 |

En los demás casos de estas dos longitudes, y en todos los de 61 a 79, se necesitan siete. La cota superior se obtiene restringiendo al intervalo de longitud $n$ la [lista de 79 que evita el punto $t$](omisiones.md). Aplicar la inversión después de restringir, con la longitud equivocada, podría cambiar el punto omitido.

## Rellenar el hueco con un color exclusivo

En cada lista con hueco, sustituimos el punto por 6 y probamos las filas que se habían quitado. Toda lista con un color solitario se obtiene así, pues retirar su única aparición deja a lo sumo seis colores. En 60 ninguna de las diez clases pasa. Si la lista fuera más larga se podría recortar a 60 conservando la marca. En 59 quedan las siguientes cinco clases.

```text
01123244500242032564551323114021354405325233010212455040341
01210034321251355400621003432125135540342100313214543552024
01210034321251355400621003432125135540342100313214543552054
01213304021251055433621330402125105543042133010214540552324
01213304021251055433621330402125105543042133010214540552354
```

La primera tiene la marca en 19 y las demás en 21. En ninguno de los $5\cdot2\cdot7=70$ intentos de ampliación se conservan todas las filas. Esto incluye usar de nuevo el color aislado, como se permite en el [problema con una marca dentro de un tramo](marca.md).

En una lista de 60 ningún color puede faltar. De faltar uno, se lo daríamos a la primera posición. Un color nuevo solo puede aumentar o conservar el número de colores de las filas que pasan por ella. Obtendríamos un color solitario, ya excluido. En consecuencia en todo tramo de 60 cada color aparece al menos dos veces. Un tramo de 59 dentro de una lista más larga está contenido en uno de 60. Tiene por tanto cada color al menos una vez. Si alguno apareciera solo una vez, el tramo sería una de las cinco clases anteriores y no podría tener ni una posición vecina. Contradicción.

## Verificación

[Ausencias.lean](../lean/Erdos160/Ausencias.lean) comprueba un testigo de 59 con marca, la imposibilidad de ampliar las cinco listas marcadas y los fallos de las diez listas de 60 con hueco en ambas orientaciones. La [cota inferior para siete](../lean/Erdos160/Hueco.lean) y la [deducción sobre dos apariciones](../lean/Erdos160/Solitario.lean) se aplican bajo hipótesis de cobertura explícitas. La clasificación completa de huecos en 59 y las dos tablas de mínimos dependen de la enumeración externa. [Controles y revisión](../review/2026-12-20-ausencias.md).
