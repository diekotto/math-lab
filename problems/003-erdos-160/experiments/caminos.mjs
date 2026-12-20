import assert from 'node:assert/strict'
import casos from './casos.json' with { type: 'json' }
import { verificar } from './verificar.mjs'

const inicio = process.argv[3] ?? casos.casi
const limite = Number(process.argv[2])
const registro = process.argv[4] === 'registro'
const n = inicio.length
const filas = Array.from({ length: n }, () => [])
for (let d = 1; 3 * d < n; d++) {
  for (let a = 0; a + 3 * d < n; a++) {
    const fila = [a, a + d, a + 2 * d, a + 3 * d]
    for (const i of fila) filas[i].push(...fila.filter(j => j !== i))
  }
}

const colores = new Uint8Array(n)
const cuenta = new Uint8Array(7)
const inicial = verificar(inicio, n).fallos.length
assert(inicial <= limite)
const vistas = new Map([[inicio, inicial]])
const histograma = Array(limite + 1).fill(0)
let distancia = 0
for (const [lista, fallos] of vistas) {
  if (vistas.size > (registro ? 2200000 : 1500000)) throw Error('Componente sin agotar')
  if (fallos === 0) {
    assert.deepEqual(verificar(lista, n).fallos, [])
    console.log(lista)
    break
  }
  histograma[fallos]++
  for (let i = 0; i < n; i++) colores[i] = lista.charCodeAt(i) - 48
  let cambios = 0
  for (let i = 0; i < n; i++) {
    if (lista[i] !== inicio[i]) cambios++
    cuenta.fill(0)
    const f = filas[i]
    for (let j = 0; j < f.length; j += 3) {
      const a = colores[f[j]]
      const b = colores[f[j + 1]]
      const c = colores[f[j + 2]]
      // Solo con dos colores distintos entre los tres puntos puede cambiar el fallo.
      if (a === b ? b === c : a !== c && b !== c) continue
      cuenta[a]++
      cuenta[a === b ? c : b]++
    }
    for (let x = 0; x < 7; x++) {
      if (colores[i] === x) continue
      const valor = fallos - cuenta[colores[i]] + cuenta[x]
      if (valor > limite) continue
      const siguiente = lista.slice(0, i) + x + lista.slice(i + 1)
      if (!vistas.has(siguiente)) vistas.set(siguiente, valor)
      else assert.equal(vistas.get(siguiente), valor)
    }
  }
  distancia = Math.max(distancia, cambios)
}
if (registro) {
  const una = [], dos = []
  for (const [w, k] of vistas) {
    if (k === 1) una.push(w)
    if (k === 2) dos.push(w)
  }
  console.log(JSON.stringify({ una, dos, histograma, distancia }))
} else console.log({ listas: vistas.size, histograma, distancia })
