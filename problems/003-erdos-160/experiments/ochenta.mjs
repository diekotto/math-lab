import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

const fuente = new URL('../lean/Erdos160/Ochenta.lean', import.meta.url)
const lean = readFileSync(process.argv[2] ?? fuente, 'utf8')
const ejemplos = [...lean.matchAll(/⟨\((\d+),(\d+)\), (\d+)⟩/g)]
const colores = Array.from({ length: 81 }, () => [])
for (const [, a, b, d] of ejemplos) {
  const i = Number(a), j = Number(b)
  assert(1 <= i && i <= j && j <= 80 && !colores[i][j])
  const w = d.padStart(80, '0')
  const { fallos, recuento } = verificar(w, 80)
  assert.equal(recuento.reduce((n, m) => n + m), 1027)
  assert(fallos.every(f => f.split(',').some(t => t === a || t === b)))
  colores[i][j] = Uint8Array.from('0' + w, Number)
}

function conDos(i, j) {
  return colores[i][i] ?? colores[j][j] ?? colores[i][j]
}

// Segundo recorrido por inicio y paso. Dos igualdades de pares ya implican un fallo.
function recorrer(w, i, j, k) {
  for (let d = 1; d <= 26; d++) {
    for (let a = 1; a + 3*d <= 80; a++) {
      const b = a+d, c = b+d, e = c+d
      if (i === a || i === b || i === c || i === e ||
          j === a || j === b || j === c || j === e ||
          k === a || k === b || k === c || k === e) continue
      const x = w[a], y = w[b], z = w[c], t = w[e]
      if ((x === y) + (x === z) + (x === t) + (y === z) + (y === t) + (z === t) > 1)
        assert.fail(`Fallo al omitir ${i} ${j} ${k} en la fila ${a} ${b} ${c} ${e}`)
    }
  }
}

const simples = [], dobles = []
let triples = 0
for (let i = 1; i <= 80; i++) {
  if (!colores[i][i]) simples.push(i)
  for (let j = i+1; j <= 80; j++) {
    if (!conDos(i,j)) dobles.push([i,j])
    for (let k = j+1; k <= 80; k++) {
      const w = conDos(i,j) ?? conDos(i,k) ?? conDos(j,k)
      assert(w)
      recorrer(w, i, j, k)
      triples++
    }
  }
}

const restantes = lean.match(/def restantes : List Nat := (\[.*\])/)
const pendientes = lean.match(/def pendientes : List \(Nat × Nat\) := (\[.*\])/)
assert.deepEqual(simples, JSON.parse(restantes[1]))
assert.deepEqual(dobles, JSON.parse(pendientes[1].replaceAll('(', '[').replaceAll(')', ']')))
assert.equal(triples, 82160)
console.log({ ejemplos: ejemplos.length, simples: 80-simples.length, dobles: 3160-dobles.length, triples })
