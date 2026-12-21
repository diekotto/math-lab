# Correlaciones entre dos altas

Justificamos los dos promedios de la [prueba de intersección](interseccion.md#2-dos-promedios-en-un-grupo-de-altas). Usamos los parámetros y cambios afines de [la distribución de cadenas](cadenas-campos.md). Las altas se toman de una regla entera $A\subset[0,v)$, en un conjunto $X_0$ de tamaño comparable con $n$. Deshacemos el cambio afín al escribir las ecuaciones de cuerpo. En los argumentos de Fourier el carácter sigue siendo generador.

## 1. Los dos compañeros de un mismo sumando

Para Singer y Bose denotemos por $\alpha$ la raíz de la primera marca parametrizada y por $\gamma_x$ la raíz del numerador de la marca compañera para el exterior $x$, como en [cadenas](cadenas-campos.md#2-singer). Ambas tienen grado pleno sobre el cuerpo base. Si $\alpha,\gamma_x,\gamma_{x'}$ tienen órbitas de Frobenius disjuntas, el argumento de caracteres de la [sección 1 de cadenas en cuerpos](cadenas-campos.md#1-criterio-común-de-caracteres-multiplicativos) se aplica directamente a las tres formas lineales. Los posibles denominadores lineales sobre el cuerpo base no cancelan las contribuciones de esas raíces. Se obtiene la distribución en el cubo. Para las parejas basta omitir el último término.

- **Singer.** $\gamma_x$ determina la transformación proyectiva $\tau_x$ sobre $\mathbb F_q$, pues $\tau_x(\gamma_x)=\alpha$ y las tres conjugadas de $\gamma_x$ son distintas. Dos transformaciones con los mismos valores en tres puntos coinciden. A su vez dos exteriores distintos no pueden tener la misma transformación. De ser así, todos los resultados $a+\tau_x(a)-x$ y $a+\tau_x(a)-x'$ pertenecerían a $D$ módulo $v$ y tendrían la misma diferencia no nula. Hay al menos $n/2$ resultados distintos para cada exterior por la unicidad de la suma modular. Esto contradice la unicidad de la diferencia para $n>2$.
- **Bose–Chowla.** Con $\delta$ el elemento exterior, $\gamma_x=\delta^q-\vartheta^q$. En efecto es el valor de $\tau_x(-\vartheta)$ por la fórmula de [Bose](cadenas-campos.md#3-bosechowla) y $\tau_x$ es involución. Luego determina a $\delta$.

En cada caso se excluyen $O(1)$ altas por confluencia con $\alpha$ y $O(1)$ compañeras por cada alta restante.

En **Ruzsa** basta que los dos exteriores $(b,c),(b',c')$ tengan $c\ne c'$. Los tres polos de las fases aditivas están en $\infty,c,c'$ y se usa [la misma estimación mixta](cadenas-campos.md#4-ruzsa). Para un valor fijo de $c$, las posiciones originales se encuentran en una sola clase módulo $p-1$, también tras cualquier cambio afín invertible. Las diferencias positivas entre ellas son múltiplos de $p-1$ menores que $p(p-1)$, luego hay $O(\sqrt p)$ posiciones por clase al ser $A$ de Sidon. Quedan $O(n^{3/2})=o(n^2)$ parejas excepcionales.

## 2. Reconocer si una marca es resultado

Para el segundo promedio recorremos los resultados $c\in D$ por su parámetro $z$ en $K=\mathbb F_q$ o $K=\mathbb F_p$. Se añade u omite como máximo un punto según la familia. Buscamos una expresión para el signo $2R_x(c)-1$ que permita acotar sus correlaciones.

En **Singer** multiplicamos el plano de traza cero por una constante de cuerpo para escribirlo como el espacio generado por $1,\vartheta$ sobre $K$, donde $\vartheta$ tiene grado tres. También se multiplica el exterior por la misma constante, de manera que la igualdad de productos de dos clases se conserva. Escribamos
$$
 \vartheta^3=A+B\vartheta+C\vartheta^2.
$$
En particular $A+BC\ne0$, pues el polinomio mínimo no se anula en $C$. Una clase exterior se normaliza de forma única como $\delta=\vartheta^2+e\vartheta+d$. Para la clase de resultado $\vartheta+z$, el producto $\delta(\vartheta+z)$ tiene coeficientes
$$
 U=dz+A,\qquad V=ez+d+B,\qquad W=z+e+C \tag{3}
$$
en la base $1,\vartheta,\vartheta^2$. Es un producto de dos formas lineales en $\vartheta$ si y solo si el polinomio $U+VT+WT^2$ se escinde sobre $K$, interpretado como forma cuadrática homogénea. En efecto el grado dos es menor que el grado de $\vartheta$. Se permiten los factores constantes que representan la marca en el infinito y se absorbe cualquier escalar de $K^\times$ en uno de los factores.

En **Bose–Chowla** usamos $\delta=d+e\vartheta$ con $e\ne1$, $T=\operatorname{Tr}(\vartheta)$ y $N=\operatorname{Norm}(\vartheta)$. Al igualar $(\vartheta+u)(\vartheta+w)=\delta(\vartheta+z)$ obtenemos
$$
 V=u+w=ez+d+(e-1)T,\qquad U=uw=dz+(1-e)N,\qquad W=1. \tag{4}
$$
En **Ruzsa** usamos el exterior $(b,c_0)$ con $c_0\ne0$ y $c_0\ne b$. Las mismas cantidades son $V=z+b$, $U=c_0 z$, $W=1$. Se excluye $z=0$, por lo que ambos parámetros de una representación son no nulos.

En las tres familias el número de resultados representables es $n/2+O(1)$ salvo para $O(1)$ altas. En efecto, por la primera sección la involución sobre los sumandos es no trivial salvo esas excepciones. Empareja $n-O(1)$ puntos con a lo sumo dos puntos fijos y cada pareja sin ordenar da un resultado distinto. Nos restringimos a esas altas no excepcionales.

## 3. Característica impar

Salvo $O(1)$ parámetros, el signo buscado es el carácter cuadrático de
$$
 F_x(z)=V^2-4UW.
$$
El polinomio tiene grado uno o dos con raíces simples. En otro caso el indicador sería constante salvo $O(1)$ puntos, contra la cuenta de resultados de la sección 2 para tamaños grandes. Para $F_x,F_{x'}$ no proporcionales, después de quitar los factores cuadrados del producto queda un polinomio no constante sin factores repetidos de grado a lo sumo cuatro. La [cota de Weil multiplicativa](../literature.md#intersección-con-las-familias-clásicas) da $O(\sqrt{|K|})$ para la correlación. Quitar o añadir los ceros cambia la suma en $O(1)$.

Veamos que un mismo polinomio salvo escala corresponde a un número acotado de altas.

- **Singer.** Evaluando (3) en $z=-\vartheta$ se obtiene
  $$
    F_x(-\vartheta)=\big(d+B+(e+2C)\vartheta-2\vartheta^2\big)^2.
  $$
  En efecto la forma de (3) en la variable $T$ tiene la raíz $\vartheta$ para ese $z$, y el discriminante es el cuadrado de la derivada allí. Si dos $F$ son proporcionales, el cociente de las cantidades entre paréntesis tiene cuadrado en $K$, luego está en $K$ por tener grado divisor de tres y a lo sumo dos. El coeficiente de $\vartheta^2$ fija el escalar y quedan determinados $d,e$.
- **Bose–Chowla.** Si $e\ne0$, el coeficiente principal es $e^2$ y
  $$
    F_x(-\vartheta)/e^2=((\delta^q-\vartheta^q+\vartheta)/e)^2.
  $$
  En efecto, los parámetros de los factores para ese valor son $-\vartheta$ y $\delta^q-\vartheta^q$. Para cada signo de la raíz, restando $\vartheta^q$ se conocen $d/e$ y $1/e$ en la base $1,\vartheta-\vartheta^q$, válida en característica impar. Si $e=0$, el polinomio lineal tiene raíz $((d-T)^2-4N)/(4d)$ y hay a lo sumo dos valores de $d$.
- **Ruzsa.** El polinomio mónico determina $b^2$ y $2b-4c_0$, con a lo sumo dos posibilidades.

## 4. Característica dos

Solo importa para Singer y Bose. Si $V$ fuera idénticamente cero todas las formas se escindirían, pues el cuadrado es biyectivo. Salvo los $O(1)$ ceros de $V$, la condición de escisión es que la traza absoluta de $UW/V^2$ sea cero. Esto se obtiene pasando a la ecuación $u^2+u=UW/V^2$, cuya imagen es el hiperplano de traza cero. Si $W=0$ la condición también vale.

Denotemos por $\psi$ el carácter aditivo de la traza absoluta, que cumple $\psi(z^2)=\psi(z)$. En $UW/V^2$ hay a lo sumo un polo doble, eventualmente en el infinito. Si $V=e(z+r)$ con $e\ne0$, escribimos
$$
 UW/V^2=\text{constante}+\frac{D_1}{z+r}+\frac{D_2}{(z+r)^2}.
$$
El signo queda, salvo un factor constante, en $\psi(\ell/(z+r))$, donde $\ell=D_1+\sqrt{D_2}$. Si $V$ es constante, usamos los coeficientes de $z,z^2$ para obtener $\psi(\ell z)$. Necesariamente $\ell\ne0$ por la cuenta de resultados. La suma de dos de estas fases con diferente polo o coeficiente tiene al menos un polo simple y ninguno de orden mayor. La [cota aditiva](../literature.md#intersección-con-las-familias-clásicas) da $O(\sqrt q)$ para la correlación aun si uno de los polos está en el infinito.

Fijemos el polo y $\ell$. Las siguientes cuentas prueban que hay a lo sumo cuatro altas para esos datos.

- **Singer, polo finito.** $d=er+B$. En la variable $u=1/e$, (3) da
  $$
  \ell^2=\big[r+(rC+B)u+(BC+A)u^2\big]^2+
             \big[r^2+(Br+A)u\big]\big[1+(r+C)u\big].
  $$
  El coeficiente de $u^4$ es $(BC+A)^2\ne0$.
- **Singer, polo infinito.** $e=0$ y $u=1/(d+B)$ dan $\ell^2=[Cu+(BC+A)u^2]^2+u+Bu^2$, de nuevo de grado cuatro.
- **Bose–Chowla, polo finito.** $d=e(r+T)+T$ y
  $$
   \ell^2=\frac{d^2}{e^4}+\frac{dr+(1-e)N}{e^2}.
  $$
  El coeficiente de $u^4$ en $u=1/e$ es $T^2\ne0$, pues el polinomio mínimo es separable.
- **Bose–Chowla, polo infinito.** $e=0$ y $\ell=d/(d+T)^2$. El valor no nulo de $\ell$ permite a lo sumo dos valores de $d$.

En consecuencia, en cualquier característica el número de parejas que hemos tenido que excluir en el segundo promedio es $O(n)$. En todas las demás la correlación es $O(\sqrt n)$. Esto completa las dos estimaciones utilizadas en [la prueba de intersección](interseccion.md).

## Control independiente de las reducciones en característica dos

Con Python 3.15.3 ejecutar desde la carpeta 005

    python3 -B experiments/interseccion.py

El [control](../experiments/interseccion.py) usa las extensiones binarias de tamaños 4, 8, 16 y 32, con los polinomios módulo indicados al final del archivo. Comprueba los inversos y escoge una cuadrática y una cúbica sin raíces en cada cuerpo como polinomios de las dos extensiones. Para cada exterior de Singer o de Bose con $V$ no idénticamente nulo compara el test directo de escisión en todos los parámetros finitos fuera del polo con el carácter reducido, salvo la constante independiente del parámetro. Se comprueban 1356 exteriores de Singer y 1292 de Bose. La multiplicidad máxima observada del par polo y coeficiente es 1 en Singer y 2 en Bose. Solo se usa la cota analítica de 4. El control no interviene en la prueba.
