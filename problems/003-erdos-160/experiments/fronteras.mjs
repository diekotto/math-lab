import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

const fuente = name => readFileSync(new URL('../lean/Erdos160/' + name + '.lean', import.meta.url), 'utf8')
const siete = fuente('SinUnPunto').match(/def filasSinPunto : List Nat :=\s*\[([\d,\s]+)\]/)[1]
  .split(',').map(s => s.trim().padStart(79, '0'))
const invertir = w => [...w].reverse().join('')
const tabla = []
for (const [, k, datos] of fuente('Fronteras').matchAll(/\| ([0-6]) => \[([^\]]+)\]/g)) {
  for (const [, x, y, w] of datos.matchAll(/\((\d+), (\d+), (\d+)\)/g)) {
    tabla.push({ k: Number(k), x: Number(x), y: Number(y), w: w.padStart(Number(x)+1+Number(y), '0') })
  }
}
assert.equal(tabla.length, 49)

function construir(n, t) {
  const a = t-1, b = n-t
  for (const { k, x, y, w } of tabla) {
    if (a <= x && b <= y) return [k, w.slice(x-a, x+1+b)]
    if (a <= y && b <= x) return [k, invertir(w.slice(x-b, x+1+a))]
  }
  const base = siete[Math.min(t, 80-t)-1]
  return [7, (t <= 40 ? base : invertir(base)).slice(0, n)]
}

const hist = Array(8).fill(0)
let total = 0
for (let n = 1; n <= 79; n++) {
  for (let t = 1; t <= n; t++) {
    const [k, w] = construir(n, t)
    const reales = new Set(w.slice(0, t-1) + w.slice(t))
    assert.equal(reales.size, k)
    assert([...reales].every(c => Number(c) < k))
    const { fallos, recuento } = verificar(w, n, Math.max(k, 1))
    assert(fallos.every(f => f.split(',').includes(String(t))))
    hist[k]++
    total += recuento.reduce((a,b) => a+b)
  }
}
assert.deepEqual(hist, [1,14,0,72,220,443,916,1494])
console.log('Testigos por número de colores de cero a siete', hist.join(' '))
console.log('Filas antes de omitir el punto', total)
