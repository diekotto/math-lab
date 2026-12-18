# Casi todos los vértices tendrían grado seis

**Teorema.** Sea $G\subseteq Q_9$ sin ciclos de longitud cuatro, $m=|E(G)|$, $\Delta=1536-m$ y $V=\sum_x(6-d_x)^2$. Entonces $V\le22\Delta$, con desigualdad estricta si $m<1536$. En particular,

| Aristas | $V$ a lo sumo | Vértices de grado seis como mínimo |
|---:|---:|---:|
| 1533 | 64 | 448 |
| 1534 | 42 | 470 |

No se presupone simetría, paridad de cuadrados, maximalidad ni una forma de elegir dos caras. La cota limita los grados de un candidato. No demuestra que exista ni que sea imposible.

## 1. Qué se reparte

Llamamos $Z$ al número de cuadrados vacíos y $O$ al de cuadrados con solo dos lados opuestos elegidos. Escribimos $r_x=9-d_x$, $y_x=r_x-3$ y $U=\sum_x (r_x-3)(r_x-2)/2$. Por el [lema 2.4 de Zhou y colaboradores](https://arxiv.org/abs/2611.27284v3), o contando pares de lados elegidos que se tocan en cada cuadrado,

$$\sum y_x=2\Delta,\qquad V=6\Delta+2Z-2O,\qquad U=V/2+\Delta=4\Delta+Z-O.$$

Vamos a demostrar

$$Z\le O+\frac23 U.\tag{1}$$

Esto da $U\le12\Delta$ y $V\le22\Delta$. Adaptamos a nueve dimensiones el reparto de la sección 5 y el apéndice B del mismo artículo. El coeficiente, los casos de igualdad y la transferencia que sigue son específicos de este argumento.

Para una arista ausente $e$, definimos

- $t_e$, número de cuadrados vacíos por $e$.
- $b_e$, número de cuadrados contados en $O$ por $e$.
- $k_e$, número de cuadrados donde $e$ es la única ausencia.

Llamaremos *especial* a una arista con $r=4$ en ambos extremos, $t_e=b_e=3$. Hay tres direcciones $p$ que dan cuadrados vacíos por ella y otras tres $h$ que dan cuadrados de tipo $O$. Será *fuerte* si, para cada pareja $p,h$, las cuatro aristas en dirección $h$ desde el cuadrado vacío están elegidas y en el cuadrado trasladado la única ausencia es $e+h$. Aquí $e+h$ significa cambiar el bit $h$ en ambos extremos. Para una especial $k_e=2$, pues las tres direcciones $p$ agotan las otras ausencias en sus extremos.

Cada cuadrado de tipo $O$ reparte una unidad entre sus dos aristas ausentes. Si una es fuerte recibe $5/9$ y la otra $4/9$. En los demás casos reciben $1/2$ cada una. La regla es coherente porque enfrente de una fuerte se tiene $k_{e+h}\ge3$, una dirección por cada $p$. Una arista distribuye su parte a partes iguales entre sus $t_e$ cuadrados vacíos si los tiene. Si $t_e=0$ su parte queda sin usar.

Cada vértice $x$ reparte $(r_x-3)(r_x-2)/3$ por igual entre sus $r_x$ aristas ausentes, y estas de nuevo por igual entre sus cuadrados vacíos. Las cantidades que no se puedan repartir quedan sin usar. Un vértice con ausencias y al que lleguen en un cuadrado los valores $i,j$ de $t$ aporta allí

$$C(r;i,j)=\frac{(r-3)(r-2)}{3r}\left(\frac1i+\frac1j\right).$$

## 2. Cuenta local en un cuadrado vacío

Numeramos las esquinas $x,y,z,u$ cíclicamente y escribimos también $x,y,z,u$ para sus valores de $r$. Los valores de $t$ en $xy,xu,uz,zy$ son $T,a,b,c$. Elegimos $T$ máximo y $a\le c$. Sea $B$ la suma de los cuatro valores de $b_e$. Una dirección es completa si las cuatro aristas que salen del cuadrado en esa dirección están elegidas. Cada dirección completa exige una ausencia en el cuadrado trasladado y por tanto al menos una incidencia contada en $B$.

En cada esquina hay $r-2$ direcciones exteriores ausentes. En los extremos de una arista hay al menos $t_e-1$ de ellas en común. Tomando un camino de tres aristas que omita un mínimo de $t$, la cota sobre la unión de las cuatro listas da

$$ B\ge H=\max(0,12-x-y-z-u+T+a+b+c-\min(a,b,c)).\tag{2}$$

Sea $C$ la suma de las cuatro contribuciones de esquina. Cada incidencia de $B$ deja por lo menos $4/(9T)$ en este cuadrado. Las únicas filas con $J=C+4H/(9T)\le1$ son las siguientes, salvo las simetrías indicadas.

| $T$ | $abc$ | $xyzu$ | $H$ | $C$ | $J$ |
|---:|:---:|:---:|---:|---:|---:|
| 1 | 111 | 3444 y giros | 0 | 1 | 1 |
| 2 | 111 | 3333 | 4 | 0 | 8/9 |
| 2 | 111 | 4333 o 3433 | 3 | 1/4 | 11/12 |
| 2 | 111 | 4433 | 2 | 1/2 | 17/18 |
| 2 | 111 | 3343 o 3334 | 3 | 1/3 | 1 |
| 3 | 111 | 4433 | 3 | 4/9 | 8/9 |
| 3 | 112 | 4433 | 4 | 13/36 | 103/108 |
| 3 | 112 | 4533 | 3 | 5/9 | 1 |

La [comprobación exacta](../experiments/contraste_grados.py) usa solo las ocho etiquetas. Para reproducir la tabla se toma $1\le T\le8$, $1\le a\le c\le T$, $1\le b\le T$. En cada esquina se recorre $1+\max(i,j)\le r\le9$ para los dos valores incidentes $i,j$. Son 156 156 tuplas, incluidas las que no provienen de un grafo. En el anexo se da otra forma de comprobarla.

Para $T=1$ solo puede haber igualdad con $B=0$. En las tres primeras filas de $T=2$, una incidencia fuera de $xy$ mejora la cota en al menos $2/9$, suficiente para superar uno. Si todas están en $xy$, esta arista no puede recibir la parte reducida. En efecto, si $k_{xy}\ge3$, en al menos una de esas tres direcciones los dos vértices lejanos con $r=3$ no pierden ningún enlace exterior. Esa dirección completa exige otra incidencia fuera de $xy$, pues la trasladada de $xy$ está elegida. Por tanto se recibe al menos $C+H/4=1$. La última fila de $T=2$ solo alcanza la igualdad si las tres incidencias se dan en $xy$ y reciben todas la parte reducida. En cualquier fila de $T=2$ con igualdad tenemos $B=H$, así que cada incidencia corresponde a una dirección completa con una única ausencia trasladada.

Para $T=3$ y $abc=112$, una incidencia fuera de $xy$ mejora la cota en al menos $4/(9\cdot2)-4/(9\cdot3)=2/27$, suficiente. Si todas están en $xy$, en la penúltima fila $b_{xy}\ge4$ y en la última un extremo de $xy$ tiene cinco ausencias y $b_{xy}\ge3$. En ambos casos $k_{xy}\le2$, luego se recibe al menos $C+H/6>1$.

Queda $T=3$, $abc=111$, $xyzu=4433$. Para recibir menos de uno tienen que concurrir exactamente tres incidencias, todas en $xy$. Así $xy$ es especial. Llamaremos *ajustado* a ese cuadrado con esas tres incidencias. Recibe $17/18$ como mínimo y uno si la especial es fuerte. Por (2) las tres direcciones de las incidencias son completas y en cada traslado la única ausencia es la trasladada de $xy$.

## 3. Sumar sin gastar dos veces un excedente

Una especial tiene tres cuadrados vacíos. Si los tres son ajustados, es fuerte por la última observación. En otro caso vamos a cubrir el déficit de los ajustados con el excedente de los demás.

En un cuadrado no ajustado reservamos $1/9$ por cada especial que contenga, salvo una excepción con reserva de $1/12$. Si hay al menos dos especiales, cada una aporta al menos $1/2$ por sus incidencias de tipo $O$. Además, al menos tres esquinas tienen $r=4$ y aportan al menos $1/9$ cada una. Esto basta incluso descontando todas las reservas.

Si solo hay una especial, la ponemos en $xy$ con $t_{xy}=3$, incluso si este valor no es máximo. Ahora $a,c\le3$ y se toma $a\le c$. El lado opuesto puede tener $b>3$. El cuadrado recibe al menos

$$ C+\frac12+\frac{4\max(0,H-3)}{9\max(a,b,c)},\tag{3}$$

usando en (2) el mínimo de los cuatro valores. Si $b\ge4$, ambos extremos lejanos tienen $r\ge b+1$. Cada uno aporta al menos $2/5\cdot(1/3+1/4)=7/30$ para $b=4$, y para $b\ge5$ al menos $(2/3)(1/3+1/8)>7/30$. Sumando las dos esquinas cercanas se supera $10/9$ con la media unidad de la especial.

Para $b\le3$ la misma comprobación de etiquetas da solo dos filas por debajo de $10/9$ en (3).

| $abc$ | $xyzu$ | Cota |
|:---:|:---:|---:|
| 111 | 4433 | 17/18 |
| 112 | 4433 | 13/12 |

En la primera, si el cuadrado no es ajustado, hay al menos una incidencia fuera de $xy$ y se supera $10/9$. En la segunda podemos reservar $1/12$.

Si una especial tiene un solo cuadrado ajustado, los otros dos reservan en total al menos $1/6>1/18$. Si tiene dos ajustados, el tercero no puede estar en la fila de $1/12$. De lo contrario una de sus aristas junto a $xy$ está en otro cuadrado vacío. En ese extremo solo faltan $xy$ y las tres direcciones de sus cuadrados propios. La otra dirección de ese cuadrado extra sería una de las de los dos ajustados, que pasaría a tener $t\ge2$ junto a $xy$, imposible. El tercer cuadrado reserva entonces $1/9$, suficiente para los dos déficits. En este último caso la desigualdad es incluso estricta. Al tener $a=c=1$, el mínimo de (3) fuera de la primera fila es $7/6$ y en la primera fila sin ajuste también se supera $10/9$.

Esto prueba (1) y muestra que en la igualdad toda especial con algún cuadrado ajustado tiene los tres ajustados. Las reservas se descuentan por arista, incluso cuando varias usan el mismo cuadrado.

## 4. La igualdad global

En la igualdad se reparte todo el presupuesto. Además de los ajustados de una fuerte, solo pueden aparecer las filas de $T=1,2$ en las condiciones de igualdad del apartado 2. En efecto, una especial sin cuadrados ajustados deja excedente y las compensaciones de especiales con uno o dos ajustados son estrictas.

**No quedan fuertes.** Si $e$ es fuerte, para cada una de sus tres direcciones $h$ de tipo $O$ la arista $f=e+h$ recibe la parte reducida. Debe estar en cuadrados vacíos y cada uno ha de ser la última fila de $T=2$, con $f$ como lado de multiplicidad dos. Sus extremos tienen $r=3$ y $b_f=3$. En ambas direcciones $p$ de sus cuadrados vacíos, las cuatro aristas en dirección $h$ están elegidas y la única ausencia en el traslado es $e$, por igualdad en (2). Por tanto estas dos direcciones $p$ son precisamente las dos contadas en $k_e$. Son las mismas para las tres aristas $f$.

Fijemos un extremo $v$ de $e$. En $v+h$ las únicas ausencias son la dirección de $e$ y esas dos direcciones de $k_e$. Así dos direcciones distintas $h,h'$ de tipo $O$ en $e$ completan un cuadrado en $v$, contradicción.

**No queda la multiplicidad dos.** Ya no hay partes reducidas. En una fila de $T=2$, el lado $e$ de multiplicidad dos no puede tener $r=4$ en un extremo. Allí faltan $e$ y los dos lados de sus cuadrados vacíos, con multiplicidades $2,1,1$. La cuarta arista ausente no puede estar en otro cuadrado vacío sin aumentar alguna de esas multiplicidades. Quedaría sin repartir parte del presupuesto del vértice.

Así en los dos extremos se tiene $r=3$, $b_e=4$ y $k_e=2$. Cada opuesta $e+h$ en un cuadrado de tipo $O$ también tiene que ser el lado de multiplicidad dos en sus cuadrados vacíos, pues todas las incidencias se concentran en esos lados. Se repite el argumento anterior. Las dos direcciones vacías de $e+h$ son las dos contadas en $k_e$, y dos de las cuatro direcciones $h$ completan un cuadrado.

**No queda la multiplicidad uno.** Cada cuadrado vacío restante tiene tres esquinas con $r=4$ y una con $r=3$, sin incidencias de tipo $O$. Las siete ausencias exteriores en sus esquinas cubren las siete direcciones exteriores, una vez cada una. En una esquina $v$ con $r=4$, las cuatro aristas ausentes deben estar repartidas en dos cuadrados vacíos en direcciones disjuntas $i,j$ y $k,l$. En el segundo, las ausencias exteriores $i,j$ solo están en $v$. Por tanto en el traslado del primero en dirección $k$ se eligen las dos aristas en $v+k$. Las otras dos también se eligen, pues sus enlaces en dirección $k$ están presentes y no hay incidencias de tipo $O$. Imposible.

La igualdad exige entonces $Z=O=U=0$, por tanto $\Delta=0$. Si $m<1536$, resulta $V<22\Delta$. Como $V$ es par, la tabla inicial se sigue restando dos.

## Anexo · Comprobación aritmética de las tablas

Para la primera tabla se puede reducir la cuenta a valores pequeños a mano. Con $T\ge4$ definamos

$$g_s(j)=\min_{s+1\le r\le9}\left(\frac{3(r-3)(r-2)(T+j)}{4rj}-(r-3)\right).$$

En (2) basta omitir $b$ al contar solapamientos. En $9TJ/4$ agrupamos las dos esquinas enlazadas por $a$ y las dos enlazadas por $c$, usando $1/b\ge1/T$ en ambas esquinas lejanas. Queda

$$\frac{9T}4(J-1)\ge\sum_{j\in(a,c)}\left(j+g_T(j)+g_j(j)-5T/8\right),$$

contando dos sumandos incluso cuando $a=c$. Los mínimos del paréntesis para $1\le j\le T$ son, en orden de $T=4$ a $8$, $1/5,7/8,101/56,907/320,4$. Basta comprobar que son positivos.

Para $T\le3$ basta ensayar $r=2,3,4,5$. Al pasar de $r-1$ a $r\ge5$, el coeficiente $(r-3)(r-2)/(3r)$ aumenta $(1-6/(r(r-1)))/3\ge7/30$. La subida de $C$ es al menos $7/(15T)>4/(9T)$ y compensa cualquier descenso de $H$. En (3) se aplica el mismo argumento a los dos extremos lejanos con $\max(a,b,c)$ en lugar de $T$.

[Grados.lean](../lean/Hipercubo/Grados.lean) comprueba las dos tablas reducidas con el núcleo de Lean. Para $T\ge4$ elimina denominadores con $8xyj$ y comprueba la positividad para todas las elecciones de las dos esquinas. Para $T\le3$ usa unidades de $1/6480$, divisibles sin redondeo por los denominadores en esos rangos. El teorema `cota` verifica la conclusión numérica bajo la desigualdad estricta de reparto. La justificación combinatoria y la reducción a las tablas están en el texto.
