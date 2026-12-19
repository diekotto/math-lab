# Revisión de las proyecciones binarias

**Pregunta.** ¿Se puede deducir de la [prueba](../proofs/proyecciones.md) que ocho direcciones estén implicadas en general? No. Se usa $m=1534$ y $V\le14$, equivalente a $Z-O\le1$ con ese número de aristas.

**¿Se exige que las dos caras sean impares?** Solo los cuadrados transversales. Al sumar los signos se cuenta dos veces cada arista interna que toca dos puentes del mismo signo. Se cancela con la de la otra cara. Si hay un solo puente se cuenta una vez en cada grupo y los signos coinciden. El control invierte dos aristas paralelas en caras opuestas. Conserva los cuadrados transversales impares y permite que cambien las caras. En esos casos solo se prueban las identidades algebraicas, sin suponer que el grafo modificado siga libre de cuadrados.

**¿Puede faltar una palabra binaria pequeña?** El [control](../paper/projection.py) toma una cara con entre uno y seis puntos de una paridad, normaliza un punto por traslación y, si hay otro, normaliza la distancia por permutación. Completa la otra cara con la adyacencia módulo dos. La lista incluye repeticiones y no presupone que los centros del lema existan. En 1 792 858 casos los únicos perfiles de tamaños mínimos por coordenada con peso hasta catorce fueron ocho unos o seis doses y dos seises. En el primer perfil una dirección con un solo punto determina una columna. En el segundo, dos puntos determinan la suma de dos columnas. No se usa la enumeración como premisa.

**¿Pueden dos proyecciones no vacías tener soportes distintos sobre siete bits?** Cada cuadrado tiene a lo sumo una pareja de suma impar en cada dirección porque una proyección no tiene dos puntos vecinos. La paridad total indica en ambas direcciones si hay una pareja. Los conjuntos coinciden al olvidar las dos coordenadas.

**¿Se ha olvidado algún grado par en el caso final?** Cuatro pesos pares pueden incluir un $+2$ aislado. El control usa pesos de $-3$ a $3$, todo el rango permitido por la norma. Para anotaciones $1,1$ y $1,1,0$ minimiza por separado las sumas sobre extremos ausentes de las dos direcciones, relajando incluso la condición de cuadrado impar. Ninguna de las diez combinaciones de perfiles que sobreviven al presupuesto permite alcanzar $-2$ en las dos direcciones.

**Reproducción.** Desde la carpeta del problema, `python3 -B paper/projection.py`. El 19 de diciembre de 2026 se comprobaron también las 108 proyecciones sobre los seis testigos y sus modificaciones. La prueba es matemática y no depende del programa.
