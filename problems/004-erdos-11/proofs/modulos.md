# A5 · Qué módulos pueden obstruir a una ganadora

[Realización de una tabla](compatibilidad.md) · [Escalas](escalas.md) · [Objetivo](../rutas/optimos.md)

Sean $G_m$ los primos $\ell$ que no introducen ningún periodo nuevo al pasar de $m$ a $m\ell$, y $\theta=\inf_m\limsup_X |G_m\cap[1,X]|/\pi(X)$. Fijamos $k\ge2$ y un entero $D\ge1$. Definimos
$$
B=32k^2 D^{2k-2},\qquad S_0=\{q\le B:q\text{ primo}\},\qquad
W(S)=\prod_{q\in S} q^{2+v_q(D!)}.
$$
La letra $D$ aquí acota el índice de los subgrupos. No representa la densidad de éxito.

**Teorema.** Si $\theta>1/(D+1)$ basta imponer la condición de generación de [escalas](escalas.md#1-resultado) en el **único módulo** $W(S_0)$ para realizar todas las tablas de tamaño $k$. Se conserva la divisibilidad por los $g_{ij}$ y la cota inferior de recuento en cajas arbitrariamente grandes. Basta comprobar que, en cada cociente no trivial de las unidades de ese módulo de orden a lo sumo $D$, para cada $m$ hay infinitos primos de $G_m$ con imagen distinta de la identidad.

En particular, si $\theta>1/3$ y falta siquiera un representante de una tabla, hay un carácter cuadrático no trivial de módulo divisor de
$$
8\prod_{3\le q\le 32k^2\,4^{k-1}}q
$$
con producto sobre primos y un entero $m$ para el cual todos los primos suficientemente grandes de $G_m$ tienen carácter $+1$. Si falta un máximo, se puede aplicar esta conclusión a cualquier tabla ganadora. Para un tamaño fijo la familia de caracteres posibles es finita y explícita.

**Versión para una sola tabla.** Con la misma hipótesis sobre $\theta$, se puede decidir la realización de una tabla con un número de consultas de [compatibilidad](compatibilidad.md#1-qué-información-exterior-se-necesita) acotado solo en función de $k,D$. No se necesita conocer el módulo ni el subgrupo de las clases que se repiten. Cada consulta debe dar un testigo o certificar que no existe entre los productos de a lo sumo $D-1$ primos, sin cota de tamaño. Para $D=2$ los módulos son explícitos desde el principio y solo se pregunta por **un primo**. Para $D>2$ se pueden añadir factores de testigos anteriores al módulo.

Ni la cota inferior de $\theta$ ni un procedimiento para contestar siempre esas consultas están demostrados para la base 2. La versión para una tabla admite los subgrupos propios y no exige realizar tablas que no se necesitan para el máximo.

## 1. Ajustar todas las parejas en un primo grande

Sea $q>B$ primo. Sea $\pi$ un homomorfismo de $\mathbb F_q^\times$ sobre un grupo de orden $d\le D$. Podemos imponer **independientemente** las imágenes $\pi(x_j-x_i)$ para $1\le i<j\le k$ con $x_i$ distintos en $\mathbb F_q$.

Para $d=1$ basta escoger residuos distintos. Para $d\ge2$, cada fibra $A$ tiene $|A|=(q-1)/d$ elementos. Ponemos $\rho=|A|/q$. Para cualquier $V\subset\mathbb F_q$ se tiene
$$
\sum_{x\in\mathbb F_q}\left(\#\{y\in V:y-x\in A\}-\rho|V|\right)^2\le q|V|.
\tag{1}
$$
En efecto, la suma exponencial $\sum_{z\in A} e^{2\pi i a z/q}$ es constante al multiplicar $a$ por cualquier elemento del núcleo. Para $a\ne0$ esto da al menos $|A|$ repeticiones. La suma de los cuadrados de los módulos sobre todas las frecuencias es $q|A|$, por ortogonalidad. Así cada frecuencia no nula tiene módulo a lo sumo $\sqrt q$. En la convolución que cuenta los $y$, restar la media suprime la frecuencia cero. Multiplicando las transformadas y usando otra vez ortogonalidad se obtiene (1).

Elegimos los $x_t$ en orden. Antes de elegir el de índice $t$, cada conjunto $V_j$ de candidatos aún compatibles para $j\ge t$ tiene al menos $q\lambda^{t-1}$ puntos, con $\lambda=(1-1/k)/d$. Se cumple al inicio. Para cada $j>t$, la diferencia $\rho-\lambda$ es al menos $1/(2kd)$ porque $q>2k$. Por (1) hay a lo sumo $4k^2d^2q/|V_j|$ valores de $x_t$ que dejarían menos de $\lambda|V_j|$ candidatos en $V_j$. Para $t<k$ basta
$$
q>4k^2d^2(k-t)\lambda^{-2(t-1)} .
$$
El lado derecho es a lo sumo $4e^2 k^2 d^{2k-2}$, pues $(k/(k-1))^{k-1}\le e$ y $k-t\le d^{2(k-t-1)}$. La elección de $B$ da margen. Sobrevive un candidato para cada paso y el último conjunto no está vacío. El cero no pertenece a ninguna fibra, de modo que no hay repeticiones.

## 2. Eliminar las componentes grandes de un módulo desconocido

Tomamos el [cociente común](compatibilidad.md#2-un-grupo-finito-común) $C$ de las unidades módulo $h$ por el grupo generado por las clases persistentes de los $G_m$. Su orden es a lo sumo $1/\theta<D+1$. Por el teorema chino es imagen del producto de las unidades locales de los $q^a\Vert h$. Denotamos por $C_q$ la imagen del factor $q$ y ponemos $C_q=\{1\}$ si $q\nmid h$. Para $S\supseteq S_0$ finito sea
$$
J(S)=\langle C_q:q\notin S\rangle .
$$

La proyección a $C/J(S)$ se lee en las unidades módulo $W(S)$. En efecto, se anulan las potencias $D!$ en cualquier grupo de orden a lo sumo $D$. En las unidades módulo $q^a$, toda clase congruente con 1 módulo $q^{2+v_q(D!)}$ es de esa forma. Para comprobarlo, elevar a $q$ lleva las unidades $1\bmod q^u$ sobre las $1\bmod q^{u+1}$ para $u\ge2$. Se levanta un dígito a la vez usando
$$
(1+bq^v)^q\equiv1+bq^{v+1}\pmod{q^{v+2}},\qquad v\ge2.
$$
La parte del exponente coprima con $q$ actúa por biyección en ese grupo finito de orden potencia de $q$. Para $q>D$ se anula ya el núcleo de la reducción módulo $q$, por tener orden potencia de $q$ y ser coprimo con $|C|$. Así, para $q\notin S$ las aplicaciones con imagen $C_q$ son de la forma tratada en la sección 1. Para $D=2$ basta 8 en la componente 2 y cada primo impar a la primera potencia, por el mismo argumento del núcleo de la reducción.

**Levantamiento.** Supongamos que en el cociente $C/J(S)$ hay [datos locales de compatibilidad](compatibilidad.md#3-datos-locales-suficientes). Son un orden de las etiquetas y unos $b_e,s_i$ con $L(b_e)=L(g_e)$ para cada pareja $e=ij$, las valuaciones de $s_j-s_i$ iguales a las de $b_e$ en $S$ y en todos los primos de los $b_e$, y la imagen de $(s_j-s_i)/b_e$ igual a 1 en ese cociente. Sea
$$
S'=S\cup\{q:q\text{ primo},\ q\mid\prod_e b_e\}.
$$
Si $J(S')=J(S)$, la tabla tiene representante.

Para demostrarlo conservamos las coordenadas de los $s_i$ en $S'$, con precisión suficiente para las valuaciones y las unidades del módulo $h$ tras dividir por $b_e$. Para cada pareja el producto de las imágenes locales de esas unidades está en $J(S)$, por la hipótesis del cociente. Su inverso se escribe como producto de elementos de los $C_q$ con $q\mid h$, $q\notin S'$. Esos factores se pueden elegir por separado para cada pareja. En uno de estos primos el $b_e$ es unidad. Multiplicamos cada imagen deseada por la de $b_e$ y aplicamos la sección 1 para imponerla a $s_j-s_i$ simultáneamente en todas las parejas. Los residuos son distintos. Para los primos adicionales que pida la [condición (1) de compatibilidad](compatibilidad.md#3-datos-locales-suficientes), todos mayores que $k$ y ajenos a los $b_e$, basta usar residuos distintos. Combinamos por el teorema chino. Se han obtenido datos para $C$ y la condición suficiente de compatibilidad da el representante.

**Aplicación a todas las tablas.** Con la hipótesis de generación de la cabecera debe ser trivial $C/J(S_0)$. Si no lo fuese, las clases persistentes en el módulo $W(S_0)$ tendrían imagen trivial. Por [estabilización y proyección](compatibilidad.md#2-un-grupo-finito-común) habría un $m$ fijo con esa propiedad salvo finitos primos de $G_m$. Esto contradice la hipótesis. Ahora tomamos $b_e=g_e$ y los códigos de A2 para $s_i$ en las bases de $S_0$, usando precisión suficiente para sus valuaciones. No se añade ningún primo a $S_0$. Se aplica el levantamiento. El último paso de escalas preserva $g_e\mid b_e$ y da la cota de recuento. Si $D=2$ el único cociente no trivial posible tiene orden dos, lo que prueba la afirmación sobre caracteres.

## 3. Un número acotado de consultas para una sola tabla

Partimos de $S=S_0$. En cada nodo probamos **todos** los cocientes de las unidades módulo $W(S)$ de orden $d\le D$. Para cada uno basta comprobar si existen los datos de la sección 2 para ese cociente. Si falla alguno, rechazamos. Una lista entera daría $b_e$ iguales a sus diferencias positivas y cumpliría la condición para cualquier cociente. Esta dirección no presupone la cota de $\theta$.

Para el cociente trivial tomamos directamente $b_e=g_e$. Para cada otro cociente guardamos una solución cualquiera, si existe. Con ella calculamos $S'$. Si se han añadido primos y $2d\le D$, continuamos en $S'$ probando solamente cocientes de orden al menos $2d$. Si ninguna rama rechaza, aceptamos.

**Por qué basta.** Entre las elecciones iniciales está la proyección a $C/J(S_0)$. Siguiendo ese cociente, si aún no funciona el levantamiento, $J(S')$ es un subgrupo propio de $J(S)$. El orden de $C/J(S')$ es por lo menos el doble del anterior, y es uno de los que probamos a continuación. Tras a lo sumo $\lfloor\log_2 D\rfloor$ aumentos debe funcionar el levantamiento. No es preciso identificar esa rama. Con $D=2$ el cociente trivial no añade primos y un cociente de orden 2 ya no puede crecer. No se necesita ningún módulo nuevo.

**Control del número de consultas.** Usamos la [búsqueda de compatibilidad](compatibilidad.md#6-búsqueda-condicional-de-profundidad-acotada) con $S$ en lugar de todos los primos hasta $\max(k,h)$. Los primos restantes son mayores que $k$ y coprimos con el módulo de la consulta. Es exactamente lo que se usa al comprimir los niveles grandes. En los primos de $S$ la cota de valuaciones de [su sección 4](compatibilidad.md#4-cuánto-hay-que-retener-de-los-primos-pequeños) usa $v_q(W(S))\le2+v_q(D!)$. Los datos iniciales se pueden agrupar por orden de las etiquetas, valuaciones e imágenes de las unidades de las parejas. Una vez comprobadas las congruencias y guardado un testigo por grupo, todas las consultas restantes son idénticas dentro del grupo. Su número de grupos está acotado en función de $k,D,|S|$, incluso si los primos de $S$ son enormes.

Una solución escogida puede introducir como máximo $d^{\binom{k}{2}}-1$ primos en las ramificaciones por niveles y $\binom{k}{2}(d-1)$ más en la terminación por factores disjuntos. También el número de cocientes que probar tiene una cota que solo depende de $D$ y $|S|$. Para $q>D$ la imagen pasa por el grupo cíclico $\mathbb F_q^\times$, y para $q\le D$ el módulo local está acotado en función de $D$. En cada grupo finito de orden a lo sumo $D$ hay a lo sumo $D$ elecciones para la imagen de cada generador. Basta enumerar las finitas tablas de grupo y sus homomorfismos sobreyectivos, sin contar duplicados como nuevas posibilidades necesarias.

Esto acota el número de consultas aritméticas en toda la búsqueda. Ni el tamaño de las respuestas ni la cantidad de operaciones ordinarias para procesarlas se han acotado por este argumento. La cuestión de la [comparación de firmas](decision.md) permanece separada.

## 4. Acotar el producto de los primos del módulo

Podemos mejorar la primera obstrucción. Sea $s=\binom k2$ y $P=\max(2k,16)$. Si $\theta>1/(D+1)$ y una tabla carece de representante, hay un **carácter no trivial de orden primo a lo sumo $D$** que vale 1 en todos los primos suficientemente grandes de algún $G_m$, con módulo a lo sumo
$$
8D^{4s+2}\prod_{q\le P}q .
\tag{2}
$$
También se cumple si la tabla no admite la realización fuerte con $g_e$ dividiendo cada diferencia. La cota es $\exp(O(k^2\log D+k))$. Para $D=2$ basta ensayar los caracteres cuadráticos de módulo a lo sumo
$$
8\cdot 2^{4s}\prod_{3\le q\le P}q .
\tag{3}
$$
Son productos sobre primos. Al contrario que el límite inicial sobre cada factor, (2) y (3) acotan el módulo entero.

**Prueba.** Retomamos el cociente real $C$ de orden $d\le D$. Si es trivial, ya se tiene la realización fuerte. Fijamos $b_e=g_e$ y los datos de las etiquetas en los primos hasta $P$ y en los divisores de $d$ usando A2. Para cada $q\mid h$ restante elegimos una inyección uniforme de las etiquetas en $\mathbb F_q$, de forma independiente para los distintos primos. En esas componentes $q\nmid d$, así que las imágenes se leen módulo $q$. Sea $Z\in C^s$ el vector aleatorio de imágenes de las diferencias divididas por sus $g_e$. Las condiciones de valuaciones se satisfacen de antemano y se pueden completar en los primos ajenos al módulo como en la sección 2.

Si $\Pr(Z=1)>0$, los datos locales de compatibilidad producen la realización fuerte. En otro caso, por ortogonalidad de caracteres de un grupo abeliano finito,
$$
0=d^s\Pr(Z=1)=1+\sum_{\boldsymbol\chi\ne1}\mathbb E\boldsymbol\chi(Z).
$$
Hay un vector de caracteres $\boldsymbol\chi=(\chi_e)_e$ con algún $\chi_e\ne1$ y módulo de la esperanza al menos $1/(d^s-1)$. Esta esperanza se factoriza por primos. Para esa arista $e=ij$, sea $T$ el conjunto de primos aleatorios en los que $\chi_e$ es no trivial sobre $C_q$.

Para $q\in T$ fijamos todas las etiquetas salvo $i,j$. Sus residuos $x,y$ son uniformes sin repetición entre los $u=q-k+2$ disponibles. El factor que queda por promediar, salvo una constante de módulo uno, es
$$
f(x)g(y)\psi(y-x),
$$
con $|f|,|g|\le1$ y $\psi$ un carácter multiplicativo no trivial de $\mathbb F_q^\times$, extendido con $\psi(0)=0$. En efecto, cada otra arista depende a lo sumo de uno de los dos residuos. Las sumas exponenciales de $\psi$ en las frecuencias aditivas no nulas tienen módulo $\sqrt q$. Tienen el mismo módulo por cambio de variable, se anula la suma en cero y la suma de sus cuadrados es $q(q-1)$ por ortogonalidad. Así la matriz de convolución tiene norma euclídea $\sqrt q$. Prolongando $f,g$ por cero fuera de los $u$ residuos, la suma doble tiene módulo a lo sumo $u\sqrt q$ por Cauchy y Schwarz. El promedio ordenado sin repetición está acotado por
$$
\frac{\sqrt q}{u-1}\le\frac{2}{\sqrt q}\le q^{-1/4}.
$$
Aquí usamos las dos condiciones $q>2k$ y $q>16$. La cota se mantiene al promediar las demás etiquetas. En las otras componentes usamos simplemente 1. Se sigue que
$$
\prod_{q\in T}q\le(d^s-1)^4<D^{4s}.
$$

Elevamos $\chi_e$ a una potencia que le deje orden primo $r\mid d$. Su soporte solo se puede reducir. Fuera de $r$, cada componente pasa por el grupo módulo el primo. En $r$ basta $r^2$ si es impar y 8 si es 2, por el levantamiento de la sección 2. Para $r$ impar se puede empezar con $u=1$ en el desarrollo binomial porque los coeficientes interiores son múltiplos de $r$ y $r\ge3$. Los factores de $d$ tienen producto sin repeticiones a lo sumo $d$ y el posible factor extra $r$ es a lo sumo $d$. Esto da (2), y dejando aparte la potencia de 2 da (3).

Este carácter vale 1 en las clases persistentes. La estabilización en el módulo fijo da un $m$ con la afirmación anunciada. El tamaño exponencial se deduce, por ejemplo, de $\prod_{q\le x}q\le \exp(O(x))$ al agrupar por potencias de dos y usar que el producto de los primos entre $n$ y $2n$ divide a $\binom{2n}n$.

**Para una sola tabla cuando $\theta>1/3$.** En la sección 3 basta ensayar el cociente trivial y todos los caracteres cuadráticos hasta (3). Si la tabla no se realiza, el cociente real tiene orden 2 y su único carácter no trivial pasa por uno de esos módulos según la prueba. Una solución local para ese carácter se eleva al módulo original. En los factores omitidos necesitamos las valuaciones de los $b_e$, ya impuestas en los primos de sus soportes y en los primos pequeños. En los que falten usamos residuos distintos. El carácter no lee esas componentes. Por tanto se habría obtenido una solución para el cociente real, contradicción. El número de caracteres queda acotado de antemano. Aun en este caso, una consulta negativa sobre los primos de la clase $-1$ requiere información sin límite de tamaño.

## 5. Para los residuos basta estudiar un solo cociente de Mersenne

La hipótesis uniforme sobre $\theta$ todavía se refiere a todos los $m$. Para la parte **adicional** de las clases, en un tamaño dado basta usar el [entero $M_k$ de A2](digitos.md#4-qué-módulos-pueden-juntar-etiquetas). El resultado tiene las dos formas siguientes.

- Si $\theta>1/(D+1)$ basta que, en cada cociente de orden a lo sumo $D$ de las unidades módulo $W(S_0)$, cada elemento distinto de la identidad sea imagen de infinitos primos de $G_{M_k}$. Esta condición solo implica una afirmación para el tamaño $k$ fijado.
- Si $\theta>1/3$ basta que para cada carácter cuadrático no trivial de módulo a lo sumo (3) haya infinitos primos de $G_{M_k}$ de signo $-1$.

En ambos casos toda tabla de A2 de ese tamaño tiene representantes fuertes. En el segundo, en particular, **si falta un óptimo**, o bien $\theta\le1/3$ o bien para uno de esos caracteres casi todos los primos de signo $-1$, con solo finitas excepciones, dan un divisor cuadrado primo de $R_{M_k}(\ell)$.

**Prueba para el primer enunciado.** Tomamos el cociente real $C$ de la sección 2 y su proyección $C/J(S_0)$. Fijamos las valuaciones de los $g_e$ en las bases de $S_0$ mediante los códigos de A2. Para cada pareja calculamos en la proyección la imagen $c_e$ de $(s_j-s_i)/g_e$. Si es la identidad dejamos $b_e=g_e$. En otro caso elegimos para esa pareja un primo $\ell_e$ de $G_{M_k}$ con imagen $c_e$, mayor que $h,B,M_k$ y todos los elegidos antes. Ponemos $b_e=g_e\ell_e$. Como $g_e\mid M_k$ y $\ell_e>M_k$, se conserva $L(b_e)=L(g_e)$. En la base de ese primo hacemos coincidir solo los extremos de la pareja en el primer dígito y los separamos en el siguiente. Los residuos de las demás bases se pueden mantener por el teorema chino. Se han obtenido datos para la proyección y ningún primo nuevo divide a $h$. Por tanto $J(S')=J(S_0)$ y se concluye por el levantamiento. No se multiplican entre sí dos primos de $G_{M_k}$ en una misma pareja, operación que no estaría justificada.

**Prueba y precisión para el segundo.** Si alguna tabla no tuviera representante fuerte, el cociente real tendría orden dos y su único carácter no trivial $\chi$ se leería en un módulo acotado por (3). Esto se deduce aplicando la sección 4 a $b_e=g_e$. Fijamos cualquier elección de códigos locales que dé las valuaciones de $g_e$ en las bases hasta $k$ y en las del carácter. Marquemos las aristas
$
E=\{e:\ \{\ell\in G_{g_e}:\chi(\ell)=-1\}\text{ es finito}\}.
$
Se excluyen siempre los primos del módulo al evaluar el carácter. Fuera de $E$ se puede corregir cualquier signo como en el párrafo anterior, esta vez usando $G_{g_e}$ para la pareja y el propio cociente de orden dos. Si el enunciado sobre $G_{M_k}$ se cumple, $E$ está vacío por la inclusión salvo finitos primos $G_{M_k}\subseteq G_{g_e}$. En ese caso todas las aristas se pueden corregir, contradicción.

Hay condiciones más precisas sobre $E$ cuando falla la realización.

- **Si $\chi(-1)=-1$**, orientamos cada arista marcada de $i$ a $j$ cuando $\chi((s_j-s_i)/g_e)=1$. Se impone una sola de las dos direcciones. Si no hubiera un ciclo dirigido, ordenaríamos las etiquetas respetando esas direcciones y corregiríamos solo las aristas no marcadas. Por tanto **para cada elección admisible de códigos hay un ciclo dirigido de aristas marcadas**. En particular hay al menos tres aristas y el grafo no puede ser un bosque.
- **Si $\chi(-1)=1$**, la orientación es irrelevante. Si todos los signos de las aristas marcadas fueran iguales, podríamos hacerlos positivos multiplicando todos los códigos por una unidad común. Basta elegir el signo apropiado en el módulo de $\chi$ y una unidad en los restantes primos pequeños. Las valuaciones no varían. Entonces solo quedarían correcciones en las aristas no marcadas. Así para cada elección deben ocurrir ambos signos entre las marcadas y hay al menos dos aristas.

Si faltara un máximo del problema sin exponentes fijos y $\theta>1/3$, el **mismo** carácter tendría que dar la obstrucción para todas las tablas ganadoras de ese tamaño. El cociente real procede de los $G_m$ y no de la tabla. La caracterización por signos anterior da condiciones necesarias. Un ciclo para una sola elección de códigos no prueba imposibilidad. Tampoco se sabe si para la base 2 hay alguna pareja marcada.

**Una reducción para las ganadoras.** Para la existencia de máximos de tamaño $k\ge3$, en el segundo enunciado se puede reemplazar $M_k$ por $M_k/2$. Basta escoger una ganadora con árboles [saturados](digitos.md#2-refinamiento-simultáneo), refinando una cualquiera. Si el refinamiento separase una pareja en un periodo efectivo, la tabla inicial no habría sido máxima.

En el árbol binario solo una pareja, como máximo, puede compartir $k-2$ dígitos. En efecto, cada paso de su rama deja fuera al menos una etiqueta. Para que queden dos al final tienen que quedar exactamente dos y todos los hermanos de la rama han de ser etiquetas individuales. Toda otra pareja tiene $g_e\mid M_k/2$. Si para el carácter de la obstrucción hay infinitos primos de $G_{M_k/2}$ de signo $-1$, se pueden corregir todas esas otras parejas. Una arista marcada sola no basta para obstruir ninguno de los dos signos de $\chi(-1)$. Así la contradicción sigue siendo válida con el cociente reducido. Esto también muestra por qué la condición de un carácter en una sola arista extrema no bastaría para refutar la existencia de un óptimo.

## 6. Controles finitos

Para tres etiquetas se recorrieron las ocho asignaciones de dos clases en $q=4621$ y las 27 de tres clases en $q=23371$, primeros primos por encima de la cota inicial con el índice requerido. Por traslación fijamos $x_1=0$. Al multiplicar por el núcleo se puede fijar el primer representante de la clase de $x_2$. También se contrastó la imagen de las potencias $D!$ en veinte grupos de unidades. Estos controles comprueban casos de las secciones 1 y 2, no la hipótesis sobre $G_m$.

~~~python
from itertools import product
from math import factorial, isqrt

for d in (2, 3):
    b = 32*9*d**4
    q = next(q for q in range(b+1, 2*b) if (q-1) % d == 0
             and all(q % t for t in range(2, isqrt(q)+1)))
    f = [pow(i, (q-1)//d, q) for i in range(q)]
    clases = set(f[1:])
    assert len(clases) == d
    for a, b, c in product(clases, repeat=3):
        x = f.index(a)
        assert any(f[y] == b and f[(y-x) % q] == c for y in range(1, q))
    print(d, q, d**3)
for d, q in product(range(2, 6), (2, 3, 5, 7, 11)):
    ex, v = factorial(d), 2
    while ex % q == 0:
        ex //= q
        v += 1
    n = q**(v+2)
    assert {pow(a, factorial(d), n) for a in range(1, n, q*q)} == set(range(1, n, q**v))
print("20 comprobaciones de potencias")
~~~
