# Revisión de la dependencia en el grado de extensión

22 de diciembre de 2026 · [Argumento](../proofs/parametros.md) · [Lema local y fuentes](../literature.md#elección-del-grado-de-extensión)

Se examinó en contexto nuevo la versión `cc76939a` del texto sobre `8d0cbe9`. La versión `1777ea96` incorpora las tres precisiones de la revisión. No quedaron objeciones de fondo.

- Se especificó el alcance del recuento de candidatos a cortar. Para pares válidos también se indica la cota más fuerte ya disponible. Los desplazamientos están restringidos a los del método de trasladar un prefijo después de borrar una marca interior.
- Se distinguió el grado $d=2\ell$ del multiplicador de la representación de un exponente en [el argumento de rotaciones](../proofs/rotaciones.md).
- Se detallaron $g_X\le(b-1)(\ell-1)$, $2g_a-2\le a(2g_X-2)+(a-1)(b+2)d$ y una cota $5bd\sqrt Q$ para el error con los lugares retirados, independiente de $a$. El grado de los polos de cada cociente y su inversa no supera $2d$.

La selección de $k$ usa como eventos solo las condiciones necesarias en las variables que corresponden a los primos impares del orden. Pedir además la divisibilidad por $p$ del tamaño del grupo haría perder la independencia. Se comprobó el producto de las probabilidades, la aplicación de la [forma asimétrica del lema local](https://web.math.princeton.edu/~nalon/PDFS/vdw7.pdf#page=4), la paridad de la truncación de Bonferroni y que el coste de todas las ventanas de las rotaciones es $o(Q/(dk))$. Para el bloqueo de los cortes de dos o más marcas se utiliza la equidistribución con longitud de cadena uno, de grado acotado independientemente de $b$.

## Contraste de la multiplicidad en la norma

Sobre $\mathbb F_2$ se toma $P=T^{11}+T^7+T^6+T^5+1$ y $M=P(T+1)^2$. Si $\theta+\lambda=\zeta$ en el lugar de la fórmula de grados, $\theta=C_{TP}(\zeta)$ porque $TP$ vale 0 módulo $P$ y 1 módulo $(T+1)^2$. Alterna entre $C_{TP}(\zeta)$ y $C_P(\zeta)$ al aplicar $\tau$. De ahí los coeficientes $12-(i\bmod 2)-\deg(T^{-i}\bmod M)$ de la transformada. La revisión obtuvo dos raíces de orden 23 módulo 461 y una norma con valoración dos. El [control local independiente](../experiments/parametros.py) usa el determinante de multiplicación en $\mathbb Z[X]/\Phi_{23}$ por eliminación de Bareiss.

```bash
python3 -B experiments/parametros.py
```

Python 3.15.3, enteros, sin dependencias externas. Se obtienen 167 y 359, y norma absoluta 8729077140419592552039004546494512207. No se usa el ejemplo en la demostración general.

El resultado cuantifica el exceso de diámetro de unas reglas asintóticamente óptimas en razón. No acredita optimalidad exacta ni revisión por especialistas.
