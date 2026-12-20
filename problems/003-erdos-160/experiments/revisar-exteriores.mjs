import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

// Para una terna dada, ¿qué cuarta cifra deja como mucho un par igual?
const permite = new Uint8Array(512)
for (let id = 0; id < 512; id++) {
  const [a, b, c] = [id >> 6, (id >> 3) & 7, id & 7]
  for (let d = 0; d < 7; d++) {
    const pares = (a === b) + (a === c) + (a === d) + (b === c) + (b === d) + (c === d)
    if (pares <= 1) permite[id] |= 1 << d
  }
}
const incidencias = Array.from({ length: 79 }, () => [])
for (let i = 0; i < 79; i++) for (let j = i + 3; j < 79; j += 3) {
  const fila = [i, (2*i + j)/3, (i + 2*j)/3, j]
  for (const pos of fila) {
    const otros = fila.filter(t => t !== pos)
    if (otros.every(t => t % 13)) incidencias[pos].push(...otros)
  }
}

function dominio(w, i) {
  const v = incidencias[i]
  let mascara = 127
  for (let j = 0; mascara && j < v.length; j += 3) {
    mascara &= permite[64*w[v[j]] + 8*w[v[j+1]] + w[v[j+2]]]
  }
  return mascara
}

const listas = readFileSync(new URL('finalistas.txt', import.meta.url), 'utf8').trim().split('\n')
for (const [j, lista] of listas.entries()) {
  if (verificar(lista).fallos.some(f => f.split(',').every(i => (i-1) % 13))) continue
  const vistas = new Set([lista])
  const hist = [0, 0, 0, 0, 0]
  let mayor = 0
  for (const texto of vistas) {
    const w = Buffer.from(texto, 'ascii')
    let distancia = 0
    for (let i = 0; i < 79; i++) {
      distancia += texto[i] !== lista[i]
      w[i] -= 48
    }
    mayor = Math.max(mayor, distancia)
    const bloqueos = () => {
      let n = 0
      for (let h = 0; h < 79; h += 13) n += !dominio(w, h)
      return n
    }
    const b = bloqueos()
    // Basta esta condición más fuerte para el ensayo de las finalistas.
    assert(b > 0 && b <= 4)
    hist[b]++
    for (let i = 0; i < 79; i++) if (i % 13) {
      const antes = w[i]
      const m = dominio(w, i)
      assert(m & (1 << antes))
      for (let x = 6; x >= 0; x--) if (x !== antes && (m & (1 << x))) {
        w[i] = x
        if (bloqueos() <= 4) vistas.add(texto.slice(0, i) + x + texto.slice(i + 1))
      }
      w[i] = antes
    }
  }
  console.log(j+1, vistas.size, mayor, ...hist)
}
