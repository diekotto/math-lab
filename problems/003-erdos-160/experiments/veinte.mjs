import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

const fuente = readFileSync(new URL('../lean/Erdos160/Veinte.lean', import.meta.url), 'utf8')
const pares = texto => [...texto.matchAll(/\((\d+), (\d+)\)/g)].map(([, i, c]) => [Number(i), c])
const patron = new Map(pares(fuente.match(/def patron[^[]+\[([^\]]+)\]/)[1]))
const visitas = fuente.match(/def visitas[^[]+\[([^\]]+)\]/)[1].split(',').map(Number).reverse()
const datos = pares(fuente.match(/def borrados[^[]+\[([^\]]+)\]/)[1])
assert.equal(patron.size, 20)
assert.equal(datos.length, 20)
assert.deepEqual(new Set(datos.map(([i]) => i)), new Set(patron.keys()))
assert.deepEqual([...patron].filter(([, c]) => c === '5').map(([i]) => i),
  [1, 7, 12, 32, 50, 61, 64, 66])
assert.deepEqual([...patron].filter(([, c]) => c === '6').map(([i]) => i),
  [14, 16, 19, 35, 37, 40, 44, 47, 49, 65, 69, 75])
const puntos = Array.from({ length: 78 }, (_, j) => j + 1)
assert.deepEqual([...visitas].sort((a, b) => a - b), puntos.filter(i => !patron.has(i)))

function comprobar(numero, n, k, salvo = 0) {
  const w = numero.padStart(n, '0')
  for (const [i, c] of patron) if (i !== salvo) assert.equal(w[i - 1], c)
  const { fallos, recuento } = verificar(w, n, k)
  assert.deepEqual(fallos, [])
  assert.equal(recuento[3] + recuento[4], n === 77 ? 950 : 1001)
  if (salvo) assert.notEqual(w[salvo - 1], patron.get(salvo))
}
comprobar(fuente.match(/def hasta77 : Nat := (\d+)/)[1], 77, 8)
comprobar(fuente.match(/def nueve : Nat := (\d+)/)[1], 79, 9)
for (const [i, w] of datos) comprobar(w, 79, 8, i)
console.log('20 marcas y 22 construcciones verificadas')

// Reconstrucción de las cláusulas por primer y último término, sin depender de su orden.
const ordenar = lits => lits.sort((a, b) => a - b).join(' ')
const n = Number(process.argv[2])
assert([75, 78].includes(n))
const orden = visitas.filter(i => i <= n)
const dominio = puntos.slice(0, n)
const esperado = []
const poner = (...lits) => esperado.push(ordenar(lits))
const x = (i, c) => 8 * i + c + 1
const y = (i, j) => 641 + 80 * i + j
const colores = Array.from({ length: 8 }, (_, j) => j)
function unica(ids) {
  for (let j = 1; j < ids.length; j++)
    for (let i = 0; i < j; i++) poner(-ids[i], -ids[j])
}
if (n === 78) {
  for (const [i, c] of patron) poner(x(i, Number(c)))
} else {
  for (const i of dominio) poner(-x(i, 7))
  for (const [i, a] of patron)
    for (const [j, b] of patron)
      if (i < j) poner(x(i, Number(a)), x(j, Number(b)))
}
for (const i of dominio) {
  const ids = colores.map(c => x(i, c))
  poner(...ids)
  unica(ids)
  for (let j = i + 1; j <= n; j++)
    for (const c of colores) poner(-x(i, c), -x(j, c), y(i, j))
}
const libres = colores.filter(c => ![5, 6].includes(c))
for (const [t, i] of orden.entries())
  for (let a = 1; a < libres.length; a++)
    poner(-x(i, libres[a]), ...orden.slice(0, t).map(j => x(j, libres[a - 1])))
for (const a of dominio) {
  for (let b = a + 3; b <= n; b += 3) {
    const d = (b - a) / 3
    const fila = [a, a + d, b - d, b]
    unica(fila.flatMap(i => fila.filter(j => i < j).map(j => y(i, j))))
  }
}
const [cabecera, ...lineas] = readFileSync(process.argv[3], 'utf8').trimEnd().split('\n')
assert.equal(cabecera, n === 78 ? 'p cnf 6879 41221' : 'p cnf 6636 38415')
const actual = lineas.map(l => {
  const ids = l.split(' ').map(Number)
  assert.equal(ids.pop(), 0)
  return ordenar(ids)
}).sort()
esperado.sort()
assert.equal(actual.length, esperado.length)
actual.forEach((s, i) => assert.equal(s, esperado[i]))
console.log(actual.length, 'cláusulas verificadas')
