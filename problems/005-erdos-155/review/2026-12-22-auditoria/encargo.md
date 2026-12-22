# Encargo común · auditoría de la partida 005 (Erdős 155)

Repositorio: raíz de `math-lab`. Carpeta del problema: `problems/005-erdos-155` (en adelante `P`). Trabaja en español.

## Contexto

Un agente produjo en dos días 76 archivos de pruebas (`P/proofs/`), 46 de revisión (`P/review/`), unos 60 programas (`P/experiments/`), un proyecto Lean (`P/lean/`) y dos manuscritos (`P/paper/`). Nadie humano ha comprobado nada. Tu trabajo es decidir qué es verdad. Lo que quede en el repositorio debe ser veraz, verificable y usable en el futuro. No asumas que algo es correcto porque el repositorio diga que ya se revisó.

Definiciones (de `P/README.md`): un conjunto de Sidon tiene todas las sumas de pares (con repetición) distintas, o equivalentemente todas las diferencias positivas distintas. $F(N)$ es el máximo tamaño de un Sidon en $\{1,\dots,N\}$. $J_m$ es el menor $N$ con $F(N)\ge m$; la longitud óptima de una regla de Golomb de $m$ marcas es $J_m-1$. Erdős 155: ¿para todo $k$ existe $N_0(k)$ con $F(N+k)\le F(N)+1$ para $N\ge N_0$? Un «fallo» (para $k=3$) es un $N\ge1$ con $F(N+3)\ge F(N)+2$. Lee `P/README.md` y `P/literature.md` para el resto del vocabulario.

## Qué hacer con cada archivo de prueba asignado

1. **Enunciado.** Extrae el resultado principal con cuantificadores, dominio e hipótesis exactos.
2. **Revisión adversarial.** Intenta refutarlo. Busca el primer paso injustificado: circularidad, casos omitidos, cambios de cuantificador o dominio, teoremas citados fuera de sus hipótesis, constantes mal arrastradas, $o(1)$ que no son uniformes, cotas numéricas que no salen. Comprueba numéricamente las constantes decisivas (p. ej. con Python y `fractions`/`mpmath` si está disponible) cuando sea barato. Distingue «falso», «hueco que se puede cerrar (di cómo)» y «correcto».
3. **Cómputo.** Para cada programa citado, ejecútalo y compara su salida con las cifras que afirman las pruebas, revisiones, el diario (`P/journal.md`) y el `P/README.md`. Lee el código: ¿calcula realmente lo que se afirma? ¿cubre todos los casos? ¿usa aritmética exacta? ¿hay podas sin justificar?
4. **Resúmenes.** Comprueba que lo que dicen `P/README.md`, `P/journal.md`, `P/roadmap.md` y `research/active.md` sobre esos resultados coincide con lo que la prueba establece (ni más fuerte ni distinto).
5. **Revisiones previas.** Solo después de formar tu propio juicio, lee los archivos de `P/review/` relacionados y comprueba si las objeciones que registran quedaron de verdad resueltas en el texto actual.

## Reglas

- **No modifiques nada dentro del repositorio.** Para ejecutar, copia lo necesario a un directorio temporal propio bajo `$TMPDIR` (algunos programas escriben archivos). Compila C++ con `c++ -O2 -std=c++20` u opciones que indique el propio archivo.
- Presupuesto de cálculo: como máximo **30 minutos de reloj por ejecución**, **un solo hilo por ejecución** y no más de dos ejecuciones simultáneas tuyas (otros revisores comparten la máquina, 10 núcleos). Si una ejecución se prevé más larga, mide una parte, estima y no la lances; anótala como «no reejecutada» con la estimación.
- No relances los barridos de diámetro 587 (`barrido.cpp`, `contraste_barrido.cpp` sobre 587); están en pausa por decisión humana.
- No contactes con nadie ni publiques nada. Puedes consultar la web para comprobar referencias si tienes herramienta para ello.
- Python: `python3` (3.15). Si falta un paquete, dilo; no lo instales globalmente.

## Informe

Guarda el informe completo en el archivo que te indique el encargo (bajo `review/2026-12-22-auditoria/`) y devuélvelo también como respuesta final. Formato:

```
# Bloque <nombre>

## <archivo.md>
- Enunciado: ...
- Veredicto: CORRECTO | CORRECTO CON RESERVAS | HUECO | FALSO | NO VERIFICADO
- Primer paso problemático (si lo hay): cita literal + por qué.
- Cómputo: comando · tiempo · ¿coincide? (cifras esperadas vs obtenidas)
- Discrepancias con README/diario/hoja de ruta/active.md: ...
- Corrección mínima propuesta (si procede): ...
```

Termina con una tabla resumen (archivo · veredicto · una línea) y una lista de las afirmaciones concretas de `P/README.md`/`research/active.md` que habría que rebajar o retirar, citando la frase. Sé concreto y conciso; no repitas las pruebas.
