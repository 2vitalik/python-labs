import { existsSync, readFileSync } from 'node:fs'
import { resolve as join } from 'node:path'
import { pathToFileURL } from 'node:url'

import { site } from '../site.js'
import { catRank } from '../tableCols.js'
import { allColumns } from '../tableName.js'
import { rel } from '../tableViews.js'
import { siteHome } from './nodeLoad.mjs'

// a site's catalog of /table columns for the server (T470 §3): its real site.js laid over the platform as start() does,
// the columns of five labs, no polls, no own fields — those the server reads from its base
export const ROOT = join(import.meta.dirname, '../../..')
export const SITES = { python: 'app', ods: 'sites/ods' }
const DEFAULTS = structuredClone(site)
const DATA = { labs: [1, 2, 3, 4, 5].map((n) => ({ n, deadlines: [] })), polls: [], fields: [] }
const plain = (v) => v && typeof v === 'object' && !Array.isArray(v)

export async function useSite(name) {
  siteHome(join(ROOT, SITES[name], 'vue'))
  const about = (await import(pathToFileURL(join(ROOT, SITES[name], 'vue/src/site.js')).href)).default
  for (const [k, v] of Object.entries(structuredClone(DEFAULTS))) site[k] = v
  for (const [k, v] of Object.entries(about)) site[k] = plain(v) && plain(site[k]) ? { ...site[k], ...v } : v
}

const label = (o) => [o.emoji, o.text].filter(Boolean).join(' ')
// a composite's parts by their keys — as an own composite of the base has them (T473); a part that is a function has no key
const keysOf = (cell) => Object.fromEntries(Object.entries(cell).map(([k, p]) => [k, Array.isArray(p) ? p.filter((x) => typeof x === 'string') : p])
  .filter(([, p]) => (Array.isArray(p) ? p.length : typeof p === 'string')))
const row = (c) => ({ key: c.key, ...(c.lab && { lab: true }), name: c.name, short: c.short, type: c.type, cat: c.cat, ...(c.fam && { fam: c.fam }),
  src: c.src, about: c.about, ...(c.options && { options: Object.fromEntries(Object.entries(c.options).map(([id, o]) => [id, label(o)])) }),
  ...(c.edit && { edit: true }), ...(c.twin && { twin: c.twin }), ...(c.off && { off: c.off }), ...(c.cell && { cell: keysOf(c.cell) }) })

// the rules of the catalog: each column named and explained, its header an icon and a word, one icon — one family
export function faults(cols, all) {
  const out = []
  const keys = new Set(cols.map((c) => c.key))
  for (const k of new Set(all.map((c) => c.key).filter((k, i, ks) => ks.indexOf(k) !== i))) out.push(`${k}: ключ двічі`)
  for (const c of cols) {
    const say = (s) => out.push(`${c.key}: ${s}`)
    if (!c.name) say('нема name')
    if (!c.cat) say('нема cat')
    if (String(c.about || '').length < 15) say('about коротший за 15 знаків')
    if (c.key !== 'name' && !(c.icon && c.word && !c.word.startsWith(' '))) say(`short «${c.short}» — не «значок слово»`)
    if (c.twin && !keys.has(c.twin)) say(`twin ${c.twin} — такої колонки нема`)
    for (const p of Object.values(c.cell || {}).flat()) if (typeof p === 'string' && !keys.has(p)) say(`cell → ${p} — такої колонки нема`)
  }
  const fams = new Map()  // a column with no family is one of its own; a lab's column — one for all five labs
  for (const c of cols) if (c.icon) fams.set(c.icon, new Set([...(fams.get(c.icon) || []), c.fam || c.key]))
  for (const [icon, f] of fams) if (f.size > 1) out.push(`значок ${icon} — у кількох родинах: ${[...f].join(', ')}`)
  return out
}

// { name, file, text, cols, bad, fresh }: a lab's column once, said of «this lab»; the sections in the catalog's order
export async function build(name) {
  await useSite(name)
  const all = allColumns(DATA)
  const seen = new Set()
  const cols = all.map((c) => ({ ...c, key: c.lab ? rel(c.key, c.lab) : c.key })).filter((c) => !seen.has(c.key) && seen.add(c.key))
    .sort((a, b) => catRank(a.cat) - catRank(b.cat))
  const cats = [...new Set([...(site.table.cats || []), ...cols.map((c) => c.cat), 'Опитування', 'Свої'])].sort((a, b) => catRank(a) - catRank(b))
  const text = `${JSON.stringify({ site: name, cats, cols: cols.map(row) }, null, 2)}\n`
  const file = join(ROOT, SITES[name], 'api/table_cols.json')
  return { name, file, text, cols, bad: faults(cols, all), fresh: existsSync(file) && readFileSync(file, 'utf8') === text }
}
