import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

const fuente = readFileSync(new URL('../lean/Erdos160/Siete.lean', import.meta.url), 'utf8')

for (const [n, cantidad] of [[63, 22], [71, 20]]) {
  const texto = fuente.split(`namespace Caso${n}\n`)[1].split(`end Caso${n}`)[0]
  const datos = nombre => texto.split(`def ${nombre} :`)[1].split(':=\n')[1].split('\n\n')[0]
  const pares = nombre => [...datos(nombre).matchAll(/\((\d+), (\d+)\)/g)]
    .map(([, i, x]) => [Number(i), x])
  const p = new Map(pares('marcas'))
  const u = JSON.parse(texto.match(/def puntos : List Nat := (\[.*\])/)[1])
  const filas = [...datos('filas').matchAll(/\((\d+), (\d+), (\d+), (\d+), (\d+)\)/g)]
    .map(r => r.slice(1).map(Number))
  assert.equal(p.size, cantidad)
  for (const [i, x] of p) assert(i >= 1 && i <= n && ['5', '6'].includes(x))
  assert.equal(u.length, 7)
  assert.equal(new Set(u).size, 7)
  assert(u.every(i => i >= 1 && i <= n && !p.has(i)))
  assert.equal(filas.length, 21)
  const prohibidos = new Map(u.map(i => [i, new Set()]))
  const vistas = new Set()
  for (const [i, j, z, a, d] of filas) {
    assert(i < j && d >= 1 && a >= 1 && a + 3*d <= n)
    assert(u.includes(i) && u.includes(j))
    const f = [a, a+d, a+2*d, a+3*d]
    assert(f.includes(i) && f.includes(j))
    for (const h of f) if (h !== i && h !== j) assert.equal(p.get(h), String(z))
    prohibidos.get(i).add(z)
    prohibidos.get(j).add(z)
    vistas.add(`${i}-${j}`)
  }
  assert.equal(vistas.size, 21)
  for (const s of prohibidos.values()) assert.deepEqual(s, new Set([5, 6]))

  const w = texto.match(/def nueve : Nat := (\d+)/)[1].padStart(79, '0')
  const otros = new Map(pares('borrados'))
  assert.deepEqual(new Set(otros.keys()), new Set(p.keys()))
  for (const [libre, s] of [[0, w], ...otros]) {
    const lista = s.padStart(79, '0')
    const { recuento, fallos } = verificar(lista, 79, libre ? 8 : 9)
    assert.equal(recuento[3] + recuento[4], 1001)
    assert.deepEqual(fallos, [])
    for (const [i, x] of p) assert.equal(lista[i - 1] !== x, i === libre)
  }
  console.log(`${n} a 79, ${p.size} marcas, ${vistas.size} parejas y ${otros.size + 1} listas verificadas`)
}
