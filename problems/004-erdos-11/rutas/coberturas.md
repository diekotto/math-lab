# C · Buscar una familia infinita de excepciones

[Partida 004](../README.md) · [Fuentes](../literature.md) · 82/100 · Propuesta

**Pregunta.** ¿Existen finitos primos impares distintos $p_i$ y residuos $a_i$ tales que las clases $a_i\bmod d_{p_i}$ cubran todos los enteros, donde $d_p$ es el menor $d>0$ con $2^d\equiv1\bmod p^2$?

**Victoria.** Entregar una cobertura completa y un verificador independiente. Por el [teorema 5 de Granville y Soundararajan](https://dms.umontreal.ca/~andrew/PDF/wieferich.pdf#page=5), bastaría exigir que $n$ fuera impar y que $n\equiv2^{a_i}\bmod p_i^2$ para todo $i$, tomando representantes no negativos. Cada exponente, incluido cero, quedaría bloqueado por algún cuadrado. El teorema chino del resto daría una progresión infinita de excepciones y refutaría la conjetura de Erdős.

**Por qué 82.** Cada primo aporta a lo sumo una clase y no elegimos su periodo. Los autores conjeturan que tal cobertura es imposible. Demostrar esa imposibilidad resolvería su conjetura 2 y dejaría abierta la [ruta B](crecimiento.md). Podrían existir excepciones cuyos primos cambien con $n$.

## Primer descarte y control

Una familia candidata requiere $\sum_i 1/d_{p_i}\ge1$ por la cota de la unión. Conviene aplicarla con fracciones exactas antes de buscar residuos. Incluso al superar ese umbral los solapamientos pueden impedir la cobertura.

Para 3, 5 y 7 los periodos son 6, 20 y 21. En 420 exponentes consecutivos las tres clases cubren a lo sumo $70+21+20-1=110$, porque las dos últimas se cortan una vez. Se alcanza con las clases 0 módulo 6, 1 módulo 20 y 1 módulo 21. La primera es disjunta de las otras dos por paridad y por residuo módulo 3. Quedan exactamente 310 posiciones en el peor caso.

**Primera jugada propuesta.** Reproducir el máximo 110 por enumeración y por conteo de intersecciones. Con un conjunto finito de primos más amplio, obtener una cota superior de cobertura y medir cuánto se pierde por solapamiento. Acordar presupuesto antes de ampliar una búsqueda costosa.

**Certificado.** Verificar primalidad, distinción y periodos mínimos. Para cada $d_p$ comprobar la potencia correspondiente y descartar $d_p/q$ para todo primo $q$ que lo divida. Cubrir cada residuo módulo el mínimo común múltiplo de los periodos o demostrar una descomposición exhaustiva equivalente. Comprobar la progresión de impares obtenida contra las congruencias originales. Una exclusión acotada solo vale para los primos y clases cubiertos por la prueba.
