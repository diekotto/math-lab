# Las sumas de posiciones opuestas en 29 marcas

**Resultados con comprobación finita.**

1. $G(29)\ge586$, sin usar el óptimo de 28. Es una reproducción por otra vía de la [cota de Badaoui y Vaughan](../literature.md#diámetro-585-y-distancias-obligatorias). Con la construcción de diámetro 585 de 28 marcas da $F(586)=28$.
2. Toda regla de 29 marcas y diámetro a lo sumo 587 realiza las distancias $1,\ldots,105$. Este enunciado mejora el [certificado en Lean hasta 99](ausencia.md). El [recorrido ampliado](#ampliación-hasta-115) alcanza 115 por diferencias. Ninguno de estos resultados decide si hay fallo en $N=585$.

Se han implementado dos comprobaciones, por sumas y por diferencias. Comparten la reducción algebraica. No se atribuye prioridad ni se presenta el cálculo de esta página como prueba formal.

## Reducción común

Conservamos las [diez filas y pesos](ausencia.md). En el primer cálculo queremos excluir $L\le585$. En el segundo, $L\le587$ cuando falta alguna distancia $d\le105$. Para una fila de tamaño $s$ ponemos
$$
m_s=\binom{s+1}2+\delta_s,\qquad e_s=S_s-m_s,\qquad
\delta_s=0\text{ en el primer caso},\quad
\delta_s=\max(0,s+1-105)\text{ en el segundo}.
$$
Los $e_s$ son enteros no negativos, por la desigualdad triangular aplicada también tras añadir $d$. La identidad de las cargas da
$$
\sum_s w_s e_s=1242L-726167-\sum_s w_s\delta_s.
$$
Sustituir los respectivos topes da 403 y 453, pues la deducción en el segundo caso es 2434. Como al bajar $L$ en uno se restarían 1242, basta tratar **exactamente** 585 y 587.

Denotamos por $a_i$ la distancia al extremo izquierdo de la marca de índice $i$ y por $b_i$ la distancia al extremo derecho de la marca de índice $28-i$, para $0\le i\le9$. Ponemos $p_i=a_i+b_i$. Como $S_6=2p_2$ es par, $e_6\ge1$. Quedan menos de 383 unidades y por tanto $e_2=0$. Los huecos exteriores distintos suman 3 y podemos orientar $a_1=1$, $b_1=2$. Se enumeran las cuatro primeras marcas de cada lado por la [desigualdad de perfiles](ausencia.md#extremos-de-un-posible-fallo) con los nuevos márgenes en lugar de 2887.

Los pares de cada fila son invariantes por reflexión $(i,j)\mapsto(28-j,28-i)$. Al desarrollar las sumas se cancelan los coeficientes de las nueve marcas centrales. Queda $S_s=d_s L+\sum_i C_{si}p_i$ con los siguientes coeficientes para las siete filas restantes.

| $s$ | $d_s$ | $p_1$ | $p_2$ | $p_3$ | $p_4$ | $p_5$ | $p_6$ | $p_7$ | $p_8$ | $p_9$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 57 | 3 | −2 | 0 | 2 | 3 | −1 | −1 | 0 | 0 | 0 |
| 83 | 6 | −3 | −1 | 1 | 2 | 2 | −1 | −1 | 0 | 0 |
| 108 | 10 | −4 | −2 | 0 | 1 | 1 | 2 | −1 | −1 | 0 |
| 128 | 15 | −4 | −3 | −1 | 0 | 0 | 1 | 0 | −1 | −1 |
| 132 | 15 | −5 | −3 | −1 | 0 | 0 | 1 | 2 | −1 | −1 |
| 157 | 21 | −6 | −4 | −2 | −2 | −1 | 0 | 1 | 2 | −1 |
| 175 | 26 | −7 | −5 | −3 | −2 | −2 | −1 | 0 | 1 | 2 |

## Comprobación por sumas

[sumas.py](../experiments/sumas.py) reparte el margen restante entre los siete $e_s$. Elige los seis últimos y la ecuación ponderada determina $e_{57}$. Llamemos $f,g,h,j,x,y$ a los seis valores $m_s+e_s-d_s L-\sum_{i=1}^3 C_{si}p_i$ para $s=83,\ldots,175$ en el orden de la tabla. Toda solución satisface
$$
\begin{aligned}
2p_7&=j-h,&p_8&=-f-2h-p_7-y,\\
5p_6&=2g-f+p_7+2p_8,&p_9&=p_6-p_8-h,\\
p_4+p_5&=g-2p_6+p_7+p_8,&p_4&=-(p_4+p_5)+p_7+2p_8-p_9-x.
\end{aligned}
$$
Se descartan los cocientes no enteros y se contrasta la fila de 57. Para cada $p_i$ queda elegir $a_i$. La marca derecha, en coordenadas ordinarias, será $a_i+L-p_i$.

**Intervalos de cada marca.** Sea $h_s=s$ salvo en el segundo cálculo para $s\ge108$, en cuyo caso $h_s=s+1$. Una diferencia incluida en la fila es a lo sumo $h_s+e_s$. Una diferencia no incluida es al menos $h_s+1-e_s$. Para la primera se aplica el mínimo a las otras $s-1$ y para la segunda se añade esa diferencia y se aplica el mínimo a las $s+1$. Cuando se usa $h_s=s+1$ se añade también la distancia ausente. Por ejemplo, para la marca 7, los pares $(3,7)$ y $(1,7)$ están fuera de las filas 108 y 128 respectivamente. Los pares $(2,7)$ y $(0,7)$ están dentro de las filas 128 y 132. Esto da los dos límites de cada lado en la función de intervalos. Para 4, 5, 6, 8 y 9 se usan los pares desde 3 y desde 0, con solo monotonía por abajo para 4.

Se prueban ambas marcas de cada pareja contra las sumas con repetición de las ya insertadas. Las sumas nuevas al añadir $z$ son $2z$ y los $z+t$ para cada marca anterior $t$. Se representan con bits. Se ordenan los seis pares por número de opciones. Se permite incluso que los índices elegidos no estén en el orden original. Toda regla genuina pasa por una rama con sus índices correctos, en la que las nueve marcas restantes tienen que estar entre la décima y la undécima de las veinte ordenadas. Allí se ensayan todas las extensiones crecientes posibles de nueve marcas.

## Comprobación por diferencias

[proyeccion.cpp](../experiments/proyeccion.cpp) fija directamente los dos lados de los índices $7,9,8,4,5,6$. No usa el sistema despejado ni enumera los excesos. Cada diferencia conocida $z$ consume al menos $(z-h_s)_+$ si está en la fila y $(h_s-z)_+$ en caso contrario. Aquí se pueden **sumar** los consumos de todos los pares conocidos. En efecto,
$$
S_s-\binom{s+1}2
=\sum_{z\ \mathrm{incluida}}(z-h_s)_+
+\sum_{\substack{1\le z\le h_s\\z\ \mathrm{no\ incluida}}}(h_s-z).
$$
La identidad vale tanto para $h_s=s$ como para $h_s=s+1$ por suma directa. Toda diferencia de un par exterior a la fila falta dentro de ella. Si $\delta_s>0$, la distancia ausente aporta por separado al menos $\delta_s$. Las diferencias de los dos extremos son todas distintas. Para las ocho marcas iniciales se puede omitir el consumo en las siete últimas filas.

Sea $B_s$ el consumo contado. Se exige $\sum_{i\ \mathrm{pendientes}}C_{si}p_i\ge m_s+B_s-d_s L-\sum_{i\ \mathrm{fijados}}C_{si}p_i$. Los vectores de la tabla de cortes del programa son combinaciones no negativas que anulan las columnas pendientes después de cada elección. El programa comprueba ambas propiedades antes del recorrido. Si el término derecho combinado es positivo, no hay extensión. El margen aún disponible limita individualmente cada nueva distancia porque su consumo multiplicado por el peso tiene que caber en él. Los cortes se obtuvieron eliminando variables de dos en dos desigualdades con coeficientes de signos opuestos. Su validez es independiente de cómo se eligieron.

Con veinte posiciones, se vuelven a comprobar todas las diferencias, incluidas las cruzadas. Después se ensayan las nueve restantes en orden creciente. En 585 las dos configuraciones finales son

| Izquierda | Derecha, medida hacia dentro | Posiciones admisibles de una en una |
|---|---|---|
| 0 1 4 10 40 82 100 134 157 171 | 0 2 7 15 35 66 112 128 150 175 | 236 245 259 308 334 337 355 365 381 |
| 0 1 4 10 33 81 101 136 157 173 | 0 2 7 15 43 69 113 130 152 177 | 222 230 232 269 275 312 351 |

En la primera son obligatorias 334 y 337, pero $337-334=4-1$. En la segunda no hay nueve posiciones.

## Reproducción

Desde la carpeta 005. Python 3.15.3 y Apple Clang 21.0.0, un proceso cada vez, enteros, sin aleatoriedad. El binario usa máscaras hasta 587 y enteros de 32 bits para las sumas de las cotas, que están muy por debajo de $2^{31}$.

```bash
python3 experiments/sumas.py
c++ -std=c++20 -O3 -Wall -Wextra -Werror -pedantic experiments/proyeccion.cpp -o /tmp/erdos155-proyeccion
/tmp/erdos155-proyeccion
```

| Diámetro | Hipótesis | Perfiles | Sistemas enteros | Tras filtrar por los ocho puntos | Veinte puntos por sumas | Con nueve opciones individuales | Veinte puntos por diferencias |
|---|---|---|---|---|---|---|---|
| 585 | Sin restricción extra | 7 | 104233 | 40843 | 622 | 68 | 2 |
| 587 | Falta una entre 1 y 105 | 9 | 231571 | 103483 | 3810 | 517 | 7 |

El segundo número impreso es la distancia ausente máxima usada para la deducción. En la primera fila se usa 586, que queda automáticamente fuera de la regla. Los dos recorridos terminan sin extensión. Los recuentos tras las podas son distintos porque estas comprueban condiciones necesarias diferentes. El primer recorrido tardó unos 28 segundos en total y la versión inicial del segundo medio segundo de CPU, sin contar la compilación. No se amplió la búsqueda completa a diámetro 586 ni a 587 sin la hipótesis de ausencia.

## Ampliación hasta 115

**Proposición.** Toda regla de 29 marcas de diámetro a lo sumo 587 realiza las 115 primeras distancias positivas. No se suponen huecos exteriores concretos ni la optimalidad de 28. En particular, el hipotético fallo en $N=585$ requiere todas esas distancias.

### Presupuesto y extremos

Supongamos que falta alguna $d\le115$. En la identidad anterior cambiamos $105$ por $115$. La suma adicional exigida es
$$
 19\cdot14+9\cdot18+8\cdot43+18\cdot61=1870.
$$
Quedan $2887-1870=1017<1242$ unidades. Por tanto el diámetro debe ser exactamente 587. Reflejamos para que $a_1<b_1$. Se cumplen $p_1\ge3$, $2p_2\ge21$, $p_2+p_3\ge36$ por los tamaños 2, 6 y 8. La condición a comprobar ahora es
$$
 383(p_1-3)+82(2p_2-21)+74(p_2+p_3-36)\le1017.
$$
Se recorre $p_1\le3+\lfloor1017/383\rfloor$. Tras restar la primera penalización, con resto $R$, se recorre $p_2\le\lfloor(21+\lfloor R/82\rfloor)/2\rfloor$. Tras la segunda, con resto $R'$, se recorre $p_3\le36+\lfloor R'/74\rfloor-p_2$. Se prueban las dos listas estrictamente crecientes y las doce diferencias internas distintas. Quedan 102 perfiles para $(a_1,b_1)=(1,2)$, tres para $(1,3)$ y uno para $(2,3)$. Esta vez sería incorrecto fijar 1 y 2 por la paridad de la segunda fila.

### Límites antes de elegir cada pareja

Se usa la [comprobación por diferencias](#comprobación-por-diferencias) con $h_s=s+\mathbf1_{s\ge115}$. En esta parte no se ejecuta la enumeración de los sistemas de sumas. Los primeros cuatro puntos de cada lado solo consumen las tres filas anteriores. Omitir sus consumos en otras filas favorece la existencia de una extensión.

Para cada corte $w$ en la fase de elegir $p_i$, llamemos $U$ al producto de $w$ por el término derecho que queda en las siete desigualdades y $V$ al producto por la columna $C_i$. Las columnas posteriores se anulan. Antes de calcular los consumos nuevos ya es necesario que $Vp_i\ge U$. Partimos de $0\le p_i\le L$ porque los dos trozos no se solapan para $i\le9$. Los cocientes con $V>0$ y $U>0$ redondean hacia arriba, y con $V<0$ y $U\le0$ hacia abajo. Si $V<0<U$ la división entera da a lo sumo cero y $p_i$ es positivo. Con $V=0<U$ se descarta la rama.

Si el intervalo que queda es $[l,h]$, tomamos $1\le a_i\le h-1$. Sean $m,M$ la menor y mayor opción izquierda tras los filtros individuales. Basta entonces recorrer $\max(1,l-M)\le b_i\le h-m$. Las listas son crecientes y se contrastan las parejas con la suma dentro de $[l,h]$. Se añaden los consumos, se vuelven a probar los mismos cortes y se desciende a la siguiente pareja. En la última se exigen las siete desigualdades por separado.

### Resultado

Con el mismo comando de C++ de la sección anterior y las aserciones habilitadas, el programa reproduce los dos controles de 2 y 7 configuraciones. La tercera línea es

~~~text
587 115 106 65745
~~~

De los 106 perfiles se llega a 65745 configuraciones de veinte marcas que pasan esos filtros. En ninguna se pueden insertar nueve marcas más entre las dos décimas. Esta última comprobación admite incluso completar la distancia supuestamente ausente. El recorrido completo tardó unos 25 segundos de CPU en un proceso local.

No se deduce de esto que las 115 primeras distancias tengan que aparecer en el recorte de 28. Por ejemplo, al eliminar la última marca se pierde la distancia 2 en la orientación de un fallo.
