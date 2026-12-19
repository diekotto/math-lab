// Ejemplo de progression-replay, iis:2612.01264. Véase la ficha 0160.
import assert from 'node:assert/strict'

const seed = '012021344506046621254653305016331264412264605405653312330554112532240161464230'
const colors = '0123456'

function progressions(n) {
  const rows = []
  for (let d = 1; 3 * d < n; d++) {
    for (let a = 0; a + 3 * d < n; a++) rows.push([a, a + d, a + 2 * d, a + 3 * d])
  }
  return rows
}

const valid = (word, row) => new Set(row.map(i => word[i])).size >= 3
const rows = progressions(79)

// Cada fila fallida necesita al menos un cambio en una posición aún libre.
// Si sus posiciones libres son disjuntas, los cambios se suman.
function repair(word, fixed, left) {
  const used = new Set()
  let needed = 0
  let branch
  for (const row of rows) {
    if (valid(word, row)) continue
    const free = row.filter(i => !fixed.has(i))
    if (!free.length) return null
    if (!branch || free.length < branch.length) branch = free
    if (free.some(i => used.has(i))) continue
    if (++needed > left) return null
    for (const i of free) used.add(i)
  }
  if (!branch) return word.join('')
  for (const i of branch) {
    const next = new Set(fixed).add(i)
    for (const c of colors) {
      if (c === word[i]) continue
      const result = repair(word.with(i, c), next, left - 1)
      if (result) return result
    }
  }
  return null
}

assert.equal(seed.length, 78)
assert([...seed].every(c => colors.includes(c)))
assert.equal(progressions(78).length, 975)
assert(progressions(78).every(row => valid(seed, row)))
assert.equal(rows.length, 1001)
assert(rows.every(row => valid('7' + seed, row)))
const damaged = [...('7' + seed)].with(1, '1')
assert.equal(repair(damaged, new Set([0]), 0), null)
assert.equal(repair(damaged, new Set([0]), 1), '7' + seed)

let attempts = 0
let best = Infinity
for (let i = 0; i <= seed.length; i++) {
  for (const color of colors) {
    const word = [...seed]
    word.splice(i, 0, color)
    attempts++
    best = Math.min(best, rows.filter(row => !valid(word, row)).length)
    assert.equal(repair(word, new Set([i]), 6), null)
  }
}

console.log(`${attempts} inserciones, mínimo de ${best} fallos. Ninguna admite hasta seis retoques.`)
