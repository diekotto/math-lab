import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

function normalizar(w) {
  const nombres = new Map()
  return w.replace(/\d/g, c => {
    if (!nombres.has(c)) nombres.set(c, nombres.size)
    return nombres.get(c)
  })
}

const invertir = w => [...w].reverse().join('')
const clave = w => [normalizar(w), normalizar(invertir(w))].sort()[0]
const lineas = readFileSync(0, 'utf8').trim().split('\n')
const modo = process.argv[2]

assert(modo === '78' || modo === '79')
const vistas = new Set()
const plantillas = new Set()
for (const linea of lineas) {
  const [semilla, cuenta, w] = linea.split(' ')
  assert.equal(cuenta, '1')
  assert.equal(verificar(w, 78).fallos.length, 1, semilla)
  assert.equal(new Set(w).size, 7)
  vistas.add(clave(w))
  for (const x of '0123456') for (const y of '0123456') if (x < y) {
    const t = w.replace(/\d/g, c => c === x || c === y ? c : '.')
    if (modo === '78') plantillas.add(clave(t) + '-')
    else for (const u of [t, invertir(t)]) plantillas.add(normalizar(u) + '.')
  }
}
assert.equal(vistas.size, 183)
assert.equal(plantillas.size, modo === '78' ? 2278 : 4556)
console.log([...plantillas].join('\n'))
