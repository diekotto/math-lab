import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import casos from './casos.json' with { type: 'json' }
import { verificar } from './verificar.mjs'

const colores = '0123456'
const invertir = w => [...w].reverse().join('')
const desdeCanli = invertir(casos.canli + '45').replace(/./g, c => '0526431'[c])
assert.equal(desdeCanli, casos.casi)
const finales = []
for (const x of colores) for (const y of colores) {
  const { fallos } = verificar(casos.canli + x + y)
  if (fallos.length <= 1) finales.push([x + y, ...fallos])
}
assert.deepEqual(finales, [['45', '3,28,53,78']])

const fuente = new URL('../lean/Erdos160/SinUnPunto.lean', import.meta.url)
const lean = readFileSync(fuente, 'utf8')
const datos = lean.match(/def filasSinPunto : List Nat :=\s*\[([\d,\s]+)\]/)
assert(datos)
const listas = datos[1].split(',').map(s => s.trim().padStart(79, '0'))
assert.equal(listas.length, 40)
assert.equal(listas[0].slice(1), casos.publicada)

const pendientes = []
const hist = {}
for (let t = 1; t <= 79; t++) {
  const base = listas[Math.min(t, 80 - t) - 1]
  if (base === '0'.repeat(79)) {
    pendientes.push(t)
    continue
  }
  const w = t <= 40 ? base : invertir(base)
  const { fallos, recuento } = verificar(w)
  assert.equal(recuento.reduce((n, m) => n + m), 1001)
  assert(fallos.every(f => f.split(',').includes(String(t))), 'Fallo fuera de ' + t)
  hist[fallos.length] = (hist[fallos.length] ?? 0) + 1
  for (const x of colores) {
    const lista = w.slice(0, t - 1) + x + w.slice(t)
    const n = verificar(lista).fallos.length
    if (!n) {
      console.log('SOLUCION', lista)
      process.exit(0)
    }
    assert(n >= fallos.length)
  }
}
console.log('Posiciones comprobadas', 79 - pendientes.length, 'pendientes', pendientes)
console.log('Mínimos al reponer el punto con las demás cifras fijas', hist)
const excepciones = lean.match(/def faltan : List Nat := (\[[\d,\s]*\])/)
assert.deepEqual(pendientes.filter(i => i <= 40), JSON.parse(excepciones[1]))

const pares = new Set()
const archivo = new URL('pares.txt', import.meta.url)
for (const linea of readFileSync(archivo, 'utf8').trim().split('\n')) {
  const [a, b, w] = linea.split(' ')
  const i = Number(a), j = Number(b)
  assert(1 <= i && i < j && j <= 79)
  const { fallos } = verificar(w)
  assert(fallos.every(f => f.split(',').includes(a) || f.split(',').includes(b)))
  pares.add(i + ',' + j)
  pares.add((80-j) + ',' + (80-i))
}
for (const i of pendientes) for (const j of pendientes) {
  if (i < j) assert(pares.has(i + ',' + j))
}
console.log('Todos los subconjuntos de tamaño 77 cubiertos')
