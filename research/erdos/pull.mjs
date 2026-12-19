// Regenera problems.jsonl y source.json. Uso: node research/erdos/pull.mjs
import { execFileSync } from 'node:child_process'
import { mkdtempSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'

const DB = 'teorth/erdosproblems'
const LEAN = 'google-deepmind/formal-conjectures'
const LEAN_DIR = 'FormalConjectures/ErdosProblems'

async function get(url) {
  const res = await fetch(url)
  if (!res.ok) throw new Error(`HTTP ${res.status} ${url}`)
  return res
}

const headOf = async repo => (await (await get(`https://api.github.com/repos/${repo}/commits/main`)).json()).sha

// Solo el subconjunto de YAML que usa problems.yaml. Cualquier otra sintaxis lanza un error.
function parseYaml(text) {
  const lines = text.split('\n')
  const records = []
  let section
  for (let i = 0; i < lines.length; i++) {
    if (!lines[i].trim()) continue
    const m = lines[i].match(/^(- | {2}| {4})(\w+):(?: (.+))?$/)
    if (!m) throw new Error(`problems.yaml:${i + 1}: sintaxis no prevista: ${lines[i]}`)
    const [, indent, key, raw] = m
    if (indent === '- ') records.push({})
    const record = records.at(-1)
    if (raw === undefined) {
      section = record[key] = {}
      continue
    }
    let value
    if (raw === '>-') {
      const block = []
      while (/^ {5,}\S/.test(lines[i + 1])) block.push(lines[++i].trim())
      value = block.join(' ')
    } else {
      let joined = raw
      const start = i
      while ((value = tryJson(joined)) === undefined) {
        if (!lines[i + 1]?.startsWith('    ')) throw new Error(`problems.yaml:${start + 1}: valor no válido`)
        joined += ' ' + lines[++i].trim()
      }
    }
    (indent === '    ' ? section : record)[key] = value
  }
  return records
}

function tryJson(s) {
  try { return JSON.parse(s) } catch { return undefined }
}

// Teoremas de investigación con el docstring que los precede, que sigue el texto de la web. Los principales, primero.
function parseLean(source, id) {
  const theorems = []
  for (const m of source.matchAll(/^(?:theorem|lemma) ([^\s:({[]+)/gm)) {
    const before = source.slice(0, m.index)
    const open = before.lastIndexOf('/--')
    const close = before.indexOf('-/', open)
    if (close < 0) continue
    const between = before.slice(close + 2)
    if (/^(?:theorem|lemma|def|noncomputable|abbrev|instance|structure)\b/m.test(between)) continue
    const category = between.match(/category research (\w+)/)?.[1]
    if (!category) continue
    theorems.push({
      name: m[1],
      category,
      text: before.slice(open + 3, close).trim(),
    })
  }
  const isMain = t => new RegExp(`^erdos_${id}(?!\\d|\\.variants)`).test(t.name)
  return [...theorems.filter(isMain), ...theorems.filter(t => !isMain(t))]
}

const [dbSha, leanSha] = await Promise.all([headOf(DB), headOf(LEAN)])
const yaml = parseYaml(await (await get(`https://raw.githubusercontent.com/${DB}/${dbSha}/data/problems.yaml`)).text())

const tmp = mkdtempSync(join(tmpdir(), 'erdos-'))
const lean = new Map()
try {
  const tarball = join(tmp, 'lean.tar.gz')
  writeFileSync(tarball, Buffer.from(await (await get(`https://codeload.github.com/${LEAN}/tar.gz/${leanSha}`)).arrayBuffer()))
  execFileSync('tar', ['-xzf', tarball, '-C', tmp, '--strip-components=3', `formal-conjectures-${leanSha}/${LEAN_DIR}`])
  for (const file of readdirSync(tmp)) {
    const id = file.match(/^(\d+)\.lean$/)?.[1]
    if (id) lean.set(id, parseLean(readFileSync(join(tmp, file), 'utf8'), id))
  }
} finally {
  rmSync(tmp, { recursive: true })
}

const problems = yaml.map(p => ({
  id: Number(p.number),
  url: `https://www.erdosproblems.com/${p.number}`,
  status: p.informal_status.state,
  status_date: p.informal_status.last_update,
  formal_status: p.formal_status.state,
  formal_url: p.formal_status.url ?? null,
  formal_note: p.formal_status.note ?? null,
  prize: p.prize,
  tags: p.tags,
  oeis: p.oeis ?? [],
  comments: p.comments ?? null,
  proof_claims: p.forum?.proof_claims ?? 0,
  lean_url: lean.has(p.number) ? `https://github.com/${LEAN}/blob/${leanSha}/${LEAN_DIR}/${p.number}.lean` : null,
  theorems: lean.get(p.number) ?? [],
}))

if (problems.some((p, i) => p.id !== i + 1)) throw new Error('los identificadores no son 1…N consecutivos')

const missing = problems.filter(p => !p.theorems.length).map(p => p.id)
writeFileSync(join(import.meta.dirname, 'problems.jsonl'), problems.map(p => JSON.stringify(p) + '\n').join(''))
writeFileSync(join(import.meta.dirname, 'source.json'), JSON.stringify({
  date: new Date().toISOString().slice(0, 10),
  commits: { [DB]: dbSha, [LEAN]: leanSha },
  problems: problems.length,
  without_statement: missing,
}, null, 2) + '\n')
console.log(`${problems.length} problemas, ${problems.length - missing.length} con enunciado, ${missing.length} sin él`)
