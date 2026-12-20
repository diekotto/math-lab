import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

const archivo = process.argv[2] ?? new URL('ternas.txt', import.meta.url)
const cargas = new Map()
const grupos = {}
let demanda = 0n

for (const linea of readFileSync(archivo, 'utf8').trim().split('\n')) {
  const [numero, ...grupo] = linea.split(' ')
  assert(/^[1-9][0-9]*$/.test(numero))
  const peso = BigInt(numero)
  assert(grupo.length % 2 === 1)
  grupos[grupo.length] = (grupos[grupo.length] ?? 0) + 1
  for (const palabras of [grupo, grupo.map(w => [...w].reverse().join(''))]) {
    const fallos = palabras.map(w => verificar(w).fallos)
    assert(fallos.every(f => f.length), 'Solución en el certificado')
    const union = new Set(fallos.flat())
    for (const f of union) {
      assert(fallos.filter(lista => lista.includes(f)).length <= 2, 'Más de dos fallos en ' + f)
      cargas.set(f, (cargas.get(f) ?? 0n) + peso)
    }
    demanda += peso * BigInt((grupo.length + 1) / 2)
  }
}

const maxima = [...cargas.values()].reduce((a, b) => a > b ? a : b)
const cota = (demanda - 1n) / maxima
console.log({ grupos, demanda, maxima, cota })
assert(cota >= 502n)
