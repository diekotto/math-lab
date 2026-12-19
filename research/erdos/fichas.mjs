// Crea problems/NNNN.md por cada problema abierto de problems.jsonl. En las fichas que ya existen solo actualiza el estado.
// Uso: node research/erdos/fichas.mjs
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'

// Los dos últimos siguen abiertos, aunque se sabe que ZFC no puede probarlos o refutarlos.
const OPEN = ['open', 'falsifiable', 'verifiable', 'decidable', 'not provable', 'not disprovable']
const dir = join(import.meta.dirname, 'problems')

const oeisLink = id => /^A\d+$/.test(id) ? `[${id}](https://oeis.org/${id})` : id

const render = p => `# Erdős ${p.id}

| Metadato | Valor |
|---|---|
| Estado | ${p.status} |
| Estado desde | ${p.status_date} |
| Prueba formal | ${p.formal_status} |
| Dificultad | — |
| Premio | ${p.prize} |
| Temas | ${p.tags.join(', ')} |
| OEIS | ${p.oeis.map(oeisLink).join(', ') || '—'} |
| Nota | ${p.comments ?? '—'} |
| Fuentes | [Ficha](${p.url})${p.lean_url ? ` · [Lean](${p.lean_url})` : ''} |

## Enunciado

${p.theorems.map(t => `### \`${t.name}\` · ${t.category}\n\n${t.text}`).join('\n\n') || `Sin copia local. Está en la [ficha](${p.url}).`}
`

const rowOf = name => new RegExp(`^(\\|\\s*${name}\\s*\\|\\s*)(.*?)(\\s*\\|\\s*)$`, 'm')

function readRow(md, name, path) {
  const match = md.match(rowOf(name))
  if (!match) throw new Error(`${path}: falta la fila «${name}»`)
  return match[2]
}

const problems = readFileSync(join(import.meta.dirname, 'problems.jsonl'), 'utf8').trim().split('\n').map(l => JSON.parse(l))
mkdirSync(dir, { recursive: true })

const created = []
const changed = []
let unchanged = 0
for (const p of problems) {
  const path = join(dir, `${String(p.id).padStart(4, '0')}.md`)
  if (!existsSync(path)) {
    if (!OPEN.includes(p.status)) continue
    writeFileSync(path, render(p))
    created.push(p.id)
    continue
  }
  const rows = { Estado: p.status, 'Estado desde': p.status_date, 'Prueba formal': p.formal_status }
  let md = readFileSync(path, 'utf8')
  const diffs = ['Estado', 'Prueba formal']
    .map(name => [name, readRow(md, name, path), rows[name]])
    .filter(([, before, after]) => before !== after)
  if (!diffs.length) {
    unchanged++
    continue
  }
  for (const [name, value] of Object.entries(rows)) {
    readRow(md, name, path)
    md = md.replace(rowOf(name), (_, start, _old, end) => start + value + end)
  }
  writeFileSync(path, md)
  changed.push(`  ${p.id} · ${diffs.map(([name, before, after]) => `${name}: ${before} → ${after}`).join(' · ')}${OPEN.includes(p.status) ? '' : ' · YA NO ESTÁ ABIERTO'}`)
}

console.log(`${created.length} fichas nuevas, ${changed.length} con cambio de estado, ${unchanged} sin cambios`)
if (changed.length) console.log(`\nCambios de estado:\n${changed.join('\n')}`)
