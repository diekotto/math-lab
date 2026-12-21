# Borradores para revisión humana

## Una cota de cardinalidad para conjuntos de Sidon finitos

[Manuscrito en inglés](sidon.tex) · [Antecedentes](../literature.md#energía-de-las-reglas) · [Segunda prueba en español](../proofs/traslaciones.md) · [Inversión](../proofs/incrementos.md) · [Primera vía](../proofs/energia.md)

El teorema 1 acota el diámetro medio de reglas que comparten un límite de multiplicidad. El corolario 2 identifica qué distribución tendrían que tener las marcas de los extremos en el límite de igualdad. El corolario 3 da una cota para $F$ con error aditivo que tiende a cero y otra para sus incrementos. El corolario 4 la aplica al espaciado de los fallos de paso tres de Erdős 155. El [teorema 5 y el corolario 6](../proofs/efectiva.md) dan una alternativa efectiva con término $1/5$ en lugar de $4/9$ desde $2^{22}$. Se conservan las [observaciones sobre la primera parte](../review/2026-12-21-manuscrito.md) y la [revisión de la prueba efectiva](../review/2026-12-21-efectiva.md). Sigue abierta la posibilidad de infinitos fallos aislados.

La prueba es analítica. No depende de los óptimos publicados, los programas de búsqueda, Lean ni una tabla de valores precalculados. El manuscrito incluye el argumento para el perfil de Cintioli y sus identidades de traslación. Revisar especialmente el signo en la convolución de la sección 6, las constantes uniformes en familias y el cambio de variable de la sección 8.

### Reproducción

Desde este directorio, con Tectonic 0.17.0 y sus paquetes ya en caché, más las utilidades de Poppler para inspeccionar el PDF.

```bash
set -euo pipefail
mkdir -p output/pdf
tectonic --only-cached --keep-logs --outdir output/pdf sidon.tex
pdfinfo output/pdf/sidon.pdf
pdftoppm -scale-to 1100 -png output/pdf/sidon.pdf output/pdf/pagina
```

En una instalación sin caché hay que obtener primero los paquetes de TeX. El fuente es autónomo e incluye la bibliografía. Solo se versiona el fuente. Se ha repetido la compilación local con una copia aislada de ese fichero y se han inspeccionado las trece páginas.

### Responsabilidad editorial

La dirección y la elección del problema fueron humanas. Codex desarrolló las pruebas, redactó el manuscrito y realizó las comprobaciones internas con asistencia de modelos de OpenAI. El documento no asigna autoría. Quedan pendientes la lectura y defensa humanas, el contraste de prioridad y cualquier decisión sobre autoría, licencia o canal de difusión. No se ha enviado ni publicado.
