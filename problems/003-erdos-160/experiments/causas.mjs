import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'

const ternas = new Map(), parejas = new Map()
const agregar = (tabla, indices) => tabla.set(indices.join(','), indices)
for (let a = 1; a <= 79; a++) {
  for (let d = a + 3; d <= 79; d += 3) {
    const b = (2 * a + d) / 3, c = (a + 2 * d) / 3
    for (const t of [[a,b,c], [a,b,d], [a,c,d], [b,c,d]]) agregar(ternas, t)
    for (const t of [[a,b,c,d], [a,c,b,d], [a,d,b,c]]) agregar(parejas, t)
  }
}
assert.equal(ternas.size, 3263)
assert.equal(parejas.size, 3003)
// Una terna se guarda como [a,b,c]. Dos parejas como [a,b,c,d].
const pruebas = [...ternas.values(), ...parejas.values()]
const cargas = Array(pruebas.length).fill(0n)
const necesarias = new Set()
let suma = 0n
const lineas = readFileSync(process.argv[2] ?? new URL('causas.txt', import.meta.url), 'utf8').trim().split('\n')
for (const linea of lineas) {
  assert.match(linea, /^[1-9]\d* [0-6]{79}$/)
  const [numero, w] = linea.split(' ')
  const peso = BigInt(numero)
  for (const v of [w, [...w].reverse().join('')]) {
    const colores = ' ' + v
    const fallos = []
    for (let i = 0; i < pruebas.length; i++) {
      const [a,b,c,d] = pruebas[i]
      if (colores[a] !== colores[b] || colores[c] !== colores[d ?? b]) continue
      fallos.push(i)
      cargas[i] += peso
    }
    assert(fallos.length, 'Posible solución de 79 ' + v)
    if (fallos.length === 1) necesarias.add(fallos[0])
    suma += peso
  }
}
const filas = []
for (let h = 1; h <= 26; h++) {
  for (let a = 1; a + 3*h <= 79; a++) filas.push([a,a+h,a+2*h,a+3*h])
}
const familias = [...necesarias].map(i => filas.filter(f => pruebas[i].every(x => f.includes(x))))
const compartidas = familias.filter(f => f.length === 2)
const dobles = [...necesarias].filter(i => pruebas[i].length === 4)
const maxima = cargas.reduce((x, y) => x > y ? x : y)
console.log(lineas.length, suma, maxima, (suma - 1n) / maxima, necesarias.size)
assert(suma > 2678n * maxima)
assert.equal(necesarias.size, 56)
assert.equal(compartidas.length, 20)
assert.equal(dobles.length, 8)
assert.equal(new Set(familias.filter(f => f.length === 1).flat()).size, 34)
assert.equal(new Set(familias.flat()).size, 72)
