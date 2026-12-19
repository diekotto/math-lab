# ¿Puede una mejora conservar una traslación de peso tres?

**Objetivo científico.** Descartar o construir un grafo de 1533 o más aristas invariante al cambiar siempre los mismos tres bits. El ensayo inicial descarta, sujeto a las respuestas de dos solucionadores SAT, el caso sin cuadrados vacíos ni de dos lados opuestos. La cuestión con esos dos tipos de cuadrados queda para otra sesión. Esta condición de simetría no se ha deducido del objetivo general.

## Reducción

La traslación de peso tres no fija aristas, de modo que habría que alcanzar 1534 por la [cota general](../literature.md#pregunta-y-cotas). Las posiciones de los otros seis bits forman un $Q_6$. En cada posición hay un $Q_3$ y, al identificar antípodas, cuatro vértices distintos. Las doce aristas pasan a seis, las de un $K_4$. Las caras cuadradas opuestas pasan a un mismo ciclo de cuatro. Se obtienen los tres ciclos posibles de $K_4$. Entre dos posiciones vecinas hay cuatro enlaces posibles que conservan la etiqueta de ese vértice.

En cada posición se pueden elegir a lo sumo cuatro aristas interiores. Cinco contendrían un ciclo de cuatro. Con cuatro se obtiene un triángulo con una hoja, determinado por el vértice de grado tres y el de grado uno. Las tres direcciones de la traslación tienen al menos 170 aristas cada una por la cota de 682 por cara. Se necesitan al menos $3\cdot170/2=255$ de las $64\cdot4=256$ aristas interiores posibles. Por tanto todas las posiciones tienen cuatro y se admite una con tres.

Si solo hay cuadrados impares y de dos lados contiguos, la [suma de las desviaciones cuadráticas](../proofs/grados.md) es doce. En el cociente es seis, así que a lo sumo seis vértices pueden tener grado distinto de seis.

## La posición inicial

Se puede elegir una posición tal que todas las posiciones a distancia a lo sumo dos tengan cuatro aristas interiores y todos los vértices a distancia horizontal a lo sumo uno tengan grado seis. En efecto, cada posición de un vértice excepcional excluye a lo sumo siete posibles orígenes, y la única posición con tres aristas interiores excluye a lo sumo 22. Para cubrir las 64 posiciones haría falta igualdad en $6\cdot7+22=64$, con las siete bolas disjuntas. Las seis posiciones excepcionales tendrían que distar al menos cuatro de la posición con tres aristas y al menos tres entre sí. Con origen en la antípoda de la posición con tres aristas, sus soportes tendrían tamaño a lo sumo dos. Deberían ser disjuntos y habría a lo sumo un soporte de tamaño uno y ninguno vacío, imposible en seis coordenadas.

En el origen bueno se etiquetan los cuatro vértices de modo que sus grados interiores sean $3,1,2,2$. Toda permutación de las cuatro etiquetas preserva los tres ciclos de cuatro y se aplica igual en todas las posiciones. Se fuerzan por tanto grados horizontales $3,5,4,4$. En cada dirección se elige el grafo interior de la posición vecina y los enlaces. La condición local de los cuadrados es que al menos uno de los dos pares de lados opuestos tenga estados distintos. Hay 24 elecciones en una dirección. Al identificar permutaciones de las seis direcciones horizontales y exigir los cuatro grados, quedan 206 casos.

## Ensayo del 19 de diciembre de 2026

El [programa](../experiments/traslacion_tres.py) trabaja en la bola de radio cuatro de $Q_6$ y aplica la condición de grado solo hasta radio tres, donde se conocen todas las aristas incidentes. Genera las cláusulas de cada cuadrado con los dos pares de lados opuestos. Se admiten hasta seis excepciones libres de grado y una posición interior de tres aristas. La relajación olvida las condiciones fuera de la bola y no exige usar las seis excepciones.

Desde la carpeta del problema, con Python 3.13 y la dependencia opcional `python-sat==1.9.dev27`, ejecutar `python -B experiments/traslacion_tres.py`. Tanto CaDiCaL 1.9.5 como Glucose 4.2 devuelven insatisfacible en los 206 casos. Comparten el generador de cláusulas. No se ha comprobado una traza independiente de refutación ni se ha incorporado esta línea al manuscrito.

**Para retomar.** Con cuadrados vacíos o de lados opuestos sigue habiendo como mucho una posición de tres aristas. La suma de desviaciones en el cociente puede subir hasta 21 y la existencia del origen bueno deja de estar justificada. Una vía es contar la pérdida que implica repetir la etiqueta de grado tres en posiciones vecinas. Si se conservan tres enlaces entre ellas, las hojas son distintas y aparece un cuadrado de lados opuestos. Usar solo la densidad de las capas no ha bastado.
