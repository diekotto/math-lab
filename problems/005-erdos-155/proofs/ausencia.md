# Distancias obligatorias en la frontera de 585

**Proposición.** Toda regla de 29 marcas de diámetro a lo sumo 587 realiza las distancias $1,\ldots,99$. No se supone optimalidad ni se fijan extremos. Lean lo comprueba en [noventaNueve](../lean/Erdos155/Ausencia.lean).

Para las diez filas de [pesos29.txt](../experiments/pesos29.txt) usamos la [codificación por pares](intervalos.md#cómo-verificar-los-pesos). Escribimos $S_s$ para la suma de las diferencias incluidas en la fila de $s$ pares, en orden
$$
s=(2,6,8,57,83,108,128,132,157,175).
$$
Sea $S$ el vector de esas sumas. Cada diferencia es suma de los huecos que atraviesa. Al sumar por huecos se obtienen las identidades siguientes, donde $L$ es el diámetro.
$$
\begin{aligned}
(383,82,74,2,20,6,19,9,8,18)\cdot S &=1242L,\\
S_6&\equiv S_2+S_{128}+S_{132}\equiv0\pmod{2},\\
(2,1,1,0,4,4,3,4,0,1)\cdot S&\equiv0\pmod{5}.
\end{aligned}
$$
Para comprobar cada línea basta sustituir $S_s$ por el número de pares de la fila que cruzan el hueco $i$, para cada $i$ de 0 a 27, y $L$ por 1. Cada línea queda verificada así en las 28 coordenadas. El [control independiente](../experiments/ausencia.py) hace estas cuentas.

Supongamos que falta alguna distancia $d$ con $1\le d\le99$. Las diferencias de una fila son distintas. Su suma es al menos $\binom{s+1}2$ y al añadir $d$ resulta al menos $\binom{s+2}2$. Por tanto
$$
S_s\ge \binom{s+1}2+\max(0,s+1-99).
$$
Los diez mínimos son $(3,21,36,1653,3486,5896,8286,8812,12462,15477)$. Su suma ponderada es 728961, a lo sumo 93 por debajo del tope $1242\cdot587=729054$.

- $S_6$ es par y sube a 22 como mínimo. Consume 82. Solo quedan 11, de modo que $S_2=3$, $S_6=22$ y $S_{128}=8286$.
- La segunda paridad obliga a que $S_{132}$ sea impar. Sube a 8813 y consume 9. Con las dos unidades restantes solo puede cambiar $S_{57}$.
- El coeficiente de $S_{57}$ en la congruencia módulo 5 es cero. Al sustituir los demás valores resulta 113179, que no es múltiplo de 5. Contradicción.

La prueba usa la integridad de las posiciones en las tres congruencias. Formalmente solo hace falta la desigualdad superior de la primera línea, que [presupuesto](../lean/Erdos155/Pesos.lean) obtiene a partir de las cargas.

## Extremos de un posible fallo

[En 585](intervalos.md#la-frontera-de-585) habría que tener $L=587$ y se pueden orientar los cuatro primeros y los cuatro últimos puntos, en distancia a cada extremo, como $a=(0,1,u,x)$ y $b=(0,2,v,y)$. Las tres primeras sumas son $3$, $2(u+v)$ y $u+v+x+y$. Sin suponer una distancia ausente, los mínimos triangulares consumen 726167. Por tanto
$$
82(2u+2v-21)+74(u+v+x+y-36)\le2887.
$$
Como los huecos 1 y 2 ya se usaron, $(x-u)+(y-v)\ge3+4$. Sustituyendo, $312(u+v)-3868\le2887$, luego $u+v\le21$. Por otra parte $2(u+v)\ge21$ da $u+v\ge11$, de donde $x+y\le62$. Al exigir que las doce diferencias internas sean distintas quedan **5271** pares. Es una condición necesaria. El margen máximo restante es 2805 en $a=(0,1,4,10)$, $b=(0,2,7,15)$.

## Comprobación

Desde la carpeta 005, con Python 3.15.3 y Lean 4.37.1,

```bash
python3 experiments/ausencia.py
cd lean
LEAN_NUM_THREADS=1 lake build
```

El recuento 5271 solo se ha realizado en Python. En Lean se demuestra directamente la proposición sobre 99 para cualquier regla de ese tamaño. No usa el resultado de distributed.net sobre 28.
