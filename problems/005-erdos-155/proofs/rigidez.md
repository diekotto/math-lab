# Qué impide el acortamiento dentro de una regla densa

**Teorema.** Hay una sucesión de reglas de Golomb $A\subset[0,L]$ de $m\to\infty$ marcas tales que

- las dos primeras y las dos últimas marcas son $0,1,L-2,L$,
- $L=(1+o(1))m^2$,
- si $B\subset[0,L]$ es de Sidon, $|B|=m-1$ y $\operatorname{diam} B\le L-3$, entonces
  $$|A\setminus B|\ \ge\ (1/8-o(1))m.$$

La distancia se mide en las coordenadas indicadas. El intervalo de llegada importa. Es posible trasladar cualquier regla corta a $[0,L]$, pero al trasladarla puede cambiar su intersección con $A$. Al final describimos las traslaciones que escapan a esta cota.

Las reglas son asintóticamente óptimas en razón por la cota clásica de Erdős y Turán. Esa comparación no asegura optimalidad exacta. La construcción impide deducir $k=3$ solo de la densidad, los huecos 1 y 2 y un método que conserve todas salvo $o(m)$ marcas dentro del intervalo original.

La pérdida de $1/8$ por inserción en Singer es un [resultado de Davis](../literature.md#inserciones-y-cortes). El [teorema 3.4 de MathLab en Hexagon](https://hexagonmath.org/pdf/2612.01079v1#page=17) ya da $1/20$ para todo conjunto perfecto de diferencias cíclicas sin suponer una representación por un cuerpo finito. Reproducimos también ese argumento y explicitamos la dependencia de la distancia al intervalo.

## 1. Representaciones enteras

Sea $D\subset\{0,\ldots,v-1\}$ un conjunto perfecto de diferencias cíclicas de tamaño $n$, es decir, cada residuo no nulo módulo $v$ aparece exactamente una vez como $c-b$ con $b,c\in D$. Así $v=n(n-1)+1$. En particular $D$ es de Sidon incluso módulo $v$.

Para un entero $x$ con $x\bmod v\notin D$, sea $G(x)$ el número de ternas ordenadas $(a,b,c)\in D^3$ con **igualdad entera** $a+b-c=x$. Si $\delta=\operatorname{dist}(x/v,[0,1])$, probaremos, uniformemente en $D,x$,
$$
G(x)\ \ge\ n(1/5-4\delta/5-o(1)).
$$
El término $o(1)$ es para $n\to\infty$.

**Distribución.** Para todo carácter no trivial $\chi$ de $\mathbb Z/v$ se tiene
$$
\left|\sum_{a\in D}\chi(a)\right|^2=n+\sum_{j=1}^{v-1}\chi(j)=n-1.
$$
Al desarrollar el indicador de un intervalo por Fourier, su coeficiente normalizado de frecuencia $j\ne0$ tiene módulo a lo sumo $1/(2\min(j,v-j))$ por la serie geométrica. Luego en cada intervalo de $[0,1]$ el número de puntos $a/v$ es $n$ veces su longitud más $O(\sqrt n\log v+1)=o(n)$. El error es uniforme, también para intervalos que incluyan sus extremos. Por integración de indicadores vale la misma estimación para sumas de funciones lineales a trozos con variación total acotada.

**La permutación.** Para cada $a\in D$, la ecuación $c-b\equiv a-x\pmod v$ determina un único par $(b,c)$. Al intercambiar $a$ y $b$ se ve que $a\mapsto b$ es una involución. Un mismo $c$ interviene a lo sumo dos veces porque $a+b\equiv x+c$ determina la pareja sin ordenar. Puede haber $a=b$. Nunca $c=a$ ni $c=b$.

**Control de los múltiplos de $v$.** Normalicemos $u=a/v$, $w=b/v$, $z=c/v$, $t=x/v$. En cada terna modular $s=u+w-t$ es congruente con $z$ módulo 1. Tenemos igualdad entera exactamente cuando $0\le s<1$. Sean $p$ y $r$ las fracciones de las $n$ ternas con $s<0$ y con $s\ge1$, respectivamente.

En cualquier selección de $\alpha n$ ternas, la suma de las $u$ es al menos $n\alpha^2/2-o(n)$, y lo mismo vale para las $w$, las $1-u$ y las $1-w$. Basta integrar entre 0 y $\alpha$ la cota inferior $n(\alpha-h)-o(n)$ para el número de términos mayores que $h$. Para las $z$ y las $1-z$ la cota inferior es $n\alpha^2/4-o(n)$ por la multiplicidad dos, integrando hasta $\alpha/2$.

Para $s<0$ tenemos $-s\ge1-z$. Para $s\ge1$ tenemos $s-1\ge z$. Resulta
$$
p^2/4-o(1)\le\frac1n\sum_{s<0}(t-u-w)\le tp-p^2+o(1),
$$
$$
r^2/4-o(1)\le\frac1n\sum_{s\ge1}(u+w-t-1)\le (1-t)r-r^2+o(1).
$$
Por la fórmula cuadrática, $p\le4\max(t,0)/5+o(1)$ y $r\le4\max(1-t,0)/5+o(1)$. Así $G(x)/n=1-p-r\ge1/5-4\delta/5-o(1)$.

Cerca de un extremo hay una mejora. Si $t\to0$, entonces $p=o(1)$, $s-z$ es entero y está acotado, y su media es $1-t-\sum z/n+o(1)\le3/4+o(1)$. Es al menos $r-o(1)$, pues los términos negativos tienen frecuencia $p$. Se obtiene $G(x)\ge(1/4-o(1))n$. Por reflexión vale lo mismo si $t\to1$.

**Consecuencia.** Si un conjunto de Sidon entero $B$ contiene $x$ ajeno a $D$ módulo $v$, tiene que omitir al menos $G(x)/4$ elementos de $D$. En efecto, cada igualdad $a+b=x+c$ obliga a omitir alguno de $a,b,c$. Cada marca participa a lo sumo una vez como $a$, una como $b$ y dos como $c$. Se cuentan las marcas en $D$ con sus representantes ordinarios.

**Mejora para Singer.** Davis obtiene $G(x)\ge(1/2-o(1))n$ cuando $0\le x<v$. Por [la distribución de las parejas](cortes.md#1-dónde-se-sitúan-las-representaciones), fuera del caso diagonal la fracción de ternas con igualdad entera tiende al área de $0\le u+w-t<1$ en el cuadrado unidad, que es $1/2+t-t^2$ para $0\le t\le1$. En efecto, la misma expansión de Fourier vale con intervalos distintos y una cuadrícula de paso fijo aproxima la franja por dentro y por fuera con error de área uniforme del orden del paso. Se toma el límite con la cuadrícula fija y luego se hace tender el paso a cero. En la diagonal la longitud en $u$ es $1/2$. La pérdida es al menos $(1/8-o(1))n$ en ambas situaciones. La prueba de distribución solo usa los dos primeros argumentos de esta sección, distribución marginal y permutación.

## 2. Cómo imponer los dos huecos

Tomamos $r\to\infty$, $q=2^{4r-1}$, $v=q^2+q+1$, $T=2^{3r-1}$. Entonces $q=2^r T$. En el grupo cíclico $\mathbb F_{q^3}^*/\mathbb F_q^*$, identificado con $\mathbb Z/v$ por exponentes, tomamos el conjunto de Singer $S$ de clases de traza cero. Véanse las [fuentes](../literature.md).

Recordamos el argumento. En característica dos la traza de 1 es 1, por lo que su núcleo es un plano de dimensión dos y contiene $q+1$ rectas. Para $\alpha\notin\mathbb F_q$ las formas traza de $z$ y traza de $\alpha z$ son independientes. En caso contrario la traza de $(\alpha-\lambda)z$ se anularía para todo $z$ y algún $\lambda\in\mathbb F_q$, imposible por invertibilidad. La intersección de ambos núcleos es una recta, lo que da una representación única de cada diferencia no nula. Además $2S=S$ por el cuadrado de Frobenius.

**Elección de una unidad.** Para todo divisor $e$ de $v$, la ortogonalidad de caracteres y el cálculo de la sección 1 dan
$$
|\{y\in S:e\mid y\}|=(q+1)/e+O(\sqrt q).
$$
Por inclusión y exclusión, el número de unidades en $S$ es $(q+1)\varphi(v)/v+O(2^{\omega(v)}\sqrt q)$, donde $\omega$ cuenta divisores primos distintos. Es positivo para $r$ grande. En efecto $\varphi(v)/v\ge2^{-\omega(v)}$ y $4^{\omega(v)}=v^{o(1)}$ porque el producto de $\omega(v)$ primos distintos es al menos $\omega(v)!$.

Sea $y$ una de esas unidades. Para
$$
s=\frac{(2^r-1)v-1}{T-1}
$$
el numerador es divisible por $T-1$, ya que $q\equiv2^r$ y $(2^r-1)v\equiv2^{3r}-1\equiv1$ módulo $T-1$. Por tanto $(T-1)(-s)\equiv1\pmod v$ y $s/v\to0$, $s\to\infty$.

Transformamos $S$ por la biyección afín
$$
D=\{(z-y)((T-1)y)^{-1}\bmod v:z\in S\}.
$$
Los puntos $y,Ty,2y,2Ty$ están en $S$ por Frobenius y tienen imágenes $0,1,v-s,v-s+2$. Tomamos $L=v-s+2$ y $A=D\cap[0,L]$. La distribución de la sección 1 implica $m=|A|=n-o(n)$ con $n=q+1$, de donde $L\sim m^2$. No hay marca en $L-1$ porque la distancia 1 ya aparece.

## 3. Conclusión y alcance

Si $B\subset[0,L]$ tuviera $m-1$ marcas todas de $A$, su diámetro sería al menos $L-2$. Por tanto contiene alguna $x\notin D$, también módulo $v$. Aplicando la mejora de Davis de la sección 1 y restando las $n-m=o(n)$ marcas ya descartadas obtenemos la cota del teorema.

**Si la regla puede salir del intervalo.** Sea ahora $B\subset\mathbb Z$ de Sidon con $m-1$ marcas, diámetro a lo sumo $L-3$ y $|A\setminus B|=o(m)$. Por distribución uniforme conserva marcas a distancia $o(v)$ de ambos extremos. Así todo $x\in B$ cumple $\delta=o(1)$ y por la misma cota, para todo término suficientemente grande de la sucesión, todos sus residuos pertenecen a $D$. Como el diámetro es menor que $v$, estos residuos son distintos. Por tanto todo cambio de ese tamaño se reduce a elegir marcas de la extensión periódica $D+v\mathbb Z$ en una ventana más corta. Recíprocamente, toda selección en dicha extensión de diámetro menor que $v$ es de Sidon por reducción módulo $v$. Esto deja abierta la posibilidad de acortar cambiando la ventana. No se excluye que una ventana desplazada baste para conseguir el acortamiento.

## 4. Ejemplo finito con desplazamiento libre

En [singer.py](../experiments/singer.py) se conserva un conjunto perfecto $D$ para $q=128$, $v=16513$. El cálculo usa directamente los 129 enteros y comprueba la perfección por todas las diferencias. Para $L=14917$ quedan $m=121$ marcas $A$. Buscamos 120 marcas en diámetro a lo sumo 14914.

Si faltan a lo sumo cuatro de $A$, queda al menos una de las cinco primeras y una de las cinco últimas. La quinta es 249 y la quinta por la derecha es 14676. Luego $B\subset[-238,15163]$. Para cada posición de este intervalo ajena a $D$ módulo $v$ hay por lo menos 45 ternas ordenadas en $A^3$ con igualdad entera. Se obtiene el mínimo en 111. Por la cuenta de cuatro incidencias por marca, entrar en cualquiera de esas posiciones obliga a omitir al menos 12 marcas. Esta cuenta también vale sin la hipótesis de cuatro bajas cuando se exige $B\subset[0,L]$. En ese caso hay que entrar en alguna de esas posiciones, pues quitar una sola de $A$ no basta.

Con cuatro bajas o menos y desplazamiento libre solo podemos usar marcas de $A$ más $-98$ y $14981$. El máximo de estas marcas que cabe en diámetro 14914 es 119. Basta probar cada una como inicio de ventana. Con cinco bajas sí se llega a 120, conservando desde 516 hasta el final de $A$ y añadiendo $14981,15272,15346,15375$. El diámetro es 14859. La comprobación de las diferencias de la nueva regla es directa.

Ejecutar `python3 experiments/singer.py` desde la carpeta 005. El ejemplo se obtuvo con $r=2$, tomando como generador la clase de la variable en el cuerpo binario definido por $X^{21}+X^2+1$ y $y=233$ en coordenadas de exponente. La verificación con los datos explícitos no depende de la construcción de ese cuerpo. La cifra cinco se refiere a las marcas perdidas, es decir, una baja y cuatro traslados. Nada aquí certifica que $A$ sea óptima.
