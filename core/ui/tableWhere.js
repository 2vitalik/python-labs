import { passes } from './tableFilter.js'

// the filter of a view, two levels deep (T460 §3): rows of conditions. With `any` off every row must hold, and a row of
// several conditions holds when one of them does — (A або B) і C; with `any` on it is the other way round — (A і B) або C.
// A condition: { id, spec, not } — a column's id, its filter as tableFilter.js reads it, «не».
// The URL and a saved view keep plain rows as they always were — f.<id>=spec — and anything more in one key:
// w=[any;]row;row — row: cond|cond — cond: [!]id=spec, with \ before ; | \ inside a spec
const cond = (id, spec, not = false) => ({ id, spec: String(spec), not })
const esc = (s) => s.replace(/[\\;|]/g, '\\$&')
const unesc = (s) => s.replace(/\\(.)/g, '$1')
// cut at a separator that is not escaped; the pieces keep their escapes for the next cut
function cut(text, sep) {
  const out = ['']
  for (let i = 0; i < text.length; i++) {
    if (text[i] === '\\' && i + 1 < text.length) out[out.length - 1] += text[i] + text[++i]
    else if (text[i] === sep) out.push('')
    else out[out.length - 1] += text[i]
  }
  return out
}
function readCond(text) {
  const not = text.startsWith('!')
  const at = text.indexOf('=')
  const spec = at < 0 ? '' : unesc(text.slice(at + 1))
  return at > Number(not) && spec ? cond(text.slice(Number(not), at), spec, not) : null
}

export const hasWhere = (q) => (q.w !== undefined && q.w !== '') || Object.keys(q).some((k) => k.startsWith('f.') && q[k] !== undefined && q[k] !== '')
export function readWhere(query) {
  const parts = cut(String(query.w || ''), ';')
  const any = parts[0] === 'any'
  const rows = parts.slice(Number(any)).map((row) => cut(row, '|').map(readCond).filter(Boolean)).filter((r) => r.length)
  for (const [k, v] of Object.entries(query)) if (k.startsWith('f.') && v !== undefined && v !== '') rows.push([cond(k.slice(2), v)])
  return { any: any && !!rows.length, rows }
}
// plain rows alone, a column once — the old keys; else the whole of it in `w`
const plain = (w) => !w.any && w.rows.every((r) => r.length === 1 && !r[0].not) && new Set(w.rows.map((r) => r[0].id)).size === w.rows.length
export function writeWhere(w) {
  if (plain(w)) return Object.fromEntries(w.rows.map(([c]) => [`f.${c.id}`, c.spec]))
  return { w: [...(w.any ? ['any'] : []), ...w.rows.map((r) => r.map((c) => `${c.not ? '!' : ''}${c.id}=${esc(c.spec)}`).join('|'))].join(';') }
}

// does a row of the table pass; the conditions come with their columns found (`col`) — one whose column is gone does not
// count; one that names a brick (bricks.js) comes with the brick's own filter found (`in`) and holds when that passes.
// `skip` — but for that column's own plain condition
export function passesWhere(w, row, skip = '') {
  const hit = (c) => (c.in ? passesWhere(c.in, row) : passes(c.col, row, c.spec)) !== c.not
  const rows = w.rows.map((r) => r.filter((c) => c.col || c.in)).filter((r) => r.length && !(skip && r.length === 1 && !r[0].not && r[0].id === skip))
  return !rows.length || (w.any ? rows.some((r) => r.every(hit)) : rows.every((r) => r.some(hit)))
}

// the tree changed — each gives a new one. (i, j): row i, its condition j
export const addRow = (w, id, spec, not = false) => ({ ...w, rows: [...w.rows, [cond(id, spec, not)]] })
export const addAlt = (w, i, id, spec, not = false) => ({ ...w, rows: w.rows.map((r, k) => (k === i ? [...r, cond(id, spec, not)] : r)) })
export const dropCond = (w, i, j) => ({ ...w, rows: w.rows.map((r, k) => (k === i ? r.filter((_, m) => m !== j) : r)).filter((r) => r.length) })
// `patch` — { spec } or { not }; an empty spec takes the condition off
export const setCond = (w, i, j, patch) => (patch.spec === ''
  ? dropCond(w, i, j) : { ...w, rows: w.rows.map((r, k) => (k === i ? r.map((c, m) => (m === j ? { ...c, ...patch } : c)) : r)) })
export const setAny = (w, any) => ({ ...w, any })
// a column's own plain condition — what its header's menu and the line of totals set: changed, added, or taken off with ''
const own = (id) => (r) => r.length === 1 && !r[0].not && r[0].id === id
export function setPlain(w, id, spec) {
  const i = w.rows.findIndex(own(id))
  return i < 0 ? (spec ? addRow(w, id, spec) : w) : setCond(w, i, 0, { spec })
}
export const plainOf = (w) => Object.fromEntries(w.rows.filter((r) => r.length === 1 && !r[0].not).map(([c]) => [c.id, c.spec]).reverse())
export const fromPlain = (map) => ({ any: false, rows: Object.entries(map).filter(([, s]) => s).map(([id, s]) => [cond(id, s)]) })
export const condsOf = (w) => w.rows.flat()

// the filter in words: word(cond) says one condition («🤖 ні»); «не» goes before it, a row of several stands in brackets
export function whereText(w, word) {
  const say = (c) => `${c.not ? 'не ' : ''}${word(c)}`
  const [inner, outer] = w.any ? [' і ', ' або '] : [' або ', ' і ']
  return w.rows.map((r) => (r.length > 1 && w.rows.length > 1 ? `(${r.map(say).join(inner)})` : r.map(say).join(inner))).join(outer)
}
