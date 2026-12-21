# Revisión adversarial de la segunda prueba

21 de diciembre de 2026 · [Traslaciones con signo](../proofs/traslaciones.md) · Versión `210a76a` · Revisor independiente con contexto nuevo.

Se verificaron los lemas 4.1 y 4.3 de Cintioli para longitudes reales, incluidos la cobertura en los extremos y el error exponencial. La cola se puede usar casi en todas partes al integrar contra una densidad. Se ha hecho explícita la elección del representante de la primera prueba. Plancherel da la norma de las diferencias. El error de la cola en $L^2$ es $O(\sqrt W\exp(-cs_j/W))$ incluso sin un tope superior sobre $s_j$.

Controles de la combinación con signos y las normas

- Para $H\ge8$, $P(2)\le-2/3+24/(5H)<0$ y el intervalo restante se controla por convexidad y signo. Al normalizar la parte positiva se tiene $\|g-\omega\|_1=2\int\omega_-$. La variación de la autocorrelación y el coste diagonal quedan dentro de las cotas.
- Para $M$ marcas de los extremos en el rango de la función de prueba, el cuadrado de la densidad suavizada integra en total a lo sumo $pn+(M+2\gamma)/\delta$. Se precisó en el texto. Cauchy da $8/9$ y la simetría de $v-u$ da el factor $1/W$ del déficit. La corrección de la ventana usa masa cero y $O(W)$ marcas en promedio por franja.
- La expansión final da $-8/9-32/(27W)$ aparte de $\lambda^2 B$. Los casos de diámetros cortos y $b>W$ quedan cubiertos. Se explicitan las condiciones sobre los parámetros y cuándo el término lineal supera al resto en orden.
- Se contrastó la traducción a los recortes y el antecedente de Yu. Para $n=2t$ y $b=1/2$ resultan los coeficientes $8,-32/3,64/9$ con error $O(t^{5/6})$.

No se identificó un paso inválido. Esta revisión no es una verificación formal ni acredita prioridad o revisión por pares. Queda abierta la finitud de los fallos para $k=3$.
