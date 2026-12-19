import assert from 'node:assert/strict'

// Las posiciones se numeran desde 1. Se eligen el primer y el último término.
export function verificar(lista, n = 79, colores = 7) {
  assert.equal(lista.length, n)
  assert([...lista].every(c => /^[0-9]$/.test(c) && Number(c) < colores))
  const fallos = []
  const recuento = [0, 0, 0, 0, 0]
  for (let a = 1; a <= n; a++) {
    for (let b = a + 1; b <= n; b++) {
      if ((b - a) % 3 !== 0) continue
      const d = (b - a) / 3
      const fila = [a, a + d, b - d, b]
      const distintos = new Set(fila.map(i => lista[i - 1])).size
      recuento[distintos]++
      if (distintos < 3) fallos.push(fila.join(','))
    }
  }
  return { recuento, fallos }
}

if (import.meta.main) {
  const resultado = verificar(process.argv[2])
  console.log(resultado)
  assert.equal(resultado.recuento[3] + resultado.recuento[4], 1001)
}
