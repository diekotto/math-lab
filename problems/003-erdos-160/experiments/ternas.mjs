import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

const archivo = process.argv[2] ?? new URL('ternas.txt', import.meta.url)
const cargas = new Map()
let demanda = 0n, individuales = 0, ternas = 0

for (const linea of readFileSync(archivo, 'utf8').trim().split('\n')) {
  const [numero, ...grupo] = linea.split(' ')
  assert(/^[1-9][0-9]*$/.test(numero))
  const peso = BigInt(numero)
  assert(grupo.length === 1 || grupo.length === 3)
  if (grupo.length === 1) individuales++
  else ternas++
  for (const palabras of [grupo, grupo.map(w => [...w].reverse().join(''))]) {
    const fallos = palabras.map(w => verificar(w).fallos)
    assert(fallos.every(f => f.length), 'Solución en el certificado')
    const union = new Set(fallos.flat())
    for (const f of union) {
      if (grupo.length === 3) assert(fallos.some(lista => !lista.includes(f)), 'Fallo común ' + f)
      cargas.set(f, (cargas.get(f) ?? 0n) + peso)
    }
    demanda += peso * (grupo.length === 1 ? 1n : 2n)
  }
}

const maxima = [...cargas.values()].reduce((a, b) => a > b ? a : b)
const cota = (demanda - 1n) / maxima
console.log({ individuales, ternas, demanda, maxima, cota })
assert(cota >= 470n)
