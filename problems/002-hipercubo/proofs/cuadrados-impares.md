# El máximo en la familia de cuadrados impares de Q₉

**Proposición.** Si en cada cuadrado de $Q_9$ hay exactamente uno o tres lados elegidos, el máximo número de aristas elegidas es 1532. La [lista de Bil812](../experiments/bil812/edges_q9_1532.txt) alcanza esa cifra. La cota superior se demuestra aquí sin enumerar configuraciones.

**Alcance.** Un grafo sin cuadrados completos puede tener cuadrados con cero o dos lados. El argumento exige paridad impar en los 4608 cuadrados, incluidos los que cruzan el corte.

**Antecedente.** El resultado es el [teorema 1.4 de Wang](https://arxiv.org/abs/2611.14906), de noviembre de 2026. Esta es una prueba alternativa para $n=9$ con el mismo esqueleto. La [revisión](../review/2026-12-18-cuadrados-impares.md) no encontró errores y compara ambas.

## 1. Dos mitades con 682 aristas

En un cubo de dimensión $n$ ponemos $+1$ en las aristas elegidas y $-1$ en las restantes. Sea $H$ la matriz simétrica con esos signos y ceros fuera de las aristas del cubo. Entonces

$$H^2=nI.$$

La diagonal cuenta los vecinos. Dos vértices distintos solo admiten caminos de dos pasos si distan dos. Los dos caminos forman un cuadrado de producto $-1$, así que sus contribuciones se cancelan. Para el vector de unos, $(H\mathbf 1)_v=2d_v-n$, donde $d_v$ es el grado elegido.

En una cara $Q_8$ con $e$ aristas elegidas usamos sus grados internos. De $\|H\mathbf 1\|^2=8\cdot256$ sale $\sum_v(d_v-4)^2=512$. Por integridad,

$$0\le \sum_v(d_v-5)(d_v-6)=4096-6e.$$

Luego $e\le682$. Además $e$ es par, porque al sumar los lados elegidos de los 1792 cuadrados de la cara obtenemos $7e$, suma de 1792 impares.

Supongamos que en $Q_9$ tenemos $m\ge1533$ aristas. Sumando las 18 caras obtenemos $8m\le18\cdot682$, de modo que $m$ es 1533 o 1534. Algún par de caras opuestas tiene 682 aristas en cada una. En caso contrario, por paridad, $8m\le9\cdot1362<8\cdot1533$.

## 2. Un vector entero pequeño

En $Q_9$ escribimos $y_v=6-d_v$. De $H\mathbf 1=3\mathbf 1-2y$ y $H^2=9I$ se deduce $Hy=-3y$. Al tomar normas en la primera identidad obtenemos

$$\|y\|^2=3\sum_v y_v=6(1536-m).$$

Separamos las dos caras anteriores y escribimos $y=(u,v)$, eligiendo primero la cara de menor norma cuadrada. Cada cara aporta $2\cdot682$ incidencias internas y $m-1364$ incidencias de puentes. Así,

$$\sum_i u_i=1536-m=:s\in\{2,3\},\qquad s\le a:=\|u\|^2\le3s.$$

La primera desigualdad usa $z^2\ge z$ para enteros. Si $M$ es la matriz con signos de la primera cara y $D$ la diagonal de signos de los puentes, $Mu+Dv=-3u$. Como $D^2=I$ y $M^2=8I$,

$$6s=\|u\|^2+\|(3I+M)u\|^2=6u^\mathsf{T}(3I+M)u.$$

Por tanto necesitamos $u^\mathsf{T}(3I+M)u=s\le3$ con $2\le a\le9$.

## 3. Por qué la forma cuadrática vale al menos cuatro

En el soporte de $u$ conservamos solo las aristas $ij$ con $M_{ij}u_i u_j<0$. Este grafo carece de cuadrados completos. Cuatro contribuciones negativas tendrían producto positivo, pero cada coordenada aparecería dos veces y los cuatro signos de $M$ tendrían producto negativo.

Sea $W$ la suma de $|u_i u_j|$ sobre esas aristas, contando cada una una vez. Al omitir las contribuciones positivas,

$$u^\mathsf{T}(3I+M)u\ge3a-2W.$$

Para un subgrafo de un cubo sin cuadrados completos, las siguientes son cotas superiores $F(r)$ de aristas en $r$ vértices.

| $r$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $F(r)$ | 0 | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 11 |

Todo ciclo tiene longitud al menos seis. Con seis vértices, un ciclo de seis no admite cuerda, pues esta cerraría un ciclo más corto. Para $r=7,8,9$ cortamos por cualquier coordenada que separe los vértices en dos partes no vacías de tamaños $i$ y $r-i$, con $i\le r/2$. Los puentes forman un emparejamiento. Maximizar $F(i)+F(r-i)+i$ da respectivamente 8, 10 y 11.

Si todas las entradas no nulas valen $\pm1$, tenemos $W\le F(a)$. Para $a=2,\ldots,9$, los valores de $3a-2F(a)$ son $4,5,6,7,6,5,4,5$. Los pesos mayores tampoco permiten bajar de cuatro.

- Un peso 3 agota el presupuesto de nueve y deja $W=0$.
- Dos pesos 2 dejan sitio a lo sumo para un peso 1. Incluso sumando las tres parejas, $W\le8$ y $3a-2W\ge8$.
- Un solo peso 2 y $t=a-4$ pesos 1 dan $W\le F(t+1)+t$, pues solo las aristas incidentes en el peso 2 cuentan doble. Para $t=0,\ldots,5$ la cota inferior es $12,11,10,9,8,5$.

Esto contradice $s\le3$ y prueba la cota.

## 4. Consecuencia para los puentes

Si ambas mitades tienen cuadrados impares, [los dos colores](mitades.md#dos-grupos-de-puentes-compatibles) dan las dos únicas elecciones de puentes que conservan la paridad impar en todo $Q_9$. En efecto, en cada arista $xy$ la condición es $p_x+p_y=1+a_{xy}+b_{xy}\pmod 2$ y basta fijar un valor inicial porque el cubo es conexo.

Para dos mitades de 682, cada color tiene a lo sumo 168 posiciones. Sea $L$ el color mayor y $R$ el menor en el grafo común $G=A\cap B$. Elegir $X\subseteq R$ permite tomar además todo $L\setminus N_G(X)$. Recíprocamente, cualquier conjunto admisible con parte $X$ en $R$ evita esos vecinos. Por tanto **hay 169 puentes si y solo si**

$$\exists X\subseteq R\qquad |X|-|N_G(X)|\ge169-|L|.$$

Es una condición exacta para cualquier distancia al corte original. Si un emparejamiento cubre $R$, el lado izquierdo nunca es positivo. El [ejecutor](../experiments/ruta_a.md) ya optimiza sobre puentes mixtos. La prueba descarta los dos colores completos como vía de mejora, dejando abierta la búsqueda mixta.
