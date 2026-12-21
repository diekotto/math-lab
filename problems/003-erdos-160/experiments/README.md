# Comprobaciones de la partida 003

Desde `problems/003-erdos-160`. Node 24.17.0, Apple Clang 21.0.0 con C++20, Python 3.9.6 para generar plantillas y Python 3.13.18 con python-sat 1.9.dev27 para CaDiCaL 3.0.0. Las comprobaciones en C++ conservan las aserciones. Cada ejecutable trabaja en serie.

## Listas y extremos

```bash
set -euo pipefail
node experiments/extremos.mjs
dir=$(mktemp -d)
for programa in buscar componente distancia contrastar-distancia independiente auditar; do
  c++ -std=c++20 -O3 -Wall -Wextra "experiments/$programa.cpp" -o "$dir/$programa"
done
A=$(sed -n '1p' experiments/finalistas.txt)
B=$(sed -n '2p' experiments/finalistas.txt)
{
  "$dir/buscar" 7731812476877203486 1 700000 1 1733
  "$dir/buscar" 8397319939506881013 1 700000 1 8191
  "$dir/buscar" 5135926768719776451 1 700000 1 8191 0 0 6 8
} | node experiments/contraste.mjs
```

[El verificador](verificar.mjs) admite una lista como argumento de línea de comandos. Exige 79 cifras de 0 a 6 y sale con error ante cualquier fallo. [Los controles](extremos.mjs) comprueban las listas de referencia, la extensión de 77 a 78, los 56 intentos de alargar las cuatro variantes de 78 y la [descomposición por extremos](../proofs/extremos.md). Las dos primeras listas del archivo son A y B. La tercera difiere de A solo en la posición 72 tras renombrar. Las 110 restantes tienen dos fallos y están ordenadas lexicográficamente.

## Recorridos exactos

Cada bloque presupone las variables y los binarios del anterior. Las cifras de tiempos son mediciones locales orientativas. Ejecutar solo el cálculo que se quiera contrastar.

```bash
# Unos 41 s. Debe haber 89 histogramas, 24 casos ya cubiertos y ninguna solución.
"$dir/componente" 5 < experiments/finalistas.txt > "$dir/componentes"
awk '/histograma/{s+=$1; n++} /Ya cubierta/{m++} END{print n,m,s}' "$dir/componentes"
# Recuento alternativo de A y B, unos 40 s en total.
node --single-threaded experiments/caminos.mjs 5 "$A"
node --single-threaded experiments/caminos.mjs 5 "$B"
# Radios completos de A a H. Unos seis minutos de reloj en total.
for programa in distancia contrastar-distancia; do
  for clave in casi otra consecutiva desplazada invertida salto18 salto17 salto7; do
    lista=$(python3 -c 'import json, sys; print(json.load(open("experiments/casos.json"))[sys.argv[1]])' "$clave")
    "$dir/$programa" 17 "$lista"
  done
done
```

Para los controles de distancia, tomar como P la cadena `publicada` de [casos.json](casos.json). Pasar como argumentos el radio, la lista y `8`. Con radio cero debe aceptar `7P` y rechazar `0P`. Con radio uno debe reparar `0P`. Con dos debe reparar también `0P` tras sustituir el primer dígito de P por 1. Las dos reparaciones pueden ser diferentes. [Alcance de las exclusiones](../proofs/un-fallo.md).

## Plantillas

```bash
python3 experiments/plantillas.py 2 | LC_ALL=C sort -u > "$dir/plantillas"
for lista in casi otra; do
  python3 experiments/plantillas.py "$lista" 2
  python3 experiments/plantillas.py ventanas "$lista" 26
  python3 experiments/plantillas.py separar "$lista" 0
done >> "$dir/plantillas"
wc -l "$dir/plantillas"
"$dir/independiente" "$dir/plantillas"
"$dir/auditar" < "$dir/plantillas"
python3 experiments/plantillas.py separar publicada 0 > "$dir/positivo"
"$dir/independiente" "$dir/positivo" 8
"$dir/auditar" 8 < "$dir/positivo"
```

El [generador](plantillas.py) usa puntos para posiciones libres, dígitos para colores fijos y A o B para dominios de tres o cuatro colores. Ambos ejecutables paran ante una solución. Con siete colores se esperan 6047 exclusiones. Con ocho debe aparecer una lista. La [justificación de las podas](../proofs/plantillas.md) es parte de la comprobación.

El modelo SAT es un contraste independiente al fijar **tres** colores, no una prueba de imposibilidad para siete colores sin restricciones. El primer comando compara el modelo con 10 681 asignaciones y comprueba los saltos de 12 a 13 y de 22 a 23. El segundo limita a 30 000 los conflictos por caso. Un caso pendiente no cuenta como exclusión.

```bash
../../.venv/bin/python experiments/modelo.py
../../.venv/bin/python experiments/reparar.py 3 30000
```

## Búsquedas heurísticas

[buscar.cpp](buscar.cpp) toma semilla de 64 bits, repeticiones y pasos, seguidos de tres pares opcionales. Se elige entre mover solo sobre fallos o en toda la lista, junto con el periodo de ajuste de pesos. Se puede fijar la longitud del prefijo reflejado y el número de transposiciones. El último par fija el plazo mínimo de veto de un movimiento inverso y el número de duraciones posibles. Por defecto son 0 y 257, 0 y 0, 5 y 10. Los extremos de la mejor candidata se optimizan aparte, pudiendo romper el reflejo. Cada línea de salida da la semilla al inicio de esa repetición, su mínimo y su lista.

El buscador alterna recálculos directos con actualizaciones incrementales. Cada cambio actualiza los costes de los otros tres puntos de cada progresión afectada. Las sumas están empaquetadas en siete bytes. El código comprueba que tres veces el grado de cada punto cabe en un byte, incluidos los recargos. Al seleccionar un movimiento se descartan costes por encima del mejor mediante el bit alto de cada byte, solo cuando el umbral está entre 0 y 126. Se comprobaron ocho trayectorias idénticas antes y después de esa optimización. Para validar una respuesta solo cuenta el recuento directo.

Las 17 tandas que aportan las 4389 listas se registran aquí para auditoría. No hace falta repetirlas para verificar los resultados. La columna de mínimos indica el número de fallos de la mejor lista de la tanda. Las letras son opciones de compilación. S usa `-DSIN_DESPLAZAR` para las primeras pruebas, R usa `-DREPLICA` y N usa el programa actual sin indicadores. El desplazamiento prueba una extensión por el lado opuesto cuando todos los fallos tocan un extremo.

| Variante | Argumentos | Mínimo | Listas con un fallo | Con dos |
|---|---|---:|---:|---:|
| S | 79001 128 700000 | 2 | 0 | 3 |
| S | 79002 256 700000 | 2 | 0 | 2 |
| S | 79001 96 700000 1 257 | 2 | 0 | 1 |
| S | 79003 128 700000 1 61 | 3 | 0 | 0 |
| S | 79004 180 700000 1 1733 | 1 | 1 | 7 |
| S | 79005 224 700000 1 8191 | 2 | 0 | 12 |
| S | 79006 192 700000 1 700001 | 2 | 0 | 7 |
| S | 79007 512 700000 1 4093 | 2 | 0 | 16 |
| S | 79010 384 700000 1 1733 | 2 | 0 | 7 |
| S | 79008 128 700000 1 1733 0 0 3 6 | 2 | 0 | 2 |
| S | 79009 160 700000 1 1733 0 0 10 14 | 2 | 0 | 2 |
| S | 79103 40 400000 1 1733 79 3 | 6 | 0 | 0 |
| S | 79104 45 400000 1 1733 78 3 | 3 | 0 | 0 |
| R | 79110 420 700000 1 257 | 2 | 0 | 7 |
| N | 79111 480 700000 1 8191 0 0 5 10 | 1 | 1 | 14 |
| N | 79112 512 700000 1 8191 0 0 6 8 | 1 | 1 | 14 |
| N | 79113 504 700000 1 2707 0 0 5 9 | 2 | 0 | 16 |

Para el control ciego de longitud 78 se compiló con `-DCONTROL_78` y se usó `78001 480 700000 1 1733`. Para reproducir la trayectoria conocida, añadir `-DREPLICA` y usar `3343669557280315994 1 700000 1 257`. Contrastar ambas salidas con `node experiments/contraste.mjs 78`. La comparación con la [fuente](../literature.md#qué-aprendemos-de-la-construcción-de-78) es por patrón de igualdades. No todas las tandas son independientes. Los pasos de una trayectoria con espejo pueden mover dos cifras.

Quedan fuera de esas 17 tandas las pruebas breves con semillas 160 y 161, las ocho repeticiones de contraste y los ensayos de 78. Los resultados del buscador son experimentales. El archivo de finalistas permite contrastar los cálculos exactos sin gastar de nuevo el tiempo de descubrimiento.

## Inserciones

En los dos programas de distancia, una entrada de 78 cifras prueba las 79 posiciones de inserción y todos los colores. La cifra nueva se fija y el radio solo cuenta cambios en las 78 antiguas. Para la [cota de 13](../proofs/un-fallo.md#insertar-en-las-cuatro-variantes-de-78), con los binarios del primer bloque, usar estas órdenes en Bash.

```bash
P=$(python3 -c 'import json; print(json.load(open("experiments/casos.json"))["publicada"])')
for programa in distancia contrastar-distancia; do
  "$dir/$programa" 0 "$P" 8
  for c in 0 3; do
    for z in 0 6; do
      "$dir/$programa" 12 "${P:0:3}$c${P:4:73}$z"
    done
  done
done
```

Por separado, las 480 salidas del control ciego de longitud 78 tampoco admitieron inserción con seis retoques. Se comprobó con el primer programa. Para reproducir las entradas se usaron `-DCONTROL_78 -DSIN_DESPLAZAR`, los parámetros del control ciego y la tercera columna de cada salida en orden. El SHA-256 de las listas, una por línea con salto final LF, es `e3620f7c20e0595da7f7202639fadf3c36a9168157a294b2372f3f07487597f1`. No hace falta ese control para verificar la cota sobre las cuatro variantes.

## Exteriores y memoria

Desde la carpeta del problema, con GNU timeout (`gtimeout` en este Mac). Cada orden de cálculo tiene su propio límite de reloj y un margen de dos segundos para interrumpirla. En la ejecución de referencia tardaron unos 25 s, 2 s y 5 s respectivamente.

```bash
set -euo pipefail
dir=$(mktemp -d)
for programa in contrastar-huecos exteriores; do
  c++ -std=c++20 -O3 -Wall -Wextra "experiments/$programa.cpp" -o "$dir/$programa"
done
P=$(python3 -c 'import json; print(json.load(open("experiments/casos.json"))["publicada"])')
gtimeout -k 2 80 "$dir/contrastar-huecos" "$P"
gtimeout -k 2 80 "$dir/exteriores" 4 < experiments/finalistas.txt > "$dir/cpp"
gtimeout -k 2 80 node --single-threaded experiments/revisar-exteriores.mjs > "$dir/js"
diff -u "$dir/cpp" "$dir/js"
cat "$dir/cpp"
```

El [contraste pequeño](contrastar-huecos.cpp) usa posiciones congruentes con 1 módulo 5. Enumera todos los exteriores, compara cada dominio con el recuento directo y prueba las completaciones en orden lexicográfico hasta acertar o agotarlas. «Internos» cuenta exteriores con todos los dominios no vacíos que fallan por la progresión de la columna. Para los dos controles positivos de 78 y 79 usa el paso 13.

| Longitud | Colores | Exteriores ensayados | Pasan las filas de fuera | Admiten completación | Internos |
|---:|---:|---:|---:|---:|---:|
| 11 | 3 | 6561 | 720 | 18 | 0 |
| 16 | 3 | 531 441 | 6864 | 0 | 0 |
| 16 | 4 | 16 777 216 | 1 712 736 | 38 808 | 45 792 |

Los dos recorridos de 79 imprimen el número de línea, los exteriores visitados, la máxima distancia al inicio y el histograma de bloqueos de cero a cuatro. [Alcance de la exclusión y tabla](../proofs/columna.md#caminos-en-las-72-posiciones). Un corte de tiempo no certifica el recorrido interrumpido.

## Buscar con una columna libre o un punto omitido

Dos opciones de [buscar.cpp](buscar.cpp) se añaden después del periodo de ajuste de pesos. Se pueden añadir al final los dos parámetros de duración del veto.

- `libre` cambia una posición exterior y vuelve a elegir los siete puntos de la columna minimizando los cruces con los pesos del recorrido. La búsqueda omite temporalmente las filas internas. Para guardar una mejora usa la cota sin pesos de las filas exteriores más el mínimo de cada hueco. Al explorar las opciones, sustituye ese mínimo por el coste de la opción y suma las filas internas que terminan ahí. Estas correcciones nunca son negativas. Si las filas exteriores ya pasan, [la caché de ternas](huecos.h) calcula los dominios y se prueban las cinco filas internas. Solo la lista completa cuenta para el resultado.
- `sin t` suprime las filas que tocan la posición `t` de 1 a 79 y conserva las demás en sus coordenadas originales. La columna central de la salida cuenta **solo fallos que evitan t**. Al encontrar cero, el dígito en el hueco sigue siendo arbitrario. Antes de guardar el certificado probamos sus siete valores.

La comprobación de las [omisiones](../proofs/omisiones.md) solo necesita el primer comando y, para la prueba formal, Lake. Los demás son ensayos de búsqueda independientes y opcionales. En Bash desde la carpeta del problema, con GNU timeout, se pueden repetir así.

```bash
set -euo pipefail
node experiments/omisiones.mjs
dir=$(mktemp -d)
c++ -O3 -std=c++20 -Wall -Wextra experiments/buscar.cpp -o "$dir/buscar"
c++ -O3 -std=c++20 -Wall -Wextra -DCONTROL_78 experiments/buscar.cpp -o "$dir/menor"
gtimeout -k 2 65 "$dir/menor" 78681 112 700000 1 1733 libre | node experiments/contraste.mjs 78
gtimeout -k 2 96 "$dir/buscar" 79701 210 700000 1 8191 libre 6 8 | node experiments/contraste.mjs
gtimeout -k 2 5 "$dir/buscar" 17200051113540838412 1 700000 1 8191 sin 13
gtimeout -k 2 5 "$dir/buscar" 476701915476625126 1 700000 1 8191 sin 6
gtimeout -k 2 5 "$dir/buscar" 5281127765355939527 1 700000 1 8191 sin 9
```

La tercera semilla de omisiones deja dos fallos que evitan el 9. Ambos contienen el 11. Las tres proceden de buscar `7902000+t` como semilla, hasta 384 recorridos de 700 000 pasos, modo 1, periodo 8191 y `sin t`, en orden 13, 9, 5, 10, 4, 11 y 6. El conjunto consumió 436 s de reloj. Se revisó cada salida contando directamente los fallos que evitaban el punto omitido. El repertorio inicial se obtuvo también probando todas las intersecciones de filas fallidas y reparaciones por conflictos de hasta cinco sustituciones sobre listas anteriores. Los certificados conservan las cifras y se verifican sin repetir la búsqueda.

En modo libre, el control de 78 dejó como mínimo dos fallos en 112 ensayos. La prueba de 79 dio cinco listas con dos fallos, 34 con tres, 121 con cuatro y 50 con cinco. Se comprobaron los 210 resultados de forma independiente. La caché respondió a 30 916 consultas de 72 863. Estas últimas corresponden a 10 409 visitas con las 684 filas exteriores satisfechas y pueden incluir repeticiones.

### Reconstruir los extremos

Para recuperar el certificado del hueco 4 conservamos los 31 colores centrales de una búsqueda que omitía el 6. En [independiente.cpp](independiente.cpp) un punto `.` puede recibir cualquier color y un guion `-` elimina el punto y todas sus filas. Se prueba el resto con [propagación de parejas](../proofs/plantillas.md#comprobación-por-dominios). Con el directorio y el binario del bloque anterior se puede repetir así.

```bash
c++ -O3 -std=c++20 -Wall -Wextra experiments/independiente.cpp -o "$dir/completar"
gtimeout -k 2 5 "$dir/buscar" 3610874390936425458 1 700000 1 8191 sin 6 |
  awk '{print "...-...................." substr($3,25,31) "........................"}' > "$dir/tramo"
gtimeout -k 2 10 "$dir/completar" "$dir/tramo"
```

La lista resultante se guardó sustituyendo el guion por 4, una de las elecciones con menos fallos. Fallan únicamente las filas $(3,4,5,6)$, $(4,8,12,16)$ y $(4,10,16,22)$.

Con `-DTRAMOS`, el buscador escribe en la salida de error las posiciones 27 a 53, la semilla del recorrido y el paso. Conserva cada tramo literal una vez por ejecución. Lo anota cuando quedan a lo sumo cuatro fallos o cuando ajustar los extremos produce una mejora de a lo sumo cuatro fallos. Las semillas siguientes reproducen los tres casos que faltaban hasta inversión sin repetir la exploración.

```bash
c++ -DTRAMOS -std=c++20 -O3 -Wall -Wextra experiments/buscar.cpp -o "$dir/tramos"
gtimeout -k 2 5 "$dir/buscar" 39173896056676220 1 700000 1 4093 sin 10 5 10
gtimeout -k 2 5 "$dir/tramos" 11977183503701064714 1 700000 1 4093 sin 9 5 10 2>"$dir/t5"
gtimeout -k 2 5 "$dir/tramos" 14461661033983967361 1 700000 1 4093 sin 9 5 10 2>"$dir/t9"
awk '$3==629291 {print "....-....................." $1 ".........................."}' "$dir/t5" > "$dir/p5"
awk '$3==531759 {print "........-.................." substr($1,1,25) "..........................."}' "$dir/t9" > "$dir/p9"
gtimeout -k 2 10 "$dir/completar" "$dir/p5"
gtimeout -k 2 10 "$dir/completar" "$dir/p9"
```

En las listas guardadas, los huecos 10, 5 y 9 llevan respectivamente 0, 4 y 0. La búsqueda para 10 obtuvo directamente una lista válida sin ese punto. Para 5 sirvió el centro de un recorrido sin el 9. Para 9 se desplazaron sus primeras 25 cifras del centro una posición a la derecha, hasta 28 a 52.

**Exploración inicial.** Un prototipo alternó los recorridos con el completador, para 79 y para las omisiones aún pendientes con sus inversiones. Se eligió `2026122000+t` para $t=10,5,9$ con 700 000 pasos, modo 1, periodo 4093 y veto 5, 10. Fueron 690, 1200 y 1200 recorridos, en 683 s de reloj en total. De 21 578 408 visitas quedaron 173 702 tramos por tratar. Puede haber duplicados entre ensayos y tras vaciar la memoria del prototipo a los 75 000 tramos. La versión conservada los recuerda durante la ejecución completa. Después se ensayaron desplazamientos del centro de 25 cifras, con todas las posiciones y sin 9 o 71, hasta localizar el ejemplo. Se probaron 543 267 plantillas en 107 s. Ninguno de estos recuentos se usa como prueba de cobertura.

### Centros sin omitir puntos

En 79 sin huecos, cada tramo de 27 cifras da siete tramos de 21 que fijamos en las posiciones 30 a 50. El resto de la lista queda libre.

```bash
gtimeout -k 2 180 "$dir/tramos" 799120 422 700000 1 4093 0 0 6 8 2>"$dir/centros" |
  node experiments/contraste.mjs
awk 'length($1)==27 {
  s=sprintf("%29s",""); gsub(/ /,".",s)
  for (i=1;i<=7;i++) print s substr($1,i,21) s
}' "$dir/centros" | LC_ALL=C sort -u > "$dir/centros21"
gtimeout -k 2 300 "$dir/completar" "$dir/centros21"
```

Los 422 mínimos fueron 13 de dos fallos, 138 de tres, 254 de cuatro y 17 de cinco. Se guardaron 2750 tramos de 27. Después de quitar duplicados quedaron 16 928 plantillas sin solución en 147 682 388 nodos. El ensayo consumió 87 s para construir las listas y 108 s para completar sus centros. Es un resultado experimental sobre las plantillas obtenidas.

## Desplazar una ventana

La opción `desde` de [buscar.cpp](buscar.cpp) empieza en una lista dada y sustituye los puntos por colores aleatorios. Todas las posiciones pueden cambiar durante el recorrido. Este ejemplo reconstruye F a partir de una de las salidas antiguas de tres fallos.

```bash
set -euo pipefail
dir=$(mktemp -d)
c++ -std=c++20 -O3 -Wall -Wextra experiments/buscar.cpp -o "$dir/buscar"
W=$("$dir/buscar" 2034949123725622617 1 700000 1 4093 | cut -d' ' -f3)
"$dir/buscar" 9770360251812711025 1 2500 1 523 desde "${W:3}..." | node experiments/contraste.mjs
```

En la exploración se desplazaron 7200 inicios, de una a seis posiciones en ambos sentidos, con 2500 pasos por intento y periodo 523. Se eligió una lista por patrón central de 53 dígitos, salvo renombrado e inversión. De 86 400 intentos, nueve llegaron a un fallo y ninguno a cero. La reproducción de F solo requiere el recorrido indicado, con la semilla al inicio de ese intento. El conjunto consumió 65,5 s de reloj.

## Cotas por ponderación

Los dos controles del [certificado](../proofs/subfamilias.md) requieren únicamente Node y Python estándar con aserciones. Ambos toman los enteros del mismo [archivo de datos](../lean/Erdos160/Subfamilias.lean). El primero compara también las excepciones. El segundo ignora esas claves y vuelve a generar los fallos por salto y comienzo.

```bash
node experiments/subfamilias.mjs
python3 experiments/revisar-pesos.py
```

**Cómo se buscaron los pesos.** A las salidas de 79 se añadieron listas con un punto omitido al probar sus siete reposiciones, desplazamientos de ventanas, recoloraciones locales y listas intermedias de pocos fallos. Para la búsqueda lineal, un representante y su inversa llevan el mismo peso. Hay 507 clases de filas salvo inversión. Cada fallo en una fila no fija aporta una unidad a su clase. Cada fallo en una fija aporta dos. Las columnas con los mismos coeficientes pueden compartir un representante. Omitir el factor dos en las fijas produjo un cálculo preliminar incorrecto que se descartó al recalcular las 1001 cargas.

El programa lineal maximiza dos veces la suma de pesos no negativos, con carga máxima uno por clase. Los precios del dual orientaron qué filas penalizar más en nuevas búsquedas, como en el [trabajo sobre 78](../literature.md#quitar-posiciones). En el último ensayo se usaron 27 977 centros, cuatro perturbaciones en cada sentido, 2100 pasos, periodo 557 y semilla 512120. Se registraron las visitas con hasta dos fallos y los mínimos de hasta tres. Las 232 954 columnas distintas de los ensayos combinados dieron 388 pesos positivos al truncar en escala $10^9$. Pasar a escala 250 redondeando hacia abajo y quitar los ceros dejó 384 registros. Las cifras se refieren al descubrimiento. El [certificado](../lean/Erdos160/Subfamilias.lean) contiene todo lo necesario para comprobar el resultado sin retener el historial de candidatos.

**Contraste opcional.** [ponderar.py](ponderar.py) acepta una lista por línea y toma el último campo. Para repetir la optimización solo sobre los 384 representantes elegidos con Python 3.13 y SciPy 1.18.1, ejecutar desde esta carpeta de la partida en Bash. El resultado puede variar con el método numérico. La última orden exige con enteros la garantía de 451. En el ensayo local dio $W=451\,997\,385\,574$ y $B=10^9$.

```bash
set -euo pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 -c 'import re; print("\n".join(x.zfill(79) for x in re.findall(r"⟨\d+, (\d+),", open("lean/Erdos160/Subfamilias.lean").read())))' |
  ../../.venv/bin/python experiments/ponderar.py |
  python3 experiments/revisar-pesos.py -
```

## Reparar ventanas de 78

Las [183 entradas guardadas](ventanas78.txt) llevan la semilla al inicio del intento y la palabra inicial de 78 posiciones. Un punto representa un color elegido por el generador. Se conservan las entradas que reproducen las 183 listas distintas de un fallo utilizadas en [la prueba](../proofs/plantillas.md#ventanas-de-78-con-un-fallo). Las repeticiones de la exploración no intervienen.

```bash
set -euo pipefail
dir=$(mktemp -d)
c++ -std=c++20 -O3 -Wall -Wextra -DCONTROL_78 experiments/buscar.cpp -o "$dir/b78"
while read -r semilla inicio; do
  "$dir/b78" "$semilla" 1 2800 1 673 desde "$inicio"
done < experiments/ventanas78.txt > "$dir/listas"
node experiments/ventanas78.mjs 78 < "$dir/listas" > "$dir/cortas"
node experiments/ventanas78.mjs 79 < "$dir/listas" > "$dir/largas"

c++ -std=c++20 -O3 -Wall -Wextra experiments/independiente.cpp -o "$dir/completar"
gtimeout -k 2 300 "$dir/completar" "$dir/cortas"
sed 's/constexpr int N = 79;/constexpr int N = 78;/' experiments/auditar.cpp > "$dir/a78.cpp"
c++ -std=c++20 -O3 -Wall -Wextra "$dir/a78.cpp" -o "$dir/a78"
cut -c1-78 "$dir/cortas" | gtimeout -k 2 300 "$dir/a78"
c++ -std=c++20 -O3 -Wall -Wextra experiments/auditar.cpp -o "$dir/a79"
gtimeout -k 2 600 "$dir/a79" < "$dir/largas"
```

[El generador](ventanas78.mjs) verifica directamente cada fallo, normaliza los nombres de izquierda a derecha y elimina duplicados. Para 78 posiciones se omite la última en el primer programa y se cambia únicamente la longitud en el segundo. Para 79 se permite cualquier color en la última posición. Se esperan 2278 plantillas sin solución en las dos primeras enumeraciones y 4556 en la última. Una interrupción deja la enumeración pendiente.

## Simetrías afines

Desde la carpeta del problema. Python estándar 3.9 o posterior y C++20. Las dos ejecuciones son independientes. Detenerse si un programa devuelve una candidata de 78 o 79 cifras. El último comando rechaza una salida incompleta. Los tres archivos de datos intermedios se pueden descartar tras la verificación.

```bash
set -euo pipefail
dir=$(mktemp -d)
python3 experiments/afines.py > "$dir/casos"
for programa in afines contrastar-afines; do
  c++ -std=c++20 -Wall -Wextra -O3 "experiments/$programa.cpp" -o "$dir/$programa"
  gtimeout -k 2 1200 "$dir/$programa" < "$dir/casos" > "$dir/$programa.txt"
  if grep -E '^[0-6]{78,79}$' "$dir/$programa.txt"; then exit 1; fi
done
python3 experiments/afines.py "$dir/afines.txt" "$dir/contrastar-afines.txt"
```

[El controlador](afines.py) escribe por línea el número de posiciones, el orden, el multiplicador, la traslación, la cantidad de ciclos no triviales de colores y el módulo. Para 25 controles de 7 a 13 posiciones compara las particiones con una enumeración directa de todos los colores de cada órbita. Comprueba también que las 280 instancias grandes, junto con sus inversas y conjugadas por la inversión del intervalo, cubren las 790 combinaciones de orden dos o tres en 79. Se añaden tres instancias sobre los residuos no nulos. [Reducción y podas](../proofs/afines.md).

Los umbrales de 14 y 15 en los desempates eligen si empezar cerca del centro fijo o lejos de él. Lo único que cambia es el orden. Las aserciones deben estar activas tanto en Python como en C++.

## Residuos de salto dos y tres

Desde la carpeta del problema. Se conserva uno de los [cinco conjuntos de posiciones](../proofs/plantillas.md#conservar-un-residuo) por plantilla. El segundo parámetro de `fases.py` indica cuántos términos se liberan en cada extremo del residuo elegido. Ambos recorridos deben descartar 449 y 724 plantillas respectivamente. Una salida de 79 cifras debe verificarse de inmediato.

```bash
set -euo pipefail
dir=$(mktemp -d)
python3 experiments/fases.py 2 7 > "$dir/2"
python3 experiments/fases.py 3 0 > "$dir/3"
c++ -O3 -std=c++20 experiments/independiente.cpp -o "$dir/i"
c++ -O3 -std=c++20 experiments/auditar.cpp -o "$dir/a"
for salto in 2 3; do
  gtimeout -k 2 300 "$dir/i" "$dir/$salto"
  gtimeout -k 2 300 "$dir/a" < "$dir/$salto"
done
```

Como control positivo se puede tomar la palabra `7` seguida de la lista publicada de 78, conservar solo los índices de uno de los conjuntos y pasar 8 como último argumento a ambos programas. Se debe obtener una palabra válida con ocho colores. Con el `7` al final y fijando todos los impares, la fila $(7,31,55,79)$ ya impide completar la plantilla.

## Conjuntos de un color

Desde la carpeta del problema. El primer paso calcula las dos [clasificaciones](../proofs/clases.md), las compara y comprueba los 59 testigos de ocho colores. No necesita resolver de nuevo sus extensiones. Los comandos presuponen Python 3.9 o posterior y C++20 con enteros sin signo de 128 bits.

```bash
set -euo pipefail
dir=$(mktemp -d)
for programa in soportes contrastar-soportes; do
  c++ -std=c++20 -Wall -Wextra -O3 "experiments/$programa.cpp" -o "$dir/$programa"
done
gtimeout -k 2 300 python3 experiments/soportes.py "$dir/soportes" "$dir/contrastar-soportes" \
  experiments/soportes8.txt > "$dir/grandes"
wc -l "$dir/grandes"
```

El [controlador](soportes.py) contrasta también con fuerza bruta en cinco casos pequeños y verifica que todo punto externo está bloqueado por una pareja elegida. Exige 44 y 118 conjuntos, respectivamente, y escribe los 59 representantes en orden lexicográfico. Cada línea fija 17 posiciones del color 6 y deja puntos en las demás casillas.

Para reconstruir los testigos de ocho se compiló [independiente.cpp](independiente.cpp) y se pasó por separado cada línea al programa con argumento final 8. Para una sola línea se puede guardar en un archivo `caso` y ejecutar `"$dir/independiente" caso 8` una vez compilado el binario en ese directorio.

## Redistribuir una paleta

Desde `experiments/`. Se examinan todas las redistribuciones de tres colores, con hasta dos filas fallidas entre pasos. El tercer argumento limita las listas procesadas en la cola. Si se alcanza el tope con trabajo pendiente, el programa devuelve código 2. Si el primer número de una línea es cero, comprobar la lista con `verificar.mjs` y detener la búsqueda.

```bash
set -euo pipefail
dir=$(mktemp -d)
c++ -O3 -std=c++20 -Wall -Wextra paletas.cpp -o "$dir/mover"
python3 -c 'from fases import entradas; print(*entradas(), sep="\n")' > "$dir/entradas"
for fuente in finalistas.txt "$dir/entradas"; do
  gtimeout -k 2 120 "$dir/mover" 3 2 6000 < "$fuente" > "$dir/salidas"
  node revisar-paletas.mjs < "$dir/salidas"
done
```

[El buscador](paletas.cpp) filtra las entradas por el límite de fallos. Guarda cada reparto una vez salvo inversión y renombrado. Para cada terna de etiquetas sustituye sus posiciones por puntos y normaliza los nombres restantes. Si esa plantilla se ha procesado antes se reutiliza el hecho de que todas sus salidas se han añadido ya a la cola. Se usan cadenas completas como claves, sin descartar por coincidencia de una huella.

En una fila parcial hacen falta $3-v$ colores nuevos si los puntos fijos tienen $v$ colores. Si hay menos huecos, el fallo es inevitable. Si basta uno y hay al menos un hueco, la fila se cumple porque la paleta libre es disjunta. Quedan restricciones que exigen dos colores en dos o tres puntos, o tres colores en cuatro. Al quedar un solo hueco en una de ellas se carga a cada opción de ese punto el coste de la fila. Así se cuenta una sola vez. La suma de los costes mínimos por punto da una cota inferior. La elección del próximo hueco solo afecta al orden. Se prueba un único color nuevo por rama porque son intercambiables los nombres que aún no se han usado.

El [recuento por extremos](revisar-paletas.mjs) examina cada salida y cuenta los conjuntos de fallos al incluir las inversiones. En las dos ejecuciones se obtienen respectivamente 1499 y 2973 repartos. El control de las salidas no acredita la exhaustividad del recorrido.

## Grupos de tamaño impar

El [archivo](ternas.txt) contiene el peso decimal seguido de una cantidad impar de palabras de 79 cifras por línea. Los controles se ejecutan desde la carpeta del problema sin dependencias externas.

```bash
node experiments/ternas.mjs
python3 experiments/revisar-ternas.py
```

Deben dar demanda 564 714 616 y carga máxima 1 000 000. [Argumento](../proofs/ternas.md). Sin argumentos, Python reconstruye además los datos de [Lean](../lean/Erdos160/Ternas.lean) y exige igualdad textual. Usa el código $100d+a$ para la fila de comienzo $a$ y paso $d$. Al pasarle un archivo de prueba omite solo el cotejo con Lean. Se usan aserciones de Python, por lo que hay que ejecutarlo sin `-O`.

**Controles negativos.** Sobre copias separadas se duplicó el primer peso, se sustituyó el primer grupo por tres copias de la misma palabra, se introdujo una cifra 8, se truncó una palabra, se cambió un peso a −1, se hizo de tamaño dos el primer grupo y se sustituyó la tercera palabra de la línea 104 por la primera. El último cambio deja tres fallos en una misma fila del grupo. Ambos verificadores rechazaron los siete casos. Aumentar en una unidad el primer peso sí conserva la desigualdad estricta y los dos lo admitieron.

**Procedencia.** Se añadió a las redistribuciones la colección de listas obtenidas por desplazamiento, ampliación y desempate por parejas. Después se incorporaron los [testigos de centros y omisiones](../journal.md#20-de-diciembre-de-2026--de-79-a-80-y-vuelta). La versión de 514 incorpora también los [recorridos por cambios y desplazamientos](#cambios-y-desplazamientos). La de 518 incluye [las dos familias de pasos 4 y 11](#dos-familias-de-pasos-4-y-11) y listas que las acompañan. La [de 551](../review/2026-12-21-551.md) llega hasta la familia N y las pruebas con una posición marcada. La [de 554](../review/2026-12-21-554.md) incluye O y P y las listas de la marca móvil. La [de 564](../review/2026-12-21-564.md) añade los ensayos de Q, R, el hueco 4 y los recorridos desde 78. Se agruparon por conjuntos de fallos de hasta cuatro filas y se eliminaron los que contenían otro completo. Se buscaron ternas que se cortasen dos a dos sin intersección común y después recorridos impares más largos. Para estos últimos se representó cada lista por aristas entre subconjuntos disjuntos de sus fallos de tamaño uno o dos. Con precios duales $x$ y $x(S)=\sum_{r\in S}x_r$, la longitud de una arista de $A$ a $B$ con conjunto de fallos $F$ fue $\max(10^{-8},2x(F)-1-x(A)-x(B))$. Se buscaron recorridos cerrados cortos manteniendo la paridad del número de aristas. Se comprobó a continuación la multiplicidad real de cada fila en el grupo y se favorecieron uniones de precio inferior a la demanda.

En la [ponderación](ponderar.py) original cada columna aportaba dos unidades de demanda por unidad de peso al contar ambas orientaciones. Un grupo de tamaño impar $m$ aporta $m+1$ y su columna se forma sobre la unión de sus fallos. Se usó programación lineal en SciPy con `highs-ds`, se multiplicaron los pesos positivos por un millón y se redondearon hacia abajo. La selección de grupos es heurística. Basta el archivo final y las cuentas enteras para auditar el teorema, independientemente de los precios y de la optimalidad del programa lineal.

## Extensiones de las clases de 17

Usar el archivo de 59 representantes de [la clasificación](#conjuntos-de-un-color). Ejecutar cada buscador por separado. Ambos deben indicar 59 plantillas sin solución. Una interrupción deja pendiente esa comprobación.

```bash
c++ -O3 -std=c++20 experiments/independiente.cpp -o "$dir/independiente"
c++ -O3 -std=c++20 experiments/auditar.cpp -o "$dir/auditar"
gtimeout -k 2 1380 "$dir/independiente" "$dir/grandes"
gtimeout -k 2 1450 "$dir/auditar" < "$dir/grandes"
```

[Prueba de cobertura](../proofs/clases.md#con-siete-colores). Ambos permiten también el color 6 fuera de sus 17 posiciones declaradas. Con 8 como último argumento, los dos devolvieron una solución válida con la primera plantilla.

## Ventanas de 60

Desde la carpeta del problema ejecutar `gtimeout -k 2 335 node --single-threaded experiments/ventanas60.mjs`. Necesita Node 24, un compilador C++20 y espacio temporal para los binarios. Los dos programas de reflexión se llaman por separado para cada par de longitud y número de intercambios. Se comparan conjuntos completos, tras normalizar cada partición. No se guardan las listas generadas.

El [controlador](ventanas60.mjs) reproduce el máximo de 22 con cuatro colores y comprueba las ventanas de las tres listas conocidas de 76 a 78. El [recorrido directo](desplazamientos.cpp) imprime un testigo por tipo de permutación que admita alguno. Solo hay una salida positiva en los 285 casos. Para la inversión se verifican cada fila y la simetría de cada palabra del primer enumerador y se comprueba que usa los siete colores. Se recorre cada prolongación de cada representante, añadiendo primero por la derecha y luego por la izquierda. Los totales esperados figuran en la [prueba](../proofs/ventanas60.md).

## Círculos y bloques dobles

Los tres comandos parten de la carpeta de la partida. Se usó Python 3.13.18 sin desactivar aserciones. Solo el segundo necesita python-sat 1.9.dev27 con CaDiCaL 3.0.0. El tercero compila los tres programas en un directorio temporal con Apple Clang 21 y C++20. Necesita unos 400 MB de espacio temporal.

```bash
set -euo pipefail
gtimeout -k 2 38 ../../.venv/bin/python experiments/ciclos.py
gtimeout -k 2 140 ../../.venv/bin/python experiments/contrastar-ciclos.py
gtimeout -k 3 620 ../../.venv/bin/python experiments/dobles.py
```

[El primer recorrido](ciclos.py) imprime para cada orden impar de 1 a 23 el número de órbitas afines, las particiones y el desglose por número de colores. De 25 a 79 imprime el umbral de frecuencia, el número de representantes y el de clases en todas sus orientaciones. Las 40 raíces son representantes de clases grandes, no particiones completas.

[El control SAT](contrastar-ciclos.py) reconstruye las restricciones sobre dos copias y busca clases omitidas y extensiones no contempladas. En 21 y 23 comprueba primero las listas de las órbitas conocidas. [El control de extensiones](dobles.py) coteja con [C++](dobles.cpp) las 479 033 particiones de los órdenes pequeños, comprueba los 72 términos y contrasta las 9 321 512 colocaciones hasta el centro. La opción de compilación `-DCONTROL_73` fija en 73 la longitud del segundo enumerador. El primero recibe 79 posiciones con seis guiones finales. El control positivo utiliza el prefijo de 72 cifras de la lista válida de 78 y exige a ambos que lo prolonguen, verificando de nuevo la salida completa. [Prueba y totales](../proofs/ciclos.md).

### El caso de nueve cifras

El [generador](nueve.py) coloca cada bloque de nueve dos veces seguidas, sin nombres nuevos entre copias. Para reproducir la prueba en 73 y sus controles, desde la partida, lanzar por separado las órdenes pertinentes.

```bash
gtimeout -k 2 65 ../../.venv/bin/python experiments/probar-desigualdades.py
gtimeout -k 3 870 ../../.venv/bin/python experiments/nueve.py
gtimeout -k 3 1650 ../../.venv/bin/python experiments/nueve.py --contraste
```

El [control](probar-desigualdades.py) compila con sanitizadores de memoria y comportamiento indefinido. Enumera las $4^7$ plantillas con tres colores más hueco y las $5^8$ con cuatro colores más hueco. Añade 500 muestras con semilla 1709. Verifica cada respuesta positiva por extremos y prueba todas las sustituciones de cada negativa.

La segunda orden emplea [pilas de desigualdades](desigualdades.cpp). La última usa [filas por extremos](independiente.cpp) con `-DCONTROL_73`, que fija 73 posiciones y desempata por el primer dominio mínimo. Ambas deben prolongar correctamente el prefijo publicado, descartar 12 600 plantillas y visitar 1 570 810 236 nodos. Las dos ejecuciones son contrastes del mismo conjunto. El recuento en 79 es redundante una vez excluido 73. Un corte por tiempo deja el recorrido sin verificar.

## Desempate por parejas

Para reproducir G y H desde la carpeta de la partida, se necesita C++20. Se verifica la única fila fallida con el comprobador independiente.

```bash
set -euo pipefail
dir=$(mktemp -d)
c++ -O3 -std=c++20 -Wall -Wextra -DPAREJAS experiments/buscar.cpp -o "$dir/b"
{
  "$dir/b" 4632770162156062294 1 320000 1 4093 0 0 6 8
  "$dir/b" 4093391821686421351 1 3650 1 703 desde \
    356610144534665210136201034322044523552641466031630210065512523465101445303.... \
    6 8 "$(cat experiments/precios7.txt)"
} | node experiments/contraste.mjs
node experiments/extremos.mjs
```

En una jugada sobre una sola posición se minimiza primero el coste de los fallos y los recargos del buscador habitual. Entre los empates se minimiza la variación del número total de parejas iguales, contando cada pareja una vez por cada progresión que la contiene. El parámetro `-DPAREJAS` activa este desempate. Cada coste empaquetado suma a lo sumo tres contribuciones por fila incidente. Se compara su valor incremental con el cálculo completo en cada actualización de recargos y cada 8192 pasos.

En el modo `desde`, un último argumento opcional asigna el recargo mínimo a cada una de las 1001 filas en orden de salto y después de comienzo. Para H, [precios7.txt](precios7.txt) guarda 0, 1 o 2 según se superen cero, uno o los dos umbrales 0,410 y 0,639 del precio dual de la prueba intermedia de 475. Solo hay que reproducir estas cifras enteras. G no usa recargos mínimos. Se conservan las [listas](casos.json) para comprobar las [dieciséis restricciones](../proofs/un-fallo.md) sin búsqueda.

## Diecisiete particiones en 77

Desde la carpeta del problema, en Bash con Python 3.9 o posterior, C++20 y GNU timeout. Los recorridos son independientes. El límite se aplica a cada ejecución. El primer programa compila sus tres enumeradores en una carpeta temporal. El segundo modo solo crea las entradas de 79.

```bash
set -euo pipefail
dir=$(mktemp -d)
gtimeout -k 2 1050 python3 experiments/interiores77.py
python3 experiments/interiores77.py "$dir"
c++ -O3 -std=c++20 -Wall -Wextra -DGRADO experiments/desigualdades.cpp -o "$dir/desigualdades"
c++ -O3 -std=c++20 -Wall -Wextra experiments/independiente.cpp -o "$dir/independiente"
gtimeout -k 2 180 "$dir/desigualdades" 79 7 < "$dir/pares77"
gtimeout -k 2 180 "$dir/independiente" "$dir/pares77"
gtimeout -k 2 1100 "$dir/desigualdades" 79 7 < "$dir/bloques21"
gtimeout -k 2 1530 "$dir/independiente" "$dir/bloques21"
```

[El controlador](interiores77.py) comprueba las 17 listas y las ampliaciones de las listas válidas por sus dos extremos. Con `CONTROL_77` el programa de paletas recorre las plantillas desde 16 listas y se detiene con código 2 si el cierre rebasa 17. En `REPARTOS_77`, A y B representan grupos de 3 y 4 colores, C y D grupos de 2 y 5. Con los símbolos 5, 6 y punto se fijan las dos clases por separado, con los otros cinco colores en cada hueco. Este último caso se contrasta con el programa de paletas. `GRADO` desempata posiciones con el mismo número de candidatos usando el grado y las desigualdades pendientes.

Las dos búsquedas de 79 deben agotar exactamente 668 y 17 051 plantillas. Una solución interrumpiría el recorrido y se imprimiría en su lugar. Véanse la [justificación del cierre](../proofs/interiores77.md) y la [revisión de las cifras](../review/2026-12-20-interiores77.md).

## Cruces de dos listas

Cada orden incluye un control positivo y un recorrido completo. Se ejecutan por separado.

```bash
gtimeout -k 2 1220 python3 -u experiments/cruces.py desigualdades
gtimeout -k 2 1650 python3 -u experiments/cruces.py independiente
```

[El controlador](cruces.py) altera las posiciones alternas de la lista publicada de 78 con semilla 23598. Ninguna de sus dos entradas conserva todas las cifras. Debe recuperar la original al combinarlas en sentido directo con la permutación identidad y el color común 0. En el recorrido por extremos queda un guion final para el punto ausente, cuyas filas se omiten.

Después se cargan las ocho [listas de un fallo](casos.json). Los dos motores usan [el mismo generador](cruces.h) con `-DCRUCES`. Se desactiva la reducción por colores aún sin asignar. Si aparece una solución se imprimen la elección y la lista y se verifican directamente todas las filas. De lo contrario el total debe ser 2 540 160. [Cobertura y recuentos](../proofs/un-fallo.md#cruzar-dos-listas).

## Coste de las plantillas centrales

Desde esta carpeta superior, con Python 3.13.18, ejecutar `gtimeout -k 2 275 python3 -u experiments/coste.py`. El [programa](coste.py) estima el coste de intentar **todos** los centros válidos de longitud impar $k$ en 79, identificando cambios de nombres e inversión. Fijado un centro, el [propagador por desigualdades](desigualdades.cpp) intenta completarlo con siete colores. Se detiene si encuentra una lista válida.

En cada muestra se escribe el centro de izquierda a derecha. Cada cifra se elige uniformemente entre las $s_i$ que conservan las filas ya completas. No tener opción da una contribución de cero. Cada palabra válida $w$ tiene probabilidad $1/P(w)$, con $P(w)=\prod_i s_i$. Si usa $r$ nombres, admite $7!/(7-r)!$ renombrados distintos. Hay que duplicar esa cifra salvo si el patrón de igualdades es invariante al invertir. Llamemos $m(w)$ al tamaño resultante de su clase.

- Para contar centros salvo simetrías se suma $P(w)/m(w)$ en cada muestra completa.
- Para contar nodos se multiplica esa cantidad por los nodos que visita el programa en el representante canónico de $w$.

Se divide por **todos** los intentos, incluidos los que se atascan. Al tomar la esperanza se cancela $P(w)$ y cada clase pesa una vez. No se presupone que los dos sentidos tengan igual probabilidad. El programa utiliza enteros con denominador común $2\cdot7!$ hasta calcular las medias y errores estándar. Con seis posiciones se recorren las $7^6$ palabras, se verifica la validez por fuerza bruta y se coteja la multiplicidad exacta de cada una de las 49 clases mediante las igualdades de los 15 pares.

Los [tiempos extrapolados](../journal.md#20-de-diciembre-de-2026--coste-del-caso-libre) usan segundos por nodo de la muestra. Dependen de la máquina y del orden de ramificación. No incluyen generar todos los representantes ni certificar una exclusión. Las muestras excluyen solo los centros que comprobaron.

## Tramos de paso dos

Cada orden recorre todas las plantillas por separado. Basta Python con biblioteca estándar y C++20.

```bash
gtimeout -k 2 520 python3 -u experiments/paridad76.py desigualdades
gtimeout -k 2 990 python3 -u experiments/paridad76.py independiente
```

[El controlador](paridad76.py) verifica las 145 listas, genera los 736 patrones, contrasta las 3190 terminaciones en 16 192 plantillas y comprueba las ampliaciones hasta 79. Con `-DPARIDAD_76` se conservan todas las hojas, incluida cada aparición de una lista cuando varias plantillas la permiten. No hacen falta los lotes de búsqueda que dieron las listas. [Cobertura y alcance](../proofs/paridad76.md).

## Omisiones en 80

```bash
node --single-threaded experiments/ochenta.mjs
bash paper/verify-80.sh
```

[El primer control](ochenta.mjs) lee las 181 entradas directamente de [Lean](../lean/Erdos160/Ochenta.lean). Cada palabra tiene 80 cifras, con ceros iniciales implícitos. Se comprueban las 1027 progresiones por extremos y se cotejan los índices cubiertos. Una segunda cuenta elige una lista y verifica las filas supervivientes, por comienzo y paso, para cada una de las 82 160 formas de retirar tres puntos. La segunda orden incluye la primera, construye la prueba formal y vuelve a comprobar la exportación. [Alcance](../proofs/ochenta.md) · [Guía de la entrega](../paper/eighty.md).

## Clasificación con seis colores

Desde la carpeta del problema, con Python 3.9 o posterior y un compilador de C++20, ejecutar las siguientes pruebas con aserciones habilitadas. Cada una tiene su propio límite en segundos.

```bash
gtimeout -k 2 15 python3 experiments/seis.py
gtimeout -k 2 360 python3 experiments/seis.py desigualdades
gtimeout -k 2 1450 python3 experiments/seis.py auditar
```

[El controlador](seis.py) lee la tabla de 198 palabras de [Seis.lean](../lean/Erdos160/Seis.lean) y repone los ceros iniciales. Sin argumento verifica las palabras, los recuentos, la tabla por centro y las extensiones con seis y siete colores. Con un argumento compila el motor elegido y compara las salidas completas con el catálogo tras renombrar. Antes reproduce los máximos de 12, 22 y 35 y los contrasta en 12 con las $3^{12}$ listas etiquetadas.

Para el [primer recorrido](desigualdades.cpp) se definen `ENUMERAR` y `GRADO`. Los centros de longitud 11 se construyen también sin usar ese programa, se reducen por inversión y se solicita la lista completa de terminaciones a partir de las 41 218 plantillas. El [segundo](auditar.cpp) define `ENUMERAR` con el valor de la longitud. Parte desde cero, desempata hacia el centro y mantiene los dos sentidos hasta el final. Las dos ejecuciones deben reproducir las 198 particiones, las 99 clases y la [tabla de ampliaciones](../proofs/seis.md). El verificador de ampliaciones solo usa Python estándar. Las comprobaciones de Lean no requieren un compilador de C++.

## Preguntas de igualdad

Desde la carpeta del problema ejecutar `python3 experiments/preguntas.py` con Python 3.9 o posterior. El [programa](preguntas.py) lee las 198 listas de [Seis.lean](../lean/Erdos160/Seis.lean), comprueba todas las rutas del [árbol](../lean/Erdos160/Preguntas.lean) y lo reconstruye con memoria por conjunto de candidatos y profundidad disponible. El orden de desempate es el de las parejas de posiciones en orden lexicográfico. Las 1378 preguntas tienen 698 vectores de respuestas diferentes, incluido el constante falso.

Para las [22 preguntas fijas](../proofs/preguntas.md) se calculan las 198 cadenas de respuestas y se cruzan todas las preguntas permitidas con los 30 grupos del certificado de cota inferior. Las comparaciones elegidas y los grupos están en las definiciones `fijas` y `grupos`. Solo hace falta Python estándar. Las comprobaciones de Lean no requieren Python.

## Cobertura a ciegas

Desde la carpeta del problema ejecutar `gtimeout -k 2 50 python3 experiments/cobertura.py` con Python 3.9 o posterior y C++20. El [controlador](cobertura.py) compila [el buscador](buscar.cpp) con `-DCOBERTURA=53` para seis colores y con `-DCOBERTURA=76 -DPAREJAS` para siete. En este modo cada arranque usa la semilla inicial más el índice desde cero multiplicado por 11 400 714 819 323 198 485, módulo $2^{64}$. Es independiente del número de cambios del arranque anterior. En longitudes de control se continúa tras un acierto. En 79 se para ante el primero. Las compilaciones normales conservan la secuencia de generador original y la parada.

En 53 se hacen 3000 arranques de hasta 2800 cambios por semilla. Se eligen solo posiciones que pertenezcan a alguna fila penalizada, con recálculo de pesos cada 47 cambios y plazo tabú de 2 a 6. Se conservan las listas con hasta dos filas fallidas y se comprueba su puntuación por extremos. Se reducen los centros de 21 cifras por renombrado e inversión y se ejecuta [el completador](desigualdades.cpp) una vez por cada centro. El control coteja las salidas completas con la restricción correspondiente de las [99 clases](../proofs/seis.md). El catálogo no interviene en la búsqueda.

Para reproducir el hallazgo en 76 basta un inicio de 9300 cambios, sin fijar cifras, con semilla 6707463496550579901. Sobre su centro de 28 cifras se comparan las particiones devueltas por los dos [programas de extensión](../proofs/plantillas.md). [Resultados y diferencias entre una muestra y una clasificación](../proofs/paridad76.md#otro-centro-de-76).

## Una marca en 36

Desde la carpeta del problema ejecutar las órdenes con Python 3.9 o posterior, aserciones habilitadas y un compilador C++20. Las dos reproducen el mismo conjunto por métodos diferentes.

```bash
gtimeout -k 2 900 python3 experiments/marca.py desigualdades marca
gtimeout -k 2 1450 python3 experiments/marca.py auditar marca
```

El [controlador](marca.py) usa primero tres colores y un cuarto reservado para la posición 7 de un intervalo de diez. Después usa seis colores y un séptimo reservado para la posición 36 de 53. `MARCA` limita el último color a su único lugar. El primer enumerador lee plantillas y el segundo recibe el número de colores y la posición contada desde 1. Tras verificar la huella y las filas se permiten los siete nombres para las ampliaciones. El control compara el recorrido por capas con el que añade primero los puntos de la izquierda y después los de la derecha. [Prueba](../proofs/marca.md) · [Resultados y tiempos](../review/2026-12-20-marca.md).

## Un hueco en 36

Para retirar la posición 36, conservando las demás coordenadas, repetir con el mismo [controlador](marca.py) en modo `hueco`.

```bash
gtimeout -k 2 900 python3 experiments/marca.py desigualdades hueco
gtimeout -k 2 1530 python3 experiments/marca.py auditar hueco
```

La opción de compilación `OMITIR=36` elimina las filas que tocan ese punto. El controlador cambia la cifra reservada por un punto antes de verificar las filas. Las ampliaciones solo admiten seis colores y siempre se omiten las filas con el punto. La ejecución vuelve a verificar el caso con marca a partir del mismo catálogo aplicando las 41 restricciones suprimidas y ampliando entonces con siete colores. Se compara cada huella sobre texto ASCII con una lista por línea, orden lexicográfico y salto LF final. [Demostración](../proofs/hueco.md) · [Controles y alcance](../review/2026-12-20-hueco.md).

## Desempate en la enumeración por extremos

En el modo `ENUMERAR` de [auditar.cpp](auditar.cpp), el desempate depende solo de la posición, la longitud y la marca si existe. Se ordenan los índices una vez por distancia, empezando por los índices mayores a igualdad de distancia. Entre dominios de tamaño mínimo se elige el primero de ese orden. Un dominio de tamaño uno ya es mínimo porque `poner` rechaza en el acto cualquier dominio vacío.

Se compararon listas y nodos contra la versión de `7ecc782` con C++20 y `-O3`. Para cada línea se compila con `-DENUMERAR=N`. En las líneas con posición $t$ se añade `-DMARCA` y, al quitar la posición, también `-DOMITIR=t`. Se pasa como argumento el número de colores, seguido de $t$ cuando se indica. La cifra reservada se incluye en el número de colores.

| N | Colores | Posición | Omitir | Listas | Nodos |
|---:|---:|---:|:---:|---:|---:|
| 9 | 3 | | | 23 | 71 |
| 10 | 4 | 7 | | 143 | 259 |
| 10 | 4 | 7 | Sí | 189 | 317 |
| 16 | 5 | 14 | Sí | 7629 | 14 300 |
| 14 | 6 | 10 | | 422 092 | 563 831 |
| 22 | 4 | | | 6 | 1235 |

## Hueco libre y color solitario

Desde la carpeta del problema, [la comprobación en Python](ausencias.py) y [la de JavaScript](ausencias.mjs) parten de [93 clases de longitud 59](huecos59.txt). Verifican las filas, los índices posibles, las ampliaciones y las listas en las que se puede poner un color exclusivo en el hueco.

```bash
python3 experiments/ausencias.py
node --single-threaded experiments/ausencias.mjs
```

Para regenerar el catálogo entero, elegir cada método por separado. Ambos parten de un control por fuerza bruta de longitudes 11 y 12 y usan hasta tres trabajadores para las cinco posiciones fijas en 54. El límite en segundos corresponde al tiempo de reloj de cada ejecución. Un corte deja la enumeración incompleta.

```bash
gtimeout -k 2 1730 python3 experiments/ausencias.py desigualdades
gtimeout -k 2 1730 python3 experiments/ausencias.py auditar
```

[Reducción y resultados](../proofs/ausencias.md) · [Controles y alcance](../review/2026-12-20-ausencias.md) · [Verificación de las implicaciones en Lean](../paper/verify-holes.sh).

## Tabla de mínimos para cada omisión

Desde la carpeta del problema ejecutar los controles sobre la [tabla en Lean](../lean/Erdos160/Fronteras.lean).

```bash
python3 experiments/fronteras.py
node --single-threaded experiments/fronteras.mjs
```

[Python](fronteras.py) verifica los testigos, la cobertura de los pares posibles y descartados y el reparto de las 19 exclusiones de seis colores. [JavaScript](fronteras.mjs) reconstruye y comprueba por extremos las 3160 coloraciones para hasta 79 posiciones. Las exclusiones nuevas se reproducen con los dos comandos siguientes, uno por ejecución. Se necesitan también las dos enumeraciones de [huecos libres](#hueco-libre-y-color-solitario) para los recortes compartidos.

```bash
gtimeout -k 2 900 python3 experiments/fronteras.py desigualdades
gtimeout -k 2 900 python3 experiments/fronteras.py auditar
```

En cada recorrido se comprueban tres casos positivos y 29 negativos con tres, cuatro y cinco colores. A continuación se resuelven dos casos con seis colores, cada uno en un trabajador independiente. [Prueba](../proofs/fronteras.md) · [Auditoría](../review/2026-12-20-fronteras.md).

## Deslizar el intervalo

En [buscar.cpp](buscar.cpp), `-DDESLIZAR=1` mueve una posición la lista tras un periodo sin mejorar el mínimo. Se retira el extremo con más fallos y se desempata al azar. Al otro lado se elige un color que deje el mínimo posible de filas incorrectas entre las recién añadidas. Se reinician los pesos y la prohibición temporal de movimientos, y se reconstruyen todos los costes. El modo se usa en intervalos completos sin posiciones fijas.

Desde la carpeta del problema, estas órdenes reproducen los dos recorridos de interés en 79.

```bash
c++ -std=c++20 -O3 -DCOBERTURA=79 -DDESLIZAR=1 experiments/buscar.cpp -o /tmp/erdos160-deslizar
/tmp/erdos160-deslizar 9884163804176447466 1 14800 0 47 0 0 2 5
/tmp/erdos160-deslizar 14162871085033128665 1 14800 0 47 0 0 2 5
gtimeout -k 2 75 python3 experiments/cobertura.py
```

El [control](cobertura.py) reproduce ambos, compara el primer recorrido con F y calcula en 76 todas las terminaciones posibles de un patrón del segundo, en los dos sentidos, con dos programas. [Conclusiones y listas](../proofs/paridad76.md#dos-clases-más-al-desplazar-la-lista).

En el contraste de 53 se utilizaron `-DCOBERTURA=53` y las semillas 539123, 3574271, 6326717, 15275257 con argumentos `2600 2800 0 47 0 0 2 5` después de la semilla. Se compararon el recorrido habitual y el desplazamiento de una posición, con y sin `-DPAREJAS`. Se retuvo una vez cada centro de las posiciones 17 a 37 de las listas de hasta dos fallos, salvo renombrado e inversión. Los aciertos se cotejaron con las 99 clases completas de 53.

## Dos cambios en el centro de 29

Desde la carpeta del problema ejecutar el [control pequeño](radio.py) y, para repetir el ensayo de 79, la tubería completa con el límite de tiempo aplicado al conjunto.

```bash
python3 experiments/radio.py
c++ -O3 -std=c++20 experiments/radio.cpp -o /tmp/erdos160-radio
c++ -O3 -std=c++20 -DGRADO experiments/desigualdades.cpp -o /tmp/erdos160-desigualdades
gtimeout -k 2 1320 bash -c 'set -euo pipefail
  gzip -cd experiments/centros29.txt.gz |
    /tmp/erdos160-radio 79 |
    /tmp/erdos160-desigualdades 79 7'
```

[Entrada comprimida](centros29.txt.gz), 59 386 patrones de 29 posiciones, uno por línea, ordenados y sin repeticiones. Son las posiciones 26 a 54, contadas desde 1, de 3 952 984 registros con repeticiones. Se tomaron los ocho lotes de H24, 456 831 representantes por sus fallos de H27, 8456 observaciones de H32 y 3098 de H38. En cada patrón se renombran los colores por orden de aparición y se conserva la menor orientación. Algunos ya contienen fallos. El ensayo permite corregirlos.

El [generador](radio.cpp) libera cada una de las 406 parejas de posiciones del centro. Esto incluye cambiar una o ninguna porque se pueden reponer los colores anteriores. Las otras 50 posiciones del intervalo largo están libres. Se guardan tres bits por posición en un entero sin signo de 128 bits. El cero queda reservado al punto libre, los otros siete valores son los colores ya renombrados. No hay colisiones entre patrones canónicos diferentes. Se puede invertir el centro porque la posición en el intervalo de 79 es simétrica. Si falta algún nombre, el renombrado parcial se extiende a una permutación de toda la paleta.

El control cambia la cuarta y la vigésima primera cifra del centro de 29 de cada clase de 53, sumando uno módulo seis. Así quedan 42 entradas alteradas. Ninguna reproduce un centro del catálogo, ni por inversión ni por renombrado. Las 14 561 plantillas obtenidas coinciden con la comparación directa en Python y recuperan las 99 clases en 14 916 nodos. El [diario](../journal.md#20-de-diciembre-de-2026--centros-de-29-con-dos-cambios) separa esta comprobación del alcance del ensayo de 79.

## Reforzar las filas cuando no queda un cambio bueno

Se compila el [buscador](buscar.cpp) con `-DIMPULSO`. Si el coste mínimo de los cambios permitidos por el recorrido es positivo, se incrementa en uno el recargo de cada fila incumplida, hasta tres. El movimiento de ese paso ya está elegido. Cada periodo se resta uno a todos los recargos positivos. El periodo por tanto mide la duración de la penalización. El control habitual repondera en instantes fijos.

Se guardan dos conjuntos de filas, las que fallan y las de recargo positivo. Al cambiar una cifra se actualizan las pertenencias que cambian. Al ajustar un peso solo cambian las cuatro tablas de costes de las posiciones de su fila. Cada campo de color ocupa nueve bits, lo que evita arrastres aunque una fila llegue a pesar cuatro. Antes de empezar se verifica que cuatro veces el número de filas incidentes en cualquier posición cabe en ese campo. La solución se juzga siempre por el número real de fallos.

Desde la carpeta del problema ejecutar las órdenes siguientes para el acierto en 76, su control independiente y el recorrido de prueba en 79.

```bash
c++ -std=c++20 -O3 -DCOBERTURA=76 -DIMPULSO experiments/buscar.cpp -o /tmp/erdos160-impulso76
/tmp/erdos160-impulso76 14767970566248983534 1 8800 0 17 0 0 2 5
gtimeout -k 2 80 python3 experiments/cobertura.py
c++ -std=c++20 -O3 -DCOBERTURA=79 -DIMPULSO experiments/buscar.cpp -o /tmp/erdos160-impulso79
gtimeout -k 2 120 /tmp/erdos160-impulso79 799417 5300 12600 0 17 0 0 2 5
```

Para el contraste con el método anterior se retira `-DIMPULSO` y se usa periodo 47. Para el segundo desempate se añade `-DPAREJAS`. La prueba reservada en 53 utiliza `-DCOBERTURA=53`, semillas 711953, 931347, 4195739 y 6731071, 2600 salidas de 2800 pasos y los mismos seis argumentos finales. [Resultados y limitaciones](../journal.md#20-de-diciembre-de-2026--fallos-persistentes).

## Prescribir dos colores

Desde la carpeta del problema. Se necesitan Python 3.9 o posterior y C++20 con soporte para enteros de 128 bits. No desactivar las aserciones. Cada comando se ejecuta por separado. El primero contrasta los dos métodos con fuerza bruta en cinco casos. El segundo comprueba las cuatro construcciones y el análisis de todos los borrados en la segunda, incluidas las ocho exclusiones por ambos métodos. Los dos últimos repiten la [clasificación](../proofs/parejas.md) completa y las exclusiones con siete colores. Se toma también la [cota de un color](#conjuntos-de-un-color).

```bash
gtimeout -k 2 60 python3 experiments/parejas.py
gtimeout -k 2 120 python3 experiments/marcas.py
gtimeout -k 2 1610 python3 experiments/parejas.py parejas
gtimeout -k 2 1610 python3 experiments/parejas.py contrastar-parejas
```

[El controlador](parejas.py) genera los ejecutables y las entradas temporales. En el recorrido por cruces, el segundo conjunto pasa por una tubería para evitar guardar varios GB. Las huellas usan una línea de caracteres ASCII por representante con salto LF, sin duplicados y en orden lexicográfico. Las cifras 5 y 6 representan los dos colores prefijados. Los puntos pueden reutilizarlos. [Revisión](../review/2026-12-20-parejas.md).

## Mínimo con veinte marcas

Desde la carpeta del problema, `gtimeout -k 2 995 bash paper/verify-twenty.sh` compila y comprueba la [tabla de las veinte marcas](../proofs/veinte.md) desde las definiciones de Lean. Requiere Bash, Node.js y la cadena Lean fijada en el proyecto con sus ejecutables de CaDiCaL, leanexport, leanchecker y con-ron. La [guía](../paper/twenty.md) explica también cómo conservar un certificado. No hace falta la búsqueda de descubrimiento para comprobar el resultado.

Control adicional de los descartes por los dos algoritmos nativos. Se permite reutilizar cualquier cifra de la paleta. Una marca liberada es un punto libre. El guion en el segundo programa omite una posición posterior al final del intervalo.

```bash
set -euo pipefail
dir=$(mktemp -d)
c++ -O3 -std=c++20 -DGRADO experiments/desigualdades.cpp -o "$dir/a"
c++ -O3 -std=c++20 experiments/independiente.cpp -o "$dir/b"
python3 - "$dir" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
w = '5.....5....5.6.6..6............5..6.6..6...6..6.65..........5..565..6.....6...'
assert len(w) == 78
for n, casos in [(78, [w]), (75, [w[:i]+'.'+w[i+1:75] for i,c in enumerate(w) if c != '.'])]:
    (p/f'a{n}').write_text(''.join(v+'\n' for v in casos))
    (p/f'b{n}').write_text(''.join(v.ljust(79, '-')+'\n' for v in casos))
PY
gtimeout -k 2 60 "$dir/a" 75 7 < "$dir/a75"
gtimeout -k 2 60 "$dir/b" "$dir/b75" 7
gtimeout -k 2 60 "$dir/a" 78 8 < "$dir/a78"
gtimeout -k 2 60 "$dir/b" "$dir/b78" 8
```

Deben terminar los cuatro recorridos, sin solución en las 20, 20, 1 y 1 plantillas respectivamente. [Revisión de los resultados](../review/2026-12-20-veinte.md).

## Prueba por siete puntos libres

Desde la carpeta del problema ejecutar `node --single-threaded experiments/siete.mjs` para comprobar los dos ejemplos de la [prueba a mano](../proofs/siete.md) por extremos. Deben verificarse 21 parejas en cada tabla, 23 listas para el caso de 63 y 21 para el de 71. Cada lista tiene 79 cifras. Las marcas se liberan de una en una sobre ese mismo intervalo.

Para la comprobación formal completa ejecutar `gtimeout -k 2 490 bash paper/verify-seven.sh`. El [guion](../paper/verify-seven.sh) compila y exporta los teoremas de [Siete.lean](../lean/Erdos160/Siete.lean) y los somete a dos núcleos. La [guía](../paper/seven.md) documenta las versiones. La prueba se puede repetir directamente desde esas tablas, sin el buscador.

## Parejas de suma treinta

Desde la carpeta del problema, con Python 3.9 o posterior, C++20 con enteros de 128 bits y las aserciones activas. Ejecutar por separado cada línea de cálculo y conservar el directorio temporal entre ellas. Los generadores exigen un fichero nuevo. El primer control compara los casos pequeños con la enumeración directa. Para los casos grandes dejar libres al menos 2 GB en disco. Solo se guardan las listas ordenadas de representantes, unos 520 MB si se conservan las cuatro copias.

```bash
dir=$(mktemp -d)
gtimeout -k 2 60 python3 experiments/treinta.py
gtimeout -k 2 1650 python3 experiments/treinta.py orden 16 "$dir/a16"
gtimeout -k 2 1650 python3 experiments/treinta.py cruce 16 "$dir/b16"
cmp "$dir/a16" "$dir/b16"
gtimeout -k 2 1650 python3 experiments/treinta.py orden 15 "$dir/a15"
gtimeout -k 2 1650 python3 experiments/treinta.py cruce 15 "$dir/b15"
cmp "$dir/a15" "$dir/b15"
gtimeout -k 2 1650 python3 experiments/treinta.py desigualdades 16 "$dir/a16"
gtimeout -k 2 1650 python3 experiments/treinta.py independiente 16 "$dir/b16"
gtimeout -k 2 1650 python3 experiments/treinta.py desigualdades 15 "$dir/a15"
gtimeout -k 2 1650 python3 experiments/treinta.py independiente 15 "$dir/b15"
```

[El controlador](treinta.py) comprueba el número de representantes y la huella SHA-256 de cada tabla con orden de bytes, fin de línea LF y sin duplicados. Para 16 y 14, el cruce produce y consume los conjuntos de 14 por una tubería. El método independiente de extensión usa dos procesos simultáneos para las líneas alternas de la tabla. El cálculo de [un solo color de tamaño 17](#conjuntos-de-un-color) se comprueba por separado.

Para repetir la parte formal de [la prueba](../proofs/treinta.md) con Lean 4.37.1 se puede reutilizar el mismo directorio temporal desde Bash.

```bash
cd lean
export LEAN_NUM_THREADS=1
lake build Erdos160.Ocupacion
bin="$(lean --print-prefix)/bin"
lake env leanexport Erdos160.Ocupacion -- Erdos160.Ocupacion.{aplicar,superior,limites} > "$dir/ocupacion"
"$bin/leanchecker" --from-export "$dir/ocupacion"
"$bin/con-ron" --verified --jobs=1 "$dir/ocupacion"
```

La formalización supone las tres exclusiones. [Revisión independiente y contadores](../review/2026-12-20-treinta.md).

## Intercambiar dos cifras

En el modo libre con pesos adaptativos, `-DINTERCAMBIO=1` prueba una permutación en cada empate o subida. Un entero $r>1$ en su lugar la prueba con probabilidad aproximada $1/r$ y permite medir cuánto cuesta examinar más parejas. El primer punto se toma de la misma opción de cambio individual. Para el segundo se consideran las posiciones con color distinto, sin veto temporal y con alguna fila común de tres colores. La cuenta ponderada de fallos se evalúa antes de modificar los pesos.

Desde la carpeta del problema, `gtimeout -k 2 110 python3 experiments/cobertura.py` repite los controles anteriores y comprueba la mejor lista con `-DAUDITAR_INTERCAMBIO`. Para cada intercambio elegido, este modo vuelve a contar las 1001 filas alterando las dos posiciones a la vez. A continuación se muestran el caso de control y el caso de 79 con el intercambio activado.

```bash
dir=$(mktemp -d)
c++ -std=c++20 -O3 -DCOBERTURA=53 -DIMPULSO -DINTERCAMBIO=1 experiments/buscar.cpp -o "$dir/i53"
c++ -std=c++20 -O3 -DCOBERTURA=79 -DIMPULSO -DINTERCAMBIO=1 experiments/buscar.cpp -o "$dir/i79"
gtimeout -k 2 60 "$dir/i53" 204553 3600 2800 0 17 0 0 2 5
gtimeout -k 2 160 "$dir/i79" 204579 5800 11800 0 17 0 0 2 5
```

Para los controles sin intercambio omitir la opción `-DINTERCAMBIO=1` y cambiar 3600 a 6600 y 5800 a 11200. Para reproducir solo la mejor salida en 79 usar la semilla 7846849882722170015 y una repetición. [Coste, resultados y alcance](../journal.md#20-de-diciembre-de-2026--intercambiar-dos-posiciones-a-la-vez).

## Clasificar las veintiuna parejas

Desde la carpeta del problema, `gtimeout -k 2 1350 bash paper/verify-cliques.sh` repite las tres fases siguientes con un solo hilo de Lean. Se usan Bash, Python 3.10 o posterior sin dependencias, un compilador C++20 con enteros de 128 bits, Lean 4.37.1 y los verificadores de la misma instalación. Las aserciones tienen que estar activas.

1. `python3 experiments/complementos.py` verifica las 62 listas de nueve, las 18 de ocho y las 21 parejas del ejemplo de longitud 69. Compara los dos enumeradores con la definición directa para cinco intervalos pequeños. El script de Bash compila además la prueba de [dieciocho marcas](../proofs/dieciocho.md) y ejecuta los dos núcleos.
2. `python3 experiments/complementos.py complementos` y `python3 experiments/complementos.py componentes` generan de forma independiente los patrones recortados de longitud hasta 79. Cada programa C++ recibe longitud máxima y número de puntos libres. Cada uno debe recuperar exactamente los mismos 24 mínimos después del filtro en Python.
3. `python3 experiments/ampliar-marcas.py` contrasta las superposiciones y las 1 417 018 prescripciones por dos métodos. El binario de desigualdades con `-DTEST -DGRADO -DNUEVE` produce una lista por maximal. Se comparan las posiciones fijadas y se recorren de nuevo todas las progresiones.

En [complementos.txt](complementos.txt) cada línea da el patrón y una coloración de nueve colores. Se usa `x` en los siete lugares elegidos, `5` y `6` en las marcas y `.` en los demás. El archivo conserva solo los mínimos de marcas que ya no pueden alargarse a izquierda ni derecha sin perder compatibilidad o superar 79. Recortar hasta el primer y último carácter que difiere del punto, invertir o intercambiar 5 y 6 y quitar duplicados da los 24 patrones. Es un catálogo reproducible, no una premisa de exhaustividad.

[Prueba del recuento](../proofs/complementos.md) · [Controles y alcance](../review/2026-12-20-complementos.md) · [Guía del paquete](../paper/cliques.md).

## Probar grupos, huecos y distintos costes

Los tres experimentos usan la secuencia de semillas de `-DCOBERTURA`. Cada línea indica semilla, mínimo de fallos o de huecos y lista. Para reproducir solo una línea se puede usar su semilla y una repetición. Ver [resultados y criterios](../journal.md#20-de-diciembre-de-2026--grupos-huecos-y-costes). Comandos desde la carpeta de la partida.

```bash
dir=$(mktemp -d)
for n in 53 79; do
    c++ -std=c++20 -O3 -DCOBERTURA="$n" -DIMPULSO -DCOMPONENTE=1 experiments/buscar.cpp -o "$dir/grupo$n"
    c++ -std=c++20 -O3 -DLONGITUD="$n" experiments/parcial.cpp -o "$dir/parcial$n"
    c++ -std=c++20 -O3 -DCOBERTURA="$n" -DIMPULSO -DPAREJAS -DSESGO experiments/buscar.cpp -o "$dir/peso$n"
done
gtimeout -k 2 120 "$dir/grupo53" 821153 4800 2800 0 17 0 0 2 5
gtimeout -k 2 120 "$dir/grupo79" 821179 6350 12800 0 17 0 0 2 5
gtimeout -k 2 60 "$dir/parcial53" 575211 4200 12200 0 4
gtimeout -k 2 60 "$dir/parcial79" 575279 2100 18200 0 4
gtimeout -k 2 60 "$dir/parcial79" 575279 2100 18200 1 3
gtimeout -k 2 60 "$dir/peso53" 821353 4300 3200 0 17 0 0 2 5 1 0
gtimeout -k 2 150 "$dir/peso79" 821379 8650 17600 0 17 0 0 2 5 1 0
```

- **Grupos.** Para el control quitar `-DCOMPONENTE=1` y cambiar 4800 a 7550 y 6350 a 9900. En empates o subidas, si quedan como máximo ocho fallos, se permite una inversión del grupo de dos a cuatro puntos conectado al cambio elegido por [H49](../hypotheses.md#mover-grupos-de-dos-colores). Una prohibición temporal impide mover todo el grupo. La cuenta sucesiva incluye también las filas con tres o cuatro puntos del grupo.
- **Parcial.** En [parcial.cpp](parcial.cpp) las dos últimas cifras de la orden son base y anchura del veto temporal a deshacer un borrado si el cambio genera conflictos. Se elige un hueco y color con coste mínimo y se vacía primero una posición que resuelve el mayor número de conflictos. Se borra luego una posición por cada conflicto aún pendiente. En una terna hay que quitar una de las otras dos apariciones. El máximo de filas incidentes es 65 en 79, así que los recuentos caben en un byte.
- **Costes.** Los dos últimos argumentos son los recargos para una fila con multiplicidades $3+1$ y $2+2$. Una fila monocroma cuenta en el segundo caso. Usamos las cuatro combinaciones de cero y uno. El recargo no influye en el criterio final. Con hasta dos de recargo y tres de peso adaptativo se necesitan como máximo $65(1+2+3)=390$ unidades por campo de nueve bits.

Para revisar las cuentas incrementales después de cada jugada añadir `-DAUDITAR` al buscador o `-DCONTROL` al buscador parcial, y reducir las repeticiones. La revisión de grupos reconstruye además la diferencia de coste sobre todas las filas. Las comparaciones cortas frente a los prototipos usaron `-O2 -fsanitize=undefined -fno-sanitize-recover=all` con Apple clang 21.0.0. Para los finales de 79 con dos huecos se probaron las 49 parejas de colores con [el recuento por extremos](cobertura.py).

## Tres colores de un tramo

El [resultado y la reducción](../proofs/tramos.md) se pueden comprobar con el [catálogo de 75](tramos75.txt.gz) como única entrada de datos. Cada línea del archivo descomprimido tiene 75 cifras. El primer programa genera los tramos según aparecen en las palabras y propaga desigualdades. El segundo genera soportes de posiciones y recorre las filas por extremos. Usan Python 3.13 y C++20. Las órdenes se ejecutan desde la carpeta de la partida. Cada una tiene su propio límite de reloj.

```bash
gtimeout -k 2 1200 ../../.venv/bin/python experiments/tramos.py 53
gtimeout -k 2 1650 ../../.venv/bin/python experiments/contrastar-tramos.py
```

[El contraste](contrastar-tramos.py) parte de todo el catálogo. [El primer programa](tramos.py) comienza sin las cuatro líneas que se obtuvieron al acortar el tramo de 65 a 59. Vuelve a probar todas las clases nuevas hasta que se cierra el conjunto. Si se empieza con tres colores distintos fijos, los otros cuatro se pueden permutar. Al acabar, los dos procedimientos comparan conjuntos completos de particiones con los de la entrada, y en cada longitud vuelven a ensayar los colores de ambos extremos.

Para reconstruir el catálogo de partida desde los [centros de 22](centros22.txt.gz) usar la primera orden de este segundo bloque. Las otras dos reproducen los ensayos intermedios. El caso 70 instala los 35 subconjuntos de tres colores en el extremo derecho de la lista de 75, con ambas lecturas del origen. En 65 y en 59 se permite cualquier desplazamiento del tramo y se sigue hasta el cierre.

```bash
gtimeout -k 2 1200 ../../.venv/bin/python experiments/tramos.py 70
gtimeout -k 2 240 ../../.venv/bin/python experiments/tramos.py 65
gtimeout -k 2 600 ../../.venv/bin/python experiments/tramos.py 59
```

Los [recuentos y controles](../review/2026-12-20-tramos.md) distinguen el origen del catálogo de la verificación de su cierre. Cada orden comprueba por sí misma las extensiones a 79.

## Clases de listas con errores

Desde la carpeta de la partida. Python 3.13 con aserciones habilitadas y Clang con C++20. Las dos órdenes son independientes. Se midieron 274,24 y 378,86 s.

```bash
shasum -a 256 experiments/casi79.txt.gz
gtimeout -k 2 690 ../../.venv/bin/python experiments/clases.py
gtimeout -k 2 1200 ../../.venv/bin/python experiments/contrastar-clases.py
```

SHA-256 `01d24a3cdb473979cf070c97d94ca686da00b73aa9d424176bf2b01c41d9bb4a`. Una palabra canónica por línea. Se contrasta el número de fallos con los extremos y con los pasos. Ambos programas deben hallar soluciones en los controles de 78 y ninguna en las 490 559 y 15 053 plantillas de 79. [Selección, recuentos y argumento](../proofs/tramos.md#partir-de-listas-con-errores).

## Escoger primero una fila

`-DFOCO=2` selecciona primero una fila fallida en aproximadamente el dos por ciento de los pasos. Usa las marcas de `-DIMPULSO`. Las cuatro variantes se ejecutan por separado sustituyendo 2 por 5 u 11 o quitando la opción para el control. El primer bloque recupera los dos mejores casos en 79.

```bash
dir=$(mktemp -d)
c++ -std=c++20 -O3 -DCOBERTURA=79 -DIMPULSO -DFOCO=2 experiments/buscar.cpp -o "$dir/f2"
c++ -std=c++20 -O3 -DCOBERTURA=79 -DIMPULSO -DFOCO=11 experiments/buscar.cpp -o "$dir/f11"
"$dir/f2" 9122695713598552622 1 18200 0 17 0 0 2 5
"$dir/f11" 10442306123428818295 1 18200 0 17 0 0 2 5
```

Para las series completas de una variante desde la carpeta de la partida.

```bash
c++ -std=c++20 -O3 -DCOBERTURA=53 -DIMPULSO -DFOCO=2 experiments/buscar.cpp -o "$dir/c2"
gtimeout -k 2 60 "$dir/c2" 5716583 5100 3200 0 17 0 0 2 5 > "$dir/control"
gtimeout -k 2 220 "$dir/f2" 5716879 8200 18200 0 17 0 0 2 5 > "$dir/libre"
```

La primera columna es la semilla, la segunda el mínimo y la tercera la lista. Para los aciertos en 53 se cuentan las filas con cero en la segunda columna. Para las clases se agrupan las listas por `canon` de [seis.py](seis.py). En 79 se detiene el programa al encontrar una solución. [Decisión y recuentos](../journal.md#20-de-diciembre-de-2026--escoger-primero-una-fila).

## Variantes de un fallo

Desde la carpeta de la partida. El [archivo de 48](variantes79.txt) tiene SHA-256 `8d80f26f96604bf5218bec7d0421689de885ce53bd81154e902997c35f89b4e5`. El control rápido de listas, movimientos directos y extensiones tarda unos 3 s. Las otras órdenes son comprobaciones independientes y cada una tiene su propio límite de reloj. Node 24.17.0, Python 3.13, Clang con C++20.

```bash
../../.venv/bin/python experiments/vecinas.py
dir=$(mktemp -d)
gtimeout -k 2 460 ../../.venv/bin/python experiments/variantes.py cpp > "$dir/capas"
gtimeout -k 2 1640 ../../.venv/bin/python experiments/variantes.py js > "$dir/listas"
cmp "$dir/capas" "$dir/listas"
shasum -a 256 "$dir/capas"
```

[El controlador](variantes.py) calcula los 889 inicios. En cada recorrido agotado imprime el inicio, la mayor distancia de Hamming y las seis cantidades de visitas. Después se listan los casos de un fallo y al final el total. La salida completa de 486 líneas tiene SHA-256 `3887be886e19bedcc72fbba9b43d4730360f269613313637f60f94d5027a7ff5`. Las listas de uno y dos fallos se usan para reconocer inicios ya cubiertos. Si una búsqueda se corta no se certifica el resto. El primer programa limita las capas en memoria a 1 500 000 listas. El segundo conserva hasta 2 200 000 por componente en modo `registro`.

Para [las 40 formas adicionales](vecinas.py) se prueban las correcciones simultáneas. A a H tienen [su cálculo anterior](#recorridos-exactos). Se espera que ambos ejecutables agoten las 40, sin testigo. [Justificación y totales](../proofs/variantes.md).

```bash
gtimeout -k 2 1520 ../../.venv/bin/python experiments/vecinas.py distancia
gtimeout -k 2 1520 ../../.venv/bin/python experiments/vecinas.py contrastar-distancia
```

## Cambios y desplazamientos

[Argumento y resultados](../proofs/capas.md) · [Revisión](../review/2026-12-20-capas.md). Desde esta carpeta, Python 3 con las aserciones habilitadas y C++20. Un proceso de cálculo por prueba. Con `gtimeout` de GNU coreutils las pruebas grandes se cortan automáticamente. Cada línea de búsqueda es un experimento independiente.

```bash
set -euo pipefail
tmp=$(mktemp -d)
c++ -std=c++20 -O3 -Wall -Wextra -Werror desplazar.cpp -o "$tmp/desplazar"
python3 desplazar.py control
python3 desplazar.py > "$tmp/listas"
python3 desplazar.py causas > "$tmp/sin-mono"
gtimeout -k 2 120 "$tmp/desplazar" uno 3 1 < "$tmp/listas" > "$tmp/uno"
gtimeout -k 2 120 "$tmp/desplazar" permuta 3 1 < "$tmp/listas" > "$tmp/permuta"
gtimeout -k 2 200 "$tmp/desplazar" dos 3 1 < "$tmp/listas" > "$tmp/dos"
gtimeout -k 2 240 "$tmp/desplazar" uno 4 1 < "$tmp/listas" > "$tmp/uno4"
gtimeout -k 2 360 "$tmp/desplazar" permuta 4 1 < "$tmp/listas" > "$tmp/permuta4"
gtimeout -k 2 120 "$tmp/desplazar" causas 3 1 < "$tmp/sin-mono" > "$tmp/causas3"
gtimeout -k 2 360 "$tmp/desplazar" causas 4 1 < "$tmp/sin-mono" > "$tmp/causas4"
```

El primer argumento selecciona el coste y los movimientos. El segundo limita el coste de las listas que se visitan. El último indica hasta qué coste se guardan las listas. Para reproducir la comparación por progresiones del último recorrido elegir 3 en el último argumento. En la salida de diagnóstico se indican el total, el máximo de claves guardadas a la vez y las frecuencias desde cero. El código 2 indica el límite de memoria de ocho millones de claves, el 3 una candidata de coste cero, el 124 el límite de tiempo. Un corte no agota el dominio.

Las claves se comparan por las 79 cifras en [desplazar.cpp](desplazar.cpp). El [control directo](desplazar.py) prueba los cuatro modos sobre cuatro entradas sin utilizar la [tabla de costes](costes.h) ni la poda por el número de progresiones compartidas. [Componente](componente.cpp) mantiene su coste original por progresión.

## Comprobar las condiciones elementales

Desde esta carpeta, con Node.js 24.17.0 y Python 3 con aserciones habilitadas. El [certificado](causas.txt) contiene líneas de peso y lista. Cada lista tiene exactamente 79 cifras conservando los ceros iniciales. Se cuentan ambos sentidos con el mismo peso.

```bash
node --single-threaded causas.mjs
python3 revisar-causas.py
```

[JavaScript](causas.mjs) enumera los extremos de cada fila y las 6266 condiciones. [Python](revisar-causas.py) busca parejas de igual color, junta dos a la vez y comprueba también que las tablas de Lean corresponden palabra por palabra y excepción por excepción al archivo de datos. Para comprobar solo los números de una copia se admite una ruta como primer argumento. Ambos programas deben dar 2640 líneas, peso total 267 833 333 312, máximo 100 000 002, garantía 2678 y 56 condiciones imprescindibles identificadas. Las condiciones señalan 72 filas diferentes en total. Hay 34 filas obligatorias y dieciocho parejas disjuntas fuera de ellas. Otras dos filas obligatorias provienen de [R](../proofs/un-fallo.md#un-único-fallo-monocromo). [Prueba](../proofs/causas.md) y [controles negativos](../review/2026-12-21-564.md#intentos-de-refutación).

Para repetir la comprobación en el núcleo con la versión de Lean fijada por el proyecto, desde la misma carpeta ejecutar

```bash
cd ../lean
export LEAN_NUM_THREADS=1
gtimeout -k 2 1430 lake build Erdos160.Universo
```

La [nota](../paper/conditions.md) incluye otro comando para compilar y volver a comprobar la prueba exportada.

**Origen de los datos.** A las listas con pocos fallos anteriores, las de los [recorridos por cambios y desplazamientos](#cambios-y-desplazamientos) y las de [H66](../review/2026-12-20-saltos.md) se les asignó una columna por conjunto de infracciones, incluyendo el reflejo. Una fila de la matriz por órbita de condiciones bajo inversión basta si se suman los coeficientes de la órbita en el conjunto directo y se duplica el coeficiente de las condiciones fijas. El programa lineal maximiza dos veces la suma de pesos no negativos con cada carga a lo sumo uno. Tras seleccionar las columnas activas y las de precio pequeño se incorporan las que violan el dual. Se usó HiGHS 1.16.1 con un hilo y el método de punto interior. Para el certificado se redondeó cada peso multiplicado por cien millones y se recalculó la carga máxima sin redondear las sumas. Los datos se verifican sin instalar el optimizador ni repetir el proceso exploratorio.

## Un color con dos apariciones

Desde esta carpeta con Python 3.13.18, Apple Clang 21.0.0, C++20 y GNU timeout. [Reducción y alcances](../proofs/dos-marcas.md) y [control de la cobertura](../review/2026-12-20-dos-marcas.md). Son ejecuciones independientes. El directorio temporal permite conservar los recortes de las dos primeras distancias para el último control.

```bash
tmp="$(mktemp -d)"
gtimeout -k 2 35 python3 dos-marcas.py control
gtimeout -k 2 1700 python3 dos-marcas.py desigualdades "$tmp"
gtimeout -k 2 1700 python3 dos-marcas.py auditar "$tmp"
gtimeout -k 2 70 python3 dos-marcas.py liberar "$tmp"
```

[El controlador](dos-marcas.py) compila los dos programas y comprueba cuatro casos pequeños por fuerza bruta. Con `desigualdades` usa tres procesos y con `auditar` cuatro. Para cada uno de los cuatro recortes distribuye las 82 101 entradas en 96 partes disjuntas por índice módulo 96. La segunda ejecución puede repetirse sin haber hecho la primera. En ambas se comprueban las huellas y se puede omitir la carpeta de salida si no se desea seguir con `liberar`. El contraste adicional permite volver a usar el séptimo color en cualquier posición añadida.

Para comprobar en Lean las implicaciones de los recuentos se puede ejecutar desde el mismo lugar

```bash
cd ../lean
LEAN_NUM_THREADS=1 gtimeout -k 2 450 lake build Erdos160.DosMarcas
```

## Dos familias de pasos 4 y 11

[Las dos primeras listas](saltos.txt) se regeneran a partir de dos semillas con el método de referencia. El [control de doce formas](saltos.py) comprueba los fallos, las sustituciones de una cifra y los desplazamientos unitarios. Los dos recorridos con cinco fallos como máximo se contrastan con los de corrección de 17 cifras sin limitar los fallos intermedios. [Resultados y tiempos](../review/2026-12-20-saltos.md).

```bash
gtimeout -k 2 35 python3 saltos.py
node --single-threaded extremos.mjs
gtimeout -k 2 120 python3 saltos.py cpp
gtimeout -k 2 160 python3 saltos.py js
gtimeout -k 2 980 python3 saltos.py distancia
gtimeout -k 2 980 python3 saltos.py contrastar-distancia
```

Para repetir el contraste con semillas reservadas, compilar cada longitud una vez como se indica y otra añadiendo `-DASPIRACION`. Se mide una ejecución por combinación. Al usar la aspiración, se levanta la penalización temporal de una vuelta atrás si mejora el récord de fallos ordinarios y en caso de empate de coste ponderado se favorece el menor número de fallos.

```bash
tmp="$(mktemp -d)"
c++ -std=c++20 -O3 -Wall -Wextra -DCOBERTURA=53 -DIMPULSO -DFOCO=5 buscar.cpp -o "$tmp/corto"
c++ -std=c++20 -O3 -Wall -Wextra -DCOBERTURA=79 -DIMPULSO -DFOCO=5 buscar.cpp -o "$tmp/largo"
gtimeout -k 2 60 "$tmp/corto" 668274 6100 3200 0 17 0 0 2 5
gtimeout -k 2 200 "$tmp/largo" 668300 9100 18200 0 17 0 0 2 5
```

## Cinco recortes más para los tramos de 73

La deducción para 73 reutiliza las [cuatro exclusiones para 79](#un-color-con-dos-apariciones). Estos comandos comprueban las cinco nuevas y sus prolongaciones, con el mismo formato de salida. El primero de los recorridos usa cuatro procesos y el segundo cinco. En ambos se comprueban todos los recortes y sus ampliaciones sin repetir el color. El último comando permite repetirlo fuera del tramo. [Contraste de las plantillas](../review/2026-12-20-dos-marcas.md#los-cinco-recortes-adicionales-para-73).

```bash
tmp="$(mktemp -d)"
gtimeout -k 2 1700 python3 dos-marcas.py desigualdades 73 "$tmp"
gtimeout -k 2 1700 python3 dos-marcas.py auditar 73 "$tmp"
gtimeout -k 2 35 python3 dos-marcas.py liberar 73 "$tmp"
```

## Reconstruir los extremos

[Recortes](recortes.cpp) recibe longitud final, número de colores, longitud que se conserva y tope de fallos. Lee listas de cifras, una por línea. Prueba cada tramo admisible en todas sus posiciones posibles y devuelve una lista por clase junto con su número de fallos. Al detectar una solución en 79 con siete colores la imprime y se detiene. [Cuentas, razones de las podas y límites](../review/2026-12-20-recortes.md).

Para reproducir el control por fuerza bruta, las dos semillas que aportaron 31 clases de 75, el cierre hasta 68 y su contraste por otro método, ejecutar cada control por separado.

```bash
gtimeout -k 2 35 python3 recortes.py
gtimeout -k 2 480 python3 recortes.py 75
gtimeout -k 2 480 python3 contrastar-tramos.py recortes
```

Para el contraste con las semillas reservadas de [H66](#dos-familias-de-pasos-4-y-11), guardar la salida de referencia y la de aspiración en dos archivos por longitud. Las etiquetas 36, 40 y 46 son los tamaños de los tramos que se conservan.

```bash
tmp="$(mktemp -d)"
for n in 53 79; do
  for modo in referencia aspiracion; do
    opciones=()
    if [[ "$modo" = aspiracion ]]; then opciones=(-DASPIRACION); fi
    c++ -std=c++20 -O3 -Wall -Wextra "-DCOBERTURA=$n" -DIMPULSO -DFOCO=5 "${opciones[@]}" buscar.cpp -o "$tmp/buscar"
    if [[ "$n" = 53 ]]; then
      gtimeout -k 2 60 "$tmp/buscar" 668274 6100 3200 0 17 0 0 2 5 > "$tmp/$n-$modo"
    else
      gtimeout -k 2 240 "$tmp/buscar" 668300 9100 18200 0 17 0 0 2 5 > "$tmp/$n-$modo"
    fi
  done
  awk '{print $3}' "$tmp/$n-referencia" "$tmp/$n-aspiracion" > "$tmp/listas$n"
done
gtimeout -k 2 35 python3 recortes.py "$tmp/listas53" 36
gtimeout -k 2 390 python3 recortes.py "$tmp/listas79" 40
gtimeout -k 2 390 python3 recortes.py "$tmp/listas79" 46
```

Para guardar los estados intermedios que tienen a lo sumo cinco fallos, se activa `RESCATAR`. El registro sale por el canal de diagnóstico. El resultado habitual del buscador se mantiene en la salida estándar.

```bash
c++ -std=c++20 -O3 -Wall -Wextra -DCOBERTURA=79 -DIMPULSO -DFOCO=5 -DRESCATAR=5 buscar.cpp -o "$tmp/guardar"
c++ -std=c++20 -O3 -Wall -Wextra recortes.cpp -o "$tmp/recortes"
gtimeout -k 2 185 "$tmp/guardar" 691999 4500 17000 0 17 0 0 2 5 > "$tmp/final" 2> "$tmp/pasos"
awk '{print $3}' "$tmp/final" > "$tmp/records"
gtimeout -k 2 240 "$tmp/recortes" 79 7 49 1 < "$tmp/records"
gtimeout -k 2 240 "$tmp/recortes" 79 7 49 1 < "$tmp/pasos"
gtimeout -k 2 128 "$tmp/recortes" 75 7 46 0 < "$tmp/records"
gtimeout -k 2 128 "$tmp/recortes" 75 7 46 0 < "$tmp/pasos"
gtimeout -k 2 128 "$tmp/recortes" 75 7 46 0 < "$tmp/listas79"
```

## Un color solitario en cualquier lugar del tramo de 53

Desde esta carpeta con Python 3.13.18, Apple Clang 21.0.0, C++20 y GNU timeout. Los dos recorridos emplean seis procesos y se hacen por separado. El segundo compara todo el archivo generado por el primero. Se puede invertir el orden. Un resultado incompleto no pasa las aserciones.

```bash
tmp="$(mktemp -d)"
gtimeout -k 2 35 python3 dos-marcas.py control
gtimeout -k 2 1700 python3 dos-marcas.py desigualdades 53 "$tmp"
gtimeout -k 2 1700 python3 dos-marcas.py auditar 53 "$tmp"
gtimeout -k 2 420 python3 dos-marcas.py liberar 53 "$tmp"
```

[El programa](dos-marcas.py) escribe en `unica53.txt` las 1 195 625 listas orientadas. En el fichero el 6 designa al color único y los demás nombres se asignan por primer uso, comenzando por 0. La operación `liberar` olvida la designación después de comprobar el catálogo y usa dos procedimientos para las ampliaciones. El último nivel no vacío debe contener [las cuatro listas de longitud 65](../proofs/solitarias.md#los-cuatro-ejemplos-máximos). [Controles](../review/2026-12-20-solitarias.md).

Para repetir la parte formal, desde esta carpeta, ejecutar `cd ../lean` y `LEAN_NUM_THREADS=1 lake build Erdos160.Solitarias`. La exhaustividad de los catálogos se mantiene como hipótesis explícita.

### Reponer el séptimo color en los siete recortes anteriores

Comprobación independiente de H71, innecesaria para H72. Usar una pareja de longitud y posición de la [tabla de recortes](../review/2026-12-20-solitarias.md#las-siete-posiciones-de-h71) por ensayo, desde esta carpeta. El ejemplo corresponde al tramo de 54 con la marca en 30. El hueco se rellena con el 6 y se revisan las progresiones que vuelven a estar presentes al hacerlo. Se permite emplear cualquier color fuera del tramo.

```bash
gtimeout -k 2 1600 python3 - 54 30 <<'PY'
import sys
from tempfile import TemporaryDirectory
import ausencias, fronteras, marca
from seis import valida

n, t = map(int, sys.argv[1:])
with TemporaryDirectory() as carpeta:
    huecos = marca.enumerar(carpeta, 'desigualdades', n, 6, t, True)
assert marca.huella(huecos) == (ausencias.firmas | fronteras.firmas)[t]
tocan = [f for f in marca.filas(n) if t-1 in f]
origen = [w.replace('.', '6') for w in huecos if marca.valida(w.replace('.', '6'), tocan)]
grupos = list(marca.capas(origen, '0123456'))
assert set.union(*grupos) == marca.extremos(origen, '0123456')
assert all(valida(w) for w in grupos[-1])
print(n, t, len(origen), n+len(grupos)-1, len(grupos[-1]))
PY
```

## Contar alternativas al desempatar

Desde esta carpeta con Python 3.13.18, Apple Clang 21.0.0 y C++20. La referencia usa el mismo criterio de H66, con semillas nuevas. Añadir `-DALTERNATIVAS=1` para maximizar el número de colores alternativos sin fallo local o `-DALTERNATIVAS=2` para permitir uno. En ambos casos se trata únicamente de elegir entre cambios empatados en el coste habitual. El 6 no está reservado en la búsqueda de 79.

```bash
set -euo pipefail
tmp="$(mktemp -d)"
for n in 53 79; do
    for modo in 0 1 2; do
        opcion=-UALTERNATIVAS
        if [[ "$modo" != 0 ]]; then opcion="-DALTERNATIVAS=$modo"; fi
        c++ -std=c++20 -O3 -Wall -Wextra -DIMPULSO -DFOCO=5 "-DCOBERTURA=$n" "$opcion" buscar.cpp -o "$tmp/buscar"
        if [[ "$n" = 53 ]]; then
            gtimeout -k 2 80 "$tmp/buscar" 758914 8200 3200 0 17 0 0 2 5 > "$tmp/${n}_$modo"
        else
            gtimeout -k 2 420 "$tmp/buscar" 758940 12400 18200 0 17 0 0 2 5 > "$tmp/${n}_$modo"
            if grep ' 0 ' "$tmp/${n}_$modo"; then break; fi
        fi
    done
done
```

Cada fichero contiene una semilla, un número de progresiones fallidas y una palabra por línea. Para comprobar los cálculos incrementales, añadir `-DAUDITAR -fsanitize=address,undefined -fno-sanitize-recover=all` en la compilación, cambiar `-O3` por `-O2` y usar los argumentos `756605 2 202 0 17 0 0 2 5`. El cálculo directo prueba todos los demás colores para cada posición y vuelve a formar las filas que la contienen.

```bash
python3 - "$tmp" <<'PY'
from pathlib import Path
import sys
from collections import Counter
from seis import canon
from vecinas import errores

tmp = Path(sys.argv[1])
for n, m in [(53, 8200), (79, 12400)]:
    niveles = [set() for _ in range(5)]
    for modo in range(3):
        filas = (tmp/f'{n}_{modo}').read_text().splitlines()
        assert len(filas) == m
        cuenta = Counter()
        for i, fila in enumerate(filas):
            semilla, k, w = fila.split()
            assert int(semilla) == (758861+n+i*0x9E3779B97F4A7C15) % 2**64
            assert len(w) == n and set(w) <= set('012345' if n == 53 else '0123456')
            k = int(k)
            assert k == len(errores(w))
            cuenta[k] += 1
            if k <= 4:
                niveles[k].add(canon(w))
        print(n, modo, [cuenta[j] for j in range(5)], sum(a*b for a,b in cuenta.items())/m)
    print(n, list(map(len,niveles)))
(tmp/'entrada').write_text(''.join(w+'\n' for w in sorted(set.union(*niveles))))
PY
c++ -std=c++20 -O3 -Wall -Wextra -Werror desplazar.cpp -o "$tmp/desplazar"
gtimeout -k 2 185 "$tmp/desplazar" uno 4 4 < "$tmp/entrada" > "$tmp/alcanzadas"
```

Las comprobaciones de las [dos listas anteriores](#dos-familias-de-pasos-4-y-11) se mantienen. La tercera línea de [saltos.txt](saltos.txt) contiene K. Para reproducir la trayectoria exacta desde la semilla y comprobar las 22 lecturas, la componente con hasta cinco fallos y el radio 17 sin limitar los fallos intermedios, usar

```bash
gtimeout -k 2 45 python3 saltos.py
gtimeout -k 2 40 node --single-threaded extremos.mjs
gtimeout -k 2 60 python3 -c 'from saltos import k, capas; print(list(capas([k])))'
gtimeout -k 2 60 python3 -c 'from saltos import k, caminos; print(list(caminos([k])))'
gtimeout -k 2 380 python3 -c 'from saltos import k, distancia; distancia([k], "distancia")'
gtimeout -k 2 380 python3 -c 'from saltos import k, distancia; distancia([k], "contrastar-distancia")'
cd ../lean
LEAN_NUM_THREADS=1 gtimeout -k 2 1210 lake build Erdos160.Obstruccion
```

[Resultados y tiempos](../review/2026-12-20-alternativas.md). El límite de compilación permite reconstruir la prueba de las 564 filas si procede.


## Las ocho plantillas para 71

Se necesitan las [nueve plantillas para 73](#un-color-con-dos-apariciones) y [el control del tramo de 53](../proofs/solitarias.md) como premisas. Para las ocho que faltan, ejecutar desde esta carpeta con Python 3.13 y C++20

```bash
gtimeout -k 2 35 python3 dos-marcas.py control
gtimeout -k 2 1700 python3 dos-marcas.py desigualdades 71
gtimeout -k 2 1700 python3 dos-marcas.py auditar 71
cd ../lean
LEAN_NUM_THREADS=1 gtimeout -k 2 450 lake build Erdos160.DosMarcas
```

[El controlador](dos-marcas.py) usa siete procesos para el primer recorrido y ocho para el segundo. Cada plantilla tiene 96 partes. La línea de progreso de la parte 96 da el total de nodos y de listas, seguida de otra línea con la cuenta de clases por longitud. Las plantillas nuevas se agotan de entrada, sin ampliación. [Recuentos y alcance formal](../review/2026-12-20-dos-marcas.md#las-ocho-plantillas-para-71).

## Anticipación y sexta componente de 77

Desde esta carpeta con Python 3.13 y C++20. La [comprobación de las dos listas](otros77.py) no requiere repetir el ensayo aleatorio. El primer programa contrasta los repartos con dos completadores. Las dos ejecuciones finales deben dar cero soluciones en 3577 plantillas.

```bash
set -euo pipefail
tmp=$(mktemp -d)
gtimeout -k 2 170 python3 otros77.py
python3 otros77.py "$tmp"
cat "$tmp/pares" "$tmp/bloques" > "$tmp/prueba"
c++ -std=c++20 -O3 -Wall -Wextra -DGRADO desigualdades.cpp -o "$tmp/desigualdades"
c++ -std=c++20 -O3 -Wall -Wextra independiente.cpp -o "$tmp/independiente"
gtimeout -k 2 480 "$tmp/desigualdades" 79 7 < "$tmp/prueba"
gtimeout -k 2 815 "$tmp/independiente" "$tmp/prueba"
```

Para reproducir el [ensayo](../review/2026-12-20-alternativas.md#anticipar-un-segundo-cambio) se compila [buscar.cpp](buscar.cpp) tres veces por longitud. Las opciones de compilación comunes son `-std=c++20 -O3 -Wall -Wextra -DIMPULSO -DFOCO=5 -DCOBERTURA=N` sustituyendo N por la longitud. En el primer método no se añade nada. En el segundo se añade `-DALTERNATIVAS=2` y en el tercero `-DALTERNATIVAS=2 -DANTICIPAR`. Estas son las tres órdenes, una por tamaño, con cada binario en `$exe` y guardando cada salida en un archivo distinto.

```bash
gtimeout -k 2 90 "$exe" 782414 6200 3200 0 17 0 0 2 5
gtimeout -k 2 360 "$exe" 782438 9000 12900 0 17 0 0 2 5
gtimeout -k 2 780 "$exe" 782440 15800 18200 0 17 0 0 2 5
```

Para la única lista válida hallada directamente en 77 basta ejecutar la siguiente prueba.

```bash
c++ -std=c++20 -O3 -Wall -Wextra -DIMPULSO -DFOCO=5 -DCOBERTURA=77 buscar.cpp -o "$tmp/origen"
"$tmp/origen" 14926312300427425265 1 12900 0 17 0 0 2 5
```

Para cada longitud 77 y 79 se concatenan sus tres salidas en `$tmp/in77` y `$tmp/in79`, respectivamente. El recorrido conserva la clave completa y olvida las capas antiguas según la [justificación de los desplazamientos](../proofs/capas.md). Ante un acierto se detiene en 79 y sigue en 77.

```bash
python3 - "$tmp" <<'PY'
from pathlib import Path
from sys import argv
from seis import canon
from vecinas import errores
tmp = Path(argv[1])
for n, tope, cantidad in [(77, 3, 5553), (79, 4, 9201)]:
    inicio = set()
    for linea in (tmp/f'in{n}').read_text().splitlines():
        s, k, w = linea.split()
        assert len(w) == n and set(w) <= set('0123456') and len(errores(w)) == int(k)
        if int(k) <= tope:
            inicio.add(canon(w))
    assert len(inicio) == cantidad
    (tmp/f'b{n}').write_text(''.join(v+'\n' for v in sorted(inicio)))
PY
c++ -std=c++20 -O3 -Wall -Wextra -DINTERIOR77 desplazar.cpp -o "$tmp/m77"
c++ -std=c++20 -O3 -Wall -Wextra desplazar.cpp -o "$tmp/m79"
gtimeout -k 2 105 "$tmp/m77" uno 3 0 < "$tmp/b77"
gtimeout -k 2 105 "$tmp/m79" uno 4 1 < "$tmp/b79"
```

El control de cada desempate en 53 y 79 usó `-DAUDITAR -fsanitize=address,undefined` con los parámetros `756605 2 202 0 17 0 0 2 5`. El piloto para el criterio elegido empleó `781354 870 3200` y `781380 990 9600` como los tres primeros argumentos.

## Desempates por frecuencias

Desde `experiments/`. Para las frecuencias actual $a$ y de destino $b$, compilar [buscar.cpp](buscar.cpp) con `-DFRECUENCIA=i` minimiza respectivamente $b-a+1$, $a-b-1$, $b$, $-b$, $-a$ o $a$ para $i=1,\ldots,6$. Sin esa opción se elige al azar. Los contadores se vuelven a contrastar cuando se recalculan los costes. [Resultados](../review/2026-12-20-alternativas.md#desempatar-por-frecuencias).

Para reproducir cada ensayo se indica `n`, `r` y `pasos` en la tabla. Usar cada opción por separado. La semilla es $836221+n$ para el piloto y $836902+n$ para la comparación.

| Ensayo | n | r | Pasos | Frecuencia |
|---|---:|---:|---:|---|
| Piloto | 53 | 1950 | 3200 | Sin opción y 1 a 6 |
| Piloto | 79 | 1540 | 8750 | Sin opción y 1 a 6 |
| Comparación | 53 | 6800 | 3200 | Sin opción, 1, 2 y 6 |
| Comparación | 77 | 19 800 | 13 300 | Sin opción, 2 y 6 |
| Comparación | 79 | 24 600 | 18 400 | Sin opción, 1, 2 y 6 |

```bash
tmp=$(mktemp -d)
n=79
c++ -std=c++20 -O3 -Wall -Wextra -DIMPULSO -DFOCO=5 -DCOBERTURA="$n" \
    -DFRECUENCIA=2 buscar.cpp -o "$tmp/b"
gtimeout -k 2 650 "$tmp/b" "$((836902+n))" 24600 18400 0 17 0 0 2 5 > "$tmp/parcial"
```

Para los cierres, concatenar las salidas de la comparación por longitud. Usar el último bloque de la sección anterior con las cantidades iniciales 9828 y 14 482.

## Dos familias a partir de una marca

[El control](saltos.py) comprueba las cinco semillas de I a M, las variantes de cada familia y los cambios de una posición. [El segundo verificador](extremos.mjs) usa los extremos de la progresión para comprobar las trece representantes en los dos sentidos.

```bash
gtimeout -k 2 60 python3 saltos.py
gtimeout -k 2 30 node --single-threaded extremos.mjs
gtimeout -k 2 70 python3 -c 'from saltos import ele, eme, capas; print(list(capas([ele, eme])))'
gtimeout -k 2 70 python3 -c 'from saltos import ele, eme, caminos; print(list(caminos([ele, eme])))'
gtimeout -k 2 850 python3 -c 'from saltos import repuestas, canon, distancia; distancia(set(map(canon, set.union(*repuestas()))), "distancia")'
gtimeout -k 2 850 python3 -c 'from saltos import repuestas, canon, distancia; distancia(set(map(canon, set.union(*repuestas()))), "contrastar-distancia")'
```

El modo `marca t` en 79 mantiene un octavo color único en un punto interior y sigue contando las 1001 filas. En `sin t` ignora las filas incidentes. Para 80 se puede usar `sin a,b` con dos posiciones interiores en orden creciente. En todos los casos los índices empiezan en uno y las posiciones fijas quedan fuera de los cambios. [Parámetros, recuperación de L y M y auditoría](../review/2026-12-21-reponer.md).

### El hueco sin marca y el paso 13

`python3 saltos.py` también reproduce N y sus seis variantes. [Semilla y transformación](../review/2026-12-21-reponer.md#el-hueco-sin-marca). Desde `experiments/` se comprueban así los recorridos completos de estas listas.

```bash
gtimeout -k 2 80 python3 -c 'from saltos import ene, capas; print(list(capas([ene])))'
gtimeout -k 2 80 python3 -c 'from saltos import ene, caminos; print(list(caminos([ene])))'
gtimeout -k 2 850 python3 -c 'from saltos import paso13, canon, distancia; distancia(set(map(canon, paso13())), "distancia")'
gtimeout -k 2 850 python3 -c 'from saltos import paso13, canon, distancia; distancia(set(map(canon, paso13())), "contrastar-distancia")'
```

## Seis clases más de 77

Desde `experiments` con Python 3.13, C++20 y GNU timeout. Usar un directorio nuevo. [Otros77](otros77.py) contiene las seis palabras y comprueba los repartos. Las dos comprobaciones finales deben excluir las 11 911 plantillas. [Resultados](../review/2026-12-20-interiores77.md#seis-clases-más).

```bash
set -euo pipefail
tmp=$(mktemp -d)
gtimeout -k 2 210 python3 otros77.py nuevas
python3 otros77.py nuevas "$tmp"
cat "$tmp/pares" "$tmp/bloques" > "$tmp/prueba"
c++ -std=c++20 -O3 -Wall -Wextra -DGRADO desigualdades.cpp -o "$tmp/desigualdades"
c++ -std=c++20 -O3 -Wall -Wextra independiente.cpp -o "$tmp/independiente"
gtimeout -k 2 1340 "$tmp/desigualdades" 79 7 < "$tmp/prueba"
gtimeout -k 2 1670 "$tmp/independiente" "$tmp/prueba"
```

## Grados por punto

Desde la carpeta del problema, con Node.js 24.17.0 y Python 3.13 con aserciones habilitadas.

```bash
node --single-threaded experiments/grados.mjs
python3 experiments/grados.py
```

[Grados](grados.txt) tiene 40 bloques. Cada cabecera indica $t$ y una transversal de filas con códigos $100d+a$ separados por comas. Las líneas siguientes son palabras de 79 caracteres. El punto representa el hueco en $t$. Cada programa acepta otra ruta de entrada como único argumento. Las columnas de salida son el punto, las palabras, los conjuntos mínimos de fallos y el tamaño de la transversal mínima. Python inserta antes de los conjuntos mínimos el número de filas que contienen el punto. La línea 27 debe dar 133 palabras, 345 conjuntos mínimos y 26 filas necesarias. [Prueba](../proofs/incidencias.md#grados-mínimos-por-un-punto) y [auditoría](../review/2026-12-21-grados.md).

## De 80 a 79

Desde `experiments/` con Python 3.13, C++20, Node y GNU timeout. [Hipótesis y límites](../review/2026-12-21-tramos.md). [saltos.py](saltos.py) regenera los dos tramos de H90 por semilla y recupera las seis soluciones de un fallo antes de incorporar las otras dos. El modo sin argumentos comprueba las ocho listas, los fallos, sus vecinos y las extensiones a ambos lados.

```bash
node extremos.mjs
gtimeout -k 2 120 python3 saltos.py
gtimeout -k 2 120 python3 - <<'PY'
from saltos import capas, caminos, canon, desde80, o
a, b = desde80()
for metodo in capas, caminos:
    recorridos = metodo([o, max(b)])
    for (_, distancia, hist, v), grupo in zip(recorridos, [a, b], strict=True):
        assert not hist[0] and set(map(canon, v)) == grupo
        print(distancia, hist)
PY
gtimeout -k 2 950 python3 -c 'from saltos import desde80, distancia; distancia(set.union(*desde80()), "distancia")'
gtimeout -k 2 950 python3 -c 'from saltos import desde80, distancia; distancia(set.union(*desde80()), "contrastar-distancia")'
```

Para H93 compilar `buscar.cpp` con `-std=c++20 -O3 -DCOBERTURA=80 -DIMPULSO -DFOCO=5`. Para cada $(a,b)$ en $(2,3),(3,78),(2,4),(4,77)$ ejecutar con semilla $9\,313\,793+100a+b$ y el resto de argumentos `24610 21800 0 17 sin a,b 2 5`, sustituyendo `a,b` por los números. El primer acierto en 80 con huecos detiene esa ejecución. Del tercer campo de cada línea se conserva el intervalo más largo que evite ambos huecos. A esas líneas se añaden los dos tramos de control de H90 y se pasan por la entrada estándar a [recortes](recortes.cpp) con `79 7 52 1`.

## Dos clases fijadas sin el punto 4

Desde `experiments/`. [rigidez.py](rigidez.py) compila cada enumerador y exige una única partición igual a la conocida por plantilla, respetando todas las marcas. El control de distancia parte de la misma lista con un 3 en el 4. Las órdenes están pensadas para Python 3.13 y un compilador C++20.

```bash
gtimeout -k 2 1560 python3 rigidez.py desigualdades
gtimeout -k 2 1560 python3 rigidez.py independiente
v=$(awk 'length($0)==79 && substr($0,4,1)=="."{sub(/\./,"3");print}' grados.txt)
test "${#v}" -eq 79
dir=$(mktemp -d)
for prog in distancia contrastar-distancia; do
  c++ -std=c++20 -O3 -Wall -Wextra "$prog.cpp" -o "$dir/$prog"
  gtimeout -k 2 660 "$dir/$prog" 18 "$v"
done
```

[Resultado y alcance](../proofs/incidencias.md#rigidez-de-la-lista-sin-el-4) · [Recuentos](../review/2026-12-21-grados.md#la-lista-sin-el-4)

## Movimientos sin conflicto

[Control de H97](../review/2026-12-21-movimientos.md). La lista Q se reproduce con `-DINTERVALO_GLOBAL=16`, argumentos `12174487450359556396 1 19500 0 17 0 0 2 5` y un desplazamiento que hace [saltos.py](saltos.py). Desde `experiments/` con Python 3.13, C++20, Node y GNU timeout.

```bash
gtimeout -k 2 120 python3 saltos.py
node extremos.mjs
gtimeout -k 2 240 python3 - <<'PY'
from saltos import q, canon, capas, caminos, distancia
for recorrido in (capas, caminos):
    (_, radio, hist, formas), = recorrido([q])
    assert radio == 26 and hist == [0, 1, 44, 588, 7397, 84298]
    assert set(map(canon, formas)) == {q}
for verificador in ('distancia', 'contrastar-distancia'):
    distancia({q}, verificador)
PY
```

Para las demás semillas se compila [buscar.cpp](buscar.cpp) con `-std=c++20 -O3 -DCOBERTURA=79 -DIMPULSO -DFOCO=5` más la opción del periodo, si procede. El control de 53 usa `-DCOBERTURA=53`. [Protocolo, semillas y límites](../review/2026-12-21-movimientos.md#posiciones-que-cumplen-todas-sus-filas). El [catálogo](saltos.py) identifica por renombrado e inversión las 82 clases conocidas hasta Q.

## Clasificación de bloques dobles en 72

Desde `experiments/` con Python 3.13, C++20 y GNU timeout. Cada orden ejecuta un programa completo, incluido el contraste con [los 179 representantes de Lean](../lean/Erdos160/Dobles.lean). Cada programa usa hasta ocho trabajadores locales. Ejecutar por separado.

```bash
gtimeout -k 2 1700 python3 dobles72.py desigualdades
gtimeout -k 2 1700 python3 dobles72.py independiente
```

[Tablas, controles y cobertura](../review/2026-12-21-dobles.md). Los dos deben dar 11, 9, 2, 4, 5, 19, 75, 16 y 38 clases en las [nueve longitudes máximas](../proofs/ciclos.md#máximo-por-tamaño-de-bloque). De ellas, 58 alcanzan las 72 posiciones. Una parada anticipada no acredita cobertura. Para reproducir la búsqueda concreta del ejemplo de longitud 73 con dos copias de cinco basta el patrón 01233 tras 31 posiciones.

```bash
gtimeout -k 2 120 python3 - <<'PY'
from tempfile import TemporaryDirectory
from dobles import compilar, comprobar, ejecutar
with TemporaryDirectory() as carpeta:
    exe = compilar(carpeta, 'desigualdades')
    w = ejecutar(exe, '73', '7', entrada='.'*31+'01233'*2+'.'*32+'\n')
    assert len(w) == 73 and w[31:41] == '01233'*2
    comprobar(w)
    print(w)
PY
```

## Desviarse una unidad

La [lista R](../proofs/un-fallo.md#un-único-fallo-monocromo) se reproduce con `-DDESVIO=4` y los argumentos `13864877323147165950 1 19500 0 17 0 0 2 5`. Desde `experiments/` con Python 3.13, C++20, Node y GNU timeout.

```bash
gtimeout -k 2 120 python3 saltos.py
node extremos.mjs
gtimeout -k 2 330 python3 - <<'PY'
from saltos import r, paso19, canon, capas, caminos, distancia
for recorrido in (capas, caminos):
    (_, radio, hist, formas), = recorrido([r])
    assert radio == 21 and hist == [0, 2, 119, 2810, 42139, 459467]
    assert set(map(canon, formas)) == set(map(canon, paso19()))
for verificador in ('distancia', 'contrastar-distancia'):
    distancia(paso19(), verificador)
PY
```

[Controles y tiempos](../review/2026-12-21-movimientos.md#la-lista-r). El [catálogo](saltos.py) contiene hasta R un total de 84 clases.

## Buscar en 78 y reconstruir 77 y 79

Desde `experiments` con C++20, Node.js y Python 3.13. La [búsqueda de H104](../review/2026-12-21-desde78.md) se reproduce con cuatro combinaciones de opciones. Para repetir solo el hallazgo bastan los dos primeros binarios de este bloque y la semilla indicada.

```bash
set -euo pipefail
tmp=$(mktemp -d)
c++ -std=c++20 -O3 -Wall -Wextra -Werror -DCOBERTURA=78 -DFOCO=5 -DIMPULSO -DDESVIO=4 buscar.cpp -o "$tmp/perdida"
c++ -std=c++20 -O3 -Wall -Wextra -Werror recortes.cpp -o "$tmp/recortes"
"$tmp/perdida" 14544735630244750554 1 19830 0 17 0 0 2 5 | awk '{print $3}' > "$tmp/semilla"
"$tmp/recortes" 77 7 47 0 < "$tmp/semilla" > "$tmp/ver"
awk '{print $2}' "$tmp/ver" | LC_ALL=C sort -u | cmp - decima77.txt
gtimeout -k 2 450 python3 otros77.py decima
python3 otros77.py decima "$tmp"
cat "$tmp/pares" "$tmp/bloques" > "$tmp/prueba"
c++ -std=c++20 -O3 -Wall -Wextra -DGRADO desigualdades.cpp -o "$tmp/desigualdades"
c++ -std=c++20 -O3 -Wall -Wextra independiente.cpp -o "$tmp/independiente"
gtimeout -k 2 820 "$tmp/desigualdades" 79 7 < "$tmp/prueba"
gtimeout -k 2 1580 "$tmp/independiente" "$tmp/prueba"
```

Para la muestra completa compilar también sin `-DDESVIO=4` y añadir `-DINTERVALO_GLOBAL=16` en otras dos compilaciones, una con desvío y otra sin él. Ejecutar cada binario con `104874 17650 19830 0 17 0 0 2 5`. Concatenar la tercera columna de sus salidas en `$tmp/listas` en el orden base, global, desvío, ambos. Los comandos siguientes prueban todos los recortes indicados y todas las inserciones que dejan hasta cuatro fallos. [Insertar](insertar.cpp) calcula una sola vez por hueco las filas que no lo tocan. Para cada terna restante, una cifra distinta de las otras dos salva la fila bicolor. Si las tres son iguales, el fallo es inevitable.

```bash
gtimeout -k 2 540 "$tmp/recortes" 79 7 49 1 < "$tmp/listas" > "$tmp/final79"
gtimeout -k 2 180 "$tmp/recortes" 78 7 47 0 < "$tmp/listas" > "$tmp/final78"
gtimeout -k 2 180 "$tmp/recortes" 77 7 47 0 < "$tmp/listas" > "$tmp/final77"
c++ -std=c++20 -O3 -Wall -Wextra -Werror insertar.cpp -o "$tmp/insertar"
gtimeout -k 2 65 "$tmp/insertar" < "$tmp/listas" > "$tmp/inserciones"
python3 - "$tmp" <<'PY'
from pathlib import Path
import sys
from saltos import canon, errores
base = Path(sys.argv[1])
v = sorted(set(map(canon, (base/'inserciones').read_text().split())))
assert len(v) == 13330 and all(len(errores(w)) <= 4 for w in v)
(base/'entrada').write_text(''.join(w+'\n' for w in v))
PY
c++ -std=c++20 -O3 -Wall -Wextra -Werror desplazar.cpp -o "$tmp/desplazar"
gtimeout -k 2 225 "$tmp/desplazar" uno 4 4 < "$tmp/entrada" > "$tmp/alcanzadas"
```

## Un solo color en 77

Desde `experiments` con Python 3.13 y C++20. [Uno77](uno77.py) emite cuatro soportes y sus ocho ampliaciones. E obliga al color 0 y F permite cualquiera de los seis restantes. La última comprobación falla si faltan listas de las marcas originales o si hay una solución de una ampliación. Comprobar también la terminación de cada enumeración, que debe emitir por el canal de diagnóstico 2, 2 y 8 plantillas, respectivamente. [Recuentos completos](../review/2026-12-20-interiores77.md#un-solo-color). Para las ampliaciones se pueden procesar las ocho líneas por separado y concatenar la salida, como en la prueba registrada.

```bash
set -euo pipefail
tmp=$(mktemp -d)
python3 uno77.py > "$tmp/marcas"
sed -n '1,2p' "$tmp/marcas" > "$tmp/m14"
sed -n '3,4p' "$tmp/marcas" > "$tmp/m24"
sed -n '5,12p' "$tmp/marcas" > "$tmp/extra"
for modo in GRADO GRADO_FIJO; do
  c++ -O3 -std=c++20 -Wall -Wextra -Werror -DREPARTOS_77 -D"$modo" desigualdades.cpp -o "$tmp/$modo"
done
c++ -O3 -std=c++20 -Wall -Wextra -Werror -DREPARTOS_77 independiente.cpp -o "$tmp/extremos"
for grupo in m14 m24 extra; do
  modo=GRADO_FIJO
  if [[ "$grupo" == m14 ]]; then modo=GRADO; fi
  gtimeout -k 2 1700 "$tmp/$modo" 77 7 < "$tmp/$grupo" > "$tmp/a$grupo"
  gtimeout -k 2 1700 "$tmp/extremos" "$tmp/$grupo" > "$tmp/b$grupo"
done
for p in a b; do
  python3 uno77.py "$tmp/${p}m14" "$tmp/${p}m24" "$tmp/${p}extra"
done
```

## Cruzar particiones y reconstruir mitades

Desde `experiments` con Python 3.13, C++20 y GNU timeout. Usar como `listas` las 70 600 palabras de [la muestra de 78](#buscar-en-78-y-reconstruir-77-y-79). [Cruce](mezclar.h) emite semilla al iniciar la búsqueda tabú, fallos, mejor palabra y estado inicial tras el cruce o un guion si el comienzo fue aleatorio. Para repetir una salida cruzada en 79, compilar el buscador con solo `-DIMPULSO -DFOCO=5` y pasar `semilla 1 pasos 0 17 desde estado 2 5`. El control con recálculo añade `-DAUDITAR` al binario de cruce. Las semillas dependen del generador de la biblioteca de C++ que se usó en el Mac.

```bash
set -euo pipefail
export LC_ALL=C
for n in 53 77 79; do
  c++ -std=c++20 -O3 -Wall -Wextra -Werror -DCOBERTURA="$n" -DIMPULSO -DFOCO=5 -DMEZCLAR buscar.cpp -o "$tmp/cruce$n"
done
while read -r semilla n cantidad pasos; do
  for modo in 0 1 2 3; do
    gtimeout -k 2 450 "$tmp/cruce$n" "$semilla" "$cantidad" "$pasos" "$modo" > "$tmp/m-$n-$pasos-$modo"
  done
done <<'MUESTRAS'
106122 53 2304 2100
106122 77 4288 4000
106122 79 4288 4000
106122 79 1600 16000
106509 77 4400 14920
106509 79 12320 16530
MUESTRAS
awk '{print $3}' "$tmp"/m-7[79]-* > "$tmp/cruces"
wc -l "$tmp/cruces" "$tmp/listas"
gtimeout -k 2 220 "$tmp/recortes" 77 7 45 0 < "$tmp/cruces" > "$tmp/tramos"
c++ -std=c++20 -O3 -Wall -Wextra -Werror mitad.cpp -o "$tmp/mitad"
c++ -std=c++20 -O3 -Wall -Wextra -Werror -DENUMERAR -DGRADO desigualdades.cpp -o "$tmp/estricto"
python3 mitad.py "$tmp/mitad"
python3 mitad.py "$tmp" "$tmp/listas" "$tmp/cruces"
for n in 77 78 79; do
  limite=0
  if [[ "$n" = 79 ]]; then limite=1; fi
  gtimeout -k 2 440 "$tmp/estricto" "$n" 7 < "$tmp/medias$n" > "$tmp/e$n"
  gtimeout -k 2 1490 "$tmp/mitad" 7 "$limite" < "$tmp/medias$n" > "$tmp/r$n"
  diff <(sort "$tmp/e$n") <(awk '$1==0 {print $2}' "$tmp/r$n" | sort)
done
```

[El contraste de las mitades](mitad.py) se puede ejecutar por separado con el binario como único argumento. El [buscador por parejas](mitad.cpp) comprueba de nuevo todas las progresiones de cada salida por sus extremos. [Resultados y alcance](../review/2026-12-21-movimientos.md#reconstrucción-por-paridades).

## Prescribir diecinueve posiciones

Desde la carpeta del problema, con Python 3.13, C++20 y Lean 4.37.1. Las órdenes siguientes se ejecutan por separado. [Escalas](escalas.py) sin argumentos comprueba directamente los testigos de ocho colores y no necesita compilar. Con un método, genera los dominios para las siete enumeraciones, compila el programa con aserciones y contrasta sus resultados con las [39 listas](escalas.txt). La versión para longitud variable del enumerador por extremos aplica la fórmula del recuento de filas y desempata por grado. [Tabla de comprobación](../review/2026-12-21-escalas.md#siete-colores).

```bash
python3 experiments/escalas.py
gtimeout -k 2 1700 python3 experiments/escalas.py desigualdades
gtimeout -k 2 1700 python3 experiments/escalas.py independiente
gtimeout -k 2 1700 bash paper/verify-scales.sh
```

Para regenerar los testigos positivos, compilar `desigualdades.cpp` con `-std=c++20 -O3 -DGRADO`. Pasar en orden los moldes de `plantillas(79, d, list(palabras()))` para $d=1,2,3,4$. Invocar el binario con `79 8` y un solo molde por la entrada estándar. Guardar una línea de 79 cifras por molde y comprimir con gzip. Basta cualquier lista que respete las marcas y las filas. El archivo comprimido se verifica por su contenido. El [chequeo de Lean](../paper/verify-scales.sh) vuelve a generar todos los patrones, en los dos sentidos, y comprueba sus propias listas de ocho colores junto con los demás teoremas de [Escalas](../lean/Erdos160/Escalas.lean).

## Medir la búsqueda libre

Desde `experiments` con Apple Clang 21 y GNU timeout. [Algoritmo, simetrías y límites](../review/2026-12-21-coste.md). El [estimador](estimar.h) recibe longitud, paleta, repeticiones, semilla y umbral del peso. Cada línea de entrada da $A,B,F$ y un indicador de inversión. El corte cero recorre el árbol completo. En 79 con siete colores cualquier acierto se imprime y detiene la búsqueda. La salida ordinaria da esos cuatro parámetros y, por orden, la estimación de nodos, su error estándar, las visitas reales, las hojas reales, los segundos medidos, los días extrapolados y la razón entre el máximo individual y la media. Las secuencias pseudoaleatorias de la biblioteca de C++ pueden variar entre plataformas.

```bash
set -euo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++20 -Wall -Wextra -Werror -DESTIMAR desigualdades.cpp -o "$tmp/estimar"
printf '13 0 0 1\n13 2 1 1\n16 2 0 1\n19 2 1 1\n16 2 0 0\n' > "$tmp/opciones"
printf '16 2 0 1\n' > "$tmp/una"
"$tmp/estimar" 33 5 1 5 0 < "$tmp/opciones"
"$tmp/estimar" 34 5 1 5 0 < "$tmp/opciones"
"$tmp/estimar" 34 5 110000 11331 7000 < "$tmp/opciones"
gtimeout -k 2 62 "$tmp/estimar" 53 6 125000 113220 1350000 < "$tmp/una"
gtimeout -k 2 263 "$tmp/estimar" 53 6 1 1 0 < "$tmp/una"
gtimeout -k 2 390 "$tmp/estimar" 79 7 63020 113314 35000000000 < "$tmp/opciones"
```

## Prescribir una progresión cualquiera

Desde la carpeta del problema, con Python 3.13, C++20 y las aserciones habilitadas. El primer comando de generación produce los testigos por la salida estándar. Si se dispone del archivo de la nota puede omitirse. Los verificadores necesitan únicamente la biblioteca estándar de su lenguaje y gzip. [Demostración](../proofs/prescripciones.md) · [Controles y tiempos](../review/2026-12-21-prescripciones.md).

```bash
set -euo pipefail
tmp=$(mktemp -d)
gtimeout -k 2 1560 python3 experiments/prescripciones.py --generar > "$tmp/prescripciones.txt.gz"
gtimeout -k 2 350 python3 experiments/prescripciones.py "$tmp/prescripciones.txt.gz"
c++ -O3 -std=c++20 -Wall -Wextra -Werror experiments/contrastar-prescripciones.cpp -o "$tmp/revisar"
gzip -dc "$tmp/prescripciones.txt.gz" | gtimeout -k 2 120 "$tmp/revisar" > "$tmp/cuentas"
awk '{a+=$2; b+=$3; c+=$4; d+=$5} END {print a,b,c,d}' "$tmp/cuentas"
```

Por orden, la tabla del [contraste](contrastar-prescripciones.cpp) indica longitud del intervalo, ubicaciones con palabra internamente válida, las compatibles con las ternas, casos finales antes de reflejar y testigos. Las sumas esperadas son `199372714 80591619 644419 322932`. En 79 la fila es `79 8082901 3183795 552670 276619`. Se vuelve a comprobar que hay 671 patrones con ubicación en 20 sitios y ninguno de longitud mayor en 79.

El [generador](prescripciones.py) llama a [desigualdades](desigualdades.cpp) con `-DTEST -DCENTRAR -DEQUILIBRAR`. Se ordenan los dominios no unitarios con el tercer criterio del [estimador](../review/2026-12-21-coste.md#árbol-que-se-mide) y los colores permitidos por frecuencia creciente entre las posiciones fijadas. El archivo descomprimido tiene una lista de cifras por línea en el orden de longitud del patrón, palabra normalizada lexicográfica, paso y margen izquierdo. El margen derecho queda determinado. No se suprimen los ceros iniciales. La comprobación permite cualquier testigo válido en cada línea.

## Las 426 clases de 75 y el hueco en cuatro

Desde `experiments/`, con Python 3.13 y C++20. Las dos primeras ejecuciones comprueban por separado el [tercer grupo](hueco75.txt). La tercera reproduce además la búsqueda de sus primeras 200 clases y las 226 que se obtienen a partir de ellas.

```bash
set -euo pipefail
gtimeout -k 2 1200 python3 hueco75.py
gtimeout -k 2 1200 python3 contrastar-tramos.py hueco
gtimeout -k 2 1650 python3 hueco75.py origen
```

[Resultado y alcance](../proofs/tramos.md#otras-426-clases-y-1270-tramos) · [Controles y parámetros](../review/2026-12-21-hueco75.md)

## Progresiones de 18 términos

Desde la carpeta del problema con Python 3.13, C++20, GNU timeout y la instalación de Lean del repositorio. [Tabla de control y límites](../review/2026-12-21-escalas18.md). Los comandos numéricos usan como máximo cuatro procesos de búsqueda. Cada ejecución prueba los cuatro pasos. Se barajan las plantillas con semilla 1204647 y se agrupan en lotes de seis para el último paso y de cien para los anteriores. No se rompe una búsqueda por tiempo entre los lotes.

```bash
set -euo pipefail
gtimeout -k 2 1650 python3 experiments/escalas18.py desigualdades
gtimeout -k 2 1650 python3 experiments/escalas18.py independiente
cd lean
export LEAN_NUM_THREADS=1
gtimeout -k 2 120 lake build Erdos160.Escalas18
archivo=$(mktemp)
gtimeout -k 2 120 lake env leanexport Erdos160.Escalas18 -- Erdos160.Escalas18.{alcanzadas,limites,cinco} > "$archivo"
bin="$(lean --print-prefix)/bin"
gtimeout -k 2 120 "$bin/leanchecker" --from-export "$archivo"
gtimeout -k 2 120 "$bin/con-ron" --verified --jobs=1 "$archivo"
```

## Los cinco escalones

Desde la carpeta del problema. Se necesitan Python 3.13, C++20, gzip y GNU timeout. Se comprueba cada paleta por separado. Los tamaños máximos correspondientes a 4, 5, 6, 7 y 8 colores son 9, 12, 15, 36 y 79. Se conserva la interfaz anterior para la paleta de ocho.

```bash
set -euo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++20 -Wall -Wextra -Werror experiments/contrastar-prescripciones.cpp -o "$tmp/revisar"
for k in 4 5 6 7 8; do
    f="$tmp/prescripciones$k.txt.gz"
    gtimeout -k 2 1560 python3 experiments/prescripciones.py --generar "$k" > "$f"
    gtimeout -k 2 350 python3 experiments/prescripciones.py "$f" "$k"
    gzip -dc "$f" | gtimeout -k 2 120 "$tmp/revisar" "$k" > "$tmp/cuentas$k"
    awk '{a+=$2; b+=$3; c+=$4; d+=$5} END {print a,b,c,d}' "$tmp/cuentas$k"
done
gtimeout -k 2 360 python3 experiments/umbrales.py
```

[Umbrales](umbrales.py) comprueba además todas las prescripciones compatibles de longitudes de intervalo 10, 13, 16 y 37, sin pasar antes a un patrón mayor. Se lee el catálogo de [23 excepciones](umbrales.txt). Un punto representa una cifra libre. En la salida figuran la capacidad de la paleta, la longitud del intervalo, el número de casos internos, los compatibles, las clases después de la inversión y las que no admiten completarse con esa paleta. [Auditoría y cifras](../review/2026-12-21-escalones.md).

## Prueba de cobertura de las cinco paletas

Desde la carpeta del problema, con Lean 4.37.1 y los requisitos de [los cinco escalones](#los-cinco-escalones).

```bash
gtimeout -k 2 1700 bash paper/verify-prescriptions.sh
```

[El guion](../paper/verify-prescriptions.sh) lee `paper/output/prescriptions4.txt.gz`, las variantes 5, 6, 7 y `paper/output/prescriptions.txt.gz` para ocho. Regenera en un directorio temporal cualquier tabla que falte. Comprueba las cinco en Python y C++ y compara las [23 excepciones](umbrales.txt). [Certificar](certificar.py) escribe en el mismo directorio los módulos de datos de Lean. Los cuatro números de control son 37 774 palabras normalizadas, 896 grupos, 13 786 combinaciones de grupo, paleta y ubicación, y 446 930 listas contando las orientaciones centrales repetidas.

La compilación ordinaria de la biblioteca demuestra la reducción. **Ejecutar el guion es imprescindible para obtener las conclusiones sin la premisa de cobertura.** Se espera que los tres teoremas de `Erdos160.Cierre` usen solo `propext`, `Classical.choice` y `Quot.sound`. Se exportan junto a los ejemplos de necesidad y de 20 marcas. Los dos últimos comandos vuelven a comprobar la misma prueba con `leanchecker` y `con-ron --verified`. [Qué se verifica](../review/2026-12-21-escalones.md#cobertura-en-lean).

## Progresiones de 17 términos

Desde la carpeta del problema, con Python 3.13, C++20 y enteros de 128 bits para el recorrido por máscaras. Se puede ejecutar cada línea por separado. Los dos últimos cálculos de 79 usan cinco y siete procesos respectivamente. La ausencia de una salida final para las 5201 plantillas deja el recorrido incompleto.

```bash
gtimeout -k 2 120 python3 experiments/probar-opuestos.py
gtimeout -k 2 850 python3 experiments/escalas17.py cortos desigualdades
gtimeout -k 2 1250 python3 experiments/escalas17.py cortos independiente
gtimeout -k 2 1000 python3 experiments/escalas17.py cortos opuestos
gtimeout -k 2 1700 python3 experiments/escalas17.py cuatro desigualdades
gtimeout -k 2 1700 python3 experiments/escalas17.py cuatro opuestos
```

[El contraste](probar-opuestos.py) compara listas y nodos de [opuestos](opuestos.cpp) con [la referencia](independiente.cpp). [El guion](escalas17.py) usa las plantillas de [18 posiciones](escalas18.py), con longitud deducida de la palabra. En el modo `cortos` coteja las clases de los tres primeros pasos con los [32 representantes](escalas17.txt) y prueba prolongaciones a ambos lados. En `cuatro` comprueba cada respuesta y cuenta las plantillas y los nodos acumulados. En caso de testigo en 79, lo imprime y se detiene para volver a comprobarlo con `verificar.mjs`. [Cifras y límites](../review/2026-12-21-escalas17.md).

```bash
set -euo pipefail
cd lean
export LEAN_NUM_THREADS=1
gtimeout -k 2 240 lake build Erdos160.Escalas17 Erdos160.Escalas18
archivo=$(mktemp)
gtimeout -k 2 160 lake env leanexport Erdos160.Escalas17 -- Erdos160.Escalas17.{alcanzadas,limites,cinco} > "$archivo"
bin="$(lean --print-prefix)/bin"
gtimeout -k 2 170 "$bin/leanchecker" --from-export "$archivo"
gtimeout -k 2 170 "$bin/con-ron" --verified --jobs=1 "$archivo"
```

## Progresiones de 26 términos

Desde la carpeta del problema con Python 3.13, C++20, GNU timeout y Lean 4.37.1. El modo sin argumentos de [escalas26.py](escalas26.py) revisa los 26 representantes y las 243 colocaciones de los dos patrones. Los modos de búsqueda regeneran el catálogo y comprueban las exclusiones de [la auditoría](../review/2026-12-21-escalas26.md). A usa como máximo unos 300 MB de archivos temporales. B no necesita generar el archivo de palabras.

~~~bash
set -euo pipefail
python3 experiments/escalas26.py
gtimeout -k 2 1450 python3 experiments/escalas26.py desigualdades
gtimeout -k 2 1650 python3 experiments/escalas26.py opuestos
cd lean
export LEAN_NUM_THREADS=1
gtimeout -k 2 250 lake build Erdos160.Patrones
archivo=$(mktemp)
gtimeout -k 2 160 lake env leanexport Erdos160.Patrones -- \
    Erdos160.Escalas17.{alcanzadas,limites,cinco} \
    Erdos160.Escalas26.{alcanzadas,limites,seis} \
    Erdos160.Patrones.{sirve17,sirve26,minimo17,minimo26} > "$archivo"
bin="$(lean --print-prefix)/bin"
gtimeout -k 2 170 "$bin/leanchecker" --from-export "$archivo"
gtimeout -k 2 170 "$bin/con-ron" --verified --jobs=1 "$archivo"
~~~

Para obtener las listas de ocho se compila [desigualdades](desigualdades.cpp) con `-std=c++20 -O3 -DCENTRAR -DTEST -DEQUILIBRAR` y se le pasa `79 8` junto a una plantilla por línea con las marcas de la primera línea de cada archivo [de 17](patron17.txt) y [de 26](patron26.txt) en el orden de `ubicaciones`. Los sitios libres se escriben como puntos. Las pruebas no dependen de recuperar la misma lista.

## Patrones de cinco colores en 79

[Traslados](traslados28.py) verifica las 5533 listas de la palabra de 28 y la cobertura de 1 760 092 pares de progresiones. [Cinco en 79](cinco79.py) comprueba los otros 81 testigos y reconstruye los vetos de los máximos 32, 30 y 28. [Comandos, formatos y alcance](../review/2026-12-21-traslados.md). El [último ensayo de búsqueda en 79](../review/2026-12-21-extremos.md) se reproduce por separado desde sus 5231 entradas.

## Diecisiete marcas de paso cuatro en 65

[paso4.py](paso4.py) genera las 970 plantillas de [H136](../hypotheses.md#extremo-exacto-para-las-marcas-a-distancia-cuatro). Los modos `desigualdades` y `opuestos` escriben las listas de 65 en la salida estándar y el progreso por el canal de diagnóstico. El modo `resumen` agrupa por plantilla, normaliza los nombres libres y emite una huella por grupo. [Control con nueve plantillas, significado de las huellas y paso posterior](../review/2026-12-21-paso4.md).
