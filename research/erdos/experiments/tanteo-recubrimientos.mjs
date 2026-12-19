// Tanteo voraz para Erdős 273 y 203: qué fracción queda sin cubrir con periodo L.
// Un hueco no demuestra nada: el método voraz no explora otras elecciones.
// Uso: node research/erdos/experiments/tanteo-recubrimientos.mjs
const gcd = (a, b) => { while (b) [a, b] = [b, a % b]; return a }
const lcm = (a, b) => a / gcd(a, b) * b

const LIMIT = 4_000_000
const composite = new Uint8Array(LIMIT + 2)
for (let i = 2; i * i <= LIMIT + 1; i++) if (!composite[i]) for (let j = i * i; j <= LIMIT + 1; j += i) composite[j] = 1
const isPrime = n => n > 1 && !composite[n]

// Elige para cada conjunto la clase que cubre más huecos. classOf(i) da la clase de la celda i.
function greedy(cells, sets) {
  let free = Uint32Array.from({ length: cells }, (_, i) => i)
  for (const { size, classOf } of sets) {
    const count = new Uint32Array(size)
    for (const i of free) count[classOf(i)]++
    let best = 0
    for (let c = 1; c < size; c++) if (count[c] > count[best]) best = c
    free = free.filter(i => classOf(i) !== best)
    if (!free.length) break
  }
  return free.length / cells
}

function coverModuli(L, minPrime) {
  const sets = []
  for (let d = minPrime - 1; d <= L; d++) if (L % d === 0 && isPrime(d + 1)) sets.push({ size: d, classOf: i => i % d })
  return { n: sets.length, sum: sets.reduce((s, x) => s + 1 / x.size, 0), left: greedy(L, sets) }
}

const show = (name, { n, sum, left }) => console.log(`${name.padEnd(16)} conjuntos ${String(n).padStart(3)}  suma ${sum.toFixed(3)}  sin cubrir ${(100 * left).toFixed(3)} %`)

console.log('273, control conocido (p ≥ 3)')
for (const L of [360, 720, 5040]) show(`L=${L}`, coverModuli(L, 3))
console.log('\n273 (p ≥ 5)')
for (const L of [5040, 55440, 720720, 1441440, 2162160, 3603600]) show(`L=${L}`, coverModuli(L, 5))

// 203: p cubre las (k,l) con 2^k 3^l ≡ c (mod p). Son una de cada |<2,3>| celdas.
const order = (a, p) => {
  let r = p - 1
  for (let m = p - 1, q = 2; m > 1; q++) {
    if (q * q > m) q = m
    while (m % q === 0) { m /= q; if (pow(a, r / q, p) === 1) r /= q }
  }
  return r
}
function pow(a, e, p) { let r = 1; for (a %= p; e; e = Math.floor(e / 2)) { if (e % 2) r = r * a % p; a = a * a % p } return r }

const groups = []
for (let p = 5; p <= LIMIT; p++) if (isPrime(p)) groups.push({ p, g: lcm(order(2, p), order(3, p)) })

console.log(`\n203 (primos hasta ${LIMIT})`)
for (const N of [60, 120, 180, 240, 360, 720, 840, 1260]) {
  const sets = groups.filter(({ g }) => N % g === 0).sort((a, b) => a.g - b.g).map(({ p, g }) => {
    // logaritmo discreto de 2^k 3^l en <2,3>, que es cíclico
    const id = new Map()
    const two = Array.from({ length: N }, (_, k) => pow(2, k, p))
    const three = Array.from({ length: N }, (_, l) => pow(3, l, p))
    const table = new Uint16Array(N * N)
    for (let k = 0; k < N; k++) for (let l = 0; l < N; l++) {
      const v = two[k] * three[l] % p
      if (!id.has(v)) id.set(v, id.size)
      table[k * N + l] = id.get(v)
    }
    if (id.size !== g) throw new Error(`p=${p}: ${id.size} clases, se esperaban ${g}`)
    return { size: g, classOf: i => table[i] }
  })
  show(`N=${N}`, { n: sets.length, sum: sets.reduce((s, x) => s + 1 / x.size, 0), left: greedy(N * N, sets) })
}
