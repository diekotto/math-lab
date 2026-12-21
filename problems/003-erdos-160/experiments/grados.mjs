import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

// Dividir en incluir o descartar una fila, con poda por familias disjuntas.
function alcanza(listas, quedan, descartadas = 0n) {
  if (!listas.length) return true
  if (!quedan) return false
  let usadas = 0n, necesarias = 0, elegida
  for (const m of listas) {
    const libres = m & ~descartadas
    if (!libres) return false
    if (!(libres & usadas)) {
      if (++necesarias > quedan) return false
      usadas |= libres
    }
    const bit = libres & -libres
    if (bit === libres) return alcanza(listas.filter(x => !(x & bit)), quedan - 1, descartadas)
    elegida ??= bit
  }
  return alcanza(listas.filter(x => !(x & elegida)), quedan - 1, descartadas) ||
    alcanza(listas, quedan, descartadas | elegida)
}

const archivo = process.argv[2] ?? new URL('grados.txt', import.meta.url)
const grupos = readFileSync(archivo, 'utf8').trimEnd().split(/\n(?=\d+ )/)
assert.equal(grupos.length, 40)
for (const [j, bloque] of grupos.entries()) {
  const [cabecera, ...palabras] = bloque.split('\n')
  const [t, numeros] = cabecera.split(' ')
  assert.equal(+t, j + 1)
  const corte = new Set(numeros.split(',').map(Number))
  const filas = new Map(), fallos = new Map()
  for (const w of palabras) {
    assert.equal(w[j], '.')
    for (const c of '0123456') {
      const r = verificar(w.replace('.', c))
      let mascara = 0n, tocada = false
      for (const f of r.fallos) {
        const posiciones = f.split(',').map(Number)
        assert(posiciones.includes(+t))
        const [a, b] = posiciones
        if (corte.has(100 * (b - a) + a)) tocada = true
        if (!filas.has(f)) filas.set(f, 1n << BigInt(filas.size))
        mascara |= filas.get(f)
      }
      assert(tocada)
      fallos.set(mascara, r.fallos.length)
    }
  }
  const minimas = []
  for (const [m] of [...fallos].sort((a, b) => a[1] - b[1])) {
    if (!minimas.some(x => (x & m) === x)) minimas.push(m)
  }
  assert(!alcanza(minimas, corte.size - 1))
  console.log(+t, palabras.length, minimas.length, corte.size)
}
