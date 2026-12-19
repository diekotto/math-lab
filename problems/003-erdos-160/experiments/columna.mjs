import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { readFileSync } from 'node:fs'
import casos from './casos.json' with { type: 'json' }
import { verificar } from './verificar.mjs'

const colores = '0123456'
const normal = w => {
  const orden = [...new Set(w)]
  return [...w].map(c => orden.indexOf(c)).join('')
}
function perfil(w) {
  const a = normal(w)
  const b = normal([...w].reverse())
  return a < b ? a : b
}

const ordenadas = new Set()
function generar(w = '') {
  if (w.length === 7) {
    if (!verificar(w, 7).fallos.length) ordenadas.add(w)
    return
  }
  for (const c of colores.slice(0, new Set(w).size + 1)) generar(w + c)
}
generar()
const clases = new Set([...ordenadas].map(perfil))
const completas = new Map()
const distintas = (a, b, c, d) => new Set([a, b, c, d]).size >= 3
for (let i = 0; i < 7 ** 7; i++) {
  const w = i.toString(7).padStart(7, '0')
  if (!distintas(w[0], w[2], w[4], w[6])) continue
  if (![0, 1, 2, 3].every(j => distintas(w[j], w[j + 1], w[j + 2], w[j + 3]))) continue
  const p = normal(w)
  completas.set(p, (completas.get(p) ?? 0) + 1)
}
assert.deepEqual(new Set(completas.keys()), ordenadas)
for (const [w, cantidad] of completas) {
  let formas = 1
  for (let i = 0; i < new Set(w).size; i++) formas *= 7 - i
  assert.equal(cantidad, formas)
}

for (let k = 3; k <= 7; k++) {
  const grupo = [...ordenadas].filter(w => new Set(w).size === k)
  const fijas = grupo.filter(w => normal([...w].reverse()) === w)
  const numero = new Set(grupo.map(perfil)).size
  assert.equal(2 * numero, grupo.length + fijas.length)
  console.log(k, 'colores, patrones', grupo.length, 'fijos', fijas.length, 'clases', numero)
}
const inicios = readFileSync(new URL('finalistas.txt', import.meta.url), 'utf8').trim().split('\n')
assert.equal(inicios.length, 113)
const vistos = new Set()
let invalidas = 0
for (const [i, w] of inicios.entries()) {
  assert.equal(verificar(w).fallos.length, i < 3 ? 1 : 2)
  const columna = Array.from({ length: 7 }, (_, j) => w[13 * j]).join('')
  if (clases.has(perfil(columna))) vistos.add(perfil(columna))
  else invalidas++
}
console.log('Clases posibles', clases.size, 'vistas', vistos.size, 'columnas inválidas', invalidas)
const ausentes = [...clases.difference(vistos)].sort()
console.log('Ausentes entre las finalistas', ausentes.length)

// Las filas que cruzan la columna solo contienen una posición de ella.
const exteriores = []
const cruces = Array.from({ length: 7 }, () => [])
let interiores = 0
for (let d = 1; d <= 26; d++) for (let a = 0; a + 3 * d < 79; a++) {
  const fila = [a, a + d, a + 2 * d, a + 3 * d]
  const dentro = fila.filter(i => i % 13 === 0)
  if (!dentro.length) exteriores.push(fila)
  else if (dentro.length === 4) interiores++
  else {
    assert.equal(dentro.length, 1)
    cruces[dentro[0] / 13].push(fila.filter(i => i % 13 !== 0))
  }
}
assert.equal(exteriores.length, 684)
assert.equal(interiores, 5)
assert.deepEqual(cruces.map(x => x.length), [24, 42, 60, 60, 60, 42, 24])

// Para cada subconjunto de colores prohibidos basta con la cobertura más corta.
function bloqueo(w, filas) {
  const mejor = new Map([[0, []]])
  for (const f of filas) {
    let prohibidos = 0
    for (const c of colores) {
      if (!distintas(c, w[f[0]], w[f[1]], w[f[2]])) prohibidos |= 1 << Number(c)
    }
    if (!prohibidos) continue
    for (const [mask, lista] of [...mejor]) {
      const union = mask | prohibidos
      if (mejor.has(union) && mejor.get(union).length <= lista.length + 1) continue
      mejor.set(union, [...lista, f])
    }
  }
  const filasMinimas = mejor.get(127)
  assert(filasMinimas && [...colores].every(c => filasMinimas.some(f =>
    new Set([c, ...f.map(i => w[i])]).size < 3)))
  return filasMinimas.map(f => f.map(i => i + 1).join(',')).join(' / ')
}

function completar(w, paleta) {
  if (exteriores.some(f => new Set(f.map(i => w[i])).size < 3)) return 'exterior'
  const opciones = cruces.map(filas => [...paleta].filter(c =>
    filas.every(f => distintas(c, w[f[0]], w[f[1]], w[f[2]]))))
  if (opciones.some(o => o.length === 0)) {
    assert.equal(paleta, colores)
    for (const [i, o] of opciones.entries()) {
      if (!o.length) console.log('Lista', inicios.indexOf(w) + 1, 'hueco', 1 + 13*i, bloqueo(w, cruces[i]))
    }
    return 'dominio vacío'
  }
  function elegir(prefijo) {
    const n = prefijo.length
    if (n === 7) {
      const lista = [...w].map((c, i) => i % 13 ? c : prefijo[i / 13]).join('')
      assert.deepEqual(verificar(lista, 79, paleta.length).fallos, [])
      return lista
    }
    for (const c of opciones[n]) {
      if (n >= 3 && !distintas(...prefijo.slice(-3), c)) continue
      if (n === 6 && !distintas(prefijo[0], prefijo[2], prefijo[4], c)) continue
      const lista = elegir(prefijo + c)
      if (lista) return lista
    }
  }
  return elegir('') ?? 'fila interna'
}
const control = completar('7' + casos.publicada, '01234567')
assert.equal(control.length, 79)
const motivos = new Map()
for (const w of inicios) {
  const resultado = completar(w, colores)
  if (resultado.length === 79) {
    console.log('Solución', resultado)
    process.exit(0)
  }
  motivos.set(resultado, (motivos.get(resultado) ?? 0) + 1)
}
console.log('Rechazos al liberar la columna', Object.fromEntries(motivos))
if (process.argv[2]) {
  for (const [i, columna] of ausentes.entries()) {
    const args = [String(79200 + i), '1', '700000', '1', '1733', columna]
    const salida = execFileSync(process.argv[2], args, { encoding: 'utf8' }).trim()
    const [semilla, cuenta, w] = salida.split(' ')
    assert.equal(semilla, args[0])
    assert.equal([...w].filter((_, j) => j % 13 === 0).join(''), columna)
    assert.equal(verificar(w).fallos.length, Number(cuenta))
    console.log(salida)
    if (cuenta === '0') break
  }
}
