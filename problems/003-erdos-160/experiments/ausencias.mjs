import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

const fuente = path => readFileSync(new URL(path, import.meta.url), 'utf8')
const lean = fuente('../lean/Erdos160/Ausencias.lean')
const registros = lean.match(/def datos : List Nat :=\s*\[([\d,\s]+)\]/)[1]
const maximas = registros.split(',').map(s => s.trim().padStart(60, '0').replace('6', '.'))
const unicas59 = lean.match(/def aisladas : List Nat :=\s*\[([\d,\s]+)\]/)[1]
  .split(',').map(s => s.trim().padStart(59, '0'))
const letras = '012345'
const invertir = w => [...w].reverse().join('')

function normal(w) {
  const nombres = new Map([['.', '.']])
  return [...w].map(c => {
    if (!nombres.has(c)) nombres.set(c, String(nombres.size-1))
    return nombres.get(c)
  }).join('')
}

function clase(w) {
  return [normal(w), normal(invertir(w))].sort()[0]
}

function comprobar(w, n) {
  assert.equal(w.length, n)
  assert.deepEqual([...new Set(w)].sort(), [...'.012345'])
  assert.equal(w.split('.').length, 2)
  const t = String(w.indexOf('.')+1)
  const { fallos } = verificar(w.replace('.', '6'), n)
  return [fallos.every(f => f.split(',').includes(t)), fallos.length]
}

let grupo = fuente('./huecos59.txt').trim().split('\n')
for (const [n, total, unicas] of [[59, 93, 5], [60, 10, 0]]) {
  assert.equal(grupo.length, total)
  assert.deepEqual(grupo, [...new Set(grupo.map(clase))].sort())
  if (n === 60) assert.deepEqual(grupo, maximas)
  const marcas = new Set()
  const siguiente = new Set()
  const posiciones = new Set()
  for (const w of grupo) {
    const [valida, errores] = comprobar(w, n)
    assert(valida)
    if (!errores) marcas.add(clase(w.replace('.', '6')))
    for (const v of [w, invertir(w)]) {
      posiciones.add(v.indexOf('.')+1)
      for (const x of letras) if (comprobar(v+x, n+1)[0]) siguiente.add(clase(v+x))
    }
  }
  assert.equal(marcas.size, unicas)
  if (n === 59) {
    assert.deepEqual([...marcas].sort(), unicas59)
    for (const w of marcas) for (const x of '0123456') {
      assert(verificar(x+w, 60).fallos.length)
      assert(verificar(w+x, 60).fallos.length)
    }
  }
  assert.deepEqual([...posiciones].sort((a,b) => a-b), n === 59 ?
    Array.from({length: 23}, (_,i) => i+19) : [23,25,27,28,30,31,33,34,36,38])
  console.log(n, grupo.length, 'clases con hueco,', marcas.size, 'con marca')
  grupo = [...siguiente].sort()
}
assert.equal(grupo.length, 0)
