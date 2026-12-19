import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

const histograma = {}
const longitud = process.argv[2] ? Number(process.argv[2]) : 79
assert(longitud === 78 || longitud === 79)
let record = Infinity
for (const linea of readFileSync(0, 'utf8').trim().split('\n')) {
  const [semilla, cuenta, lista] = linea.split(' ')
  const { fallos } = verificar(lista, longitud)
  assert.equal(fallos.length, Number(cuenta), semilla)
  histograma[cuenta] = (histograma[cuenta] ?? 0) + 1
  if (fallos.length < record || fallos.length <= 1) {
    record = fallos.length
    console.log(semilla, record, lista, fallos.join(' | '))
  }
}
console.log(histograma)
