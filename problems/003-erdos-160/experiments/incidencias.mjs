import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

const pruebas = new URL('incidencias.txt', import.meta.url)
const lineas = readFileSync(process.argv[2] ?? pruebas, 'utf8').trim().split('\n')
const usadas = Array.from({ length: 80 }, () => new Set())
const cotas = Array(80).fill(0)

function anotar(t, palabra) {
  const { fallos } = verificar(palabra)
  assert(fallos.length, 'Solución completa ' + palabra)
  for (const f of fallos) {
    assert(f.split(',').includes(String(t)), 'Fallo fuera del punto ' + t)
    assert(!usadas[t].has(f), 'Fallo repetido en ' + t)
    usadas[t].add(f)
  }
  cotas[t]++
}

for (const linea of lineas) {
  const [indice, w, ...extra] = linea.split(' ')
  const t = Number(indice)
  assert(Number.isInteger(t) && t >= 1 && t <= 40 && !extra.length)
  anotar(t, w)
  if (t !== 40) anotar(80 - t, [...w].reverse().join(''))
}
assert(cotas.slice(1).every(n => n > 0))
console.log('Filas necesarias por posición de 1 a 40', cotas.slice(1, 41).join(' '))
console.log('Posiciones con al menos dos', cotas.filter(n => n >= 2).length)
console.log('Filas que pasan por 28 sin repetir', usadas[28].size)
