import { answers, hasValue, numberOf, option, optionLabel, picks, yes } from './table.js'

// the order of the rows and the groups they fall in (T315 §4, T460 §4): several columns at once, level after level

// a key to sort by; empty cells go last whichever way
export function sortKey(col, row) {
  const v = col.get(row)
  if (!hasValue(v)) return null
  if (col.type === 'number') return numberOf(v)
  if (picks(col)) return Math.min(...answers(v).map((id) => Object.keys(col.options || {}).indexOf(id)).map((i) => (i < 0 ? 999 : i)))
  if (yes(col)) return 0
  return String(v).toLowerCase()
}
// texts with numbers in them go as people count: «25-2» before «25-10»
export function compare(a, b) {
  if (a === null || b === null) return (a === null) - (b === null)
  return typeof a === 'number' && typeof b === 'number' ? a - b : String(a).localeCompare(String(b), 'uk', { numeric: true })
}
// rows by levels [{ col, desc }]: the first decides, the next breaks its ties, the name breaks the last
export const sorter = (levels) => (a, b) => {
  for (const { col, desc } of levels) {
    const ka = sortKey(col, a)
    const kb = sortKey(col, b)
    if (ka === null || kb === null) {
      if (ka !== kb) return (ka === null) - (kb === null)
      continue
    }
    const d = compare(ka, kb)
    if (d) return desc ? -d : d
  }
  return compare(a.name || '', b.name || '')
}

const rank = (col, id) => { const i = Object.keys(col.options || {}).indexOf(id); return i < 0 ? 999 : i }
const p2 = (n) => String(n).padStart(2, '0')
const dayOf = (v) => { const d = new Date(v); return `${d.getFullYear()}-${p2(d.getMonth() + 1)}-${p2(d.getDate())}` }  // the reader's day, not UTC's

// the group a row falls in by any column: { key, at, text } — rows of one key share a group, `at` puts the groups in order,
// the empty one last. A checkmark — так / ні; answers — the set of them; a date — its day; a number — its value
export function groupOf(col, row) {
  const v = col.get(row)
  if (!hasValue(v)) return { key: null, at: null, text: yes(col) ? `${col.short} ні` : `${col.short === col.title ? '' : `${col.short} `}порожньо` }
  if (yes(col)) return { key: 1, at: 0, text: `${col.short} так` }
  if (picks(col)) {
    const ids = answers(v).sort((a, b) => rank(col, a) - rank(col, b))
    return { key: ids.join(), at: rank(col, ids[0]), text: ids.map((id) => optionLabel(option(col, id))).join(', ') }
  }
  if (col.type === 'date') return { key: dayOf(v), at: dayOf(v), text: new Date(v).toLocaleDateString('uk-UA', { day: 'numeric', month: 'long', year: 'numeric' }) }
  if (col.type === 'number') return { key: numberOf(v) ?? String(v), at: numberOf(v) ?? String(v), text: `${col.short} ${v}` }  // a bare «5» says nothing
  return { key: String(v).toLowerCase(), at: String(v).toLowerCase(), text: String(v) }
}
// rows in groups inside groups, a level per column: [{ id, key, text, col, rows, kids }] — `kids` is null at the last level
export function groups(rows, cols, path = '') {
  if (!cols.length) return null
  const out = new Map()
  for (const r of rows) {
    const g = groupOf(cols[0], r)
    const id = `${path}/${g.key}`
    if (!out.has(id)) out.set(id, { ...g, id, col: cols[0], rows: [] })
    out.get(id).rows.push(r)
  }
  return [...out.values()].sort((a, b) => compare(a.at, b.at) || compare(a.key, b.key))
    .map((g) => ({ ...g, kids: groups(g.rows, cols.slice(1), g.id) }))
}
