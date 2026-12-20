import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

const archivo = process.argv[2] ?? new URL('../lean/Erdos160/Subfamilias.lean', import.meta.url)
const datos = [...readFileSync(archivo, 'utf8').matchAll(/⟨(\d+), (\d+), \[([\d, ]+)\]⟩/g)]
assert.equal(datos.length, 384)
const cargas = new Map()
let total = 0n
for (const [, numero, palabra, claves] of datos) {
  const w = palabra.padStart(79, '0')
  const peso = BigInt(numero)
  assert(peso > 0n)
  for (const lista of [w, [...w].reverse().join('')]) {
    const { fallos } = verificar(lista)
    if (lista === w) {
      const numeros = fallos.map(f => {
        const [a, b] = f.split(',').map(Number)
        return 100 * (b - a) + a
      })
      assert.deepEqual(numeros, claves.split(', ').map(Number))
    }
    for (const f of fallos) cargas.set(f, (cargas.get(f) ?? 0n) + peso)
    total += peso
  }
}
const maximo = [...cargas.values()].reduce((a, b) => a > b ? a : b)
const garantia = (total - 1n) / maximo
console.log({ representantes: datos.length, total, maximo, garantia })
assert.equal(total, 112760n)
assert.equal(maximo, 250n)
assert.equal(garantia, 451n)
