# Cotas para la cardinalidad y para sus incrementos

Sea $c=2\sqrt2/3$. La [cota cuantitativa del diámetro](traslaciones.md) implica
$$
 F(N)\le\sqrt N+cN^{1/4}+O(N^{-1/12}), \tag{1}
$$
y para $1\le h\le N+1$ se obtiene uniformemente
$$
 F(N+h)-F(N)\le\sqrt{h/2}+c(h/2)^{1/4}+O(h^{-1/12}). \tag{2}
$$

En (1) el error tiende a cero. [Umaru](../literature.md#cardinalidad-y-tercer-término) tiene $4/9$ como último sumando a partir de $10^7$ con un teorema formalizado. La mejora aquí es asintótica. No damos todavía una constante explícita para el error ni un umbral de comparación. Se conserva el coeficiente de $N^{1/4}$, de modo que no se resuelve el [problema 30](https://erdosproblemaday.com/problem/30).

## Inversión

Sea $Q(x)=x^2-2cx^{3/2}+2c^2x$. Si $Q(m)\le y+O(m^{5/6})$ para $m\ge1$ entero e $y\ge1$, entonces
$$
 m\le\sqrt y+cy^{1/4}+O(y^{-1/12}).
$$
En efecto $m=O(\sqrt y)$. Escribimos $z=\sqrt y+cy^{1/4}$. Por concavidad $\sqrt z\le y^{1/4}+c/2$ y por ello
$$
 Q(z)=(z-c\sqrt z+c^2/2)^2+c^3\sqrt z-c^4/4\ge y.
$$
Para $m>z$ y $y$ grande, $Q'(u)\ge u$ en $[z,m]$, pues $Q'(u)-u=(\sqrt u-c)(\sqrt u-2c)$. Se sigue $(m-z)\sqrt y\le O(m^{5/6})$. Para $y$ acotado se absorbe la constante.

En (1) basta una regla de $F(N)$ marcas y diámetro a lo sumo $N-1$. En (2), tomemos un conjunto óptimo en $[1,N+h]$. Tanto los primeros $h$ enteros como los últimos $h$ contienen al menos $m=F(N+h)-F(N)$ marcas, porque al suprimir cualquiera de esos intervalos queda una longitud de $N$. Como comparten a lo sumo un entero, escoger $m$ marcas de cada lado da dos reglas con diferencias positivas internas disjuntas. Si $m\ge1$, el teorema con $p=2,\gamma=1$ da $Q(m)\le(h-1)/2+O(m^{5/6})$. Invertir con $y=h/2$ basta para $h\ge2$ y se absorbe el caso $h=1$.

## Contar fallos de k = 3

Para $N\ge1$ y $1\le L\le N-2$, sea $t$ el número de fallos en $[N,N+L]$ con ambos extremos incluidos. Los intervalos de tres pasos de cada fallo son disjuntos por la [separación de 12](separacion.md). En particular $2t\le F(N+L+3)-F(N)$. Aplicando (2) con $h=L+3$ y absorbiendo el cambio de argumento se obtiene
$$
 t\le\sqrt{L/8}+\frac{2^{1/4}}{3}L^{1/4}+O(L^{-1/12}).
$$

Esta estimación es uniforme en la posición inicial. Para un número fijo de pasos, el error de (2) depende de $h$ y no disminuye al crecer $N$. El enunciado de Erdős 155 para $k=3$ exige excluir los fallos individuales a partir de algún $N$. Las cotas anteriores no llegan a esa conclusión.
