# Revisión de los certificados de dos reglas

22 de diciembre de 2026 · [Prueba](../proofs/triangulos.md) · [Pesos](../experiments/triangulos.txt) · [Comprobador exacto](../experiments/triangulos.py)

Un revisor en contexto nuevo intentó refutar la desigualdad de las cuatro puntas y sus aplicaciones. Se comprobó el caso de la fórmula (9) de [Erdős](https://hrj.episciences.org/125/pdf#page=5), los supuestos de la reducción a las reglas y la convención $J=n-1$ de [Shearer](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1r31/pdf/#page=5).

## Qué se comprobó

El segundo recorrido usó por separado cada suma $S$ de 10 a 20 y cada $d$ de 1 a 6. Para cada composición positiva de $S$ en cuatro sumandos distintos, ordenados por parejas, comprobó las diferencias de dos reglas de diámetros 256 y $256-d$. Para cada $39\le T\le b-R$ usó las composiciones positivas de $T-S$ en cuatro sumandos. Con las ternas fijadas se comprobaron las treinta distancias directamente. Los cruces son mayores que las distancias cortas porque $z_i\le60$ y $d\le6$. De esta forma se cubren también configuraciones en las que los dos grupos de distancias chocarían para diámetros menores.

| Caso | $R$ | Cuaternas por valor de $R$ | Extensiones |
|---|---|---|---|
| Sin la separación de 1 y 2 | 32,34,36,38 | 1,4,9,16 | 151322 |
| Con separación | 36,38,40,42,44 | 2,2,8,8,18 | 380894 |

Las tres igualdades coinciden y los testigos funcionan con diámetro 64. La comprobación de las identidades afines evaluó cada una en cero y en los $2n+1$ vectores unitarios de las marcas y del diámetro, con las sumas por diferencias. Reprodujo los once certificados y las 33 cotas. Se comprobaron los cinco testigos para índices pequeños y las separaciones 160, 229, 310, 404 y 512. Otra prueba local temporal recorrió ternas en orden de coste y comprobó las treinta diferencias en diámetro 100. Encontró las mismas tres configuraciones.

## Alcance

Se corrigió la frase sobre el orden de impresión del comprobador. El dato de [A010895](https://oeis.org/A010895) obliga a distinguir la tabla de 1999 de resultados posteriores para once marcas. No quedan objeciones de validez en la revisión. Sigue sin acreditarse prioridad ni revisión por especialistas. Las cotas del diámetro no son valores exactos. El caso $k=3$ permanece abierto.
