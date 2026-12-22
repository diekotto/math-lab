# Resto uniforme del programa de Shearer

En la [expansión del programa lineal](shearer.md#el-problema-que-se-relaja) se puede precisar
$$
          L_I(n)=n^2-\frac{4\sqrt2}3 n^{3/2}
                      +\frac{59}{36}n+O(n^{3/4})
$$
con constante absoluta y las mismas variantes respecto de $I$ y los complementos. Conservamos las fórmulas de la medida de referencia y damos los cambios necesarios en las dos pruebas. En ambas $W\asymp\sqrt n$ y basta un error $O(W^{-1/2})$ en $S$.

## 1. Cota inferior sin extraer límites

Seguimos [la prueba inferior](programa-inferior.md) hasta (4). Para una cota por debajo podemos tomar $B\le 2$. Su (3) da una cota inferior absoluta para $B$ y el error en (4) es $O(1/W)$ por Taylor. En cada extremo escribir $P(v)=\Delta([0,v])$ en las coordenadas medidas desde él y prolongar por cero a la izquierda.

Por la media de (3) hay $h_*\in[W/2,3W/4]$ con $V_{h_*}=O(W^2)$. De aquí se deducen dos hechos.

1. Cada intervalo de longitud $h_*/2$ contiene $O(W)$ marcas. Si hay $k$ marcas, las ventanas de longitud $h_*$ que lo contienen tienen inicios de medida $h_*/2$ y su recuento en $\sigma$ es $O(W)$. Por tanto $(h_*/2)(k-CW)_+^2\le V_{h_*}$. En particular las dos zonas extremas de longitud $R=W^{3/2}$ contienen $O(W^{3/2})$ masa de $|\Delta|$. El error uniforme $O(1)$ de la cuadratura de [la sección 2](programa-inferior.md#2-medir-a-media-unidad) cuesta $O(W^{3/2})$ antes de dividir por $W^2$. En el centro sigue valiendo la aproximación exponencial. Se obtiene
   $$
              \sum_i\omega_i V_{h_i}/W^2
                         \le B-8/9+O(W^{-1/2}).                  \tag{1}
   $$
2. En cada extremo
   $$
                    \int_0^{2W} P(v)^2\,dv=O(W^2).               \tag{2}
   $$
   Escribir $P(v)$ como suma telescópica de cinco incrementos de paso $h_*$ comenzando en $v-5h_*<0$. Cada incremento tiene integral de su cuadrado a lo sumo $V_{h_*}$ en ese intervalo. Basta aplicar Cauchy. La reflexión solo cambia la convención sobre los extremos de las ventanas en un conjunto de medida cero.

Sea $K_0=\log W$ y sea $\mu_e$ la medida de conteo hasta distancia $K_0$ del extremo $e$ multiplicada por $2/W$. Escribimos $H_e(y)=\mu_e([0,y])$. La masa de cada medida es $O(1)$ por el primer hecho. En $0\le y\le K_0$,
$$
                     2P(y)/W=H_e(y)-1+O((1+y)/W).
$$

**Coste de las puntas.** Usar las longitudes $h_i>2K_0$ cuya masa es $2-O(K_0^2/W^2)$. En la banda de ventanas que terminan en $y$ tomar $Z=-2P(y)/W$, y en la que empieza en $y$ tomar $Z=2(P(y+h_i)-P(y))/W$. Las bandas de una longitud fija son disjuntas, también entre las dos puntas, para $n$ grande. En cada una usar
$$
                Z^2\ge 2e^{-2y}Z-e^{-4y}.
$$
El término sin traslación en la integral de la derecha sobre $[0,K_0]$ es
$$
            \frac34-\int e^{-2y}\,d\mu_e(y)+O(1/W).
$$
Se obtiene intercambiando las integrales de $2e^{-2y}H_e(y)$. La frontera en $K_0$ cuesta $O(e^{-2K_0})$. En la banda con traslación el término adicional tiene valor absoluto, al promediar, a lo sumo
$$
       \frac4W\sum_i\omega_i\int_0^{K_0}
                      e^{-2y}|P(y+h_i)|\,dy = O(W^{-1/2}).        \tag{3}
$$
En efecto la suma de las funciones $e^{-2(v-h_i)}\mathbf1_{h_i\le v\le h_i+K_0}$ está acotada por una constante absoluta porque los $h_i$ están separados por $1/\lambda\sim1$. Los pesos son $O(1/W)$, el soporte queda en $[0,2W]$ y por (2) la integral de $|P|$ allí es $O(W^{3/2})$.

**Cota de la transformada.** Poner $\rho=W^{-1/2}$ y $f_e=\mu_e*\mathbf1_{[0,\rho]}/\rho$. Por (1) de la prueba inferior, retirando primero las $n$ diagonales del recuento total y conservando los pares de cada zona,
$$
         \sum_e\int f_e^2\le
               \frac{4n}{W^2}+O\left(\frac1{W\rho}\right)
               =2+O(W^{-1/2}).
$$
El error devuelve las diagonales de las $O(W)$ marcas de las dos zonas. Cada una aporta $4/(W^2\rho)$. La identidad de las normas con el núcleo triangular se obtiene por solapamiento de los intervalos de longitud $\rho$. Ahora
$$
 \frac{1-e^{-2\rho}}{2\rho}\sum_e\int e^{-2y}\,d\mu_e(y)
       =\sum_e\int_0^\infty e^{-2y} f_e(y)\,dy
       \le\left(\tfrac12\sum_e\int f_e^2\right)^{1/2}.
$$
El factor izquierdo es $1+O(\rho)$, así que la suma de transformadas es a lo sumo $1+O(W^{-1/2})$.

Al pasar de $Z^2$ a $V_{h_i}/W^2$ se divide por cuatro. Las dos bandas y los pesos de masa dos compensan ese factor, y las dos puntas aportan al menos $3/2-1-O(W^{-1/2})$ en (1). El centro da $1/4-O(W^{-1/2})$ por la [sección 4](programa-inferior.md#4-la-energía-del-centro), pues la zona descartada tiene longitud $O(W^{3/2})$. Esto da $B\ge59/36-O(W^{-1/2})$.

## 2. Cota superior con parámetros simultáneos

En [la construcción de listas](programa-superior.md#1-construcción) tomamos
$$
          \delta=W^{-1/2},\qquad u=1/2+C W^{-1/2},
$$
con una constante absoluta grande que se fija al final. Para $n$ suficientemente grande en función de esa constante se tiene $1/2<u<3/5$. Todas las cotas a continuación son uniformes en ese intervalo salvo el margen explícito $u-1/2$.

1. La parte negativa de la corrección por punta retira exactamente $2a/(3\delta^2 W)=1/24$ en densidad dentro de $[\delta W,2\delta W]$. Allí la densidad anterior es al menos $1/2-o(1)$. La parte continua sigue acotada inferiormente en el intervalo inicial y su variación total sigue acotada. Las masas puntuales son $m=\lambda W/2+O(\sqrt W)$ y $2m^2=n+O(W^{3/2})$. La diferencia respecto de la densidad uniforme sobre el intervalo sigue teniendo variación total como medida $O(W)$. Las cotas del inverso de la densidad tras extender a las dos puntas son uniformes como en la sección 4 de la construcción.
2. En (2) de la construcción, para $0\le h=Wt\le RW$ y $R>1$ fijo, la energía de las correcciones en una punta requiere una estimación con cancelación. La masa firmada es $a$, la variación total es $O(\sqrt W)$ y el soporte tiene diámetro $2\sqrt W$. Restar la constante $h$ del núcleo cuesta en la integral doble a lo sumo $O(W^{3/2})$ por la cota de Lipschitz. El término constante es $a^2h$. No hay interacción entre correcciones opuestas en este rango. Además $\int B_t\,d\nu=O_R(1)$ por la forma de $\nu$ y la cota de Lipschitz $O_R(1)$ de $B_t$ cerca de cero. El término de error en (2) es así $O_R(W^{-1/2})$ tras dividir por $n$. El mismo argumento de Taylor, con la compensación de $O_R(t-1)$ por $-cW(t-1)^2$ si $t>1$, da
   $$
       (E_h(\tau)-n(h^2+h))/n\le 4a+O_R(W^{-1/2}).              \tag{4}
   $$
   Cuando $h\le\log W$ se puede usar directamente $|B_t|\le O(t)$ en el soporte de la corrección, $|\nu|([0,\infty))=O(\sqrt W)$ y $t\le(\log W)/W$. Así el lado izquierdo de (4) es a lo sumo $o(1)$ en este tramo.
3. En (4) de la construcción, el cambio de $2m^2$ por $n$ cuesta $O(W^{3/2})$. Los términos cruzados con la parte continua siguen costando $O(W)$. Al tomar cuantiles el término cruzado es $O_R(W)$ y el coste de las puntas en la integral del cuadrado del diente de sierra es $O_R(W\log W)$. La variación de la primitiva, la cota del inverso de la densidad y la uniformidad de la aproximación afín en el centro se justifican como en la construcción, ya que las dos correcciones de soporte $2\sqrt W$ caben dentro de las zonas retiradas. Por tanto
   $$
      (E_h(X)-n(h^2+h))/n
            \le 4a-u(1-e^{-h/u})+1/4+O_R(W^{-1/2}).
   $$
   Para $h\ge\log W$ el término exponencial es $o(W^{-1/2})$. Como $4a=1/4$, basta tomar $C$ mayor que la constante del error con margen de uno. Esto absorbe también $h/n=O_R(1/W)$ en la condición (6) de la reducción. Para $3/4\le h\le\log W$ se usa en cambio $o(1)$ en lugar de $4a$ y el margen fijo $\inf_{1/2\le u\le3/5}u(1-e^{-3/(4u)})>1/4$.
4. Si $0<h<3/4$, en la [cuenta local](programa-superior.md#5-las-diferencias-más-cortas) la suma de las cotas de densidad $b_x$ es a lo sumo
   $$
         \frac{2m^2}{2u}+O(W\log W)
           \le n\left(\frac1{2u}+O(W^{-1/2})\right).
   $$
   Puesto que $1-1/(2u)\ge C W^{-1/2}$ para $n$ grande, aumentar $C$ si hace falta deja margen $nh^2/\sqrt W$. Si hay algún par a distancia menor que $h$, $h\gg1/W$ y el margen supera $h$. En caso contrario no hay pérdida.
5. Para $h\ge RW$ en las sumas inferiores la prueba con la densidad constante tiene constantes absolutas uniformes por el punto 1. Para los complementos cortos el coeficiente $1/(4u)+O_R(W^{-1/2})$ queda separado de uno y el error $O_R(v(W+1))/(nh^2)$ es $O_R(W^{-1/2})$ cuando $v>0$. Para los largos sigue valiendo la cota por el acumulado $\lambda x+O(W)$. Así se puede fijar primero un $R$ absoluto que funcione para todos los intervalos largos, después un $C$ absoluto según las cotas para $h\le RW$, y al final el umbral para $n$.

El tope obtenido es $\widehat S=(\sqrt n-2\sqrt2/3)^2-1/4+2u+W^{-1/2}$. Multiplicar por $n$ da la otra desigualdad. El error no depende de $I$ porque se satisfacen conjuntamente (6) y (7) de [la reducción](shearer.md#reducción-a-una-lista).
