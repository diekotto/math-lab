import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

const pruebas = new URL('incidencias.txt', import.meta.url)
const lineas = readFileSync(process.argv[2] ?? pruebas, 'utf8').trim().split('\n')
const usadas = Array.from({ length: 80 }, () => new Set())
const cotas = Array(80).fill(0)
const bloqueos = new Map()

function anotar(t, palabra) {
  const { fallos } = verificar(palabra)
  assert(fallos.length, 'Solución completa ' + palabra)
  for (const f of fallos) {
    assert(f.split(',').includes(String(t)), 'Fallo fuera del punto ' + t)
    assert(!usadas[t].has(f), 'Fallo repetido en ' + t)
    usadas[t].add(f)
  }
  cotas[t]++
  const marcada = palabra.slice(0, t - 1) + '7' + palabra.slice(t)
  const forzadas = verificar(marcada, 79, 8).fallos
  if (!bloqueos.has(t) || forzadas.length < bloqueos.get(t).length) bloqueos.set(t, forzadas)
  for (const x of '0123456') {
    const w = marcada.replace('7', x)
    assert(verificar(w).fallos.length, 'Solución completa ' + w)
  }
}

for (const linea of lineas) {
  const [indice, w, ...extra] = linea.split(' ')
  const t = Number(indice)
  assert(Number.isInteger(t) && t >= 1 && t <= 40 && !extra.length)
  anotar(t, w)
  if (t !== 40) anotar(80 - t, [...w].reverse().join(''))
}
assert(cotas.slice(1).every(n => n > 0))
const excepciones = [...bloqueos].filter(([, filas]) => filas.length).sort(([a], [b]) => a - b)
assert.deepEqual(excepciones, [
  [4, ['3,4,5,6']], [8, ['3,8,13,18']], [9, ['5,9,13,17']],
  [71, ['63,67,71,75']], [72, ['62,67,72,77']], [76, ['74,75,76,77']]
])
console.log('Posiciones con un octavo color único', bloqueos.size - excepciones.length)
console.log('Filas necesarias por posición de 1 a 40', cotas.slice(1, 41).join(' '))
console.log('Posiciones con al menos cuatro filas necesarias', cotas.filter((n, t) =>
  n >= 4 || bloqueos.get(t)?.length === 0).length)
console.log('Filas que pasan por 28 sin repetir', usadas[28].size)
