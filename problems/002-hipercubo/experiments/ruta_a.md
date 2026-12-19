# Ruta A · Barrido histórico por cortes

**Cerrado para construir 1533.** Este ejecutor conserva dos caras con todos los cuadrados impares. La [cota de 1532](../proofs/dos-mitades-impares.md) cubre cualquier tamaño de cambio. Conservamos los comandos para reproducir los ensayos. La [ruta A actual](../rutas/construir-1533.md) utiliza otras caras.

El [ejecutor](ruta_a.py) busca 1533 aristas sin cuadrados en el corte 0 de Bil812. Fija la mitad baja y busca cambios de la mitad alta que conserven 682 aristas y admitan al menos 169 puentes. **No cubre las mitades que pierden aristas interiores ni demuestra una exclusión general.** Parte de los [resultados hasta dieciséis](../proofs/mitades.md#cambios-de-dieciséis-vértices).

## Desde la raíz del repositorio

Preparado para Python 3.11 o posterior, macOS o Linux y un compilador `c++` con C++17 (Clang o GCC). Usa un proceso de cálculo local. No envía avisos externos, no instala dependencias y no hace commits.

Para ver los repartos y el número de bloques por tamaño sin compilar ni buscar, usa el modo de planificación.

```bash
python3 problems/002-hipercubo/experiments/ruta_a.py --plan --hasta 20
```

Para iniciar o reanudar, este ejemplo fija como límites el tamaño 20 y una hora de cálculo. Son parámetros de ejemplo. El [diario](../journal.md#18-de-diciembre-de-2026--veinte-vértices) recoge la ejecución hasta veinte.

```bash
python3 problems/002-hipercubo/experiments/ruta_a.py --hasta 20 --minutos 60
```

- El programa siempre empieza leyendo los certificados de 8 a 16. Para cada tamaño siguiente solo calcula los bloques sin confirmar. Puedes aumentar `--hasta` al reanudar. Es obligatorio y admite de 17 a 128, ya que el complemento induce el mismo corte.
- `--minutos` es opcional, entero y por ejecución. Se cuenta después de compilar. El programa comprueba el plazo entre bloques y limita el tiempo del proceso C++. Puede terminar de procesar en Python los resultados que ya ha recibido. Sin esta opción no hay límite de tiempo.
- Se para al alcanzar el objetivo, completar el último tamaño, agotar el tiempo o recibir Ctrl+C o SIGTERM. Una pausa por tiempo termina con código 0 y una interrupción controlada con 130. Un error de ejecución termina con 1. No se avanza a otro tamaño tras un error.
- Si un mismo bloque agota siempre el presupuesto, aumenta los minutos. No hay reanudación dentro del recorrido de un solo mínimo.

## Segundo plano en macOS

Desde la raíz, ejecuta los controles. Usan temporales y puedes pasarlos mientras hay un barrido activo.

```bash
exp=problems/002-hipercubo/experiments
out="$exp/resultados_ruta_a"
mkdir -p "$out"
(set -o pipefail; python3 "$exp/test_ruta_a.py" -v 2>&1 | tee -a "$out/controles.log")
```

Si terminan con `OK` y no hay otro barrido activo, puedes iniciar o reanudar hasta 25 sin límite de tiempo. Para pasar una ejecución en primer plano a este modo, páusala antes con Ctrl+C y espera a que vuelva el prompt.

```bash
nohup caffeinate -i python3 -u "$exp/ruta_a.py" --hasta 25 </dev/null >>"$out/terminal.log" 2>&1 &
```

`nohup` permite cerrar la terminal y `caffeinate -i` evita el reposo por inactividad mientras dure el cálculo. Mantén abierta la tapa del portátil. Usa `tail -f "$out/progreso.log"` para seguir cualquier ejecución o `tail -f "$out/terminal.log"` para ver también los errores de la iniciada en segundo plano. Ctrl+C en `tail` solo termina la visualización.

## Reanudación y errores

Todos los resultados persistentes se escriben en `problems/002-hipercubo/experiments/resultados_ruta_a/`, con independencia del directorio desde el que se invoque el script. Git ignora el directorio completo. Conserva una copia aparte si necesitas trasladar el cálculo a otro equipo.

| Archivo | Qué contiene |
|---|---|
| `progreso.log` | Inicio, avance, pausas por tiempo y cierres por tamaño |
| `errores.log` | Fecha y traza del fallo, con la salida de error del barrido si la hay |
| `compilacion.log` | Mensajes del compilador de cada ejecución |
| `17/previos.bloque` | Extensiones y uniones de componentes del tamaño 17 |
| `17/000.bloque` … `17/239.bloque` | Resultados de cada mínimo, incluso si no hay candidatos |
| `17/certificados.txt` y `17/resumen.json` | Resultados de un tamaño completo, con recuentos por origen, reparto y número de aristas |
| `objetivo.txt` y `objetivo.cert` | Aristas de la construcción y certificado de puentes si se alcanza el objetivo |

Los demás tamaños usan la misma estructura. Cada bloque lleva una suma SHA-256 asociada a su tamaño y nombre. Se escribe en un temporal, se sincroniza y se renombra. Un temporal interrumpido no se considera un resultado. El bloqueo del sistema impide dos escritores simultáneos y se libera cuando muere el proceso. La presencia del archivo `.lock` por sí sola no indica que esté activo.

Si falla, copia la línea `ERROR ruta A` de la terminal. Contiene fecha, tipo de error y, cuando corresponde, tamaño y bloque. Corrige la causa y repite el comando. El programa relee los bloques válidos aunque falten los resúmenes. Si detecta un bloque dañado, conserva el archivo para diagnóstico y apártalo del directorio de trabajo antes de repetir. No borres los demás. Si se descubre un error matemático que invalide resultados previos, hay que apartar los bloques afectados y los tamaños posteriores que dependían de ellos.

## Qué se puede predecir

Para un tamaño $k$ se conocen de antemano los mínimos posibles, de $0$ a $256-k$. Para los candidatos fuera de las extensiones, el lado menor $i$ de la partición por paridad satisface $k-i\le\binom{i}{2}$ e $i\le k/2$. Es la [cuenta de parejas](../proofs/mitades.md#cobertura-de-los-cambios-de-dieciséis). El recorrido cubre todos esos repartos a la vez. A tamaño 17 hay 959 extensiones distintas y los repartos 6 + 11, 7 + 10 y 8 + 9. Para tamaños posteriores el número de extensiones depende de las soluciones de la etapa anterior. Se calcula y deduplica al llegar a ella.

El argumento de cobertura es inductivo. Si aparece una mitad con más de 682 aristas, el ejecutor se detiene para revisar el supuesto y deja las posiciones en el diagnóstico. Suponiendo comprobados todos los tamaños menores, hay tres casos.

1. **Extensiones.** Una eliminación conserva 682. Se prueba cada posición exterior a cada conjunto del tamaño anterior.
2. **Uniones.** Si el grafo original inducido por el cambio es inconexo, su variación de tamaño es la suma de las variaciones de sus componentes menos dos por cada arista del cubo entre ellas. Ninguna componente puede ganar por la hipótesis inductiva. Para conservar 682 deben conservarlas todas y no puede existir ninguna arista del cubo entre ellas. Cada parte tiene al menos ocho vértices. Basta separar una componente del resto y combinar dos soluciones anteriores sin puntos comunes ni adyacencias cruzadas. El resto puede ser a su vez inconexo. Se eliminan duplicados y extensiones ya tratadas.
3. **Conexos restantes.** Retirar cualquier posición pierde al menos dos aristas, por lo que todas las posiciones elegidas tienen grado final de al menos cinco. El [barrido en anchura](barrido_dieciseis.cpp) fija su mínimo y decide cada vecino una vez. Para alcanzar cinco, los déficits máximos en las dos paridades requieren incorporaciones disjuntas. Si su suma excede los huecos libres, la rama es imposible. El barrido puede visitar conjuntos que pierden aristas. Se evalúa el corte exacto de cada uno.

Para cada cambio que conserva 682, se certifica el máximo de puentes por emparejamiento y puentes compatibles. El [verificador](verificar_corte_ocho.py) comprueba el flujo y las parejas de vértices. Un acierto exige además comprobar directamente los 4608 cuadrados antes de escribir la construcción. La verificación de cada certificado no sustituye al contraste independiente de la cobertura para un futuro artículo.

## Controles preparados

```bash
python3 problems/002-hipercubo/experiments/test_ruta_a.py
```

Prueban el plan, los conjuntos separados, la interrupción, la corrupción de un bloque, la salida incompleta del motor y un caso conocido de dieciséis vértices. Usan temporales y no inician la búsqueda de diecisiete.
