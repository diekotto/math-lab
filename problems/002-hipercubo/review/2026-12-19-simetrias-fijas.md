# Control de las simetrías con vértices fijos

**Extremos intercambiados.** En el [argumento de las involuciones](../proofs/simetrias-fijas.md) se ha trasladado un punto fijo a cero. La permutación así obtenida conserva la paridad y no puede invertir una arista. Esta premisa faltaría en una composición de transposiciones y una traslación sin punto fijo. La prueba no pretende cubrirla.

**Cuatro parejas.** El promedio de los grados en los puntos fijos solo fuerza 32 unidades positivas, compatible con las 35 disponibles con 1533. El paso que cierra el caso usa el número impar de aristas elegidas entre las 16 aristas fijas y la paridad del grado en los extremos de una ausente. Ambos extremos son distintos. No hace falta suponer que los demás grados sean cinco.

**Los dos cuadrados fijos en el giro.** Los conjuntos de vecinos en las siete direcciones están en niveles de peso uno y seis de los bits del giro. Son disjuntos y no incluyen puntos fijos. El grado cuatro usado allí es interno en siete dimensiones. Las aristas de las otras dos direcciones se cuentan por separado.

**Presupuesto.** En un cuadrado fijo con las cuatro esquinas de grado siete cada arista está en un único cuadrado vacío. Una incidencia aporta al menos $4/9$ aunque la arista de enfrente sea fuerte. La cota es sobre el excedente que conserva cada cuadrado después de las reservas. Ninguna de sus aristas es especial porque los extremos tienen grado siete. Una simple media sobre todos los cuadrados vacíos no daría la misma conclusión.

**Contraste.** `python3 -B paper/fixed.py` desde la carpeta del problema. Se recorrieron las órbitas de las 2304 aristas en los cinco casos. Se comprobaron los recuentos de puntos fijos, de cuadrados invariantes en cada pareja, las dos capas de 28 vecinos, los residuos módulo siete y la incompatibilidad de los excedentes con las normas 64 y 50. La prueba no depende del programa.
