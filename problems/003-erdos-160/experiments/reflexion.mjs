import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import casos from './simetricas.json' with { type: 'json' }
import { verificar } from './verificar.mjs'

const colores = '0123456'
const imagen = ['01234567', '02134567', '02143567', '02143657']
const extremas = [...casos.dos, ...casos.tres]
const par = readFileSync(new URL('../lean/Erdos160/Par.lean', import.meta.url), 'utf8')
function leer(nombre, cantidad) {
  const cifras = par.split('def ' + nombre + ' : List Nat :=')[1].split(']')[0]
  const palabras = cifras.match(/\d+/g).map(s => s.padStart(74, '0'))
  assert.equal(palabras.length, cantidad)
  return palabras
}
const dos74 = leer('dos74', 11)
const tres74 = leer('tres74', 21)

function comprobar(w, n, p, k = 7) {
  const { fallos } = verificar(w, n, k)
  assert.deepEqual(fallos, [])
  if (n % 2) assert.equal(w[(n - 1) / 2], '0')
  for (let i = 0; i < n; i++) assert.equal(w.at(-1 - i), imagen[p][w[i]])
}

function formas(listas) {
  return new Set(listas.map(w => {
    const orden = [...new Set(w)]
    return [...w].map(c => orden.indexOf(c)).join('')
  }))
}

for (const w of casos.una) comprobar(w, 57, 1)
for (const w of casos.dos) comprobar(w, 71, 2)
for (const w of casos.tres) comprobar(w, 71, 3)
comprobar(casos.ocho, 79, 3, 8)
assert.equal(formas(extremas).size, 3)
for (const w of extremas) {
  assert.equal(new Set(w).size, 7)
  const derecha = [...colores].map(c => verificar(w + c, 72).fallos.length)
  assert(derecha.every(x => x > 0))
  assert([...colores].every(c => verificar(c + w, 72).fallos.length > 0))
  console.log(w, 'fallos a la derecha', derecha.join(' '))
}
console.log('Testigos de 57, 71 y 79 comprobados. Ningún extremo admite prolongar los tres de 71.')

for (const w of dos74) comprobar(w, 74, 2)
for (const w of tres74) comprobar(w, 74, 3)
const pares = [...dos74, ...tres74]
assert.equal(formas(pares).size, 32)
const minimos = [0, 0, 0, 0, 0]
for (const w of pares) {
  assert.equal(new Set(w).size, 7)
  const derecha = [...colores].map(c => verificar(w + c, 75).fallos.length)
  const izquierda = [...colores].map(c => verificar(c + w, 75).fallos.length)
  assert.deepEqual(derecha.sort(), izquierda.sort())
  minimos[Math.min(...derecha)]++
}
assert.deepEqual(minimos, [0, 8, 7, 15, 2])
comprobar('77' + dos74[0] + '77', 78, 2, 8)
console.log('32 particiones en 74 comprobadas, 448 extensiones fallidas y testigo de ocho en 78.')

function pequenas(n, p) {
  const validas = []
  const mitad = Math.floor(n / 2)
  for (let i = 0; i < 7 ** mitad; i++) {
    const izq = i.toString(7).padStart(mitad, '0')
    const der = [...izq].reverse().map(c => imagen[p][c]).join('')
    const w = izq + (n % 2 ? '0' : '') + der
    if (!verificar(w, n).fallos.length) validas.push(w)
  }
  return validas
}

function auditar(dir, nombre) {
  const bin = join(dir, nombre)
  execFileSync('c++', ['-std=c++20', '-O3', join(import.meta.dirname, nombre + '.cpp'), '-o', bin])
  function comparar(n, p, esperadas, total) {
    const listas = execFileSync(bin, [String(n), String(p)], { encoding: 'utf8' }).trim().split('\n')
    const resumen = listas.pop()
    assert.equal(resumen.split(' nodos ')[0], [n, p, 'total', listas.length].join(' '))
    assert.equal(new Set(listas).size, listas.length)
    for (const w of listas) comprobar(w, n, p)
    assert.deepEqual(formas(listas), formas(esperadas))
    if (nombre === 'recontar') assert.equal(listas.length, total)
    else if (n > 10) assert.equal(listas.length, esperadas.length)
    console.log(nombre, resumen)
  }
  for (const n of [7, 10]) for (let p = 0; p <= 3; p++) {
    const control = pequenas(n, p)
    comparar(n, p, control, control.length)
  }
  comparar(57, 1, casos.una, 192)
  comparar(59, 1, [], 0)
  comparar(71, 1, [], 0)
  comparar(71, 2, casos.dos, 32)
  comparar(71, 3, casos.tres, 48)
  for (let p = 1; p <= 3; p++) comparar(73, p, [], 0)
  comparar(74, 1, [], 0)
  comparar(74, 2, dos74, 11 * 48)
  comparar(74, 3, tres74, 21 * 48)
}

if (process.argv.length > 2) {
  assert.deepEqual(process.argv.slice(2), ['--auditar'])
  const dir = mkdtempSync(join(tmpdir(), 'erdos160-'))
  try {
    auditar(dir, 'reflexion')
    auditar(dir, 'recontar')
  } finally {
    rmSync(dir, { recursive: true })
  }
}
