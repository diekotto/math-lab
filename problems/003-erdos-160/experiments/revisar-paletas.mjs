import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

const leidas = new Set()
const grupos = new Set()
const solas = new Set()
const hist = new Map()
const inversa = f => f.split(',').map(x => 80 - Number(x)).reverse().join(',')

for (const linea of readFileSync(0, 'utf8').trim().split('\n')) {
  const [n, w, ...extra] = linea.split(' ')
  assert(!extra.length && !leidas.has(w))
  const { fallos } = verificar(w)
  assert.equal(fallos.length, Number(n))
  assert(fallos.length, 'Solución ' + w)
  leidas.add(w)
  hist.set(n, (hist.get(n) ?? 0) + 1)
  for (const filas of [fallos, fallos.map(inversa)]) {
    grupos.add(filas.sort().join('/'))
    if (filas.length === 1) solas.add(filas[0])
  }
}

const minimos = [...grupos].filter(g => {
  const filas = g.split('/')
  return filas.length === 2 && filas.every(f => !solas.has(f))
})
console.log(leidas.size, 'listas', Object.fromEntries(hist))
console.log(grupos.size, 'conjuntos de fallos con inversiones')
console.log(solas.size, 'fallos individuales', minimos.length, 'parejas sin esos fallos')
