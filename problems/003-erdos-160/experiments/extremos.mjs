import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { verificar } from './verificar.mjs'

// Fuentes y versiones en literature.md.
import casos from './casos.json' with { type: 'json' }
const { publicada, canli, schluer, casi } = casos
const siete = '0123456'

function borde(interior, lado, paleta) {
  const extremo = lado === 1 ? 1 : 79
  const fallos = Object.fromEntries([...paleta].map(c => [c, []]))
  for (let d = 1; d <= 25; d++) {
    const fila = [0, 1, 2, 3].map(j => extremo + lado * j * d)
    const vistos = new Set(fila.slice(1).map(i => interior[i - 2]))
    if (lado < 0) fila.reverse()
    const prohibidos = vistos.size === 1 ? paleta : vistos.size === 2 ? vistos : []
    for (const c of prohibidos) fallos[c].push(fila.join(','))
  }
  return fallos
}

const base = publicada.slice(0, -1)
assert.deepEqual(verificar(schluer, 76).fallos, [])
assert.deepEqual(verificar(casi), { recuento: [0, 0, 1, 683, 317], fallos: ['2,27,52,77'] })
assert.deepEqual(verificar(casos.otra), { recuento: [0, 0, 1, 683, 317], fallos: ['53,55,57,59'] })
assert.deepEqual(verificar([...casi].reverse().join('')).fallos, ['3,28,53,78'])
assert.deepEqual(verificar([...casos.otra].reverse().join('')).fallos, ['21,23,25,27'])
assert.deepEqual(verificar(casos.consecutiva), { recuento: [0, 0, 1, 666, 334], fallos: ['61,62,63,64'] })
assert.deepEqual(verificar([...casos.consecutiva].reverse().join('')).fallos, ['16,17,18,19'])
assert.deepEqual(verificar(casos.desplazada), { recuento: [0, 0, 1, 690, 310], fallos: ['32,33,34,35'] })
assert.deepEqual(verificar([...casos.desplazada].reverse().join('')).fallos, ['45,46,47,48'])
assert.deepEqual(verificar(casos.invertida), { recuento: [0, 0, 1, 682, 318], fallos: ['46,47,48,49'] })
assert.deepEqual(verificar([...casos.invertida].reverse().join('')).fallos, ['31,32,33,34'])
assert.deepEqual(verificar(casos.salto18), { recuento: [0, 0, 1, 680, 320], fallos: ['14,32,50,68'] })
assert.deepEqual(verificar([...casos.salto18].reverse().join('')).fallos, ['12,30,48,66'])
assert.deepEqual(verificar(casos.salto17), { recuento: [0, 0, 1, 657, 343], fallos: ['14,31,48,65'] })
assert.deepEqual(verificar([...casos.salto17].reverse().join('')).fallos, ['15,32,49,66'])
assert.deepEqual(verificar(casos.salto7), { recuento: [0, 0, 1, 668, 332], fallos: ['40,47,54,61'] })
assert.deepEqual(verificar([...casos.salto7].reverse().join('')).fallos, ['19,26,33,40'])

const [salto4, salto11, salto10, salto15, segunda7, salto13, salto6, salto20, salto12, salto19] =
  readFileSync(new URL('saltos.txt', import.meta.url), 'utf8').trim().split('\n')
assert.deepEqual(verificar(salto4), { recuento: [0, 0, 1, 656, 344], fallos: ['12,16,20,24'] })
assert.deepEqual(verificar([...salto4].reverse().join('')).fallos, ['56,60,64,68'])
assert.deepEqual(verificar(salto11), { recuento: [0, 0, 1, 677, 323], fallos: ['8,19,30,41'] })
assert.deepEqual(verificar([...salto11].reverse().join('')).fallos, ['39,50,61,72'])
assert.deepEqual(verificar(salto10), { recuento: [0, 0, 1, 679, 321], fallos: ['10,20,30,40'] })
assert.deepEqual(verificar([...salto10].reverse().join('')).fallos, ['40,50,60,70'])
assert.deepEqual(verificar(salto15), { recuento: [0, 0, 1, 679, 321], fallos: ['14,29,44,59'] })
assert.deepEqual(verificar([...salto15].reverse().join('')).fallos, ['21,36,51,66'])
assert.deepEqual(verificar(segunda7), { recuento: [0, 0, 1, 676, 324], fallos: ['17,24,31,38'] })
assert.deepEqual(verificar([...segunda7].reverse().join('')).fallos, ['42,49,56,63'])
assert.deepEqual(verificar(salto13), { recuento: [0, 0, 1, 688, 312], fallos: ['3,16,29,42'] })
assert.deepEqual(verificar([...salto13].reverse().join('')).fallos, ['38,51,64,77'])
assert.deepEqual(verificar(salto6), { recuento: [0, 0, 1, 668, 332], fallos: ['5,11,17,23'] })
assert.deepEqual(verificar([...salto6].reverse().join('')).fallos, ['57,63,69,75'])
assert.deepEqual(verificar(salto20), { recuento: [0, 0, 1, 670, 330], fallos: ['14,34,54,74'] })
assert.deepEqual(verificar([...salto20].reverse().join('')).fallos, ['6,26,46,66'])
assert.deepEqual(verificar(salto12), { recuento: [0, 0, 1, 684, 316], fallos: ['28,40,52,64'] })
assert.deepEqual(verificar([...salto12].reverse().join('')).fallos, ['16,28,40,52'])
assert.deepEqual(verificar(salto19), { recuento: [0, 1, 0, 675, 325], fallos: ['12,31,50,69'] })
assert.deepEqual(verificar([...salto19].reverse().join('')).fallos, ['11,30,49,68'])
assert.deepEqual(verificar(base, 77).fallos, [])
assert.deepEqual(verificar(publicada, 78).recuento, [0, 0, 0, 679, 296])
assert.throws(() => verificar(publicada))
assert.throws(() => verificar('7' + publicada))
assert.throws(() => verificar(' ' + publicada))
const derecha = borde(base, -1, siete)
const izquierda = borde(base, 1, siete)
for (const c of siete) {
  assert.deepEqual(derecha[c], verificar(base + c, 78).fallos.map(fila =>
    fila.split(',').map(i => Number(i) + 1).join(',')).reverse())
  assert.deepEqual(izquierda[c], verificar(c + base, 78).fallos)
}
assert.deepEqual(Object.values(derecha).map(v => v.length), [0, 2, 4, 3, 6, 3, 0])
assert.deepEqual(Object.values(izquierda).map(v => v.length), [3, 2, 3, 2, 3, 2, 3])
console.log('77 → 78. Fallos a la derecha', Object.values(derecha).map(v => v.length).join(' '))

function contrastar(interior, paleta = siete) {
  const centro = verificar(interior, 77, paleta.length)
  assert.equal(centro.recuento.reduce((s, x) => s + x), 950)
  const fijos = centro.fallos.map(fila => fila.split(',').map(i => Number(i) + 1).join(','))
  const izq = borde(interior, 1, paleta)
  const der = borde(interior, -1, paleta)
  const parejas = []
  for (const x of paleta) {
    for (const y of paleta) {
      const fallos = [...fijos, ...izq[x], ...der[y]]
      if (new Set([x, interior[25], interior[51], y]).size < 3) fallos.push('1,27,53,79')
      const directo = verificar(x + interior + y, 79, paleta.length)
      assert.equal(directo.recuento.reduce((s, n) => s + n), 1001)
      assert.deepEqual(fallos.sort(), directo.fallos.sort())
      parejas.push({ extremos: x + y, fallos })
    }
  }
  const minimo = Math.min(...parejas.map(p => p.fallos.length))
  return parejas.filter(p => p.fallos.length === minimo)
}

assert(contrastar(publicada.slice(0, -1), siete + '7').some(p => p.extremos === '70' && !p.fallos.length))
assert.equal(contrastar('0'.repeat(77))[0].fallos.length, 1000)
assert(contrastar('1' + base.slice(1))[0].fallos.length > 0)
const interiores = new Set([canli])
for (const cuarto of '03') {
  for (const ultimo of '06') {
    const variante = publicada.slice(0, 3) + cuarto + publicada.slice(4, -1) + ultimo
    assert.deepEqual(verificar(variante, 78).fallos, [])
    for (const c of siete) {
      assert(verificar(c + variante).fallos.length >= 2)
      assert(verificar(variante + c).fallos.length >= 2)
    }
    interiores.add(variante.slice(0, -1))
    interiores.add(variante.slice(1))
  }
}
for (const interior of interiores) {
  assert.deepEqual(verificar(interior, 77).fallos, [])
  const mejores = contrastar(interior)
  console.log(interior, mejores[0].fallos.length, mejores.map(p => p.extremos).join(' '), mejores[0].fallos)
}
