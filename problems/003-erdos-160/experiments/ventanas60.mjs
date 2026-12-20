import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { mkdtempSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { verificar } from './verificar.mjs'
import casos from './casos.json' with { type: 'json' }

const imagen = ['', '0213456', '0214356', '0214365']
const w = new Uint8Array(120)
const contadores = Array(80).fill(0)
const distintos = new Uint8Array(128)
for (let i = 1; i < 128; i++) distintos[i] = 1 + distintos[i & (i - 1)]

// Probar los siete colores para el extremo y solo las filas nuevas.
function ampliar(ini, fin, izq) {
  const n = fin - ini
  contadores[n]++
  assert(n < 75)
  for (const dir of izq ? [1] : [-1, 1]) {
    const i = dir === 1 ? ini - 1 : fin
    for (let x = 1; x <= 64; x *= 2) {
      let d = 1
      while (3 * d <= n) {
        const j = dir * d
        if (distintos[x | w[i+j] | w[i+2*j] | w[i+3*j]] < 3) break
        d++
      }
      if (3 * d <= n) continue
      w[i] = x
      if (dir === 1) ampliar(i, fin, true)
      else ampliar(ini, i+1, false)
    }
  }
}

function cotejar(s, p, n) {
  assert.match(s, /^[0-6]+$/)
  assert.equal(s.length, n)
  let usados = 0
  for (let i = 0; i < n; i++) {
    assert.equal(s[i], imagen[p][s[n-1-i]])
    w[20+i] = 1 << s[i]
    usados |= w[20+i]
  }
  assert.equal(usados, 127)
  for (let d = 1; 3*d < n; d++) for (let i = 20; i + 3*d < 20+n; i++) {
    if (distintos[w[i] | w[i+d] | w[i+2*d] | w[i+3*d]] < 3) assert.fail(s)
  }
  ampliar(20, 20+n, false)
}

function normalizar(s) {
  const mapa = new Uint8Array(7)
  const b = Buffer.alloc(s.length)
  let c = 48
  for (let i = 0; i < s.length; i++) b[i] = mapa[s[i]] ||= c++
  return b.toString('ascii')
}

function leer(texto, base, n, p, visitar) {
  const filas = texto.trimEnd().split('\n')
  const resumen = filas.pop()
  const caso = base ? [n, p] : [n, 2, n-1, n-1, p, n]
  assert.equal(resumen.split(' nodos ')[0], [...caso, 'total', filas.length].join(' '))
  for (const s of filas) visitar(s)
  return filas.length
}

function comprobarReflexion(n, directo, contraste) {
  contadores.fill(0)
  for (const p of [1, 2, 3]) {
    const formas = new Set()
    const a = leer(directo([n, p]), true, n, p, s => {
      cotejar(s, p, n)
      formas.add(normalizar(s))
    })
    assert.equal(formas.size, a)
    const entrada = [n, 2, n-1, n-1, p, n].join(' ') + '\n'
    const b = leer(contraste([], entrada), false, n, p, s => {
      assert(formas.delete(normalizar(s)))
    })
    assert.equal(b, a)
    assert.equal(formas.size, 0)
    console.log(n, p, a)
  }
  const totales = contadores.slice(n,76)
  const esperados = n === 61
    ? [13469, 4994, 5035, 2334, 2165, 1048, 580, 28, 18, 6, 3, 0, 0, 0, 0]
    : [1069799, 661376, 569145, 261700, 226840, 78712, 54208, 19384, 9396, 2980, 1680, 182, 88, 0]
  assert.deepEqual(totales, esperados)
  console.log(n, totales.join(' '))
}

// Usar siempre el siguiente nombre libre en la primera aparición de un color.
function cuatro(i = 0, usados = 0) {
  let mejor = i
  for (let x = 0; x <= Math.min(usados, 3); x++) {
    w[i] = 1 << x
    let d = 1
    while (3*d <= i && distintos[w[i] | w[i-d] | w[i-2*d] | w[i-3*d]] >= 3) d++
    if (3*d > i) {
      assert(i < 22)
      mejor = Math.max(mejor, cuatro(i+1, Math.max(usados, x+1)))
    }
  }
  return mejor
}

function compilar(dir, nombre) {
  const bin = join(dir, nombre)
  execFileSync('c++', ['-std=c++20', '-O3', join(import.meta.dirname, nombre + '.cpp'), '-o', bin])
  return (args = [], input) => execFileSync(bin, args.map(String), {
    input, encoding: 'utf8', maxBuffer: 48 * 1024 * 1024
  })
}

function comprobarDesplazamientos(salida) {
  const lineas = salida.trim().split('\n')
  assert.equal(lineas.length, 19)
  for (let t = 1; t <= 19; t++) {
    const [prefijo, nodos] = lineas[t-1].split(' nodos ')
    assert(Number(nodos) > 0)
    const [a, n, ...ejemplos] = prefijo.split(' ')
    assert.equal(Number(a), t)
    assert.equal(Number(n), 60+t)
    assert.equal(ejemplos.length, t === 3 ? 1 : 0)
    for (const s of ejemplos) {
      assert.deepEqual(verificar(s, 63).fallos, [])
      assert.equal(normalizar(s.slice(3)), normalizar(s.slice(0, 60)))
      assert.equal(s, s.slice(0, 21).repeat(3))
    }
  }
  console.log('De los 19 desplazamientos, solo 3 permite repetir un bloque de 60.')
}

assert.equal(cuatro(), 22)
for (const s of [casos.schluer, casos.canli, casos.publicada]) {
  const formas = new Set()
  for (let i = 0; i+60 <= s.length; i++) {
    const v = s.slice(i, i+60)
    const par = [normalizar(v), normalizar([...v].reverse().join(''))]
    formas.add(par.sort()[0])
  }
  assert.equal(formas.size, s.length-59)
}
const dir = mkdtempSync(join(tmpdir(), 'ventanas-'))
try {
  comprobarDesplazamientos(compilar(dir, 'desplazamientos')())
  const directo = compilar(dir, 'reflexion')
  const contraste = compilar(dir, 'contrastar-afines')
  for (const n of [61, 62]) comprobarReflexion(n, directo, contraste)
} finally {
  rmSync(dir, { recursive: true, force: true })
}
